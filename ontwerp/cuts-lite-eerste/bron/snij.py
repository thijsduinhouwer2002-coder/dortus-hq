"""Eerste beeld Click Cuts Lite (Beeldmaker, 29 nov 2026, issue #570), stap 1: het paard echt snijden met Lite.

blender -b --factory-startup --python snij.py -- <click_cuts_lite.zip> <modelmap horse_statue_01> <uit.blend> <uit.json>

Laadt Horse Statue 01 (Poly Haven, https://polyhaven.com/a/horse_statue_01, CC0, https://polyhaven.com/license),
maakt het LT_HOOGTE mm hoog (standaard 300) en drukt de echte knoppen van Lite in, in de volgorde van een gebruiker:
Make watertight copy, Add cut, as LT_AS (standaard Y: van links naar rechts door het paard, zodat het snijvlak het
hele silhouet is), Cut with pins. Alles wat de add-on teruggeeft (delen, gaten, pennen, de regel in het paneel) gaat
naar <uit.json>; de scène met de gesneden delen naar <uit.blend> voor de render en de schermafbeelding.
Geen AI-beeld. Het beeld is een render, geen foto van een print.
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
AS = os.environ.get("LT_AS", "1")
PLEK = os.environ.get("LT_PLEK")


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
for o in s.objects:
    o.select_set(False)
ob.select_set(True)
bpy.context.view_layer.objects.active = ob

uit = {"model_mm": [round(v, 1) for v in (mx - mn)], "knoppen": []}
r = bpy.ops.click_cuts_lite.make_watertight()
uit["knoppen"].append(["Make watertight copy", list(r)])
r = bpy.ops.click_cuts_lite.add_cut()
uit["knoppen"].append(["Add cut", list(r)])
inst = s.click_cuts_lite
inst.as_ = AS
if PLEK:
    inst.plek_mm = float(PLEK)
uit["as"], uit["plek_mm"] = AS, round(inst.plek_mm, 1)
r = bpy.ops.click_cuts_lite.cut()
uit["knoppen"].append(["Cut with pins", list(r)])
uit["paneel"] = inst.uitslag
delen = sorted((o for o in s.objects if o.get("ccl_deel")), key=lambda o: o["ccl_deel"])
uit["delen"] = []
for d in delen:
    ok, fout = None, None
    try:
        from click_cuts_lite import snijden  # noqa: F401
    except Exception:  # noqa: BLE001
        snijden = None
    gaten = json.loads(d.get("ccl_gaten", "[]"))
    uit["delen"].append({"naam": d.name, "deel": d["ccl_deel"], "maat_mm": [round(v, 1) for v in d.dimensions],
                         "gaten": len(gaten)})
uit["gaten_voorbeeld"] = json.loads(delen[0].get("ccl_gaten", "[]"))[:1] if delen else []
uit["pennen"] = [{"naam": o.name, "n": o["ccl_pennen"], "d": o["ccl_pen_d"]} for o in s.objects if o.get("ccl_pennen")]
log(json.dumps(uit))
json.dump(uit, open(META, "w"), indent=1)
bpy.ops.wm.save_as_mainfile(filepath=BLEND)
