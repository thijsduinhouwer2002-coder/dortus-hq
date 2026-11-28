"""Proef Regisseur 28 nov 2026 (regisseur-34): kan Shoulder (kogel) na Shift + rechtsklik?
Figuur: Knight van Quaternius (CC0), 250 mm, als STL zonder rig uit producten/blender-gewrichten/e2e/gids_stl_bron.py.
Shift + rechtsklik zet de 3D-cursor op de huid met Z naar de kijker (zie betaald/cursor_lid.py). Voor het scharnier
schuift Pro 1.2.7 dat punt naar het midden en schat de lidas; de kogel (gewricht.py plaats) gebruikt het punt en de
as zoals ze zijn. Deze proef zet de cursor zoals Shift + rechtsklik dat doet en drukt de preset Shoulder.
    blender -b --python proef_schouder.py -- <figure.stl> <click_joints_betaald.zip>
Uitslag 28 nov (Pro van main, Blender 5.3.0, GEZIEN): alleen met de cursor IN de arm en de as LANGS de arm een kogel;
op de huid of met de as naar de kijker steeds "too thin here for a ball joint"."""
import math
import sys

import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree

STL, ZIP = sys.argv[sys.argv.index("--") + 1:][:2]
bpy.ops.extensions.package_install_files(filepath=ZIP, repo="user_default", enable_on_install=True)
sc = bpy.context.scene
sc.unit_settings.system, sc.unit_settings.scale_length, sc.unit_settings.length_unit = "METRIC", 0.001, "MILLIMETERS"
f = sys.modules[[m for m in sys.modules if m.endswith("click_joints.betaald.figuur")][0]]
SCHOUDER = Vector((34.0, 5.8, 165.6))   # kop van bot UpperArm.L van de Knight, omgerekend naar de STL (mm)


def laad():
    for o in list(sc.objects):
        bpy.data.objects.remove(o)
    bpy.ops.wm.stl_import(filepath=STL)
    return bpy.context.active_object


def proef(label, punt, as_):
    laad()
    sc.cursor.location = punt
    sc.cursor.rotation_mode = "QUATERNION"
    sc.cursor.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(Vector(as_).normalized())
    sc.click_joints.as_bron = "CURSOR"
    ok, melding, _d = f.plaats_gewricht(bpy.context, "SHOULDER")
    print(f"PROEF {label:45s} {'KOGEL' if ok else 'NEE'}  {melding}")


ob = laad()
bvh = BVHTree.FromObject(ob, bpy.context.evaluated_depsgraph_get())
boven = bvh.ray_cast(SCHOUDER + Vector((0, 0, 300)), Vector((0, 0, -1)))[0]
voor = bvh.ray_cast(SCHOUDER - Vector((0, 300, 0)), Vector((0, 1, 0)))[0]
proef("in de arm, as langs de arm (zoals een script)", SCHOUDER, (1, 0, 0))
proef("in de arm, as naar de kijker (vooraanzicht)", SCHOUDER, (0, -1, 0))
proef("huid voorkant, as naar de kijker (Shift+RMB)", voor, (0, -1, 0))
for gr in (0, 15, 30):
    e = math.radians(gr)
    proef(f"huid bovenkant, as {gr} graden schuin langs de arm", boven, (math.cos(e), 0, -math.sin(e)))
