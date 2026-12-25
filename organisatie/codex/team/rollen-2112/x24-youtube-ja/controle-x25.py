"""Strenge controle na keuring X25 (vervangt de tijdvergelijking van controle.py: blokken zijn samengevoegd). python controle-x25.py"""
import re, sys, glob, os, unicodedata as u
sys.stdout.reconfigure(encoding="utf-8"); H = os.path.dirname(os.path.abspath(__file__)); fout = 0
DUUR = {"1": 30.2, "2": 222, "3": 139.1, "4": 102, "5": 127}
def zeg(*a):
    global fout; fout += 1; print("  FOUT", *a)
br = lambda s: sum(1 if u.east_asian_width(c) in "FWA" else .5 for c in s)
def sec(t):
    m = re.fullmatch(r"(\d\d):([0-5]\d):([0-5]\d),(\d{3})", t); return int(m[1])*3600+int(m[2])*60+int(m[3])+int(m[4])/1000
def lees(p): return [b.split("\n") for b in open(p, encoding="utf-8").read().strip().split("\n\n")]
for d in sorted(glob.glob(H + "/[1-9]-*/")):
    k = os.path.basename(d[:-1])[0]; en = {b[1].split(" --> ")[0] for b in lees(d + "en-bron.srt")}; vorig = 0; v = []
    J = lees(d + "ja.srt")
    for i, b in enumerate(J, 1):
        a, e = b[1].split(" --> "); s, t = sec(a), sec(e); c = sum(map(br, b[2:])) / (t - s); v.append(c)
        if b[0] != str(i): zeg(k, i, "nummer")
        if a not in en: zeg(k, i, "start niet op een Engels blok")
        if s < vorig or t <= s or t > DUUR[k] + .1: zeg(k, i, "tijd")
        if not 1 <= len(b[2:]) <= 2 or max(map(br, b[2:])) > 18: zeg(k, i, "regels of breedte")
        if c > 7: zeg(k, i, "te snel", round(c, 1))
        vorig = t
    ti = open(d + "ja-titel.txt", encoding="utf-8").read().strip(); be = open(d + "ja-beschrijving.txt", encoding="utf-8").read(); tg = open(d + "ja-tags.txt", encoding="utf-8").read().strip()
    if len(ti) > 100 or re.search("[<>]", ti + be) or len(be.encode()) > 5000 or len(tg) > 500: zeg(k, "titel, beschrijving of tags")
    h = [int(m[1])*60+int(m[2]) for m in re.finditer(r"^(\d+):(\d\d) ", be, re.M)]
    if h and (h[0] or any(y - x < 10 for x, y in zip(h, h[1:])) or h[-1] > DUUR[k] - 10): zeg(k, "hoofdstukken", h)
    print(f"video {k}: {len(J)} blokken, gemiddeld {sum(v)/len(v):.1f} en hooguit {max(v):.1f} tekens/s, titel {len(ti)}, hoofdstukken {len(h)}")
print("FOUTEN:", fout); sys.exit(fout > 0)
