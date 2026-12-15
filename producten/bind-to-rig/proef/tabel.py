"""Tabel uit de verslagen van meet.py:  python tabel.py <map>"""
import glob
import json
import os
import sys

KOP = ["Automatic Weights (Ctrl+P)", "Bind to rig prototype (v0)", "Click Bind v0.1"]
print("| model | punten | botten | lege punten Ctrl+P / v0 / v0.1 | botten met gewicht | lekken | tijd v0.1 s |")
print("|---|---|---|---|---|---|---|")
for p in sorted(glob.glob(os.path.join(sys.argv[1], "*-verslag.json"))):
    d = json.load(open(p, encoding="utf-8"))
    r = [d[k] for k in KOP]

    def lk(x):
        v = x.get("lekken")
        return "-" if v is None else (sum(v.values()) if isinstance(v, dict) else v)
    print(f"| {d['model']} | {d['punten']} | {d['botten_vervormend']} | "
          + " / ".join(str(x["lege_punten"]) for x in r) + " | "
          + " / ".join(str(x["botten_met_gewicht"]) for x in r) + " | "
          + " / ".join(str(lk(x)) for x in r) + f" | {r[2]['tijd_s']} |")
