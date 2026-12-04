"""Proef Regisseur 65: Figure from rig op de hond (figuur_hond.py), zonder interface.
    blender -b --factory-startup --python proef_hond.py -- <betaalde zip> [uit.png]
"""
import os
import sys

import bpy

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HIER, "..", "studio"))
args = sys.argv[sys.argv.index("--") + 1:]
bpy.ops.extensions.package_install_files(filepath=args[0], repo="user_default", enable_on_install=True)
import figuur_hond as H  # noqa: E402

arm, fig, p = H.laad_hond()
inst = bpy.context.scene.click_joints
inst.speling_mm = 0.2
bpy.context.view_layer.update()
for o in bpy.context.scene.objects:
    o.select_set(False)
fig.select_set(True)
bpy.context.view_layer.objects.active = fig
uit = bpy.ops.click_joints.figuur_uit_rig(meer=False)
print("PROEF knop", uit)
delen = [o for o in bpy.context.scene.objects if o.type == "MESH"]
print("PROEF delen", len(delen), sorted(o.name for o in delen))
for o in delen:
    for k in o.keys():
        if k.startswith("cj_"):
            print("PROEF", o.name, k, o[k] if not hasattr(o[k], "to_list") else o[k].to_list())
if len(args) > 1:
    sc = bpy.context.scene
    sc.render.engine = "BLENDER_WORKBENCH"
    sc.render.resolution_x = sc.render.resolution_y = 900
    sc.display.shading.color_type = "RANDOM"
    cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam"))
    sc.collection.objects.link(cam)
    sc.camera = cam
    cam.location = (330, -260, 230)
    from mathutils import Vector
    d = Vector((0, -10, 80)) - cam.location
    cam.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
    cam.data.clip_end = 5000
    sc.render.filepath = args[1]
    bpy.ops.render.render(write_still=True)
