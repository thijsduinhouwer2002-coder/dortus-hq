"""Geeft bind-voor en bind-na één gezamenlijk figuurvak (beide figuren samen plus 2,5% lucht), zodat opmaak.py ze even groot en met ruimte plaatst.
python3 bind_vak.py <map met bind-voor.json en bind-na.json>      Direct na het renderen, gumroad_rest.sh doet dit zelf."""
import json, sys
P = [f"{sys.argv[1]}/bind-{n}.json" for n in ("voor", "na")]; D = [json.load(open(p)) for p in P]; F = [d.setdefault("figuur_echt", d["figuur"]) for d in D]
vak = [round(max(0, min(f[i] for f in F) - .025), 4) for i in (0, 1)] + [round(min(1, max(f[i] for f in F) + .025), 4) for i in (2, 3)]
for p, d in zip(P, D): d["figuur"] = vak; json.dump(d, open(p, "w"))
print("gezamenlijk vak", vak)
