"""Galerij Click Cuts Lite (Beeldmaker, 30 nov 2026, issue #612), stap 1: het paard echt snijden met Lite.

blender -b --factory-startup --python snij.py -- <click_cuts_lite.zip> <modelmap horse_statue_01> <uit.blend> <uit.json>

Laadt Horse Statue 01 (Poly Haven, https://polyhaven.com/a/horse_statue_01, CC0, https://polyhaven.com/license),
maakt het LT_HOOGTE mm hoog en drukt de echte knoppen van Lite in, zoals een gebruiker: Make watertight copy, dan per
snede in LT_SNEDES (json-lijst van [stuk, as, plek_mm]; stuk = index in de lijst van stukken tot nu toe, of -1 voor
het hele model) een stuk aanklikken, Add cut, as en plek kiezen, Cut with pins. "Click a part and cut again" staat zo
in de beschrijving van Lite. Alles wat Lite teruggeeft (delen, maten, gaten, pennen, de regel in het paneel) gaat naar
<uit.json>. Geen AI-beeld. Het beeld is een render, geen foto van een print.
"""
import json
import os
import sys

import bmesh
import bpy
from mathutils import Matrix, Vector

a = sys.argv[sys.argv.index("--") + 1:]
ZIP, MODEL, BLEND, META = a[0], a[1], a[2], a[3]
HOOGTE = float(os.environ.get("LT_HOOGTE", "300"))
SNEDES = json.loads(os.environ.get("LT_SNEDES", '[[-1, "2", 0]]'))


def log(*t):
    print("[lt]", *t, flush=True)


bpy.ops.extensions.package_install_files(filepath=ZIP, repo="user_default", enable_on_install=True)
s = bpy.context.scene
for o in list(s.objects):
    bpy.data.objects.remove(o)
s.unit_settings.system, s.unit_settings.scale_length, s.unit_settings.length_unit = "METRIC", 0.001, "MILLIMETERS"
naam = os.path.basename(MODEL.rstrip("/"))
bpy.ops.import_scene.gltf(filepath=os.path.join(MODEL, f"{naam}_1k.gltf"))
ob = [o for o in s.objects if o.type == "MESH"][0]
for o in list(s.objects):
    if o is not ob:
        bpy.data.objects.remove(o)
ob.name = "Horse"
ob.data.transform(ob.matrix_world)
ob.matrix_world = Matrix.Identity(4)
zs = [v.co.z for v in ob.data.vertices]
ob.data.transform(Matrix.Scale(HOOGTE / (max(zs) - min(zs)), 4))
bm = bmesh.new()
bm.from_mesh(ob.data)
bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=0.05)
bm.to_mesh(ob.data)
bm.free()
ps = [v.co for v in ob.data.vertices]
mn = Vector([min(p[i] for p in ps) for i in range(3)])
mx = Vector([max(p[i] for p in ps) for i in range(3)])
ob.data.transform(Matrix.Translation(Vector((-(mn.x + mx.x) / 2, -(mn.y + mx.y) / 2, -mn.z))))
log("model mm", [round(v, 1) for v in (mx - mn)])


def kies(o):
    for x in s.objects:
        x.select_set(False)
    o.hide_set(False)
    o.select_set(True)
    bpy.context.view_layer.objects.active = o


uit = {"model_mm": [round(v, 1) for v in (mx - mn)], "knoppen": [], "snedes": []}
kies(ob)
r = bpy.ops.click_cuts_lite.make_watertight()
uit["knoppen"].append(["Make watertight copy", list(r)])
heel = bpy.context.view_layer.objects.active
stukken = []  # [object, gaten in wereld-mm (lijst van dicts p, n, pen_d)]
pennen = []
inst = s.click_cuts_lite
for nr, (st, as_, plek) in enumerate(SNEDES):
    bron = heel if st < 0 else stukken[st][0]
    kies(bron)
    r = bpy.ops.click_cuts_lite.add_cut()
    uit["knoppen"].append(["Add cut", list(r)])
    inst.as_ = str(as_)
    inst.plek_mm = float(plek)
    voor = set(s.objects)
    r = bpy.ops.click_cuts_lite.cut()
    uit["knoppen"].append(["Cut with pins", list(r)])
    nieuw = [o for o in s.objects if o not in voor]
    delen = sorted((o for o in nieuw if o.get("ccl_deel")), key=lambda o: o["ccl_deel"])
    oud = [] if st < 0 else stukken[st][1]
    if st >= 0:
        stukken[st] = None
    for d in delen:
        g = json.loads(d["ccl_gaten"])
        # gaten van eerdere snedes horen bij het stuk aan de kant waar ze liggen
        lo = [min((d.matrix_world @ v.co)[i] for v in d.data.vertices) for i in range(3)]
        hi = [max((d.matrix_world @ v.co)[i] for v in d.data.vertices) for i in range(3)]
        erf = [x for x in oud if all(lo[i] - 1 <= x["p"][i] <= hi[i] + 1 for i in range(3))]
        d.name = f"stuk {len(stukken) + 1}"
        stukken.append([d, g + erf])
    for o in nieuw:
        if o.get("ccl_pennen"):
            pennen.append({"naam": o.name, "n": o["ccl_pennen"], "d": o["ccl_pen_d"]})
            o.name = f"pennen snede {nr + 1}"
    uit["snedes"].append({"stuk": st, "as": as_, "plek_mm": plek, "paneel": inst.uitslag})
    log("snede", nr + 1, inst.uitslag.replace("\n", " | "))
stukken = [x for x in stukken if x]
uit["delen"] = []
for i, (d, g) in enumerate(stukken):
    d.name = f"stuk {i + 1}"
    d["lt_stuk"] = i + 1
    d["lt_gaten"] = json.dumps(g)
    uit["delen"].append({"naam": d.name, "maat_mm": [round(v, 1) for v in d.dimensions], "gaten": len(g),
                         "open": d.get("ccl_open")})
uit["pennen"] = pennen
log(json.dumps(uit))
json.dump(uit, open(META, "w"), indent=1)
bpy.ops.wm.save_as_mainfile(filepath=BLEND)
