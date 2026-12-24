"""Test in een echt Blender-venster: installeren, paneel, tekenen met de muis, ongedaan maken, dubbel klikken.

blender --factory-startup --enable-event-simulate --window-geometry 0 0 1600 1000 -P venster.py -- <zip> <uitmap>
Schrijft schermfoto's en uitslag.txt in de uitmap.
"""
import os
import subprocess
import sys
import traceback

import bpy

ZIP, UIT = sys.argv[sys.argv.index("--") + 1:][:2]
os.makedirs(UIT, exist_ok=True)
LOG = open(os.path.join(UIT, "uitslag.txt"), "w", buffering=1)
FOUT = 0


def zeg(naam, goed, extra=""):
    global FOUT
    FOUT += not goed
    LOG.write("%s %s %s\n" % ("GOED" if goed else "FOUT", naam, extra))


def venster():
    return bpy.context.window_manager.windows[0]


def beeld():
    win = venster()
    area = next(a for a in win.screen.areas if a.type == "VIEW_3D")
    region = next(r for r in area.regions if r.type == "WINDOW")
    return win, area, region


def foto(naam):
    win, area, region = beeld()
    with bpy.context.temp_override(window=win, area=area, region=region):
        bpy.ops.wm.redraw_timer(type="DRAW_WIN_SWAP", iterations=1)
    subprocess.run(["import", "-window", "root", os.path.join(UIT, naam + ".png")], check=False)


def doe(op, **kw):
    win, area, region = beeld()
    with bpy.context.temp_override(window=win, area=area, region=region):
        return op("INVOKE_DEFAULT", True, **kw)              # True: met stap voor ongedaan maken, zoals een klik


def muis(soort, waarde, x, y, **kw):
    venster().event_simulate(type=soort, value=waarde, x=int(x), y=int(y), **kw)


def ritsen():
    return [o for o in bpy.data.objects if "Zipper Anything" in {m.name for m in o.modifiers}
            or any(m.type == "NODES" and m.node_group and m.node_group.name.startswith("Zipper") for m in o.modifiers)]


def toets(naam, x, y, **kw):
    muis(naam, "PRESS", x, y, **kw)
    muis(naam, "RELEASE", x, y, **kw)


def verloop():
    zeg("versie", True, bpy.app.version_string)
    bpy.context.preferences.view.show_splash = False
    bpy.ops.extensions.package_install_files(filepath=ZIP, repo="user_default", enable_on_install=True)
    zeg("installeren", hasattr(bpy.types, "ZIPPER_PT_main"))
    yield 1
    win, area, region = beeld()
    area.spaces.active.show_region_ui = True
    yield 1
    ui = next(r for r in area.regions if r.type == "UI")
    try:
        ui.active_panel_category = "Zipper"
    except Exception as e:                                          # 4.2: alleen lezen of nog niet getekend
        LOG.write("tabblad %r\n" % e)
    yield 1
    win, area, region = beeld()
    mx, my = region.x + region.width * .45, region.y + region.height * .5

    for _ in range(3):                                              # welkomstscherm en melding over Vulkan weg
        toets("ESC", mx, my)
        yield .5
    foto("1-begin")

    # knop Add Zipper op de standaardkubus
    doe(bpy.ops.zipper.add)
    yield 1.5
    zeg("Add Zipper op de kubus", len(ritsen()) == 1)
    foto("2-kubus-dicht")
    doe(bpy.ops.zipper.animate)
    bpy.context.scene.frame_set(30)
    yield 1.5
    foto("3-kubus-halfopen")
    doe(bpy.ops.zipper.add)                                         # nog eens klikken = Update
    yield 1
    zeg("twee keer klikken geeft geen tweede rits", len(ritsen()) == 1, len(ritsen()))

    # ongedaan maken met Ctrl Z, tot alles weg is, en weer opnieuw
    for i in range(3):
        toets("Z", mx, my, ctrl=True)
        yield .6
        LOG.write("na ctrl z %d: %d rits(en), kubus zichtbaar %s\n" % (
            i + 1, len(ritsen()), bpy.data.objects["Cube"].visible_get()))
    zeg("ongedaan maken haalt de rits weg", len(ritsen()) == 0)
    zeg("ongedaan maken geeft de kubus terug", bpy.data.objects["Cube"].visible_get())
    toets("Z", mx, my, ctrl=True, shift=True)
    yield 1
    zeg("opnieuw doen", len(ritsen()) == 1, len(ritsen()))
    toets("Z", mx, my, ctrl=True)
    yield 1

    # een aap, en dan tekenen met de muis
    bpy.data.objects["Cube"].hide_set(True)
    bpy.ops.mesh.primitive_monkey_add(size=3)
    bpy.ops.object.shade_smooth()
    ob = bpy.context.active_object
    ob.modifiers.new("Subdivision", "SUBSURF").levels = 2
    win, area, region = beeld()
    with bpy.context.temp_override(window=win, area=area, region=region):
        bpy.ops.view3d.view_axis(type="FRONT")
    yield 1.5
    with bpy.context.temp_override(window=win, area=area, region=region):
        bpy.ops.view3d.view_selected()
    yield 1.5
    LOG.write("tekenen: %s\n" % doe(bpy.ops.zipper.draw))
    yield .5
    from bpy_extras import view3d_utils
    import mathutils

    def plek(x, z):
        p = view3d_utils.location_3d_to_region_2d(region, area.spaces.active.region_3d, mathutils.Vector((x, 0, z)))
        return p.x + region.x, p.y + region.y

    x, y = plek(-.6, .9)
    muis("MOUSEMOVE", "NOTHING", x, y)
    yield .1
    muis("LEFTMOUSE", "PRESS", x, y)
    yield .1
    for i in range(1, 41):
        x, y = plek(-.6 + 1.2 * i / 40, .9 + .12 * i / 40)
        muis("MOUSEMOVE", "NOTHING", x, y)
        yield .03
    foto("4-tekenen")
    muis("LEFTMOUSE", "RELEASE", x, y)
    yield 3
    zeg("tekenen op de aap", len(ritsen()) == 1, len(ritsen()))
    if ritsen():
        mod = next(m for m in ritsen()[0].modifiers if m.type == "NODES")
        ids = {i.name: i.identifier for i in mod.node_group.interface.items_tree if getattr(i, "in_out", "") == "INPUT"}
        try:
            getattr(mod.properties.inputs, ids["Open"]).value = .7
        except AttributeError:
            mod[ids["Open"]] = .7
        ritsen()[0].update_tag()
    yield 1.5
    foto("5-aap-open")
    area.spaces.active.shading.type = "MATERIAL"
    yield 6
    foto("6-aap-kleur")
    area.spaces.active.shading.type = "SOLID"

    # Esc tijdens tekenen, en een veel te korte lijn
    voor = len(bpy.data.objects)
    doe(bpy.ops.zipper.draw)
    yield .3
    muis("LEFTMOUSE", "PRESS", x, y)
    yield .1
    muis("LEFTMOUSE", "RELEASE", x, y)
    yield .5
    toets("ESC", x, y)
    yield .5
    zeg("te kort en Esc verandert niets", len(bpy.data.objects) == voor)
    doe(bpy.ops.zipper.remove)
    yield 1
    zeg("Remove Zipper", len(ritsen()) == 0 and ob.visible_get())

    # Edit Mode paneel
    bpy.ops.object.mode_set(mode="EDIT")
    yield 1
    foto("7-edit-mode")
    bpy.ops.object.mode_set(mode="OBJECT")
    LOG.write("KLAAR fouten=%d\n" % FOUT)


loop = verloop()


def tik():
    try:
        return next(loop)
    except StopIteration:
        pass
    except Exception:
        LOG.write("FOUT uitzondering\n" + traceback.format_exc())
    LOG.close()
    os._exit(1 if FOUT else 0)


bpy.app.timers.register(tik, first_interval=3)
