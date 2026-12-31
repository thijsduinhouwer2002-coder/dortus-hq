"""Plaatje 30 (issue 675): figuur van drie meshes op één rig (lichaam grijs, haar bruin, broek blauw).

30a: vóór de knop, het paneel met "+ 2 parts on this rig, joined into one" in stap 1.
30: na Figure from rig, met Exploded view: de broek is bij de linkerknie mee gesneden (blauw boven en onder de
naad), het haar zit vast aan de romp.
Regel "DELEN BEELD OK" als de knop slaagde, de Left knee er is, er een deel met broekkleur onder de knie ligt en de
uitsneden bestaan.
    blender --python e2e/scherm_delen.py -- <map> <betaalde zip>
"""
import importlib
import math
import os
import subprocess
import sys

import bpy
from mathutils import Euler

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import toetsen_delen as td  # noqa: E402
from scherm_basis import log, open_paneel, schiet, toestand, uitmap, wiel_naar_tabblad, zijbalk, zip_pad  # noqa: E402

staat = {}


def kleur(ob, naam, rgba):
    m = bpy.data.materials.new(naam)
    m.diffuse_color = rgba
    ob.data.materials.append(m)


def bouw():
    lijf, h, b, arm = td.bouw()
    arm.data.display_type = "STICK"
    kleur(lijf, "cj_lijf", (0.75, 0.75, 0.75, 1))
    kleur(h, "cj_haar", (0.35, 0.18, 0.07, 1))
    kleur(b, "cj_broek", (0.12, 0.3, 0.75, 1))
    staat["lijf"] = lijf


def kijk():
    _venster, gebied, _ = zijbalk()
    ruimte = gebied.spaces.active
    ruimte.shading.type = "SOLID"
    ruimte.shading.color_type = "MATERIAL"
    ruimte.clip_start, ruimte.clip_end = 0.1, 10000
    rv = ruimte.region_3d
    rv.view_perspective = "ORTHO"
    rv.view_rotation = Euler((math.radians(80), 0.0, math.radians(-35)), "XYZ").to_quaternion()
    rv.view_location = (0.0, 0.0, 48.0)
    rv.view_distance = 150.0


def uitsnede(naam):
    venster, _gebied, regio = zijbalk()
    bron = os.path.join(uitmap, f"{naam}-x.png")
    doel = os.path.join(uitmap, f"{naam}-paneel.png")
    if not (regio and os.path.exists(bron)):
        return False
    x = venster.x + regio.x
    y = venster.y + venster.height - (regio.y + regio.height)
    r = subprocess.run(["convert", bron, "-crop", f"{regio.width}x{regio.height}+{x}+{y}", "+repage", doel],
                       capture_output=True, text=True)
    return r.returncode == 0 and os.path.exists(doel)


def broek_onder_knie():
    """Een zichtbaar deel onder de knie (z < 29) met punten buiten r 7,6 mm van de linkerbeenas: de broek."""
    for o in bpy.context.scene.objects:
        if not (o.get("cj_deel") and o.visible_get() and o.type == "MESH"):
            continue
        for v in o.data.vertices:
            p = o.matrix_world @ v.co - o.delta_location
            if 19 < p.z < 29 and p.x < 0 and ((p.x + 9.0) ** 2 + p.y ** 2) ** 0.5 > 7.6:
                return True
    return False


def stap():
    toestand["n"] += 1
    n = toestand["n"]
    if n == 1:
        log(f"Blender {bpy.app.version_string}, betaalde zip {zip_pad}")
        bpy.ops.extensions.package_install_files(filepath=zip_pad, repo="user_default", enable_on_install=True)
        return 1.0
    if n == 2:
        bouw()
        open_paneel()
        kijk()
        return 1.0
    if n < 20 and not wiel_naar_tabblad():
        return 0.5
    if "voor" not in staat:
        staat["voor"] = True
        zijbalk()[1].tag_redraw()
        return 1.0
    if "voor_geschoten" not in staat:
        staat["voor_geschoten"] = True
        schiet("30a-delen-voor.png")
        staat["ok_voor"] = uitsnede("30a-delen-voor")
        bpy.context.scene.click_joints.uit_elkaar = True
        staat["knop"] = bpy.ops.click_joints.figuur_uit_rig()
        fig = importlib.import_module("bl_ext.user_default.click_joints.betaald.figuur")
        staat["namen"] = [x["naam"] for x in fig.figuur_gewrichten(bpy.context.scene.objects, "pop_watertight")]
        log(f"DELEN knop {staat['knop']} gewrichten {staat['namen']}")
        return 1.5
    schiet("30-delen-na.png")
    ok_na = uitsnede("30-delen-na")
    broek = broek_onder_knie()
    ok = staat["knop"] == {"FINISHED"} and "Left knee" in staat["namen"] and broek and staat["ok_voor"] and ok_na
    log(f"DELEN BEELD {'OK' if ok else 'FOUT'} knop={staat['knop']} gewrichten={staat['namen']} broek_onder_knie={broek} "
        f"uitsneden={staat['ok_voor']},{ok_na}")
    bpy.ops.wm.quit_blender()
    return None


bpy.app.timers.register(stap, first_interval=3.0)
