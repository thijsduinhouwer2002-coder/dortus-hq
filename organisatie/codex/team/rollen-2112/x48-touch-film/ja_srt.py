"""Japanse ondertitels op de tijden van de Engelse. python3 ja_srt.py tekst/ja-ondertitels.txt <engels.srt> <uit.srt>  (film.json naast --film voor de gemeten seconden)
ja-ondertitels.txt: per regel "Engelse zin | Japanse tekst", \\n is een regeleinde. Klopt een zin niet precies met de stem, dan stopt het script."""
import json, os, re, sys
Z, EN, UIT = sys.argv[1:4]; kaal = lambda t: re.sub(r"[^a-z0-9]", "", t.lower())
sec = json.load(open(sys.argv[5], encoding="utf-8"))["seconden"] if len(sys.argv) > 5 and sys.argv[4] == "--film" else None
zin = [[q.strip() for q in r.split(" | ")] for r in open(Z, encoding="utf-8").read().splitlines() if r.strip()]
cue = [(a, b, " ".join(t.split())) for a, b, t in re.findall(r"(\d\d:\d\d:\d\d,\d+) --> (\d\d:\d\d:\d\d,\d+)\n(.+(?:\n.+)*)", open(EN, encoding="utf-8").read())]
sec_ = lambda x: sum(float(q) * w for q, w in zip(x.replace(",", ".").split(":"), (3600, 60, 1)))
def st(T): m = round(T * 1000); return f"{m // 3600000:02d}:{m // 60000 % 60:02d}:{m // 1000 % 60:02d},{m % 1000:03d}"
breed = lambda t: sum(.5 if ord(c) < 256 else 1 for c in t); uit, i, snel = [], 0, []
for n, (en, ja) in enumerate(zin, 1):
    begin = i; t = ""; wil = re.compile("^" + re.escape(kaal(en.replace("{sec}", "SECSEC"))).replace("secsec", "[a-z0-9]+") + "$")
    while i < len(cue) and not wil.match(kaal(t)):
        t += " " + cue[i][2]; i += 1
        if len(t) > len(en) + 40: break
    if not wil.match(kaal(t)): sys.exit(f"FOUT: Japans regel {n} past niet: '{en}' tegenover '{t.strip()}'")
    if "{sec}" in ja:
        if sec is None: sys.exit("FOUT: geef --film film.json voor de seconden")
        ja = ja.replace("{sec}", f"{sec}秒" if sec < 100 else f"約{round(sec / 60)}分")
    ja = ja.replace("\\n", "\n")
    if max(map(breed, ja.split("\n"))) > 18.5 or ja.count("\n") > 1: sys.exit(f"FOUT: Japans regel {n} is te lang: {ja}")
    a, e = sec_(cue[begin][0]), sec_(cue[i - 1][1]); vlg = sec_(cue[i][0]) if i < len(cue) else e + 1.5; e = max(e, min(vlg - .04, e + 1.5)); v = breed(ja.replace("\n", "")) / (e - a)   # tot de volgende zin laten staan
    if v > 7: snel.append(f"{n} ({v:.1f} per s)")
    uit.append(f"{n}\n{st(a)} --> {st(e)}\n{ja}\n")
if i != len(cue): sys.exit(f"FOUT: {len(cue) - i} Engelse ondertitels zonder Japans, vanaf '{cue[i][2]}'")
open(UIT, "w", encoding="utf-8").write("\n".join(uit)); print(len(uit), "Japanse ondertitels:", os.path.basename(UIT)); print("LET OP te snel om te lezen: " + ", ".join(snel) if snel else "leestempo goed")
