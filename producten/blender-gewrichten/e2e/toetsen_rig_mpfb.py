"""Toets #625 (30 nov): "Figure from rig" op een rig met de botnamen van MPFB (MakeHuman voor Blender).

MPFB splitst elk lid in een 01-bot (gewricht op de kop) en een 02-bot (draaistuk midden in het lid): upperleg01.L,
upperleg02.L, lowerleg01.L, lowerleg02.L. Met de helpers van MPFB (standaard "Lower + upper") staat op lowerleg01 een
IK-grens om X van -5 tot 150 graden (entities/rigging/righelpers/leghelpers/defaultleghelpers.py in zijn zip).
Figuur zoals toetsen_rig.py (twee benen, romp). Eisen:
- de rig geeft precies Left hip, Left knee, Right hip, Right knee, op de 01-botten (de 02-botten tellen niet);
- Left knee: scharnier, label "from rig", eindstop 150 (uit de IK-grens);
- Right knee: eigen IK-grens -5 tot 120, dus "from rig" met 120 (elke kant leest zijn eigen grens); in 4.2 mag de
  tweede knie overgeslagen worden met een reden (zelfde BEKEND als in toetsen_rig.py, Exact-solver). Rechts niet 150:
  op dit proefbeen van 14 mm, 18 mm naast het andere been, gaf de tweede knie bij 150 "the cut lost part of the model"
  (bij 120 en 135 wel goed, GEZIEN 5.3.0 op 30 nov); dat is de maat van het figuurtje, niet de herkenning.
- alle delen gesloten.
Gebruik: blender -b --factory-startup --python e2e/toetsen_rig_mpfb.py -- <betaalde zip>
"""
import importlib
import math
import os
import sys

import bpy

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from toetsen_rig import figuur, gesloten, leeg  # noqa: E402

FOUT = []


def log(t):
    print(f"[cj-mpfb] {t}", flush=True)


def check(ok, t):
    log(("OK   " if ok else "FOUT ") + t)
    if not ok:
        FOUT.append(t)


def rig_mpfb(mesh):
    data = bpy.data.armatures.new("rig_mpfb")
    arm = bpy.data.objects.new("rig_mpfb", data)
    bpy.context.scene.collection.objects.link(arm)
    bpy.context.view_layer.objects.active = arm
    arm.select_set(True)
    bpy.ops.object.mode_set(mode="EDIT")
    for kant, x in (("L", -9.0), ("R", 9.0)):
        x += 0.031
        vorige = None
        # (naam, kop z, staart z): heup op 58, knie op 30,071, draaistukken halverwege
        for naam, kop, staart in ((f"upperleg01.{kant}", 58.07, 44.07), (f"upperleg02.{kant}", 44.07, 30.071),
                                  (f"lowerleg01.{kant}", 30.071, 18.0), (f"lowerleg02.{kant}", 18.0, 6.0)):
            b = data.edit_bones.new(naam)
            b.head, b.tail = (x, 0.137, kop), (x, 0.137, staart)
            if vorige is not None:
                b.parent, b.use_connect = vorige, True
            vorige = b
    bpy.ops.object.mode_set(mode="OBJECT")
    for kant, top in (("L", 150), ("R", 120)):
        pb = arm.pose.bones[f"lowerleg01.{kant}"]
        pb.use_ik_limit_x, pb.ik_min_x, pb.ik_max_x = True, math.radians(-5), math.radians(top)
    mod = mesh.modifiers.new("Armature", "ARMATURE")
    mod.object = arm
    return arm


def main():
    zip_pad = sys.argv[sys.argv.index("--") + 1]
    bpy.ops.extensions.package_install_files(filepath=zip_pad, repo="user_default", enable_on_install=True)
    rigm = importlib.import_module("bl_ext.user_default.click_joints.betaald.rig")
    fig = importlib.import_module("bl_ext.user_default.click_joints.betaald.figuur")
    log(f"Blender {bpy.app.version_string}")

    leeg()
    inst = bpy.context.scene.click_joints
    inst.speling_mm, inst.as_bron, inst.uit_elkaar, inst.kogel_auto = 0.2, "CURSOR", False, True
    mesh = figuur()
    arm = rig_mpfb(mesh)
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    mesh.select_set(True)
    bpy.context.view_layer.objects.active = mesh
    lijst = rigm.gewrichten(arm)
    log(f"gewrichten in de rig: {lijst}")
    check([(x[0], x[2]) for x in lijst] == [("upperleg01.L", "Left hip"), ("lowerleg01.L", "Left knee"),
                                            ("upperleg01.R", "Right hip"), ("lowerleg01.R", "Right knee")],
          "vier gewrichten op de 01-botten, 02 telt niet")
    check(rigm.grens_x(arm.pose.bones["lowerleg01.L"]) is not None, "IK-grens op lowerleg01.L gelezen")
    try:
        r = bpy.ops.click_joints.figuur_uit_rig()
    except RuntimeError as e:
        r = f"fout {e}"
    check(r == {"FINISHED"}, f"Figure from rig ({r})")
    alle = fig.figuur_gewrichten(bpy.context.scene.objects, "pop")
    for rec in alle:
        log(f"regel: {fig.regel(rec)}")
    per_naam = {x["naam"]: x for x in alle}
    lk, rk = per_naam.get("Left knee"), per_naam.get("Right knee")
    check(lk is not None and lk["soort"] == "HINGE" and lk["herkomst"] == "from rig"
          and lk["graden"] is not None and 148.0 <= lk["graden"] <= 150.2, f"Left knee uit de rig, 150: {lk}")
    overgeslagen = next((o.get("cj_rig_overgeslagen", "") for o in bpy.context.scene.objects
                         if o.get("cj_figuur") == "pop" and o.get("cj_deel")), "")
    if rk is None and bpy.app.version < (4, 5, 0):
        log(f"BEKEND 4.2: Right knee niet geplaatst ({overgeslagen})")
        check("Right knee (" in overgeslagen, "4.2: Right knee overgeslagen met een reden")
    else:
        check(rk is not None and rk["soort"] == "HINGE" and rk["herkomst"] == "from rig"
              and rk["graden"] is not None and 118.0 <= rk["graden"] <= 120.2,
              f"Right knee uit de rig, 120: {rk} ({overgeslagen})")
    delen = [o for o in bpy.context.scene.objects if o.get("cj_figuur") == "pop" and o.get("cj_deel")
             and o.visible_get()]
    check(bool(delen) and all(gesloten(o) for o in delen), f"alle {len(delen)} delen gesloten")
    tekst = fig.samenvatting(alle)
    log(f"samenvatting: {tekst}; overgeslagen: {overgeslagen}")
    check(" rig" in tekst, f"samenvatting noemt de rig: '{tekst}'")
    log(f"KLAAR {len(FOUT)} FOUT")


if __name__ == "__main__":
    main()
