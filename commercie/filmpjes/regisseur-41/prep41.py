"""Vóór de opname (niet in beeld): de robot van Dortus (../studio/figuur_robot.py, eigen werk) als één gesloten mesh
zonder rig en zonder gewrichten, weggeschreven als STL, zoals een actiefiguur-STL van een modelsite.
Make watertight komt van de gratis Click Joints. Schrijft ook de knie- en heuppunten naar <uit>.json.
    blender -b --python prep41.py -- <gratis zip> <uit.stl>"""
import bpy, sys, os, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "studio"))
a = sys.argv[sys.argv.index("--") + 1:]
bpy.ops.extensions.package_install_files(filepath=a[0], repo="user_default", enable_on_install=True)
import figuur_robot as R
arm, fig, pt = R.laad_robot(float(os.environ.get("H", "220")))
sc = bpy.context.scene
for o in list(sc.objects):
    if o is not fig:
        bpy.data.objects.remove(o)
fig.modifiers.clear(); fig.parent = None
for o in sc.objects: o.select_set(False)
fig.select_set(True); bpy.context.view_layer.objects.active = fig
bpy.ops.wm.stl_export(filepath=a[1], export_selected_objects=True, global_scale=1.0, apply_modifiers=True)
json.dump({k: [round(x, 2) for x in v] for k, v in pt.items()}, open(a[1] + ".json", "w"), indent=1)
print("ROBOT", [round(d, 1) for d in fig.dimensions], len(fig.data.polygons), {k: [round(x,1) for x in v] for k, v in pt.items()})
