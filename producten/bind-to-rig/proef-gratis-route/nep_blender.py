"""Doet voor de droge test alsof hij Blender is: schrijft een uitslag, hangt of valt om. Wordt nooit in een echte run gebruikt."""
import json
import os
import sys
import time

naam, pad, _, oud = sys.argv[sys.argv.index("--") + 1:][:4]
doe = os.environ.get("NEP", "goed")
with open(os.environ["NEP_TELLER"], "a", encoding="utf-8") as f:
    f.write(naam + "\n")
with open(oud[4:], encoding="utf-8") as f:
    u = json.load(f)
r = u["routes"]
u["routes"] = {"automatisch": r["automatisch"], "samenvoegen": dict(r["splitsen"], fout_pct=50.0)}
if doe == "om" and naam == "kaykit-barbarian":
    u["status"] = "BEZIG"
elif doe != "hangt":
    u["routes"]["gratis_eerlijk"] = r["splitsen"] if doe == "zelfde" else dict(r["splitsen"], fout_pct=0.0, rek_extra_pct=0.0, leeg=0, leeg_deel=0.0)
with open(pad, "w", encoding="utf-8") as f:
    json.dump(dict(u, status="BEZIG" if doe == "hangt" else u["status"]), f)
if doe == "hangt":
    time.sleep(60)
sys.exit(3 if doe == "om" and naam == "kaykit-barbarian" else 0)
