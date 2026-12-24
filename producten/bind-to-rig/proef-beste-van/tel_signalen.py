"""E47: hoe vaak wijst een signaal de betere van twee aan? (signalen-uitslag.json)"""
import itertools
import json
import os

from laden import maat

U = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "signalen-uitslag.json")))
print(len(U), "figuren", list(U))
for paren in ([("k03", "afstand"), ("k03", "warmte")], [("afstand", "warmte")]):
    print(paren)
    for s in ("rek_max_pct", "posecontrole", "ver", "sprong", "scheef"):
        g = f = 0
        for u in U.values():
            for a, b in paren:
                v = maat.vergelijk(u[a], u[b])
                d = u[b][s] - u[a][s]
                if v and abs(d) > 1e-9:
                    g, f = g + ((d > 0) == (v > 0)), f + ((d > 0) != (v > 0))
        print(f"  {s:14} goed {g} fout {f}", "| maker zelf hoger dan de beste manier:", sum(u["maker"][s] > min(u[k][s] for k in ("k03", "afstand", "warmte")) for u in U.values()))
