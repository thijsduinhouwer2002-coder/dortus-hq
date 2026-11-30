"""Olaf #663: CPU uit run1 en run2 samen. Per stand gemiddelde, mediaan en het bovenste kwart (de starts waarin
Windows elk beeld echt tekent; de runner heeft geen GPU en zakt per start soms naar bijna 0, zie per-seconde.txt).
Gebruik: python3 reken.py"""
import re, statistics, os
H = os.path.dirname(os.path.abspath(__file__))
v = {}
for r in ("run1", "run2"):
    for l in open(os.path.join(H, r, "cpu.txt")):
        m = re.match(r"(\w+) : CPU-s per 10 s (.*?) gemiddeld", l)
        if m:
            v.setdefault(m[1], []).extend(float(x) for x in m[2].split(" / "))
def kw(x):
    s = sorted(x); n = max(1, len(s) // 4); return statistics.mean(s[-n:])
rij = {}
for k, x in v.items():
    rij[k] = (statistics.mean(x), statistics.median(x), kw(x))
    print(f"{k:10s} n={len(x):2d} gemiddeld {rij[k][0]:.3f} mediaan {rij[k][1]:.3f} bovenste kwart {rij[k][2]:.3f}")
for h in ("120", "216"):
    for i, naam in enumerate(("gemiddeld", "mediaan", "bovenste kwart")):
        p = (rij["proef" + h][i] / rij["voor" + h][i] - 1) * 100
        pl = (rij["proef" + h + "b"][i] / rij["proef" + h][i] - 1) * 100
        print(f"{h} {naam}: proef tegen voor {p:+.0f} procent, placebo (proef b tegen proef) {pl:+.0f} procent")
