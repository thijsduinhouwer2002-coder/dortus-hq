"""Controle voor elke vervanger (hoofdchat 12 dec): zit elke zichtbare stof van de avatar echt in de delen?

    blender -b figuur.blend --python toets_kleding.py

Gebruikt sneeuwbal/kleding.py (kapitein). Drukt per materiaal het deel van de punten dat verder dan 1,2 mm (op 300 mm)
van de delen ligt, en eindigt met KLEDING OK of KLEDING ONTBREEKT. Bij ONTBREEKT: geen beeld maken.
"""
import os
import sys

import bpy
import numpy as np
from mathutils.bvhtree import BVHTree

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.normpath(os.path.join(HIER, "..", "..", "..", "producten", "blender-gewrichten", "sneeuwbal")))
import kleding  # noqa: E402

sc = bpy.context.scene
dg = bpy.context.evaluated_depsgraph_get()
delen = [o for o in sc.objects if o.type == "MESH" and o.get("cj_figuur")]
def hoogte(o):
    zs = [(o.matrix_world @ v.co).z for v in o.data.vertices]
    return max(zs) - min(zs) if zs else 0
H = max(hoogte(o) for o in delen) if delen else 0
# de hele avatar (niet het losse gezicht: daar meet kleding.py de oogvlakken tegen de hoogte van het hoofd); één bron
bron = sorted((o for o in sc.objects if o.type == "MESH" and not o.get("cj_figuur") and len(o.data.materials) > 3
               and hoogte(o) > 0.5 * H), key=lambda o: (not o.name.startswith("ORIG"), o.name))[:1]
print(f"[kleding] {len(delen)} delen, bron {[o.name for o in bron]}", flush=True)
fout = []
for b in bron:
    fout += kleding.ontbrekend(b, delen, dg)
    # ook de cijfers van de stoffen die wel goed zijn, als bewijs
    bvhs = [BVHTree.FromPolygons([o.matrix_world @ v.co for v in o.data.vertices], [tuple(p.vertices) for p in o.data.polygons]) for o in delen]
    me = b.evaluated_get(dg).to_mesh(); mw = b.matrix_world
    co = [mw @ v.co for v in me.vertices]; h = max(p.z for p in co) - min(p.z for p in co)
    per = {}
    for p in me.polygons:
        per.setdefault(p.material_index, set()).update(p.vertices)
    for mi, vs in sorted(per.items()):
        pts = [co[i] for i in vs][::max(1, len(vs) // 300)]
        d = np.array([min(bv.find_nearest(p)[3] for bv in bvhs) for p in pts])
        naam = b.data.materials[mi].name if mi < len(b.data.materials) and b.data.materials[mi] else str(mi)
        print(f"[kleding] {naam:40s} ver {float(np.mean(d > kleding.AFSTAND * h)):.2f}", flush=True)
    b.evaluated_get(dg).to_mesh_clear()
print("[kleding] KLEDING ONTBREEKT " + repr(fout) if fout else "[kleding] KLEDING OK", flush=True)
