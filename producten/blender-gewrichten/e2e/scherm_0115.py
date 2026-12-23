"""Beelden van voor (0.1.14) en na (0.1.15) in een echt Blender-venster, met de muis (xdotool onder Xvfb), plus de negen
stappen tot en met drie STL's: blender start.blend --python e2e/scherm_0115.py -- <map> <zip>
start.blend is een net opgeslagen nieuw bestand met de startkubus."""
import os
import subprocess
import sys
import time

import bpy
from bpy_extras.view3d_utils import location_3d_to_region_2d
from mathutils import Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scherm_basis import DOEL, args, log, open_paneel, wiel_naar_tabblad, xdo, zijbalk, zip_pad  # noqa: E402

UIT = args[0]


def venster_punt(gebied_regio, x, y):
    venster, _, _ = zijbalk()
    return int(venster.x + gebied_regio.x + x), int(venster.y + venster.height - (gebied_regio.y + y))


def hoofdregio():
    _, gebied, _ = zijbalk()
    return gebied, next(r for r in gebied.regions if r.type == "WINDOW")


def eis(goed, wat):
    """Stopt de proef hoorbaar: een plaatje van een klik die niet aankwam bewijst niets."""
    log(f"{'OK' if goed else 'FOUT'} {wat}")
    if not goed:
        log(f"objecten: {[o.name for o in bpy.data.objects]}")
        schiet("fout.png")
        raise RuntimeError(wat)


def klik(x, y, knop="1"):
    xdo("mousemove", str(x), str(y))
    time.sleep(0.2)
    xdo("click", knop)


def klik_knop(y):
    """Klik op een brede knop in de zijbalk. y is de hoogte op het scherm (1920x1080), afgelezen van de plaatjes."""
    venster, _, ui = zijbalk()
    klik(int(venster.x + ui.x + ui.width * 0.45), y)


def aantal_delen():
    return len([o for o in bpy.context.scene.objects if o.get("cj_deel")])


def klik_op(punt, knop="1"):
    gebied, regio = hoofdregio()
    p = location_3d_to_region_2d(regio, gebied.spaces.active.region_3d, Vector(punt))
    x, y = venster_punt(regio, p.x, p.y)
    log(f"klik op {tuple(round(v, 2) for v in punt)} is beeldpunt {x},{y} knop {knop}")
    klik(x, y, knop)


def schiet(naam):
    pad = os.path.join(UIT, naam)
    subprocess.run(["import", "-window", "root", pad])  # het hele scherm, zoals scherm_basis.schiet
    log(f"plaatje {naam} actief={getattr(bpy.context.view_layer.objects.active, 'name', None)}")


def voorkant(ob, afstand=2.6):
    gebied, _ = hoofdregio()
    r = gebied.spaces.active.region_3d
    r.view_rotation = (0.7071068, 0.7071068, 0, 0)
    r.view_perspective = "ORTHO"
    hoeken = [ob.matrix_world @ Vector(h) for h in ob.bound_box]
    r.view_location = sum(hoeken, Vector()) / 8
    r.view_distance = max((a - b).length for a in hoeken for b in hoeken) * afstand / 1.8
    gebied.tag_redraw()


def leeg():
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o)
    bpy.context.scene.unit_settings.scale_length = 1.0


def lijf():
    ms = [o for o in bpy.context.view_layer.objects if o.type == "MESH" and o.visible_get() and o.name != "Cube"
          and not o.name.startswith("Icosphere")]
    return max(ms, key=lambda o: max(o.dimensions))


def stappen():
    nieuw = "0.1.15" in zip_pad
    log(f"Blender {bpy.app.version_string} zip {os.path.basename(zip_pad)}")
    bpy.ops.extensions.package_install_files(filepath=zip_pad, repo="user_default", enable_on_install=True)
    open_paneel()
    yield 1.5
    for _ in range(14):
        if wiel_naar_tabblad():
            break
        yield 0.6
    eis(zijbalk()[2].active_panel_category == DOEL, "tabblad Click Joints open")

    # Beeld 1: de startkubus staat er nog, dus het voorbeeld zit erin verstopt. De beginner klikt op wat hij ziet.
    klik_knop(128)  # Load sample character
    yield 1.5
    pop = next((o for o in bpy.data.objects if o.get("cj_voorbeeld")), None)
    eis(pop is not None, "Load sample character met de muis")
    kubus = bpy.data.objects["Cube"]
    klik_op((0, 0, 0))
    yield 1.5
    eis(bpy.context.view_layer.objects.active == kubus, "de klik raakt de kubus")
    schiet("1-kubus-ervoor.png")
    yield 0.4
    x, y = venster_punt(hoofdregio()[1], 300, 300)
    xdo("mousemove", str(x), str(y))
    yield 0.3
    xdo("key", "h")
    yield 1.0
    log(f"na H: kubus verborgen={kubus.hide_get()} actief={getattr(bpy.context.view_layer.objects.active, 'name', None)} "
        f"context={getattr(bpy.context.active_object, 'name', None)}")
    schiet("1b-na-H.png")
    yield 0.4

    # Beeld 2: voorbeeld gekozen en in beeld, zoals stap 4.
    for o in bpy.context.view_layer.objects:
        o.select_set(o is pop)
    bpy.context.view_layer.objects.active = pop
    voorkant(pop)
    yield 1.5
    schiet("2-voorbeeld-in-beeld.png")
    yield 0.4
    if nieuw:
        klik_knop(153)  # First steps: two knees
        yield 1.5
        schiet("2b-hulp-open.png")
        yield 0.4
        klik_knop(153)
        yield 1.0

    # Beeld 3: na de eerste knie.
    u = pop.dimensions.z / 117.0
    xdo("keydown", "shift")
    yield 0.4
    klik_op((11 * u, -7 * u, 29 * u), "3")
    yield 0.6
    xdo("keyup", "shift")
    yield 0.6
    c = bpy.context.scene.cursor.location
    eis(c.length > u, f"cursor op de knie {tuple(round(v / u, 1) for v in c)} mm")

    def plaats():
        w, g, ui = zijbalk()
        with bpy.context.temp_override(window=w, area=g, region=ui):
            return bpy.ops.click_joints.plaats()

    log(f"snede 1: {plaats()}")
    zijbalk()[1].tag_redraw()
    yield 1.5
    eis(aantal_delen() == 2, "eerste knie: 2 delen")
    schiet("3-na-eerste-knie.png")
    yield 0.4

    # Stap 6 tot en met 9.
    bpy.context.scene.click_joints.uit_elkaar = False
    yield 1.0
    klik_op((0, -8 * u, 65 * u))
    yield 1.0
    b = bpy.context.view_layer.objects.active
    eis(b.get("cj_deel") == "B", f"klik op de borst kiest {b.name}")
    schiet("4-borst-gekozen.png")
    yield 0.4
    xdo("keydown", "shift")
    yield 0.4
    klik_op((-11 * u, -7 * u, 29 * u), "3")
    yield 0.6
    xdo("keyup", "shift")
    yield 0.6
    log(f"snede 2: {plaats()}")
    zijbalk()[1].tag_redraw()
    yield 1.5
    zichtbaar = [o.name for o in bpy.context.scene.objects if o.get("cj_deel") and o.visible_get()]
    eis(len(zichtbaar) == 3, f"tweede knie: zichtbaar {zichtbaar}")
    schiet("5-na-tweede-knie.png")
    yield 0.4
    bpy.ops.click_joints.exporteer()
    stls = sorted(f for f in os.listdir(bpy.path.abspath("//click_joints")) if f.endswith(".stl"))
    eis(len(stls) == 3, f"STL's: {stls}")
    log("WEGWIJS KLAAR")


loop = stappen()


def tik():
    try:
        return next(loop)
    except StopIteration:
        pass
    except Exception:  # noqa: BLE001
        import traceback
        traceback.print_exc()
        log("WEGWIJS FOUT")
    bpy.ops.wm.quit_blender()
    return None


bpy.app.timers.register(tik, first_interval=2.0)
