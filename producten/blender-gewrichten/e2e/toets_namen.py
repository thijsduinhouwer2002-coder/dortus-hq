"""Naamregels van "Figure from rig" zonder Blender (#526 en #542, 29 nov).

Leest het deel van click_joints/betaald/rig.py boven de operator (dat deel gebruikt geen bpy) met een lege
mathutils, en toetst herken() op alle botnamen uit VERWACHT. toetsen_rig.py toetst dezelfde lijst in Blender.
Gebruik: python3 -I e2e/toets_namen.py   (exit 1 bij een fout)
"""
import os
import sys
import types

HIER = os.path.dirname(os.path.abspath(__file__))
RIG = os.path.join(HIER, "..", "click_joints", "betaald", "rig.py")

VERWACHT = {
    "mixamorig:LeftForeArm": "ELBOW", "mixamorig:RightUpLeg": "HIP", "mixamorig:RightLeg": "KNEE",
    "mixamorig:Neck": "NECK", "upper_arm.L": "SHOULDER", "DEF-shin.R": "KNEE", "spine.004": "NECK",
    "Calf_L": "KNEE", "Hips": None, "Spine": None, "mixamorig:LeftHand": None, "Leg": None,
    # 16 nov run 13: Unreal, Character Creator, VRoid, 3ds Max Biped, Daz
    "upperarm_l": "SHOULDER", "neck_01": "NECK", "CC_Base_L_Forearm": "ELBOW", "CC_Base_R_Calf": "KNEE",
    "J_Bip_L_UpperLeg": "HIP", "J_Bip_C_Neck": "NECK", "Bip01 L Thigh": "HIP", "Bip01 R Calf": "KNEE",
    "lShldrBend": "SHOULDER", "rForearmBend": "ELBOW", "lShin": "KNEE", "lHand": None,
    "clavicle_l": None, "CC_Base_L_Hand": None,
    # 17 nov run 25: Auto-Rig Pro (vervormend _stretch, FK c_..._fk, referentie _ref, midden .x)
    "forearm_stretch.l": "ELBOW", "arm_stretch.r": "SHOULDER", "thigh_stretch.l": "HIP",
    "leg_stretch.r": "KNEE", "c_forearm_fk.l": "ELBOW", "c_leg_fk.r": "KNEE", "thigh_ref.l": "HIP",
    "neck.x": "NECK", "c_neck.x": "NECK", "forearm_twist.l": None, "leg_twist.r": None,
    "c_hand_fk.l": None, "c_thigh_b.l": None,
    # 29 nov #526: elk Mixamo-voorvoegsel (FBX-namespace tot en met de laatste ":", of mixamorig<cijfers>_)
    "mixamorig1:LeftLeg": "KNEE", "mixamorig2:RightArm": "SHOULDER", "LeftLeg": "KNEE",
    "mixamorig3:LeftLeg": "KNEE", "mixamorig12:RightUpLeg": "HIP", "mixamorig_LeftLeg": "KNEE",
    "Armature_mixamorig:LeftLeg": "KNEE", "mixamorig7:Neck": "NECK", "mixamorig5_RightForeArm": "ELBOW",
    "mixamorig3:LeftHand": None, "mixamorig_Hips": None, "mixamorig9:Spine": None,
    "mixamorig: LeftArm": "SHOULDER",  # kan van Daan (#538): spatie na de dubbele punt
    # 29 nov #542: MMD zoals MMD Tools importeert (Japans met .L/.R of 左/右), gewone namen, CloudRig, Daz 8
    "腕.L": "SHOULDER", "ひじ.R": "ELBOW", "ひざ.L": "KNEE", "足首.R": "ANKLE", "首": "NECK", "左腕": "SHOULDER",
    "右ひざ": "KNEE", "肘.L": "ELBOW", "足IK.L": None, "肩.L": None, "ひざD.R": "KNEE", "足首D.L": "ANKLE", "Shoulder.L": None,
    "Knee.L": "KNEE", "knee_L": "KNEE", "Elbow.R": "ELBOW", "ankle_L": "ANKLE", "Ankle.L": "ANKLE",
    "DEF-Thigh_1.L": "HIP", "DEF-Knee_1.L": "KNEE", "DEF-UpperArm_1.L": "SHOULDER", "DEF-Forearm_1.R": "ELBOW",
    "Knee.R": "KNEE", "neckLower": "NECK", "Leg.L": "KNEE", "spine_1": None,
}
# Namen die hun betekenis uit het hele skelet halen (#542): (alle botten, {bot: verwachte soort})
IN_RIG = [
    (["足.L", "ひざ.L", "足首.L", "足.R", "ひざ.R", "足首.R", "足IK.L", "足D.L"],
     {"足.L": "HIP", "ひざ.L": "KNEE", "足首.L": "ANKLE", "足.R": "HIP", "足IK.L": None, "足D.L": "HIP"}),
    (["Leg.L", "Knee.L", "Ankle.L", "Leg.R", "Knee.R", "Arm.L", "Elbow.L"],
     {"Leg.L": "HIP", "Knee.L": "KNEE", "Leg.R": "HIP", "Knee.R": "KNEE", "Arm.L": "SHOULDER", "Elbow.L": "ELBOW"}),
    # Mixamo blijft: LeftLeg is de knie, want er is geen bot dat knee heet
    (["mixamorig:LeftUpLeg", "mixamorig:LeftLeg", "mixamorig:RightUpLeg", "mixamorig:RightLeg"],
     {"mixamorig:LeftUpLeg": "HIP", "mixamorig:LeftLeg": "KNEE", "mixamorig:RightLeg": "KNEE"}),
    # Alleen links een knee: rechts blijft Leg de knie
    (["Leg.L", "Knee.L", "Leg.R"], {"Leg.L": "HIP", "Leg.R": "KNEE"}),
]
# Naast de soort ook de leesbare naam voor de vier namen uit het issue
NAAM = {"mixamorig3:LeftLeg": "Left knee", "mixamorig12:RightUpLeg": "Right hip",
        "mixamorig_LeftLeg": "Left knee", "Armature_mixamorig:LeftLeg": "Left knee"}


def laad():
    src = open(RIG, encoding="utf-8").read()
    src = src.split("# ---------- Operator", 1)[0]
    mu = types.ModuleType("mathutils")
    mu.Matrix = mu.Vector = object
    sys.modules.setdefault("mathutils", mu)
    m = {"__name__": "rig_namen"}
    exec(compile(src, RIG, "exec"), m)
    return m


def toets(herken, knie_kanten, uit=print):
    """Toetst VERWACHT (los) en IN_RIG (met het hele skelet); geeft (aantal, fouten). Ook gebruikt door toetsen_rig.py."""
    fout = n = 0
    for naam, sleutel in VERWACHT.items():
        h = herken(naam)
        goed = (h[0] if h else None) == sleutel and (naam not in NAAM or (h and h[1] == NAAM[naam]))
        uit(f"[cj-namen] {'OK  ' if goed else 'FOUT'} {naam} -> {h}")
        fout += not goed
        n += 1
    for botten, verwacht in IN_RIG:
        knie = knie_kanten(botten)
        for naam, sleutel in verwacht.items():
            h = herken(naam, knie)
            goed = (h[0] if h else None) == sleutel
            uit(f"[cj-namen] {'OK  ' if goed else 'FOUT'} {naam} (in rig met {', '.join(botten[:3])} ...) -> {h}")
            fout += not goed
            n += 1
    return n, fout


def main():
    m = laad()
    n, fout = toets(m["herken"], m["knie_kanten"])
    print(f"[cj-namen] klaar: {n} namen, {fout} FOUT")
    sys.exit(1 if fout else 0)


if __name__ == "__main__":
    main()
