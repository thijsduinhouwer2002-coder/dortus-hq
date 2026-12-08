"""Naamregels van "Figure from rig" zonder Blender (#526 en #542, 29 nov; hele MPFB-skeletten #625, 30 nov).

Toetst herken() uit kern/botten.py (sinds #1018 de bron van de naamregels in rig.py, zonder Blender) op alle botnamen
uit VERWACHT. toetsen_rig.py toetst dezelfde lijst in Blender.
Gebruik: python3 -I e2e/toets_namen.py   (exit 1 bij een fout)
"""
import os
import sys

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
    # 30 nov #625: MPFB Default, alleen het 01-bot is het gewricht; 02 is het draaistuk, shoulder01 het schouderblad
    "upperarm01.L": "SHOULDER", "lowerarm01.R": "ELBOW", "upperleg01.L": "HIP", "lowerleg01.R": "KNEE",
    "neck01": "NECK", "upperarm02.L": None, "lowerarm02.R": None, "upperleg02.L": None, "lowerleg02.R": None,
    "shoulder01.L": None, "spine01": None, "foot.L": "ANKLE",
    # zonder OpenPose-skelet blijven LShoulder en LHip onbekend (geen kern)
    "LShoulder": None, "LHip": None,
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
# 30 nov #625: hele skeletten van MPFB 2.0.18 (MakeHuman voor Blender; alleen de botnamen, uit de zip van Extensions,
# data/rigs/standard/, GPL-3). Default (no toes) is de standaard van "Add rig". Gewricht op de kop van het 01-bot,
# het 02-bot is een draaistuk midden in het lid en telt niet. OpenPose noemt elk bot naar zijn eindpunt: LElbow loopt
# van de schouder naar de elleboog, dus LElbow is de schouder.
# Default (no toes), 137 botten
MPFB_DEFAULT_NO_TOES = ('breast.L', 'breast.R', 'clavicle.L', 'clavicle.R', 'eye.L', 'eye.R', 'finger1-1.L',
    'finger1-1.R', 'finger1-2.L', 'finger1-2.R', 'finger1-3.L', 'finger1-3.R', 'finger2-1.L', 'finger2-1.R',
    'finger2-2.L', 'finger2-2.R', 'finger2-3.L', 'finger2-3.R', 'finger3-1.L', 'finger3-1.R', 'finger3-2.L',
    'finger3-2.R', 'finger3-3.L', 'finger3-3.R', 'finger4-1.L', 'finger4-1.R', 'finger4-2.L', 'finger4-2.R',
    'finger4-3.L', 'finger4-3.R', 'finger5-1.L', 'finger5-1.R', 'finger5-2.L', 'finger5-2.R', 'finger5-3.L',
    'finger5-3.R', 'foot.L', 'foot.R', 'head', 'jaw', 'levator02.L', 'levator02.R', 'levator03.L', 'levator03.R',
    'levator04.L', 'levator04.R', 'levator05.L', 'levator05.R', 'levator06.L', 'levator06.R', 'lowerarm01.L',
    'lowerarm01.R', 'lowerarm02.L', 'lowerarm02.R', 'lowerleg01.L', 'lowerleg01.R', 'lowerleg02.L', 'lowerleg02.R',
    'metacarpal1.L', 'metacarpal1.R', 'metacarpal2.L', 'metacarpal2.R', 'metacarpal3.L', 'metacarpal3.R',
    'metacarpal4.L', 'metacarpal4.R', 'neck01', 'neck02', 'neck03', 'oculi01.L', 'oculi01.R', 'oculi02.L',
    'oculi02.R', 'orbicularis03.L', 'orbicularis03.R', 'orbicularis04.L', 'orbicularis04.R', 'oris01', 'oris02',
    'oris03.L', 'oris03.R', 'oris04.L', 'oris04.R', 'oris05', 'oris06', 'oris06.L', 'oris06.R', 'oris07.L',
    'oris07.R', 'pelvis.L', 'pelvis.R', 'risorius02.L', 'risorius02.R', 'risorius03.L', 'risorius03.R', 'root',
    'shoulder01.L', 'shoulder01.R', 'special01', 'special03', 'special04', 'special05.L', 'special05.R',
    'special06.L', 'special06.R', 'spine01', 'spine02', 'spine03', 'spine04', 'spine05', 'temporalis01.L',
    'temporalis01.R', 'temporalis02.L', 'temporalis02.R', 'toe1-1.L', 'toe1-1.R', 'tongue00', 'tongue01', 'tongue02',
    'tongue03', 'tongue04', 'tongue05.L', 'tongue05.R', 'tongue06.L', 'tongue06.R', 'tongue07.L', 'tongue07.R',
    'upperarm01.L', 'upperarm01.R', 'upperarm02.L', 'upperarm02.R', 'upperleg01.L', 'upperleg01.R', 'upperleg02.L',
    'upperleg02.R', 'wrist.L', 'wrist.R')
# OpenPose (BODY_25), 24 botten
MPFB_OPENPOSE = ('LAnkle', 'LBigToe', 'LEar', 'LElbow', 'LEye', 'LHeel', 'LHip', 'LKnee', 'LShoulder', 'LSmallToe',
    'LWrist', 'MidHip', 'Neck', 'RAnkle', 'RBigToe', 'REar', 'RElbow', 'REye', 'RHeel', 'RHip', 'RKnee', 'RShoulder',
    'RSmallToe', 'RWrist')
# 8 dec (voorraad Bram): VRChat-avatars. CATS na "Fix Model" (namen uit tools/armature_bones.py van CATS; "Left shoulder"
# is daar het sleutelbeen, "Left arm" de bovenarm, "Left leg 2" een tweede dijbot) en Unity-humanoid (HumanBodyBones,
# ook in kleine beginletter zoals VRM ze schrijft).
CATS = (('Hips', 'Spine', 'Chest', 'Upper Chest', 'Neck', 'Head', 'Eye_L', 'Eye_R')
        + tuple(f"{k} {w}" for k in ("Left", "Right")
                for w in ("shoulder", "arm", "elbow", "wrist", "leg", "leg 2", "knee", "ankle", "toe"))
        + tuple(f"{v}{i}_{k}" for k in "LR" for i in (1, 2, 3)
                for v in ("IndexFinger", "MiddleFinger", "RingFinger", "LittleFinger")) + ('Thumb0_L', 'Thumb0_R'))
UNITY = (('Hips', 'Spine', 'Chest', 'UpperChest', 'Neck', 'Head', 'Jaw')
         + tuple(k + w for k in ("Left", "Right")
                 for w in ("UpperLeg", "LowerLeg", "Foot", "Toes", "Shoulder", "UpperArm", "LowerArm", "Hand", "Eye",
                           "ThumbProximal", "IndexIntermediate", "LittleDistal")))
VRM = tuple(n[0].lower() + n[1:] for n in UNITY)


def _negen(hip, knee, shoulder, elbow, neck):
    uit = {}
    for k in ("Left", "Right"):
        for maak, w in ((hip, "hip"), (knee, "knee"), (shoulder, "shoulder"), (elbow, "elbow")):
            uit[maak(k)] = f"{k} {w}"
    uit[neck] = "Neck"
    return uit


HELE_SKELETTEN = [
    ("CATS (VRChat)", CATS, _negen(lambda k: f"{k} leg", lambda k: f"{k} knee", lambda k: f"{k} arm",
                                   lambda k: f"{k} elbow", "Neck")),
    ("Unity humanoid", UNITY, _negen(lambda k: k + "UpperLeg", lambda k: k + "LowerLeg", lambda k: k + "UpperArm",
                                     lambda k: k + "LowerArm", "Neck")),
    ("VRM humanoid", VRM, _negen(lambda k: k.lower() + "UpperLeg", lambda k: k.lower() + "LowerLeg",
                                 lambda k: k.lower() + "UpperArm", lambda k: k.lower() + "LowerArm", "neck")),

    ("MPFB Default (no toes)", MPFB_DEFAULT_NO_TOES,
     {"upperarm01.L": "Left shoulder", "upperarm01.R": "Right shoulder", "lowerarm01.L": "Left elbow",
      "lowerarm01.R": "Right elbow", "upperleg01.L": "Left hip", "upperleg01.R": "Right hip",
      "lowerleg01.L": "Left knee", "lowerleg01.R": "Right knee", "neck01": "Neck"}),
    ("MPFB OpenPose", MPFB_OPENPOSE,
     {"LElbow": "Left shoulder", "RElbow": "Right shoulder", "LWrist": "Left elbow", "RWrist": "Right elbow",
      "LKnee": "Left hip", "RKnee": "Right hip", "LAnkle": "Left knee", "RAnkle": "Right knee", "Neck": "Neck"}),
]
STANDAARD_SOORTEN = ("SHOULDER", "ELBOW", "HIP", "KNEE", "NECK")
# Naast de soort ook de leesbare naam voor de vier namen uit het issue
NAAM = {"mixamorig3:LeftLeg": "Left knee", "mixamorig12:RightUpLeg": "Right hip",
        "mixamorig_LeftLeg": "Left knee", "Armature_mixamorig:LeftLeg": "Left knee"}


def laad():
    """Sinds #1018 staan de naamregels in kern/botten.py (rig.py haalt ze daar vandaan). Eerst nagaan dat rig.py ze
    echt uit de kern haalt, dan de kern zelf laden (alleen numpy, geen Blender)."""
    src = open(RIG, encoding="utf-8").read()
    if "from ..kern.botten import" not in src:
        print("[cj-namen] FOUT rig.py haalt de naamregels niet uit kern/botten.py")
        sys.exit(1)
    sys.path.insert(0, os.path.join(HIER, ".."))
    from kern import botten
    return vars(botten)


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
    # Hele skeletten (#625): precies de 9 standaardgewrichten op de goede botten, één per naam, verder niets
    for titel, botten, verwacht in HELE_SKELETTEN:
        knie = knie_kanten(botten)
        gevonden = {}
        for b in botten:
            h = herken(b, knie)
            if h and h[0] in STANDAARD_SOORTEN:
                gevonden.setdefault(b, h[1])
        goed = gevonden == verwacht
        uit(f"[cj-namen] {'OK  ' if goed else 'FOUT'} {titel}: {len(set(gevonden.values()))} van 9 -> {gevonden}")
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
