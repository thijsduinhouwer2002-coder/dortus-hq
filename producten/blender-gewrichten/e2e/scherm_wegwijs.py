"""Vier vastloopsituaties met een eigen model, in een echt Blender-venster met echte muisklikken (xdotool, onder Xvfb):
blender start.blend --python e2e/scherm_wegwijs.py -- <map> <zip> <avatar.glb> <robot.glb>
Draait met de oude zip (voor) en de nieuwe (na); de plaatjes zijn dus naast elkaar te leggen.
1 skelet gekozen na import (niets doen) · 2 klik op het lijf, daarna Convert to mm · 3 model van losse stukken na Check
mesh · 4 geweigerde tweede snede. Klikken op het figuur, Check mesh en de eerste Place joint gaan met de muis; Convert to mm en de tweede
Place joint via hun operator, want hun plek in het paneel verschilt per versie."""
import os
import subprocess
import sys
import time

import bpy
from bpy_extras.view3d_utils import location_3d_to_region_2d
from mathutils import Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scherm_basis import DOEL, args, log, open_paneel, wiel_naar_tabblad, xdo, zijbalk, zip_pad  # noqa: E402

UIT, AVATAR, ROBOT = args[0], args[2], args[3]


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
    gebied.spaces.active.clip_end = 1e5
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
    log(f"Blender {bpy.app.version_string} zip {os.path.basename(zip_pad)}")
    bpy.ops.extensions.package_install_files(filepath=zip_pad, repo="user_default", enable_on_install=True)
    open_paneel()
    yield 1.5
    for _ in range(14):
        if wiel_naar_tabblad():
            break
        yield 0.6
    log(f"TABBLAD {'OK' if zijbalk()[2].active_panel_category == DOEL else 'NIET GELUKT'}")

    # 1. Import zoals een beginner: het skelet is gekozen. De startkubus is al weg.
    leeg()
    bpy.ops.import_scene.gltf(filepath=AVATAR)
    voorkant(lijf())
    yield 2.0
    schiet("1-na-import.png")
    yield 0.5

    # 2. Klik met de muis op het lijf, dan Convert to mm.
    b = lijf()
    hoeken = [b.matrix_world @ Vector(h) for h in b.bound_box]
    midden = sum(hoeken, Vector()) / 8
    klik_op(midden)
    yield 1.5
    log(f"MUIS lijf gekozen: {bpy.context.view_layer.objects.active.type}")
    schiet("2a-lijf-gekozen.png")
    yield 0.3
    bpy.ops.click_joints.zet_om_mm()
    yield 1.0
    schiet("2b-na-convert.png")
    yield 0.3

    # 3. Model van losse stukken, met de muis op Check mesh.
    leeg()
    bpy.ops.import_scene.gltf(filepath=ROBOT)
    r = lijf()
    bpy.context.view_layer.objects.active = r
    r.select_set(True)
    voorkant(r)
    yield 1.5
    voor = set(r.keys())
    klik_knop(281)  # Check mesh
    yield 3.0
    eis(set(r.keys()) - voor, f"Check mesh met de muis, nieuw op het model: {sorted(set(r.keys()) - voor)}")
    schiet("3-na-check-mesh.png")
    yield 0.3

    # 4. Tweede snede geweigerd: het voorbeeldfiguur, knie 1 met shift + rechtsklik, daarna weer op het onderbeen.
    leeg()
    bpy.context.scene.cursor.location = (0, 0, 0)
    bpy.ops.click_joints.voorbeeld()
    v = bpy.context.view_layer.objects.active
    u = v.dimensions.z / 117.0
    voorkant(v)
    yield 1.5
    # Blender kijkt pas bij het verwerken of shift is ingedrukt: houd hem dus vast tot na de volgende tik.
    xdo("keydown", "shift")
    yield 0.4
    klik_op((11 * u, -7 * u, 28 * u), "3")
    yield 0.6
    xdo("keyup", "shift")
    yield 0.4
    cursor = bpy.context.scene.cursor.location
    eis(cursor.length > u, f"MUIS cursor: {tuple(round(c / u, 1) for c in cursor)} mm")
    klik_knop(597)  # Place joint, onder de tip bij het voorbeeldfiguur
    yield 4.0
    eis(aantal_delen() == 2, f"snede 1 met de muis: {aantal_delen()} delen")
    schiet("4a-na-snede-1.png")
    yield 0.3
    w, g, ui = zijbalk()
    with bpy.context.temp_override(window=w, area=g, region=ui):  # het onderbeen is nog gekozen, zoals bij een beginner
        log(f"snede 2: {bpy.ops.click_joints.plaats()} actief={bpy.context.view_layer.objects.active.name}")
    eis(aantal_delen() == 2, f"snede 2 geweigerd: nog steeds {aantal_delen()} delen")
    ui.tag_redraw()
    # Stap 3 van het paneel staat onder de rand: scrol met het muiswiel.
    x, y = venster_punt(ui, ui.width // 2, ui.height // 2)
    xdo("mousemove", str(x), str(y))
    for _ in range(12):
        xdo("click", "5")
    yield 1.0
    schiet("4b-geweigerde-snede.png")
    yield 0.3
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
