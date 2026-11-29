"""Eerste beeld Click Cuts Lite (issue #570), stap 3: schermafbeelding van het echte paneel na de snede.

xvfb-run -s "-screen 0 1920x1080x24" blender --gpu-backend opengl <gesneden.blend> --python paneel.py -- <zip> <uit.png>

Opent de scène van snij.py in de echte Blender-interface (UI-schaal LT_UI, standaard 2, zodat het paneel op de kaart
leesbaar is), zet Lite aan, opent de zijbalk op het tabblad Cut (Ctrl + muiswiel met xdotool, zoals de e2e van Lite)
en maakt een foto van het hele scherm. De uitsnede van het paneel gebeurt in tekst.py. Niets wordt nagetekend.
"""
import subprocess
import sys

import bpy

args = sys.argv[sys.argv.index("--") + 1:]
ZIP, UIT = args[0], args[1]
staat = {"stap": 0, "pogingen": 0}


def log(t):
    print(f"[lt-scherm] {t}", flush=True)


def gebied_3d():
    for venster in bpy.context.window_manager.windows:
        for gebied in venster.screen.areas:
            if gebied.type == "VIEW_3D":
                ui = next(r for r in gebied.regions if r.type == "UI")
                hoofd = next(r for r in gebied.regions if r.type == "WINDOW")
                return venster, gebied, ui, hoofd
    return None, None, None, None


def xdo(*a):
    subprocess.run(["xdotool", *a], capture_output=True, text=True)


def stap():
    try:
        if staat["stap"] == 0:
            import os
            bpy.context.preferences.view.ui_scale = float(os.environ.get("LT_UI", "2.0"))
            bpy.ops.extensions.package_install_files(filepath=ZIP, repo="user_default", enable_on_install=True)
            venster, gebied, ui, hoofd = gebied_3d()
            sp = gebied.spaces.active
            sp.show_region_ui = True
            sp.shading.type, sp.shading.color_type = "SOLID", "OBJECT"
            delen = [o for o in bpy.context.scene.objects if o.get("ccl_deel")]
            for o in delen:
                o.color = (0.94, 0.45, 0.37, 1) if o["ccl_deel"] == 1 else (0.36, 0.48, 0.92, 1)
            for o in bpy.context.scene.objects:
                o.select_set(o in delen)
            bpy.context.view_layer.objects.active = delen[0]
            with bpy.context.temp_override(window=venster, area=gebied, region=hoofd):
                bpy.ops.view3d.view_axis(type="FRONT")
                bpy.ops.view3d.view_selected()
            log(f"uitslag: {bpy.context.scene.click_cuts_lite.uitslag!r}")
            staat["stap"] = 1
            return 1.5
        if staat["stap"] == 1:
            venster, gebied, ui, hoofd = gebied_3d()
            if ui.active_panel_category == "Cut":
                staat["stap"] = 2
                for w in bpy.context.window_manager.windows:
                    for ar in w.screen.areas:
                        ar.tag_redraw()
                return 1.5
            x = venster.x + ui.x + ui.width - 8
            y = venster.y + venster.height - (ui.y + ui.height // 2)
            xdo("mousemove", str(x), str(y))
            xdo("keydown", "ctrl")
            xdo("click", "5" if staat["pogingen"] < 6 else "4")
            xdo("keyup", "ctrl")
            staat["pogingen"] += 1
            log(f"tabblad {ui.active_panel_category!r} poging {staat['pogingen']}")
            if staat["pogingen"] > 14:
                log("FOUT tabblad")
                bpy.ops.wm.quit_blender()
                return None
            return 0.6
        if staat["stap"] == 2:
            venster, gebied, ui, hoofd = gebied_3d()
            xdo("mousemove", "5", "5")
            subprocess.run(["import", "-window", "root", UIT], capture_output=True)
            log(f"FOTO OK {UIT} ui x={ui.x} y={ui.y} w={ui.width} h={ui.height} venster h={venster.height}")
    except Exception as e:  # noqa: BLE001
        log(f"FOUT {e!r}")
    bpy.ops.wm.quit_blender()
    return None


bpy.app.timers.register(stap, first_interval=2.0)
