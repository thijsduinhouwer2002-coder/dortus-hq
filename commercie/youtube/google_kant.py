#!/usr/bin/env python3
"""Draait alleen in GitHub Actions (.github/workflows/youtube.yml). Praat met Google met de sleutels uit de secrets.

Leest een opdracht (json) en schrijft een antwoord (json). Het antwoord komt in een openbare tak: er staat dus nooit
een sleutel in, en de inhoud is versleuteld: alleen de aanvrager kan hem lezen (uploadadres, titels van geplande video's,
cijfers). Alleen de reden van een fout is leesbaar.
"""
import json
import os
import subprocess
import sys
import tempfile
import urllib.error
import urllib.parse
import urllib.request
from datetime import date, datetime, timedelta, timezone

API = os.environ.get("YT_API", "https://www.googleapis.com")
TOKEN = os.environ.get("YT_TOKEN", "https://oauth2.googleapis.com/token")
CIJFERS = os.environ.get("YT_CIJFERS", "https://youtubeanalytics.googleapis.com/v2/reports")
KANAAL = "UCTspMNCOwnBkGT2LZ7tB2dg"  # @Dortusapps; er is nog een ander kanaal dat ook Dortus heet
BASIS = "https://www.googleapis.com/auth/"
NODIG = [BASIS + "youtube.upload", BASIS + "youtube.readonly"]


class Stop(Exception):
    """Fout met een tekst die openbaar mag zijn."""


def verzoek(url, data=None, kop=None, methode=None):
    r = urllib.request.Request(url, data=data, headers=kop or {}, method=methode)
    try:
        with urllib.request.urlopen(r, timeout=120) as a:
            return a.headers, a.read()
    except urllib.error.HTTPError as e:
        # Alleen de korte reden van Google doorgeven, nooit het hele antwoord of het adres.
        try:
            f = json.loads(e.read()).get("error", {})
            if isinstance(f, dict):
                reden = (f.get("errors") or [{}])[0].get("reason") or f.get("status")
            else:
                reden = f
        except ValueError:
            reden = "geen uitleg"
        raise Stop(f"Google zei nee: {e.code} {reden}") from None


def inloggen():
    velden = {k: os.environ.get(k, "").strip() for k in ("YT_CLIENT_ID", "YT_CLIENT_SECRET", "YT_REFRESH_TOKEN")}
    leeg = [k for k, v in velden.items() if not v]
    if leeg:
        raise Stop("deze secrets ontbreken nog: " + ", ".join(leeg))
    data = urllib.parse.urlencode({
        "client_id": velden["YT_CLIENT_ID"], "client_secret": velden["YT_CLIENT_SECRET"],
        "refresh_token": velden["YT_REFRESH_TOKEN"], "grant_type": "refresh_token"}).encode()
    antwoord = json.loads(verzoek(TOKEN, data)[1])
    return antwoord["access_token"], antwoord.get("scope", "").split()


def haal(token, pad, **vraag):
    return json.loads(verzoek(f"{API}/youtube/v3/{pad}?{urllib.parse.urlencode(vraag)}",
                              kop={"Authorization": "Bearer " + token})[1])


def kanaal(token):
    items = haal(token, "channels", part="snippet,contentDetails,statistics", mine="true").get("items", [])
    if not items:
        raise Stop("bij deze toestemming hoort geen YouTube-kanaal")
    k = items[0]
    if k["id"] != KANAAL:
        raise Stop(f"verkeerd kanaal: {k['snippet'].get('customUrl') or k['id']}, verwacht @Dortusapps")
    return k


def controleer(o):
    """Alles wat een video openbaar of fout kan maken, moet uitdrukkelijk in de opdracht staan."""
    titel = o.get("titel", "")
    if not titel or len(titel) > 100 or "<" in titel or ">" in titel:
        raise Stop("titel moet 1 tot 100 tekens zijn, zonder < of >")
    tekst = o.get("beschrijving", "")
    if len(tekst.encode()) > 5000 or "<" in tekst or ">" in tekst:
        raise Stop("beschrijving mag hooguit 5000 bytes zijn, zonder < of >")
    if not isinstance(o.get("computerstem_of_bewerkt"), bool):
        raise Stop("computerstem_of_bewerkt moet true of false zijn")
    if not isinstance(o.get("grootte"), int) or o["grootte"] < 1:
        raise Stop("grootte van de video ontbreekt")
    stand = o.get("stand")
    if stand not in ("prive", "gepland", "openbaar"):
        raise Stop("stand moet prive, gepland of openbaar zijn")
    status = {"privacyStatus": "public" if stand == "openbaar" else "private",
              "selfDeclaredMadeForKids": False, "embeddable": True,
              "containsSyntheticMedia": o["computerstem_of_bewerkt"]}
    if stand == "gepland":
        try:
            t = datetime.fromisoformat(o.get("tijd", "").replace("Z", "+00:00"))
        except ValueError:
            t = None
        if t is None or t.tzinfo is None:
            raise Stop("tijd moet een datum met tijdzone zijn")
        if t < datetime.now(timezone.utc) + timedelta(minutes=15):
            raise Stop("tijd ligt niet minstens 15 minuten in de toekomst")
        status["publishAt"] = t.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    elif o.get("tijd"):
        raise Stop("een tijd hoort alleen bij stand gepland")
    return {"snippet": {"title": titel, "description": tekst, "tags": o.get("tags", []),
                        "categoryId": str(o.get("categorie", "28")), "defaultLanguage": "en"}, "status": status}


def al_geplaatst(token, k, titel):
    lijst = k["contentDetails"]["relatedPlaylists"]["uploads"]
    items = haal(token, "playlistItems", part="snippet", playlistId=lijst, maxResults=50).get("items", [])
    return any(i["snippet"]["title"].strip().lower() == titel.strip().lower() for i in items)


def versleutel(tekst, certificaat):
    with tempfile.NamedTemporaryFile("w", suffix=".pem") as c:
        c.write(certificaat)
        c.flush()
        return subprocess.run(["openssl", "cms", "-encrypt", "-aes-256-cbc", "-outform", "PEM", c.name],
                              input=tekst.encode(), check=True, capture_output=True).stdout.decode()


def upload(token, o):
    video = controleer(o)
    k = kanaal(token)
    if not o.get("zelfde_titel_mag") and al_geplaatst(token, k, o["titel"]):
        raise Stop("er staat al een video met deze titel bij de laatste 50")
    kop, _ = verzoek(f"{API}/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status",
                     json.dumps(video).encode(),
                     {"Authorization": "Bearer " + token, "Content-Type": "application/json; charset=UTF-8",
                      "X-Upload-Content-Length": str(o["grootte"]), "X-Upload-Content-Type": "video/mp4"}, "POST")
    if not kop.get("Location"):
        raise Stop("Google gaf geen uploadadres")
    return {"uploadadres": kop["Location"]}


def video_status(token, o):
    kanaal(token)
    items = haal(token, "videos", part="snippet,status,processingDetails", id=o["video"]).get("items", [])
    if not items:
        raise Stop("video niet gevonden")
    v = items[0]
    return {"titel": v["snippet"]["title"], "stand": v["status"]["privacyStatus"],
            "gepland": v["status"].get("publishAt"), "upload": v["status"]["uploadStatus"],
            "verwerking": v.get("processingDetails", {}).get("processingStatus")}


def lijst(token, _o):
    """De laatste 50, ook prive en gepland. Handig voor: staat hij klaar, is hij echt online, staat hij er dubbel op?"""
    speel = kanaal(token)["contentDetails"]["relatedPlaylists"]["uploads"]
    items = haal(token, "playlistItems", part="contentDetails", playlistId=speel, maxResults=50).get("items", [])
    nrs = ",".join(i["contentDetails"]["videoId"] for i in items)
    videos = haal(token, "videos", part="snippet,status", id=nrs, maxResults=50).get("items", []) if nrs else []
    return {"videos": [{"video": v["id"], "titel": v["snippet"]["title"], "stand": v["status"]["privacyStatus"],
                        "gepland": v["status"].get("publishAt"), "op": v["snippet"].get("publishedAt")}
                       for v in videos]}


def beschrijvingen(token, _o):
    """Alleen lezen: tekst en weergaven van alle openbare video's. Prive en gepland blijven weg, het antwoord is openbaar."""
    speel = kanaal(token)["contentDetails"]["relatedPlaylists"]["uploads"]
    uit, blad = [], {}
    while True:
        a = haal(token, "playlistItems", part="contentDetails", playlistId=speel, maxResults=50, **blad)
        nrs = ",".join(i["contentDetails"]["videoId"] for i in a.get("items", []))
        videos = haal(token, "videos", part="snippet,status,statistics", id=nrs, maxResults=50).get("items", []) if nrs else []
        uit += [{"video": v["id"], "titel": v["snippet"]["title"], "beschrijving": v["snippet"].get("description", ""),
                 "weergaven": int(v.get("statistics", {}).get("viewCount", 0))}
                for v in videos if v["status"]["privacyStatus"] == "public"]
        if not a.get("nextPageToken"):
            return {"videos": sorted(uit, key=lambda v: -v["weergaven"])}
        blad = {"pageToken": a["nextPageToken"]}


def miniatuur(token, o, map_):
    kanaal(token)
    beeld = os.path.join(map_, "miniatuur.jpg")
    if not os.path.isfile(beeld) or os.path.getsize(beeld) > 2_000_000:
        raise Stop("miniatuur ontbreekt of is groter dan 2 MB")
    with open(beeld, "rb") as f:
        verzoek(f"{API}/upload/youtube/v3/thumbnails/set?uploadType=media&videoId={urllib.parse.quote(o['video'])}",
                f.read(), {"Authorization": "Bearer " + token, "Content-Type": "image/jpeg"}, "POST")
    return {"miniatuur": "gezet"}


def rapport(token, **vraag):
    tot = date.today()
    vraag = {"ids": "channel==MINE", "startDate": str(tot - timedelta(days=28)), "endDate": str(tot), **vraag}
    a = json.loads(verzoek(CIJFERS + "?" + urllib.parse.urlencode(vraag),
                           kop={"Authorization": "Bearer " + token})[1])
    namen = [c["name"] for c in a.get("columnHeaders", [])]
    return [dict(zip(namen, r)) for r in a.get("rows") or []]


def cijfers(token, _o):
    kanaal(token)
    return {"dagen": 28,
            "video": rapport(token, dimensions="video", sort="-views", maxResults=50,
                             metrics="views,averageViewDuration,averageViewPercentage,subscribersGained"),
            "herkomst": rapport(token, dimensions="insightTrafficSourceType", sort="-views", metrics="views")}


def proef(token, scopes):
    k = kanaal(token)
    mist = [s.rsplit("/", 1)[1] for s in NODIG + [BASIS + "yt-analytics.readonly"] if s not in scopes]
    return {"kanaal": k["snippet"].get("customUrl"), "videos": k["statistics"].get("videoCount"), "toestemming_mist": mist}


def main(opdracht, uit):
    try:
        with open(opdracht) as f:
            o = json.load(f)
        token, scopes = inloggen()
        soort = o.get("soort")
        if soort == "proef":
            a = proef(token, scopes)
        elif soort == "upload":
            a = upload(token, o)
        elif soort == "status":
            a = video_status(token, o)
        elif soort == "lijst":
            a = lijst(token, o)
        elif soort == "beschrijvingen":
            a = beschrijvingen(token, o)
        elif soort == "miniatuur":
            a = miniatuur(token, o, os.path.dirname(opdracht))
        elif soort == "cijfers":
            a = cijfers(token, o)
        else:
            raise Stop("onbekende soort opdracht")
        a = {"goed": True, "versleuteld": versleutel(json.dumps(a, ensure_ascii=False), o["certificaat"])}
    except Stop as e:
        a = {"goed": False, "fout": str(e)}
    except Exception as e:  # noqa: BLE001  het antwoord is openbaar: alleen het soort fout noemen
        a = {"goed": False, "fout": "onverwachte fout: " + type(e).__name__}
    with open(uit, "w") as f:
        json.dump(a, f, indent=1, ensure_ascii=False)
    print("goed" if a["goed"] else a["fout"])


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
