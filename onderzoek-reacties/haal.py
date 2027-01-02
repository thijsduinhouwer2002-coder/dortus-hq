#!/usr/bin/env python3
"""Leest openbare YouTube-reacties en antwoorden met de officiele YouTube Data API (alleen lezen, gratis quotum).
Opdracht Thijs 2 jan 2027. Namen van schrijvers en mailadressen gaan er meteen uit; alleen "maker" blijft staan."""
import json, os, re, sys, urllib.error, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
API = "https://www.googleapis.com/youtube/v3/"
MAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
AT = re.compile(r"(?<!\w)@[\w.\-]+")
op = [0]


def vraag(eind, **p):
    op[0] += 100 if eind == "search" else 1
    p["key"] = os.environ["YOUTUBE_API_KEY"]
    try:
        with urllib.request.urlopen(API + eind + "?" + urllib.parse.urlencode(p), timeout=30) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:  # nooit de url printen: daar staat de sleutel in
        try:
            reden = json.load(e)["error"]["errors"][0]["reason"]
        except Exception:
            reden = "?"
        if reden != "commentsDisabled":
            print("API-fout", e.code, eind, reden, file=sys.stderr)
    except Exception as e:
        print("fout", eind, type(e).__name__, file=sys.stderr)
    return {}


def reactie(s, kanaal):
    return {"t": AT.sub("@iemand", MAIL.sub("[mail]", s.get("textOriginal") or s["textDisplay"])), "l": s["likeCount"],
            "d": s["publishedAt"][:10], "maker": s.get("authorChannelId", {}).get("value") == kanaal}


def video(v, paginas):
    kanaal, uit, tok = v["snippet"]["channelId"], [], None
    for _ in range(paginas):
        r = vraag("commentThreads", part="snippet,replies", videoId=v["id"], maxResults=100, order="relevance",
                  textFormat="plainText", **({"pageToken": tok} if tok else {}))
        for i in r.get("items", []):
            n, antw = i["snippet"]["totalReplyCount"], i.get("replies", {}).get("comments", [])
            if n > len(antw):
                antw = vraag("comments", part="snippet", parentId=i["id"], maxResults=100, textFormat="plainText").get("items", antw)
            c = reactie(i["snippet"]["topLevelComment"]["snippet"], kanaal)
            c["a"] = [reactie(a["snippet"], kanaal) for a in sorted(antw, key=lambda a: a["snippet"]["publishedAt"])]
            uit.append(c)
        tok = r.get("nextPageToken")
        if not tok:
            break
    st = v["statistics"]
    return {"id": v["id"], "titel": v["snippet"]["title"], "kanaal": v["snippet"]["channelTitle"], "datum": v["snippet"]["publishedAt"][:10],
            "views": int(st.get("viewCount", 0)), "aantal": int(st.get("commentCount", 0)), "q": v["q"],
            "tekst": MAIL.sub("[mail]", v["snippet"]["description"])[:600], "reacties": uit}


def main():
    o = json.load(open(sys.argv[1], encoding="utf-8"))
    bron = {i: "los" for i in o.get("videos", [])}
    for q in o.get("zoek", []):
        for i in vraag("search", part="id", q=q, type="video", maxResults=50, order="relevance", relevanceLanguage="en").get("items", []):
            bron.setdefault(i["id"]["videoId"], q)
    ids, vs = list(bron), []
    for k in range(0, len(ids), 50):
        vs += vraag("videos", part="snippet,statistics", id=",".join(ids[k:k + 50])).get("items", [])
    per, kies = {}, []
    for v in sorted(vs, key=lambda v: ids.index(v["id"])):
        v["q"] = bron[v["id"]]
        if int(v["statistics"].get("commentCount", 0)) < o.get("min", 5) or per.get(v["q"], 0) >= o.get("per_zoek", 25) and v["q"] != "los":
            continue
        per[v["q"]] = per.get(v["q"], 0) + 1
        kies.append(v)
    with ThreadPoolExecutor(8) as ex:
        uit = list(ex.map(lambda v: video(v, o.get("paginas", 2)), kies))
    json.dump(uit, open("reacties.json", "w", encoding="utf-8"), ensure_ascii=False)
    n = sum(len(v["reacties"]) for v in uit)
    print(len(uit), "video's", n, "reacties", sum(len(c["a"]) for v in uit for c in v["reacties"]), "antwoorden", op[0], "eenheden")


main()
