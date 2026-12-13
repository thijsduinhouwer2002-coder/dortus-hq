#!/usr/bin/env python3
"""YouTube-makers vinden voor reply-first outreach (Click Joints), 13 dec 2026, opdracht Thijs (GitHub-tools, top 1).

Zoekt met de officiele YouTube Data API v3 (sleutel YOUTUBE_API_KEY, alleen YouTube lezen, gratis quotum
10.000 eenheden per dag) naar kanalen die figuren, avatars of poppen maken, en schrijft een lijst naar
commercie/vinden/youtube-makers.md. Openbare repo: GEEN mailadressen of andere persoonsgegevens. We noteren
alleen OF er een mailadres in de beschrijving staat; het adres zelf zoekt de outreach-agent later op en zet
het in dortus-uitgaven. De sleutel wordt nooit geprint.

Quotum: search.list = 100 eenheden, channels.list = 1 per 50 kanalen. Standaard ~12 zoekopdrachten = ~1.250.
Gebruik: YOUTUBE_API_KEY=... python3 commercie/vinden/yt_makers.py ["eigen zoekterm"]
"""
import csv
import html
import datetime
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

MAP = os.path.dirname(os.path.abspath(__file__))
GEZIEN = os.path.join(MAP, "youtube-gezien.csv")
UIT = os.path.join(MAP, "youtube-makers.md")
API = "https://www.googleapis.com/youtube/v3/"

ZOEK = [
    "VRoid 3D print figure", "print my vtuber model", "vtuber figure 3d printed",
    "ball jointed doll blender", "BJD 3d print", "3d printed action figure blender",
    "articulated figure 3d print", "VRChat avatar 3d print", "indie game merch figure",
    "blender character to 3d print", "poseable figure 3d print", "Mixamo character 3d print",
    "resin kit doll 3d printed", "vtuber merch figure acrylic", "indie game plush figure kickstarter",
    "3d printed bjd articulated", "vroid model blender tutorial", "my oc as a figure 3d print",
]
SLEUTELWOORDEN = ["3d print", "3d-print", "resin", "figure", "figurine", "merch", "vtuber", "vroid", "vrchat",
                  "bjd", "doll", "etsy", "booth.pm", "gumroad", "ko-fi", "patreon", "commission", "blender", "indie"]
MAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
URL = re.compile(r"https?://[^\s<>\"')]+")
WINKELS = ("etsy.com", "booth.pm", "gumroad.com", "ko-fi.com", "patreon.com", "artstation.com", "itch.io",
           "cgtrader.com", "printables.com", "thangs.com", "cults3d.com", "makerworld.com", "superhivemarket.com")


def schoon(t):
    """Titels van anderen: geen gedachtestreepjes of pijpen in onze openbare repo (check.py)."""
    return re.sub(r"\s*[\u2012-\u2015\u2212]\s*", ", ", html.unescape(t)).replace("|", "/").strip()


def benaderd():
    """Alles wat al in een outreach-kaart of het logboek staat (namen, handles), kleine letters, voor overslaan."""
    import glob
    tekst = []
    root = os.path.dirname(os.path.dirname(MAP))
    for f in glob.glob(os.path.join(root, "commercie", "plaatsrij", "*.md")) + [os.path.join(root, "commercie", "geplaatst.md")]:
        try:
            tekst.append(open(f, encoding="utf-8").read().lower())
        except OSError:
            pass
    return "\n".join(tekst)


def al_benaderd(corpus, naam, handle):
    h = handle.lstrip("@").lower()
    n = naam.lower().strip()
    return (len(h) >= 4 and h in corpus) or (len(n) >= 5 and n in corpus)


def vraag(eind, **p):
    p["key"] = os.environ["YOUTUBE_API_KEY"]
    url = API + eind + "?" + urllib.parse.urlencode(p)
    try:
        with urllib.request.urlopen(url, timeout=30) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:  # url niet printen: daar staat de sleutel in
        reden = ""
        try:
            reden = json.load(e)["error"]["errors"][0]["reason"]
        except Exception:
            pass
        print(f"API-fout {e.code} bij {eind}: {reden}", file=sys.stderr)
        return None


def main():
    if not os.environ.get("YOUTUBE_API_KEY"):
        sys.exit("YOUTUBE_API_KEY ontbreekt")
    zoek = [a for a in sys.argv[1:] if a.strip()] or ZOEK
    gezien = set()
    if os.path.exists(GEZIEN):
        with open(GEZIEN, newline="", encoding="utf-8") as f:
            gezien = {r["kanaal"] for r in csv.DictReader(f)}
    nieuw, waarom = [], {}
    for term in zoek:
        d = vraag("search", part="snippet", q=term, type="video", maxResults=50,
                  relevanceLanguage="en", publishedAfter=(datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(days=365)).strftime("%Y-%m-%dT%H:%M:%SZ"))
        if d is None:
            continue
        for it in d.get("items", []):
            k = it["snippet"]["channelId"]
            if k in gezien:
                continue
            waarom.setdefault(k, (term, it["snippet"]["title"][:80]))
            if k not in nieuw:
                nieuw.append(k)
    rijen, overgeslagen = [], 0
    corpus = benaderd()
    for i in range(0, len(nieuw), 50):
        d = vraag("channels", part="snippet,statistics", id=",".join(nieuw[i:i + 50]))
        for c in (d or {}).get("items", []):
            s, st = c["snippet"], c.get("statistics", {})
            subs = int(st.get("subscriberCount", 0) or 0)
            if al_benaderd(corpus, s.get("title", ""), s.get("customUrl", "")):
                overgeslagen += 1
                continue
            beschr = s.get("description", "")
            laag = beschr.lower()
            links = sorted({u.rstrip(".,") for u in URL.findall(beschr)})
            winkel = sorted({w for w in WINKELS if any(w in u for u in links)})
            score = sum(w in laag for w in SLEUTELWOORDEN) + 2 * len(winkel) + (2 if MAIL.search(beschr) else 0)
            if not 1000 <= subs <= 500000:   # reply-first: kleine en middelgrote makers antwoorden vaker
                score -= 5
            term, video = waarom[c["id"]]
            rijen.append({"kanaal": c["id"], "naam": schoon(s.get("title", ""))[:60],
                          "handle": s.get("customUrl", ""), "land": s.get("country", "?"), "abonnees": subs,
                          "mail_in_beschrijving": "ja" if MAIL.search(beschr) else "nee",
                          "winkels": " ".join(winkel), "score": score, "zoekterm": term,
                          "video": schoon(video), "datum": datetime.date.today().isoformat()})
    rijen.sort(key=lambda r: -r["score"])
    velden = ["kanaal", "naam", "handle", "land", "abonnees", "mail_in_beschrijving", "winkels", "score", "zoekterm", "video", "datum"]
    nieuwbestand = not os.path.exists(GEZIEN)
    with open(GEZIEN, "a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=velden)
        if nieuwbestand:
            w.writeheader()
        w.writerows(rijen)
    with open(UIT, "w", encoding="utf-8") as f:
        f.write(f"# YouTube-makers, nieuw gevonden {datetime.date.today().isoformat()}\n\n")
        f.write("Bron: YouTube Data API v3 (GEZIEN), workflow youtube-makers.yml. Geen mailadressen in deze openbare repo; "
                "\"mail\" zegt alleen of er een adres in de kanaalbeschrijving staat. Score = passende woorden plus winkels "
                "plus mail; buiten 1.000 tot 500.000 abonnees min 5. Alles in youtube-gezien.csv wordt niet nog eens getoond.\n\n")
        f.write("| score | kanaal | land | abonnees | mail | winkels | gevonden via |\n|---|---|---|---|---|---|---|\n")
        for r in rijen[:60]:
            link = f"https://www.youtube.com/{r['handle']}" if r["handle"] else f"https://www.youtube.com/channel/{r['kanaal']}"
            f.write(f"| {r['score']} | [{r['naam']}]({link}) | {r['land']} | {r['abonnees']} | {r['mail_in_beschrijving']} | "
                    f"{r['winkels']} | {r['zoekterm']}: {r['video']} |\n")
    print(f"{overgeslagen} al benaderd, overgeslagen")
    print(f"{len(rijen)} nieuwe kanalen, top {min(60, len(rijen))} in {os.path.relpath(UIT)}")


if __name__ == "__main__":
    main()
