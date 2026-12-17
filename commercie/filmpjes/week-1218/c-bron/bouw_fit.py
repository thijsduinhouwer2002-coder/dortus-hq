"""Shorts reeks C: Fit test strip van Click Joints Pro in een lege scene (mm), drie .blend-bestanden.
blender -b --factory-startup --python bouw_fit.py -- <pro.zip> <uitmap>"""
import bpy, os, sys, json
a = sys.argv[sys.argv.index("--") + 1:]
ZIP, UIT = a[0], a[1]
if "testkaart" not in dir(bpy.ops.click_joints):
    bpy.ops.extensions.package_install_files(filepath=ZIP, repo="user_default", enable_on_install=True)
for o in list(bpy.data.objects):
    bpy.data.objects.remove(o)
sc = bpy.context.scene
us = sc.unit_settings
us.system, us.scale_length, us.length_unit = "METRIC", 0.001, "MILLIMETERS"
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(UIT, "leeg.blend"))
r = bpy.ops.click_joints.testkaart(soort="KOGEL")
print("[fit] kogel", r, [o.name for o in sc.objects])
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(UIT, "kogel.blend"))
r = bpy.ops.click_joints.testkaart(soort="SCHARNIER")
print("[fit] scharnier", r, [o.name for o in sc.objects])
info = {o.name: [round(v, 2) for v in o.dimensions] for o in sc.objects}
info["_speling_mm_scene"] = sc.click_joints.speling_mm
info["_pro"] = os.path.basename(ZIP)
json.dump(info, open(os.path.join(UIT, "fit.json"), "w"), indent=1)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(UIT, "beide.blend"))
