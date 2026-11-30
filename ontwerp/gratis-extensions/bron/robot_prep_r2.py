"""Ronde 2 previews gratis Click Joints (Beeldmaker, 30 nov 2026, issue #636, Daan #650 moet 2: de vuist moet weg).
Zelfde robot van Dortus als robot_prep40.py van de Regisseur (../../../commercie/filmpjes/studio/figuur_robot.py,
eigen werk), maar met de onderarmen naar voren en omhoog (vuisten op borsthoogte, klaar-houding), zodat geen vuist
naast het bovenbeen hangt. Daarna één gesloten mesh met Make watertight van de gratis add-on, rig weg.
    blender -b --factory-startup --python robot_prep_r2.py -- <gratis zip> <uit.blend>
CJ_VOXEL (standaard 0.3) kleiner dan 0.5 geeft fijnere kleurgrenzen (Daan kan 1)."""
import os
import sys

import bpy
from mathutils import Vector

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HIER, "..", "..", "..", "commercie", "filmpjes", "studio"))
args = sys.argv[sys.argv.index("--") + 1:]
bpy.ops.extensions.package_install_files(filepath=args[0], repo="user_default", enable_on_install=True)
os.environ.setdefault("CJ_VOXEL", "0.3")
import figuur_robot as R  # noqa: E402

_oud = R.punten


def punten(h=220.0):
    p = _oud(h)
    f = h / 220.0
    for k, s in (("l", 1), ("r", -1)):
        p[f"{k}-elbow"] = Vector((44 * s, 4, 136)) * f
        p[f"{k}-hand"] = Vector((40 * s, -24, 146)) * f
        p[f"{k}-hand-2"] = Vector((39 * s, -32, 149)) * f
    return p


R.punten = punten
arm, fig, pt = R.laad_robot(220.0)
sc = bpy.context.scene
for o in list(sc.objects):
    if o is not fig:
        bpy.data.objects.remove(o)
fig.modifiers.clear()
fig.parent = None
fig.name = "Robot"
for k in list(fig.keys()):
    del fig[k]
bpy.ops.wm.save_as_mainfile(filepath=args[1])
print("ROBOT", [round(d, 1) for d in fig.dimensions], len(fig.data.polygons))
print("KNIE", [round(v, 1) for v in pt["l-knee"]], [round(v, 1) for v in pt["r-knee"]])
