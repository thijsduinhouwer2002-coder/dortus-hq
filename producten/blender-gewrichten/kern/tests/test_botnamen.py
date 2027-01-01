"""Botnamen zoals Sketchfab ze in een .glb zet: achter elke naam een volgnummer (28 dec 2026, zeven echte figuren)."""
from kern import botten as B

NEGEN = {"Neck"} | {f"{k} {g}" for k in ("Left", "Right") for g in ("shoulder", "elbow", "hip", "knee")}


def _sketchfab(namen, extra=""):
    return ["_rootJoint"] + [f"{n}{extra}_{i:02d}" for i, n in enumerate(namen, 1)]


def _namen(botten):
    return {naam: bot for bot, _k, naam in B.gewrichten(botten)}


UNREAL = ["root", "pelvis", "spine_01", "spine_02", "neck_01", "head"] + [
    f"{b}_{k}" for k in "lr" for b in ("clavicle", "upperarm", "lowerarm", "hand", "thumb_01", "thigh", "calf", "foot")]
KNIE = ["hips", "spine", "neck", "head"] + [
    f"{k}_{b}" for k in "LR" for b in ("shoulder", "arm", "elbow", "wrist", "leg", "knee", "ankle", "toes")]
BLENDER = ["Pelvis", "Torso", "Neck1", "Head"] + [
    f"{b}.{k}" for k in "LR" for b in ("Shoulder", "Upper Arm", "Forearm", "Wrist", "Thigh", "LowerLeg", "Foot")]
MIXAMO = ["mixamorig:" + b for b in ("Hips", "Spine", "Neck", "Head")] + [
    f"mixamorig:{k}{b}" for k in ("Left", "Right") for b in ("Shoulder", "Arm", "ForeArm", "Hand", "UpLeg", "Leg", "Foot")]


def test_volgnummer_telt_niet():
    for botten in (UNREAL, BLENDER, MIXAMO, KNIE):
        zonder, met = _namen(botten), _namen(_sketchfab(botten))
        assert set(met) == NEGEN
        assert {n: B._zonder_nummer(b) for n, b in met.items()} == zonder  # dezelfde botten als zonder nummer


def test_tweede_nummer():
    met = _namen(_sketchfab(KNIE, "_2"))  # Overlord: L_leg_2_02, L_knee_2_03
    assert set(met) == NEGEN
    assert met["Left hip"].startswith("L_leg_") and met["Left knee"].startswith("L_knee_")


def test_nummer_dat_iets_zegt_blijft():
    # leg_1 is de dij en leg_2 het onderbeen: dan mag "leg" niet voor allebei gelezen worden.
    botten = ["hips", "spine", "chest", "head"] + [f"{k}_{b}" for k in "LR" for b in ("leg_1", "leg_2", "arm_1", "arm_2")]
    assert not _namen(_sketchfab(botten))


def test_gewoon_skelet_verandert_niet():
    for botten in (UNREAL, BLENDER, MIXAMO, KNIE):
        assert B.VOLGNUMMER not in B.knie_kanten(botten)
    assert B.herken("neck_01", B.knie_kanten(UNREAL)) == ("NECK", "Neck")
    assert B.herken("calf_l_051") is None  # één los bot zegt niets over het skelet


def test_maya_staart():
    # Bitmoji: elk bot eindigt op _bind_JNT, 0001 is het gewricht en 0003 een draaistuk.
    botten = ["C_spine0001_bind_JNT", "C_neck0001_bind_JNT", "C_head0001_bind_JNT"] + [
        f"{k}_{b}_bind_JNT" for k in "LR" for b in ("clavicle", "armUpper0003", "armUpper0001", "armLower0003", "armLower0001",
                                                    "hand0001", "legUpper0001", "legLower0001", "foot0001")]
    met = _namen(botten)
    assert set(met) == NEGEN
    assert met["Left shoulder"] == "L_armUpper0001_bind_JNT" and met["Right knee"] == "R_legLower0001_bind_JNT"


CESIUM = {"torso_1": None, "torso_2": "torso_1", "torso_3": "torso_2", "Skeleton_neck_joint_1": "torso_3",
          "Skeleton_arm_joint_L__4_": "torso_3", "Skeleton_arm_joint_L__3_": "Skeleton_arm_joint_L__4_",
          "Skeleton_arm_joint_L__2_": "Skeleton_arm_joint_L__3_", "Skeleton_arm_joint_R": "torso_3",
          "Skeleton_arm_joint_R__2_": "Skeleton_arm_joint_R", "Skeleton_arm_joint_R__3_": "Skeleton_arm_joint_R__2_"}
for _k in "LR":
    CESIUM.update({f"leg_joint_{_k}_1": "torso_1", f"leg_joint_{_k}_2": f"leg_joint_{_k}_1",
                   f"leg_joint_{_k}_3": f"leg_joint_{_k}_2", f"leg_joint_{_k}_5": f"leg_joint_{_k}_3"})


def test_keten():
    met = {naam: bot for bot, _s, naam in B.gewrichten(list(CESIUM), ouders=CESIUM)}
    assert met["Left shoulder"] == "Skeleton_arm_joint_L__4_" and met["Left elbow"] == "Skeleton_arm_joint_L__3_"
    assert met["Right shoulder"] == "Skeleton_arm_joint_R" and met["Right elbow"] == "Skeleton_arm_joint_R__2_"
    assert set(met) == NEGEN and met["Neck"] == "Skeleton_neck_joint_1"
    assert met["Left hip"] == "leg_joint_L_1" and met["Right knee"] == "leg_joint_R_2"


def test_keten_alleen_als_het_zeker_is():
    los = {b: o for b, o in CESIUM.items() if "arm_joint_R" not in b}  # één arm: niets zeggen over de armen
    assert not any("shoulder" in n for _b, _s, n in B.gewrichten(list(los), ouders=los))
    splitst = dict(CESIUM, Skeleton_arm_joint_L__9_="Skeleton_arm_joint_L__4_")
    assert not any("shoulder" in n for _b, _s, n in B.gewrichten(list(splitst), ouders=splitst))
    for botten in (UNREAL, BLENDER, MIXAMO, KNIE):  # met ouders erbij blijven gewone skeletten gelijk
        assert B.gewrichten(botten, ouders={b: None for b in botten}) == B.gewrichten(botten)


def test_maya_nummer_dat_iets_zegt_blijft():
    # L_leg0001 is de dij en L_leg0002 het onderbeen: dan is 0001 niet "het gewricht zelf" van de knie.
    botten = ["C_spine0001_jnt", "C_chest0001_jnt", "C_head0001_jnt"] + [
        f"{k}_{b}000{i}_jnt" for k in "LR" for b in ("leg", "arm") for i in (1, 2, 3)]
    assert not {n for n in _namen(botten) if n != "Neck"}


def test_keten_geen_tafelpoot():
    for woord in ("table", "wing", "ik", "cloth"):
        om = {b: b.replace("leg_joint", woord + "_leg").replace("Skeleton_arm", woord + "_arm") for b in CESIUM}
        tafel = {om[b]: om.get(o) for b, o in CESIUM.items()}
        assert not B.gewrichten(list(tafel), ouders=tafel), woord


def test_staart_zonder_streepje():
    meebit = ["HipsBone", "SpineBone", "ChestBone", "NeckBone", "HeadBone"] + [
        f"{k}{b}Bone" for k in ("Left", "Right") for b in ("Shoulder", "UpperArm", "LowerArm", "Hand", "UpperLeg", "LowerLeg", "Foot")]
    assert set(_namen(meebit)) == NEGEN
    assert B._STAART.sub("", "Backbone") == "Backbone" and B._STAART.sub("", "L_bone") == "L"


def test_biped_elk_nummer():
    """1.2.38: 3ds Max Biped heet Bip01, Bip001 of Bip02; alleen "Bip01 " werd herkend (derde proef: 0 gewrichten)."""
    leden = ["Pelvis", "Spine", "Spine1", "Spine2", "Neck", "Head"] + [
        f"{k} {b}" for k in "LR" for b in ("Clavicle", "UpperArm", "Forearm", "Hand", "Finger0", "Thigh", "Calf", "Foot", "Toe0")]
    for stam in ("Bip01", "Bip001", "Bip02", "Bip"):
        for t in (" ", "_", "-"):
            assert set(_namen([f"{stam}{t}{b.replace(' ', t)}" for b in leden])) == NEGEN, (stam, t)
    assert set(_namen([f"Bip001_{b.replace(' ', '_')}_{i:03d}" for i, b in enumerate(leden)])) == NEGEN  # Sketchfab
    assert set(_namen([f"ValveBiped.Bip01_{b.replace(' ', '_')}" for b in leden])) == NEGEN  # Source-modellen
    assert B.herken("bipod_l") is None


def test_hoofd_zonder_nek():
    """1.2.39: een skelet zonder nekbot (KayKit) gebruikt het hoofdbot als nek; met een nekbot verandert er niets."""
    zonder = {"hips": None, "chest": "hips", "head": "chest"}
    for k in "lr":
        zonder |= {f"upperarm.{k}": "chest", f"lowerarm.{k}": f"upperarm.{k}", f"upperleg.{k}": "hips", f"lowerleg.{k}": f"upperleg.{k}"}
    assert {n for _b, _p, n in B.gewrichten(list(zonder), ouders=zonder)} == NEGEN
    met = zonder | {"neck": "chest", "head": "neck"}
    assert [b for b, p, _n in B.gewrichten(list(met), ouders=met) if p == "NECK"] == ["neck"]
    vreemd = zonder | {"neckX": "chest"}  # er is wel een nek, maar we kennen de naam niet zeker: dan niets raden
    assert not [b for b, p, _n in B.gewrichten(list(vreemd), ouders=vreemd) if p == "NECK"]
    dier = {"body": None, "head": "body", "tail": "body"}
    assert not B.gewrichten(list(dier), ouders=dier)
