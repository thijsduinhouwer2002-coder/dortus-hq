"""Beginbestand voor de Pro-film: eigen robot (figuur_robot.py) op 300 mm, gesloten, met rig, nog niet geknipt.
    blender -b --python begin.py -- <pro.zip> <uit.blend>"""
import os
import sys

import bpy

a = sys.argv[sys.argv.index("--") + 1:]
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "studio"))
bpy.ops.extensions.package_install_files(filepath=a[0], repo="user_default", enable_on_install=True)
import figuur_robot as R  # noqa: E402

rig, fig, _ = R.laad_robot(300.0)
fig.name, rig.name = "Robot", "Rig"
bpy.ops.object.select_all(action="DESELECT")
bpy.context.view_layer.objects.active = None
bpy.ops.wm.save_as_mainfile(filepath=a[1])
print("KORT begin", [round(v) for v in fig.dimensions], len(fig.data.vertices))
