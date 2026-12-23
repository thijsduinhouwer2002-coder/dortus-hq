"""Schrijft figuren.json. De lijst en de volgorde van de reserves staan vast voor de eerste meting."""
import json
import os

MAP, WIN = "dortus-uitgaven/click-bind-modellen/", "dortus-uitgaven/winkelset-2212/modellen/"
MON = "dortus-hq/commercie/filmpjes/monsters/blends/"
KAY = "CC0 (KayKit, licentiebestand in de GitHub-repo van de maker)"
THE = "CC BY 3.0, thecubber, OpenGameArt.org"


def botten(b, o, d, k, v, t=None, **meer):
    return dict(bovenarm=b, onderarm=o, dij=d, knie=k, voet=v, teen=t, **meer)


VROID = botten("J_Bip_L_UpperArm", "J_Bip_L_LowerArm", "J_Bip_R_UpperLeg", "J_Bip_R_LowerLeg", "J_Bip_R_Foot", "J_Bip_R_ToeBase")
KAYK = botten("upperarm.l", "lowerarm.l", "upperleg.r", "lowerleg.r", "foot.r", "toes.r")
MIX = botten(*("mixamorig:" + x for x in ("LeftArm", "LeftForeArm", "RightUpLeg", "RightLeg", "RightFoot", "RightToeBase")))
CUB = botten("upper_arm.L", "forearm.L", "thigh.R", "shin.R", "tarsal.R", "toe.R")
PIA = ("arm.L", "forearm.L", "thigh.R", "shin.R", "foot.R")
QUA = botten("UpperArm.L", "LowerArm.L", "UpperLeg.R", "LowerLeg.R", "Foot.R", None, voor=[0, -1, 0], ouders={"Foot.R": "LowerLeg.R"})

rijen = [
    # groep bekend: hier is Click Bind op bijgesteld of eerder op gemeten
    ("vroid-d", "bekend", MAP + "D.glb", "CC0 (VRoid AvatarSample_D)", VROID),
    ("vroid-f", "bekend", MAP + "F.glb", "CC0 (VRoid AvatarSample_F)", VROID),
    ("kaykit-barbarian", "bekend", MAP + "Barbarian.glb", KAY, KAYK),
    ("kaykit-knight", "bekend", MAP + "Knight.glb", KAY, KAYK),
    ("kaykit-skeleton-mage", "bekend", MAP + "Skeleton_Mage.glb", KAY, KAYK),
    ("cesiumman", "bekend", MAP + "CesiumMan.glb", "CC BY 4.0, Khronos/Cesium", botten(
        "Skeleton_arm_joint_L__4_", "Skeleton_arm_joint_L__3_", "leg_joint_R_1", "leg_joint_R_2", "leg_joint_R_3", "leg_joint_R_5")),
    ("riggedfigure", "bekend", MAP + "RiggedFigure.glb", "CC BY 4.0, Khronos", botten(
        "arm_joint_L_1", "arm_joint_L_2", "leg_joint_R_1", "leg_joint_R_2", "leg_joint_R_3", "leg_joint_R_5")),
    ("michelle", "bekend", MAP + "mix/Michelle.glb", "three.js-voorbeeld, Mixamo-skelet; herkomst GOK, alleen lokaal meten", MIX),
    ("soldier", "bekend", MAP + "mix/Soldier.glb", "Mixamo (three.js-voorbeeld); alleen lokaal meten", MIX),
    ("xbot", "bekend", MAP + "mix/Xbot.glb", "Mixamo (three.js-voorbeeld); alleen lokaal meten", MIX),
    # groep nieuw: nooit met Click Bind gebruikt voor zover in de repo te vinden
    ("barbaar", "nieuw", WIN + "barbaar/bron/LOW_barbarian_rig_051.blend", THE, dict(CUB, objecten=[
        "LOW_body", "LOW_cloth", "LOW_cloth_underpants", "LOW_eyes", "LOW_hair", "LOW_leather_belt", "LOW_leather_boots",
        "LOW_leather_forearm", "LOW_leather_sbelts", "LOW_metal_belt", "LOW_metal_belt_01", "LOW_metal_chains",
        "LOW_metal_shoulder", "LOW_metal_sphere", "LOW_metal_torso_big", "LOW_metal_torso_smal"])),
    ("beul", "nieuw", WIN + "beul/bron/exec_rigged.blend", THE, dict(CUB, objecten=["Exec_mesh"])),
    ("dwerg", "nieuw", WIN + "dwerg/dwerg.blend", THE, dict(CUB, objecten=["armor", "body", "cloth", "leather"])),
    ("bosmonster", "nieuw", WIN + "bosmonster/bron/forest-monster-final.blend", "CC0, CDmir, OpenGameArt.org", botten(
        "Arm_L", "Forearm_L", "Thigh_R", "Leg_R", "Foot_R", "Footfinger21_R", ouders={"Foot_R": "Leg_R"}, objecten=["Monster", "Tree"])),
    ("imp", "nieuw", WIN + "imp/imp.blend", "CC BY 3.0, piacenti, OpenGameArt.org", botten(*PIA, objecten=["Male_degrade.002"])),
    ("trol", "nieuw", WIN + "trol/trol.blend", "CC BY 3.0, piacenti, OpenGameArt.org", botten(
        *PIA, "foot_tip.R", objecten=["med", "eye med", "cloth", "cloth.001"])),
    ("scifi-soldaat", "nieuw", WIN + "scifi-soldaat/bron/Sci-fi Soldiers 2/Mesh.blend", "CC0, Irondust, OpenGameArt.org", botten(
        "upper_arm.L", "forearm.L", "thigh.R", "shin.R", "foot.R", "toe.R", objecten=["Body", "HandSimple", "Head1"])),
    ("quaternius-knight", "nieuw", MON + "Knight.blend", "CC0, Quaternius (Single Knight Pack)", dict(QUA, objecten=["Knight"])),
    ("quaternius-mike", "nieuw", MON + "Mike.blend", "CC0, Quaternius (Animated Mech Pack)", dict(QUA, objecten=["Mike"])),
    ("seed-san", "nieuw", WIN + "seed-san/Seed-san.vrm", "VRM Public License 1.0, VirtualCast (naam noemen)", botten(
        "upper_arm.L", "forearm.L", "thigh.R", "shin.R", "foot.R", "toe.R")),
]
reserve = [
    ("vroid-e", "bekend", MAP + "E.glb", "CC0 (VRoid AvatarSample_E)", VROID),
    ("kaykit-mage", "bekend", MAP + "Mage.glb", KAY, KAYK),
    ("vroid-g", "bekend", "dortus-uitgaven/recept-video/avatars/avatar_g.glb", "CC0 (VRoid AvatarSample_G)", VROID),
    ("tps-soldaat", "nieuw", WIN + "tps-soldaat/player.glb", "CC BY 3.0, Linietsky en Calabro, Godot TPS demo", botten(
        "upper_arm.L", "forearm.L", "thigh.R", "shin.R", "foot.R", "toe.R")),
]
uit = [dict(id=i, groep=g, reserve=r, pad=p, licentie=lic, **b)
       for r, l in ((False, rijen), (True, reserve)) for i, g, p, lic, b in l]
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "figuren.json"), "w", encoding="utf-8", newline="\n") as f:
    json.dump(uit, f, indent=1, ensure_ascii=False)
print(len(rijen), "figuren en", len(reserve), "reserves")
