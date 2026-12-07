"""Controle voorbeeld-zwaard (#1033): elk STL waterdicht, op het bed (z = 0), past op 256 mm, aantallen kloppen.
python3 controleer_zwaard.py   (trimesh)  geeft ALLES GOED of FOUT per regel."""
import json
import os
import sys

import numpy as np
import trimesh

HIER = os.path.dirname(os.path.abspath(__file__))
BED = 256.0
fout = 0
for naam in sorted(os.listdir(os.path.join(HIER, "stl"))):
    m = trimesh.load(os.path.join(HIER, "stl", naam), force="mesh")
    delen = m.split(only_watertight=False)
    ext = m.bounds[1] - m.bounds[0]
    onder = m.bounds[0][2]
    normaal = m.face_normals[:, 2]
    laag = m.triangles_center[:, 2] < onder + 0.05
    contact = m.area_faces[(normaal < -0.99) & laag].sum()
    ok = m.is_watertight and abs(onder) < 0.01 and max(ext[:2]) <= BED and ext[2] <= BED and contact > 1
    fout += not ok
    print(f"{'OK  ' if ok else 'FOUT'} {naam}: {len(delen)} deel/delen, waterdicht {m.is_watertight}, "
          f"maat {ext[0]:.1f} x {ext[1]:.1f} x {ext[2]:.1f} mm, z0 {onder:.2f}, plat contact {contact:.0f} mm2, "
          f"volume {m.volume / 1000:.1f} cm3")
u = json.load(open(os.path.join(HIER, "uitslag.json")))
if len(u["stukken"]) != 5 or any(s["status"] != "groen" for s in u["stukken"]):
    fout += 1
    print("FOUT uitslag: niet 5 groene stukken")
print("ALLES GOED" if not fout else f"{fout} FOUT")
sys.exit(1 if fout else 0)
