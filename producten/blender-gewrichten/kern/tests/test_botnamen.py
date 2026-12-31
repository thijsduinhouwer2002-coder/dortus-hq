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
