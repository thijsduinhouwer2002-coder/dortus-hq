"""Gratis voorbeeld-zwaard voor Printables en Gumroad (Productbouwer, issue #1033).

python3 maak_zwaard.py <click_cuts.zip> <uitmap>     (pip-module bpy; bpy wordt hier als eerste geladen)

Bouwt het zelfgemaakte zwaard van 1030 mm uit ontwerp/cuts-prop/bron/zwaard.py (geen download, geen AI),
snijdt het met de echte knop Split to fit van Click Cuts (Bambu Lab A1, bed 256 mm, PLA, pen 5 mm, speling 0,20)
en schrijft met de echte knop Export (STL, Lay parts flat) alle stukken en pennen naar <uitmap>/stl.
Bewaart <uitmap>/click_cuts_sword_example.blend (heel zwaard plus de stukken) en <uitmap>/uitslag.json.
"""
import bpy  # noqa: I001  eerst bpy, dan bmesh
import json
import os
import sys

import bmesh  # noqa: F401  gebruikt door zwaard.py
from mathutils import Vector  # noqa: F401

ZIP, UIT = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
HIER = os.path.dirname(os.path.abspath(__file__))
BRON = os.path.join(HIER, "../../../ontwerp/cuts-prop/bron/zwaard.py")


def log(*a):
    print("[zwaard]", *a, flush=True)


import math  # noqa: E402,F401
_z = open(BRON).read().split("# ------------------------------------------------------------------ het zwaard (zelf gemaakt)")[1]
exec(compile(_z.split("\ndef laad():")[0], "zwaard.py", "exec"))  # noqa: S102  ring_mesh, draai, kling, pareerstang, bouw_zwaard

os.makedirs(os.path.join(UIT, "stl"), exist_ok=True)
bpy.ops.extensions.package_install_files(filepath=ZIP, repo="user_default", enable_on_install=True)
s = bpy.context.scene
for o in list(s.objects):
    bpy.data.objects.remove(o)
s.unit_settings.system = "METRIC"
s.unit_settings.scale_length = 0.001
s.unit_settings.length_unit = "MILLIMETERS"
zwaard, maat = bouw_zwaard()  # noqa: F821

# heel zwaard bewaren in een eigen collectie, verborgen, zodat de koper zelf opnieuw kan snijden
heel = zwaard.copy()
heel.data = zwaard.data.copy()
heel.name = "Sword (whole, 1030 mm)"
col = bpy.data.collections.new("Whole sword")
s.collection.children.link(col)
col.objects.link(heel)

inst = s.split_joints
inst.printer = "A1"
for o in s.objects:
    o.select_set(False)
bpy.context.view_layer.objects.active = zwaard
zwaard.select_set(True)
r = bpy.ops.split_joints.split_to_fit()
stukken = sorted((o for o in s.objects if o.get("sj_stuk")), key=lambda o: o["sj_stuk"])
log("split", r, len(stukken), [o.get("sj_status") for o in stukken])
col.hide_viewport = True

blend = os.path.join(UIT, "click_cuts_sword_example.blend")
inst.exportmap = "//stl/"
inst.formaat = "STL"
inst.plat = True
bpy.ops.wm.save_as_mainfile(filepath=blend)
r2 = bpy.ops.split_joints.exporteer()
bestanden = sorted(os.listdir(os.path.join(UIT, "stl")))
log("export", r2, bestanden)
bpy.ops.wm.save_as_mainfile(filepath=blend)

uitslag = {
    "model": "Sword, made by Dortus in ontwerp/cuts-prop/bron/zwaard.py",
    "maat_mm": [round(v, 1) for v in maat],
    "printer": inst.printer, "materiaal": inst.materiaal, "pen_mm": round(inst.pen_mm, 2),
    "speling_mm": round(inst.speling_mm, 2), "split": list(r), "export": list(r2),
    "stukken": [{"nr": int(o["sj_stuk"]), "status": o.get("sj_status"),
                 "maat_mm": sorted(round(v, 1) for v in o.dimensions)} for o in stukken],
    "bestanden": bestanden, "blender": bpy.app.version_string,
}
with open(os.path.join(UIT, "uitslag.json"), "w") as f:
    json.dump(uitslag, f, indent=1)
log(json.dumps(uitslag))
