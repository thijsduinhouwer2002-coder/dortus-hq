"""Tijdelijke proef met een echt venster: figuur, een gewricht, zijpaneel open, schermbeeld, klaar.

blender --factory-startup -P venster.py -- <zip> <beeld.png>
"""
import os
import sys
import traceback

import bpy
from mathutils import Vector

ZIP, BEELD = sys.argv[sys.argv.index("--") + 1:][:2]
stap = [0]


def plek():
    win = bpy.context.window_manager.windows[0]
    area = next(a for a in win.screen.areas if a.type == "VIEW_3D")
    return win, area, next(r for r in area.regions if r.type == "WINDOW")


def doe():
    win, area, regio = plek()
    with bpy.context.temp_override(window=win, area=area, region=regio):
        if stap[0] == 0:
            bpy.context.preferences.view.show_splash = False
            bpy.ops.extensions.package_install_files(filepath=ZIP, repo="user_default", enable_on_install=True)
            for o in list(bpy.data.objects):
                bpy.data.objects.remove(o)
            us = bpy.context.scene.unit_settings
            us.system, us.scale_length, us.length_unit = "METRIC", 0.001, "MILLIMETERS"
            bpy.ops.click_joints.voorbeeld()
            ob = bpy.context.view_layer.objects.active
            co = [v.co for v in ob.data.vertices]
            b = max(c.x for c in co)
            ring = [c for c in co if abs(c.x - b * 0.55) < b * 0.06]
            c = bpy.context.scene.cursor
            c.location = sum(ring, Vector()) / len(ring)
            c.rotation_mode = "QUATERNION"
            c.rotation_quaternion = Vector((1, 0, 0)).to_track_quat("Z", "Y")
            bpy.context.scene.click_joints.as_bron = "CURSOR"
            print("VENSTER plaats", bpy.ops.click_joints.plaats(), flush=True)
            sp = area.spaces.active
            sp.show_region_ui = True
            sp.clip_end = 10000
            sp.region_3d.view_rotation = Vector((0.3, -1, 0.35)).to_track_quat("Z", "Y")
        elif stap[0] == 1:
            try:
                next(r for r in area.regions if r.type == "UI").active_panel_category = "Click Joints"
            except Exception as e:
                print("VENSTER tabblad", e, flush=True)
            bpy.ops.view3d.view_all()
        elif stap[0] == 4:
            print("VENSTER beeld", bpy.ops.screen.screenshot(filepath=BEELD), flush=True)
            import gpu
            print("VENSTER kaart", gpu.platform.renderer_get(), "|", gpu.platform.version_get(), flush=True)
            os._exit(0)
    stap[0] += 1
    return 1.0


def veilig():
    try:
        return doe()
    except Exception:
        traceback.print_exc()
        sys.stderr.flush()
        os._exit(3)


bpy.app.timers.register(veilig, first_interval=2.0)
