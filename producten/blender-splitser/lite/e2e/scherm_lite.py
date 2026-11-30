"""Screenshots of the real Blender window with the Click Cuts Lite panel (under xvfb, with the interface).
blender --gpu-backend opengl /tmp/start.blend --python lite/e2e/scherm_lite.py -- <out dir> <lite zip>
Installs Lite, makes a watertight Suzanne of 300 mm, opens the sidebar on the tab Cut (Ctrl + mouse wheel with
xdotool, as in the Click Cuts screen test), and takes three pictures: lite-start.png (open Suzanne: the red line
and the button), lite-snede.png (standard Solid view: the orange plane, the light orange side of part 2, axis and position), lite-na.png (after Cut with pins: the
result line, the parts a little apart so holes and pins show), lite-vraag.png (#598: the rating window after
the 3rd good cut, opened the real way through a timer). Logs LITE <name> OK per picture."""
import os
import subprocess
import sys

import bmesh
import bpy
from mathutils import Matrix

args = sys.argv[sys.argv.index("--") + 1:]
uitmap, zip_pad = args[0], args[1]
os.makedirs(uitmap, exist_ok=True)
DOEL = "Cut"
staat = {"stap": 0, "pogingen": 0}


def log(t):
    print(f"[ccl-scherm] {t}", flush=True)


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


def ververs():
    for w in bpy.context.window_manager.windows:
        for a in w.screen.areas:
            a.tag_redraw()


def foto(naam, voorwaarde=True):
    pad = os.path.join(uitmap, f"lite-{naam}.png")
    subprocess.run(["import", "-window", "root", pad], capture_output=True)
    ok = voorwaarde and os.path.exists(pad) and os.path.getsize(pad) > 20000
    log(f"LITE {naam.upper()} {'OK' if ok else 'FOUT'} {pad}")


def kijk():
    venster, gebied, ui, hoofd = gebied_3d()
    with bpy.context.temp_override(window=venster, area=gebied, region=hoofd):
        bpy.ops.view3d.view_axis(type="FRONT")
        bpy.ops.view3d.view_orbit(angle=0.35, type="ORBITUP")
        bpy.ops.view3d.view_orbit(angle=0.6, type="ORBITLEFT")
        bpy.ops.view3d.view_all()


def klaarzetten():
    bpy.ops.extensions.package_install_files(filepath=zip_pad, repo="user_default", enable_on_install=True)
    for ob in list(bpy.data.objects):
        bpy.data.objects.remove(ob)
    s = bpy.context.scene
    s.unit_settings.system, s.unit_settings.scale_length, s.unit_settings.length_unit = "METRIC", 0.001, "MILLIMETERS"
    bm = bmesh.new()
    bmesh.ops.create_monkey(bm)
    me = bpy.data.meshes.new("Suzanne")
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new("Suzanne", me)
    s.collection.objects.link(ob)
    ob.modifiers.new("sub", "SUBSURF").levels = 1
    me.transform(Matrix.Scale(300.0 / ob.dimensions.x, 4))
    for o in bpy.context.view_layer.objects:
        if o is not None:
            o.select_set(False)
    ob.select_set(True)
    bpy.context.view_layer.objects.active = ob
    venster, gebied, ui, hoofd = gebied_3d()
    sp = gebied.spaces.active
    sp.show_region_ui = True
    sp.shading.type, sp.shading.color_type = "SOLID", "MATERIAL"  # the standard view: the plane must be orange here
    sp.clip_start, sp.clip_end = 0.5, 100000
    sp.overlay.show_floor = sp.overlay.show_axis_x = sp.overlay.show_axis_y = False
    kijk()


def tabblad():
    venster, gebied, ui, hoofd = gebied_3d()
    if ui.active_panel_category == DOEL:
        return True
    x = venster.x + ui.x + ui.width - 8
    y = venster.y + venster.height - (ui.y + ui.height // 2)
    xdo("mousemove", str(x), str(y))
    xdo("keydown", "ctrl")
    xdo("click", "5" if staat["pogingen"] < 6 else "4")
    xdo("keyup", "ctrl")
    staat["pogingen"] += 1
    log(f"tabblad nu {ui.active_panel_category!r}, poging {staat['pogingen']}")
    return False


def stap():
    try:
        s = bpy.context.scene
        inst = s.click_cuts_lite if hasattr(s, "click_cuts_lite") else None
        if staat["stap"] == 0:
            klaarzetten()
            staat["stap"] = 1
            return 1.5
        if staat["stap"] == 1:
            if tabblad():
                log("TABBLAD OK")
                staat["stap"] = 2
                return 1.5
            if staat["pogingen"] > 14:
                log("LITE FOUT: tabblad Cut niet actief")
                bpy.ops.wm.quit_blender()
                return None
            return 0.6
        if staat["stap"] == 2:
            foto("start")
            venster, gebied, ui, hoofd = gebied_3d()
            with bpy.context.temp_override(window=venster, area=gebied, region=hoofd):
                bpy.ops.click_cuts_lite.make_watertight()
                bpy.ops.click_cuts_lite.add_cut()
            inst.as_ = "2"  # for this picture a horizontal cut: the top of the head lights up orange as part 2
            inst.plek_mm = 40.0
            ververs()
            staat["stap"] = 3
            return 2.0
        if staat["stap"] == 3:
            foto("snede", s.objects.get("Click Cuts Lite cut") is not None
                 and s.objects.get("Click Cuts Lite part 2") is not None)
            inst.as_ = "1"  # front to back: the cut runs across the face, pins show in the picture
            inst.plek_mm = 10.0
            venster, gebied, ui, hoofd = gebied_3d()
            with bpy.context.temp_override(window=venster, area=gebied, region=hoofd):
                r = bpy.ops.click_cuts_lite.cut()
            log(f"cut {r} '{inst.uitslag}'")
            delen = [o for o in s.objects if o.get("ccl_deel")]
            for d in delen:  # a little apart, only for the picture
                d.location.y = (-40.0 if d["ccl_deel"] == 1 else 40.0)
            pins = [o for o in s.objects if o.get("ccl_pennen")]
            for o in delen + pins:
                o.color = (0.92, 0.42, 0.36, 1) if o.get("ccl_deel") == 1 else \
                    (0.36, 0.48, 0.9, 1) if o.get("ccl_deel") == 2 else (0.95, 0.75, 0.2, 1)
            sp = gebied_3d()[1].spaces.active
            sp.shading.color_type = "OBJECT"  # only for this picture: the parts in two colours
            kijk()
            ververs()
            staat["stap"] = 4
            staat["n"] = len(delen)
            return 2.0
        if staat["stap"] == 4:
            foto("na", staat["n"] == 2 and not inst.uitslag.startswith("!"))
            # #598: the real way in: this is the 3rd good cut, so geslaagd() opens the window through a timer
            import importlib
            b = importlib.import_module("bl_ext.user_default.click_cuts_lite.beoordeel")
            b.bewaar({"aantal": 2, "volgende": 3, "klaar": False})
            venster, gebied, ui, hoofd = gebied_3d()
            xdo("mousemove", str(venster.x + gebied.x + gebied.width // 2),
                str(venster.y + venster.height - (gebied.y + gebied.height // 2)))
            staat["vraag"] = b.geslaagd()
            staat["stap"] = 5
            return 2.0
        if staat["stap"] == 5:
            foto("vraag", staat["vraag"])
    except Exception as e:
        log(f"LITE FOUT {e!r}")
    bpy.ops.wm.quit_blender()
    return None


bpy.app.timers.register(stap, first_interval=2.0)
