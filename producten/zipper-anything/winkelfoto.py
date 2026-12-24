"""Drie schermfoto's voor de winkelpagina, uit een echt Blender-venster met de echte knoppen.

blender --factory-startup --enable-event-simulate --window-geometry 0 0 1920 1080 -P winkelfoto.py -- <zip> <uitmap>
"""
import os
import subprocess
import sys
import traceback

import bpy
from mathutils import Euler, Vector

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HIER, "voorbeeld"))
ZIP, UIT = sys.argv[sys.argv.index("--") + 1:][:2]
os.makedirs(UIT, exist_ok=True)


def beeld():
    win = bpy.context.window_manager.windows[0]
    area = next(a for a in win.screen.areas if a.type == "VIEW_3D")
    return win, area, next(r for r in area.regions if r.type == "WINDOW")


def foto(naam):
    win, area, region = beeld()
    with bpy.context.temp_override(window=win, area=area, region=region):
        bpy.ops.wm.redraw_timer(type="DRAW_WIN_SWAP", iterations=2)
    subprocess.run(["import", "-window", "root", os.path.join(UIT, naam + ".png")], check=False)


def doe(op, **kw):
    win, area, region = beeld()
    with bpy.context.temp_override(window=win, area=area, region=region):
        return op("INVOKE_DEFAULT", True, **kw)


def muis(soort, waarde, x, y):
    beeld()[0].event_simulate(type=soort, value=waarde, x=int(x), y=int(y))


def leeg():
    for ob in list(bpy.data.objects):
        bpy.data.objects.remove(ob)


def kijk(plek, hoek, ver):
    r3 = beeld()[1].spaces.active.region_3d
    r3.view_perspective = "PERSP"
    r3.view_location, r3.view_rotation, r3.view_distance = Vector(plek), Euler(hoek).to_quaternion(), ver


def kies(ob):
    bpy.ops.object.select_all(action="DESELECT")
    ob.select_set(True)
    bpy.context.view_layer.objects.active = ob


def verloop():
    import modellen as M
    v = bpy.context.preferences.view
    v.show_splash, v.ui_scale = False, 1.25
    bpy.ops.extensions.package_install_files(filepath=ZIP, repo="user_default", enable_on_install=True)
    yield 1
    win, area, region = beeld()
    ruimte = area.spaces.active
    ruimte.show_region_ui = True
    yield 1
    next(r for r in area.regions if r.type == "UI").active_panel_category = "Zipper"
    for _ in range(3):
        for w in ("PRESS", "RELEASE"):
            muis("ESC", w, region.x + region.width * .4, region.y + region.height * .5)
        yield .5
    leeg()
    lijf, los = M.beer()
    kies(lijf)
    for deel in los:
        deel.select_set(True)
    bpy.ops.object.join()
    ruimte.shading.type = "MATERIAL"
    ruimte.overlay.show_cursor = False
    ruimte.overlay.show_outline_selected = False                     # de oranje rand valt anders over de tandjes
    kijk((.0, 0, .25), (1.42, 0, .22), 8.2)
    kies(lijf)
    bpy.context.scene.zipper_anything.inside = "BALLS"
    yield 60                                                        # materialen worden een keer klaargezet
    foto("scherm-1-voor")
    doe(bpy.ops.zipper.add)
    yield 2
    rits = bpy.context.active_object
    mod = next(m for m in rits.modifiers if m.type == "NODES")
    ids = {i.name: i.identifier for i in mod.node_group.interface.items_tree if getattr(i, "in_out", "") == "INPUT"}
    try:
        getattr(mod.properties.inputs, ids["Open"]).value = .6
    except AttributeError:
        mod[ids["Open"]] = .6
    rits.update_tag()
    yield 60
    foto("scherm-2-na")

    leeg()
    bpy.context.scene.zipper_anything.inside = "COPY"
    tas, lijn, _ = M.tas()
    kies(tas)
    kijk((0, 0, 0), (.85, 0, .25), 7.5)
    yield 40
    doe(bpy.ops.zipper.draw)
    yield 1
    from bpy_extras import view3d_utils
    win, area, region = beeld()
    pts = lijn[0]
    pts = [pts[int(k * (len(pts) - 1) / 50)] for k in range(38)]
    plek = [view3d_utils.location_3d_to_region_2d(region, area.spaces.active.region_3d, Vector(p)) for p in pts]
    plek = [(p.x + region.x, p.y + region.y) for p in plek]
    muis("MOUSEMOVE", "NOTHING", *plek[0])
    yield .1
    muis("LEFTMOUSE", "PRESS", *plek[0])
    yield .1
    for p in plek[1:]:
        muis("MOUSEMOVE", "NOTHING", *p)
        yield .05
    yield 1
    foto("scherm-3-tekenen")
    muis("LEFTMOUSE", "RELEASE", *plek[-1])
    yield 30
    foto("scherm-4-getekend")


loop = verloop()


def tik():
    try:
        return next(loop)
    except StopIteration:
        pass
    except Exception:
        traceback.print_exc()
    sys.stdout.flush()
    os._exit(0)


bpy.app.timers.register(tik, first_interval=3)
