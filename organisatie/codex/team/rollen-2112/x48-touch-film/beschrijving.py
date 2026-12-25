"""Vult de hoofdstuktijden en de gemeten seconden in: python3 beschrijving.py <film-hoofdstukken.txt> <film.json> <uitmap>  ->  beschrijving-en.txt en beschrijving-ja.txt"""
import json, os, re, sys
H, FILM, UIT = sys.argv[1:4]; T = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tekst"); sec = json.load(open(FILM, encoding="utf-8"))["seconden"]
JA = {"Two characters holding hands": "手をつなぐ2人", "Why it goes wrong by hand": "手作業だとなぜ合わないのか", "Install the free add-on": "無料アドオンのインストール", "Bring in two characters": "VRoidのキャラを2人読み込む", "Make them hold hands": "手をつなぐポーズにする",
      "Check the hands": "手を確認する", "Change it, or pick another pose": "ポーズの調整と、ほかのポーズ", "What still goes wrong": "まだうまくいかないこと", "Try it on your own two": "自分のキャラで試してみる"}
h = [r.split(" ", 1) for r in open(H, encoding="utf-8").read().splitlines() if r]; s = [int(a) * 60 + int(b) for a, b in (t.split(":") for t, _ in h)]
if s[0] or len(h) < 3 or any(b - a < 10 for a, b in zip(s, s[1:])): sys.exit(f"FOUT: hoofdstukken kloppen niet voor YouTube: {h}")
for taal, naam, tijd in (("en", lambda n: n, f"{sec} seconds" if sec < 100 else f"about {round(sec / 60)} minutes"), ("ja", JA.__getitem__, f"{sec}秒" if sec < 100 else f"約{round(sec / 60)}分")):
    t = open(f"{T}/{taal}.txt", encoding="utf-8").read().replace("{HOOFDSTUKKEN}", "\n".join(f"{q} {naam(n)}" for q, n in h)).replace("{SEC}", tijd)
    if re.search(r"[{}<>]", t) or len(t.encode()) > 4950: sys.exit(f"FOUT: beschrijving {taal}: haken over of te lang ({len(t.encode())} bytes, YouTube neemt 5000)")
    open(f"{UIT}/beschrijving-{taal}.txt", "w", encoding="utf-8").write(t); print("beschrijving", taal, len(t.encode()), "bytes")
