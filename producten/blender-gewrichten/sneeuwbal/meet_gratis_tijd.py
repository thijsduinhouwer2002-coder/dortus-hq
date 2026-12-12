"""Meting 12 dec 2026: hoe lang rekent de GRATIS versie (0.1.9) aan 9 gewrichten op een figuur, met de hand geplaatst?

Gebruik: blender -b --factory-startup --python meet_gratis_tijd.py -- <gratis.zip> <model.vrm> <uit.json>
Doet wat een beginner in de docs leest (Your first figure in 4 steps, stap 3, Free): Make watertight, dan per gewricht
het deel kiezen, de 3D-cursor op het gewricht en Place joint. Hier zet het script de cursor op de kop van het bot
(as langs het bot, Axis: 3D cursor), zoals een beginner hem met Shift + rechtsklik zou zetten. Het meet alleen de
rekentijd van Blender per Place joint; de tijd van de mens (klikken, draaien, zoeken) staat apart in de plaatsrij.
Volgorde zoals een beginner van boven naar beneden: nek, schouders, ellebogen, heupen, knieën.
"""
import json
import os
import sys
import time

import bpy
from mathutils import Vector

HIER = os.path.dirname(os.path.abspath(__file__))
_DEMO = os.path.join(HIER, "..", "levering", "pro_demo.py")
D = {"__name__": "pro_demo", "__file__": _DEMO}
exec(compile(open(_DEMO, encoding="utf-8").read().replace("\nmain()\n", "\n"), _DEMO, "exec"), D)

# (naam in de uitslag, bot in VRoid, soort in de gratis versie)
GEWRICHTEN = [
    ("Neck", "J_Bip_C_Neck", "KOGEL"),
    ("Left shoulder", "J_Bip_L_UpperArm", "KOGEL"), ("Right shoulder", "J_Bip_R_UpperArm", "KOGEL"),
    ("Left elbow", "J_Bip_L_LowerArm", "PEN"), ("Right elbow", "J_Bip_R_LowerArm", "PEN"),
    ("Left hip", "J_Bip_L_UpperLeg", "KOGEL"), ("Right hip", "J_Bip_R_UpperLeg", "KOGEL"),
    ("Left knee", "J_Bip_L_LowerLeg", "PEN"), ("Right knee", "J_Bip_R_LowerLeg", "PEN"),
]


def deel_met(punt):
    """Het deel waar het punt in ligt (dichtstbijzijnde oppervlak, punt aan de binnenkant)."""
    beste = None
    for o in bpy.context.scene.objects:
        if o.type != "MESH" or not o.visible_get() or o.name.startswith("cj_"):
            continue
        inv = o.matrix_world.inverted()
        ok, p, n, _i = o.closest_point_on_mesh(inv @ punt)
        if not ok:
            continue
        d = (inv @ punt - p).length
        binnen = (inv @ punt - p).dot(n) < 0
        if binnen and (beste is None or d < beste[0]):
            beste = (d, o)
    return beste[1] if beste else None


def main():
    argv = sys.argv[sys.argv.index("--") + 1:]
    zip_pad, model, uit = argv
    bpy.ops.extensions.package_install_files(filepath=zip_pad, repo="user_default", enable_on_install=True)
    D["importeer"](model)
    t = time.perf_counter()
    rig, lijf = D["voorbereiden"](300.0)
    watertight = round(time.perf_counter() - t, 1)
    sc = bpy.context.scene
    inst = sc.click_joints
    inst.as_bron = "CURSOR"
    regels = []
    for naam, bot, soort in GEWRICHTEN:
        b = rig.data.bones.get(bot)
        if b is None:
            regels.append({"gewricht": naam, "uitslag": "bot niet gevonden"})
            continue
        kop = rig.matrix_world @ b.head_local
        staart = rig.matrix_world @ b.tail_local
        inst.soort = soort
        pogingen = []
        # Weigert Place joint, dan schuift een beginner de cursor iets op langs het lid en probeert opnieuw.
        for f in (0.0, 0.3, 0.5):
            punt = kop.lerp(staart, f)
            sc.cursor.location = punt
            sc.cursor.rotation_mode = "QUATERNION"
            sc.cursor.rotation_quaternion = (staart - kop).to_track_quat("Z", "Y")
            deel = deel_met(punt)
            if deel is None:
                pogingen.append({"plek": f, "uitslag": "geen deel om de cursor"})
                continue
            for o in sc.objects:
                o.select_set(False)
            deel.select_set(True)
            bpy.context.view_layer.objects.active = deel
            t = time.perf_counter()
            try:
                r = str(bpy.ops.click_joints.plaats())
            except RuntimeError as e:
                r = f"fout: {str(e).splitlines()[-1][:200]}"
            pogingen.append({"plek": f, "uitslag": r, "seconden": round(time.perf_counter() - t, 1)})
            print(f"[cj-meet] {naam} (cursor {f:.0%} langs het bot): {r}, {pogingen[-1]['seconden']} s", flush=True)
            if "FINISHED" in r:
                break
        regels.append({"gewricht": naam, "soort": soort, "pogingen": pogingen,
                       "uitslag": pogingen[-1]["uitslag"] if pogingen else "geen",
                       "seconden": round(sum(x.get("seconden", 0) for x in pogingen), 1)})
    uitslag = {"blender": bpy.app.version_string, "make_watertight_s": watertight, "gewrichten": regels,
               "geplaatst": sum(1 for x in regels if "FINISHED" in x.get("uitslag", "")),
               "rekentijd_place_joint_s": round(sum(x.get("seconden", 0) for x in regels), 1)}
    with open(uit, "w", encoding="utf-8") as f:
        json.dump(uitslag, f, indent=1)
    print(f"[cj-meet] KLAAR {uitslag['geplaatst']} van 9, rekentijd {uitslag['rekentijd_place_joint_s']} s", flush=True)


main()
