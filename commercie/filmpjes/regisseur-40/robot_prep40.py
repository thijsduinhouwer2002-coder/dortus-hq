"""Vóór de opname (niet in beeld): de robot van Dortus (../studio/figuur_robot.py) als één gesloten mesh met kleuren
per vlak, gemaakt met Make watertight van de gratis Click Joints 0.1.1, rig weg, als robot220.blend.
    blender -b --python robot_prep40.py -- <gratis zip> <uit.blend>"""
import bpy, sys, os
from mathutils import Vector
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "studio"))
bpy.ops.extensions.package_install_files(filepath=sys.argv[sys.argv.index("--") + 1], repo="user_default", enable_on_install=True)
import figuur_robot as R
H = float(os.environ.get("H", "220"))
arm, fig, pt = R.laad_robot(H)
sc = bpy.context.scene
print("ROBOT", fig.name, [round(d,1) for d in fig.dimensions], len(fig.data.polygons), len(fig.data.materials), fig.get("cj_gesloten"))
# rig weg: de gebruiker heeft alleen de mesh
for o in list(sc.objects):
    if o is not fig: bpy.data.objects.remove(o)
fig.modifiers.clear(); fig.parent = None
fig.name = "Robot"
for k in list(fig.keys()): del fig[k]
bpy.ops.wm.save_as_mainfile(filepath=sys.argv[sys.argv.index("--") + 2])
print("KNIE", [round(v,1) for v in pt["l-knee"]], [round(v,1) for v in pt["r-knee"]])
