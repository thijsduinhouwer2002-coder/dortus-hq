"""Vier vastloopsituaties met een eigen model, in een echt Blender-venster met echte muisklikken (xdotool, onder Xvfb):
blender start.blend --python e2e/scherm_wegwijs.py -- <map> <zip> <avatar.glb> <robot.glb>
Draait met de oude zip (voor) en de nieuwe (na); de plaatjes zijn dus naast elkaar te leggen.
1 skelet gekozen na import (niets doen) · 2 klik op het lijf, daarna Convert to mm · 3 model van losse stukken na Check
mesh · 4 geweigerde tweede snede. Klikken op het figuur gaan met de muis, de knoppen in de zijbalk via hun operator."""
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


def klik(x, y, *toetsen):
    xdo("mousemove", str(x), str(y))
    time.sleep(0.2)
    for t in toetsen:
        xdo("keydown", t)
    xdo("click", "3" if toetsen else "1")
    for t in toetsen:
        xdo("keyup", t)


def klik_op(punt, *toetsen):
    gebied, regio = hoofdregio()
    p = location_3d_to_region_2d(regio, gebied.spaces.active.region_3d, Vector(punt))
    x, y = venster_punt(regio, p.x, p.y)
    log(f"klik op {tuple(round(v, 2) for v in punt)} is beeldpunt {x},{y} {toetsen}")
    klik(x, y, *toetsen)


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

    # 3. Model van losse stukken. Check mesh met de muis: de plek zoeken we op.
    leeg()
    bpy.ops.import_scene.gltf(filepath=ROBOT)
    r = lijf()
    bpy.context.view_layer.objects.active = r
    r.select_set(True)
    voorkant(r)
    yield 1.5
    bpy.ops.click_joints.controleer()
    yield 1.0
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
    klik_op((11 * u, -7 * u, 28 * u), "shift")
    yield 1.0
    log(f"MUIS cursor: {tuple(round(c / u, 1) for c in bpy.context.scene.cursor.location)} mm")
    w, g, ui = zijbalk()
    with bpy.context.temp_override(window=w, area=g, region=ui):
        log(f"snede 1: {bpy.ops.click_joints.plaats()}")
    yield 1.0
    with bpy.context.temp_override(window=w, area=g, region=ui):
        log(f"snede 2: {bpy.ops.click_joints.plaats()} actief={bpy.context.view_layer.objects.active.name}")
    log(f"delen: {len([o for o in bpy.context.scene.objects if o.get('cj_deel')])}")
    # Stap 3 van het paneel staat onder de rand: scrol met het muiswiel.
    x, y = venster_punt(ui, ui.width // 2, ui.height // 2)
    xdo("mousemove", str(x), str(y))
    for _ in range(12):
        xdo("click", "5")
    yield 1.0
    schiet("4-geweigerde-snede.png")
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
