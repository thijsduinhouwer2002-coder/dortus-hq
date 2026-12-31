"""Toets met venster: de hulp "First steps: two knees" in de gratis zip (0.1.15 en later), stap voor stap.
  xvfb-run ... blender --gpu-backend opengl --factory-startup --enable-event-simulate --python e2e/toets_hulp_gratis.py -- <zip> <map>
Klikt de hulp open, laadt het voorbeeld, zet met Shift + rechtsklik de cursor op beide knieen (de tweede terwijl
Exploded view de delen uit elkaar toont), plaatst de gewrichten en exporteert. Verwacht: drie STL's en 0 FOUT."""
import glob
import importlib
import os
import subprocess
import sys
import traceback

import bpy
from bpy_extras.view3d_utils import location_3d_to_region_2d
from mathutils import Vector

ZIP, UIT = sys.argv[sys.argv.index("--") + 1:][:2]
MOD = "bl_ext.user_default.click_joints"
FOUT = []


def eis(naam, goed, gezien=""):
    print(f"[hulp] {'OK  ' if goed else 'FOUT'} {naam} {gezien}", flush=True)
    if not goed:
        FOUT.append(naam)


def win():
    return bpy.context.window_manager.windows[0]


def gebied():
    return max((a for a in win().screen.areas if a.type == "VIEW_3D"), key=lambda a: a.width * a.height)


def regio(soort):
    return next(r for r in gebied().regions if r.type == soort)


def hier(soort="WINDOW"):
    return bpy.context.temp_override(window=win(), area=gebied(), region=regio(soort))


def druk(toets, xy, **k):
    x, y = int(xy[0]), int(xy[1])
    win().event_simulate(type="MOUSEMOVE", value="NOTHING", x=x + 3, y=y)
    yield 0.1
    win().event_simulate(type="MOUSEMOVE", value="NOTHING", x=x, y=y)
    yield 0.1
    win().event_simulate(type=toets, value="PRESS", x=x, y=y, **k)
    yield 0.15
    win().event_simulate(type=toets, value="RELEASE", x=x, y=y, **k)
    yield 0.5


def op_scherm(punt):
    q = location_3d_to_region_2d(regio("WINDOW"), gebied().spaces.active.region_3d, punt)
    return regio("WINDOW").x + q.x, regio("WINDOW").y + q.y


def foto(naam):
    """Beeld van het X-scherm (ImageMagick); Blender zelf geeft onder Xvfb een zwart beeld."""
    with bpy.context.temp_override(window=win()):
        bpy.ops.wm.redraw_timer(type="DRAW_WIN_SWAP", iterations=1)
    subprocess.run(["import", "-window", "root", os.path.join(UIT, naam + ".png")], check=False)


def delen():
    return [o for o in bpy.context.scene.objects if o.get("cj_deel")]


def knie(x, nummer, op):
    voor = {o.name for o in delen()}
    plek = Vector((x, -7.0, 29.25)) / 1000 + op
    yield from druk("RIGHTMOUSE", op_scherm(plek), shift=True)
    c = bpy.context.scene.cursor.location
    eis(f"knie {nummer}: cursor staat op de knie", max(abs(c.x - plek.x), abs(c.z - plek.z)) < 0.0015, [round(v * 1000, 1) for v in c])
    with hier("UI"):
        uitslag = bpy.ops.click_joints.plaats("INVOKE_DEFAULT")
    yield 0.8
    nieuw = [o for o in delen() if o.name not in voor]
    eis(f"knie {nummer}: Good fit, twee nieuwe delen", uitslag == {"FINISHED"} and len(nieuw) == 2
        and all(o.get("cj_passing") == "groen" for o in nieuw), [(o.name, o.get("cj_passing")) for o in nieuw])


def verloop():
    yield 1.0
    sc = bpy.context.scene
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(UIT, "proef.blend"))
    yield 0.5
    sc = bpy.context.scene
    bpy.data.objects.remove(bpy.data.objects["Cube"])
    gebied().spaces.active.show_region_ui = True
    for _ in range(15):
        yield 0.3
        try:
            regio("UI").active_panel_category = "Click Joints"
        except (TypeError, AttributeError):
            pass
        regio("UI").tag_redraw()
    eis("tabblad Click Joints", regio("UI").active_panel_category == "Click Joints")
    foto("1-dicht")
    P = importlib.import_module(MOD + ".paneel")
    geteld, echt = [], P.textwrap.wrap
    P.textwrap = type("Spion", (), {"wrap": staticmethod(lambda *a, **k: (geteld.append(a[0]), echt(*a, **k))[1])})
    eenheid = 20 * bpy.context.preferences.system.ui_scale
    for keer in (3.65, 3.5, 3.85):
        ui = regio("UI")
        yield from druk("LEFTMOUSE", (ui.x + ui.width * 0.5, ui.y + ui.height - keer * eenheid))
        geteld.clear()
        regio("UI").tag_redraw()
        yield 0.5
        if geteld:
            break
    eis("hulp klapt open", len(geteld) >= 12, f"{len(geteld)} regels")
    foto("2-hulp-open")
    with hier("UI"):
        bpy.ops.click_joints.voorbeeld("INVOKE_DEFAULT")
    yield 0.6
    with hier():
        bpy.ops.view3d.view_selected("INVOKE_DEFAULT")
        bpy.ops.view3d.view_axis("INVOKE_DEFAULT", type="FRONT")
    yield 1.0
    foto("3-voorbeeld")
    yield from knie(-11, 1, Vector())
    foto("4-knie-1")
    eis("Exploded view staat aan", sc.click_joints.uit_elkaar)
    a = bpy.context.view_layer.objects.active
    lijf = next(o for o in delen() if o != a)
    U = importlib.import_module(MOD + ".uit_elkaar")
    op = lijf.matrix_world.translation - U.echte_matrix(lijf).translation
    print("[hulp] lijf verschoven (mm)", [round(v * 1000, 1) for v in op], flush=True)
    yield from druk("LEFTMOUSE", op_scherm(Vector((0, -7, 75)) / 1000 + op))
    eis("klik op de borst kiest het lijf", bpy.context.view_layer.objects.active == lijf, bpy.context.view_layer.objects.active)
    foto("5-lijf")
    yield from knie(11, 2, op)
    foto("6-knie-2")
    with hier("UI"):
        eis("Export STL klaar", bpy.ops.click_joints.exporteer("INVOKE_DEFAULT") == {"FINISHED"})
    yield 0.6
    stl = glob.glob(os.path.join(UIT, "click_joints", "*.stl"))
    eis("drie STL's", len(stl) == 3, sorted(os.path.basename(s) for s in stl))
    foto("7-export")


def tik(gang=[None]):
    try:
        gang[0] = gang[0] or verloop()
        return next(gang[0])
    except StopIteration:
        pass
    except Exception:
        traceback.print_exc()
        FOUT.append("uitzondering")
    print(f"[hulp] KLAAR {len(FOUT)} FOUT", flush=True)
    bpy.ops.wm.quit_blender()
    return None


os.makedirs(UIT, exist_ok=True)
bpy.context.preferences.view.show_splash = False
bpy.ops.extensions.package_install_files(filepath=ZIP, repo="user_default", enable_on_install=True)
bpy.app.timers.register(tik, first_interval=1.0, persistent=True)
