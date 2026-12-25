"""Doet het met een echte muis: Shift + rechtsklik op de andere knie van het voorbeeldfiguur, dan een klik op de knop Place joint.
De toetsen die de opdracht rechtstreeks aanroepen missen fouten die pas bij een klik in het venster ontstaan. Alleen Linux:
  xvfb-run -a -s "-screen 0 1400x900x24" python3 toets_echte_muis.py <blender> <map met de add-on> <uitvoermap>
Nodig: xdotool en ffmpeg. Code 0: gewricht met Good fit. Bekijk ook voor.png en na.png."""
import os
import shutil
import subprocess
import sys


def buiten():
    blender, bron, uit = (os.path.abspath(p) for p in sys.argv[1:4])
    thuis = os.path.join(uit, "profiel")
    shutil.rmtree(uit, ignore_errors=True)
    shutil.copytree(bron, os.path.join(thuis, "extensions", "user_default", "click_joints"))
    env = dict(os.environ, BLENDER_USER_RESOURCES=thuis, MUIS_UIT=uit, PYTHONDONTWRITEBYTECODE="1")
    r = subprocess.run([blender, *(["--gpu-backend", "opengl"] if "5." in blender else []), "--factory-startup", "--window-geometry", "0", "0", "1400", "900", "--python", os.path.abspath(__file__)],
                       env=env, capture_output=True, text=True, timeout=200)
    regel = next((x for x in r.stdout.splitlines() if x.startswith("[muis]")), "[muis] geen uitslag " + r.stdout[-500:] + r.stderr[-500:])
    print(regel)
    sys.exit(0 if regel.startswith("[muis] GOED") else 1)


def binnen():
    from math import radians

    import addon_utils
    import bpy
    from bpy_extras.view3d_utils import location_3d_to_region_2d
    from mathutils import Euler, Vector
    uit = os.environ["MUIS_UIT"]
    bpy.context.preferences.view.show_splash = False
    addon_utils.enable("bl_ext.user_default.click_joints", default_set=True)
    gevonden = {}

    def x(*a):
        subprocess.run(["xdotool", *map(str, a)], check=True)

    def foto(naam):
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "x11grab", "-video_size", "1400x900", "-i", os.environ["DISPLAY"],
                        "-frames:v", "1", os.path.join(uit, naam)], check=True)

    def stappen():
        sc = bpy.context.scene
        w = bpy.context.window_manager.windows[0]
        a = next(a for a in w.screen.areas if a.type == "VIEW_3D")
        a.spaces.active.show_region_ui = True
        yield
        ui, beeld = (next(r for r in a.regions if r.type == s) for s in ("UI", "WINDOW"))
        ui.active_panel_category = "Click Joints"
        with bpy.context.temp_override(window=w, area=a, region=ui):
            bpy.ops.click_joints.voorbeeld("INVOKE_DEFAULT")
        ob = bpy.context.view_layer.objects.active
        a.spaces.active.region_3d.view_rotation = Euler((radians(80), 0, radians(15))).to_quaternion()
        a.spaces.active.region_3d.view_location = (0, 0, 0.055)
        a.spaces.active.region_3d.view_distance = 0.4
        sc.cursor.location = (0, 0, 0)
        yield
        yield
        raak = ob.closest_point_on_mesh(Vector((-0.011, -0.04, 0.032)))[1]
        p = location_3d_to_region_2d(beeld, a.spaces.active.region_3d, raak)
        x("mousemove", int(beeld.x + p.x), int(w.height - beeld.y - p.y))
        yield
        # zonder vensterbeheerder krijgt Blender anders geen toetsen; indrukken en loslaten met een pauze ertussen
        venster = subprocess.run(["xdotool", "search", "--name", "Blender"], capture_output=True, text=True).stdout.split()
        x("windowfocus", venster[-1])
        yield
        for actie in (("keydown", "shift"), ("mousedown", 3), ("mouseup", 3), ("keyup", "shift")):
            x(*actie)
            yield
        yield
        gevonden["cursor_mm"] = [round(c * 1000, 1) for c in sc.cursor.location]
        foto("voor.png")
        x("mousemove", ui.x + ui.width // 2 - 20, KNOP_Y)
        yield
        x("mousedown", 1)
        yield
        x("mouseup", 1)
        for _ in range(16):
            yield
        foto("na.png")
        delen = [o for o in sc.objects if o.get("cj_deel")]
        gevonden.update(delen=len(delen), passing=delen[0]["cj_passing"] if delen else None, melding=str(list(sc.get("cj_melding") or [""])[0])[:120])
        goed = len(delen) == 2 and gevonden["passing"] == "groen"
        print("[muis]", "GOED" if goed else "FOUT", gevonden, flush=True)

    KNOP_Y = int(os.environ.get("MUIS_Y", "709"))  # hoogte van de knop Place joint in dit venster, te zien in voor.png
    gang = stappen()

    def tik():
        try:
            next(gang)
            return 0.5
        except StopIteration:
            pass
        except Exception as e:  # noqa: BLE001
            print("[muis] FOUT", repr(e), flush=True)
        os._exit(0)

    bpy.app.timers.register(tik, first_interval=1.5)


if "bpy" in sys.modules:
    binnen()
else:
    buiten()
