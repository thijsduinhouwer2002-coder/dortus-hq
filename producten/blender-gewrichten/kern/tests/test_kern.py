"""Kern zonder Blender (alleen numpy): naamregels, eindstop, spiegelen, assenkruis, kogel- en scharniermaten op een
rechte cilinder waarvan de uitkomst met de hand na te rekenen is. Draait overal: python3 -m pytest kern/tests"""
import importlib.util
import math
import os

import numpy as np
import pytest

from kern import botten, kogel, scharnier

HIER = os.path.dirname(os.path.abspath(__file__))


def test_namen_zoals_pro():
    """Dezelfde lijst botnamen als e2e/toets_namen.py (Rigify, Mixamo, MMD, VRoid, Daz, ARP, MPFB, OpenPose)."""
    spec = importlib.util.spec_from_file_location("toets_namen", os.path.join(HIER, "..", "..", "e2e", "toets_namen.py"))
    t = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(t)
    n, fout = t.toets(botten.herken, botten.knie_kanten)
    assert n > 100 and fout == 0


def test_vroid_skelet():
    namen = ["J_Bip_C_Hips", "J_Bip_L_UpperLeg", "J_Bip_L_LowerLeg", "J_Bip_L_Foot", "J_Bip_C_Neck",
             "J_Bip_R_UpperArm", "J_Bip_R_LowerArm"]
    assert botten.gewrichten(namen) == [("J_Bip_L_UpperLeg", "HIP", "Left hip"),
                                         ("J_Bip_L_LowerLeg", "KNEE", "Left knee"),
                                         ("J_Bip_C_Neck", "NECK", "Neck"),
                                         ("J_Bip_R_UpperArm", "SHOULDER", "Right shoulder"),
                                         ("J_Bip_R_LowerArm", "ELBOW", "Right elbow")]
    assert ("J_Bip_L_Foot", "ANKLE", "Left ankle") in botten.gewrichten(namen, meer=True)


def test_eindstop_en_spiegel():
    assert botten.eindstop((0.0, 120.0)) == (120, 1)
    assert botten.eindstop((-160.0, 10.0)) == (150, -1)
    assert botten.eindstop((-2.0, 3.0)) is None
    assert botten.spiegel_stops({"Left knee": (120, 1), "Right knee": None, "Neck": None}) == {
        "Left knee": ((120, 1), "from rig"), "Right knee": ((120, 1), "mirrored"), "Neck": (None, "preset")}


def test_cursor_matrix_recht_en_scheef():
    m = np.eye(4)
    m[:3, 3] = (1, 2, 3)
    c = botten.cursor_matrix(m, [(1, 12, 3)], 1)  # kind langs +Y: recht
    assert np.allclose(c[:3, 0], (-1, 0, 0)) and np.allclose(c[:3, 1], (0, 0, 1)) and np.allclose(c[:3, 2], (0, 1, 0))
    assert np.allclose(c[:3, 3], (1, 2, 3))
    c = botten.cursor_matrix(m, [(11, 2, 3)], -1)  # kind langs +X: 90 graden scheef, lidas wordt +X
    assert np.allclose(c[:3, 2], (1, 0, 0))
    assert abs(np.linalg.det(c[:3, :3]) - 1) < 1e-9
    assert botten.is_scheef(m, [(11, 2, 3)]) and not botten.is_scheef(m, [(1, 12, 3)])


def test_cursor_matrix_kogel_omgekeerd():
    # 8 dec: VRChat-FBX, dijbot recht omhoog (+Z) terwijl de knie eronder ligt. Kogel: lidas naar de knie,
    # scharnieras gelijk; scharnier (omgekeerd=False) blijft zoals hij was.
    m = np.eye(4)
    m[:3, :3] = [[1, 0, 0], [0, 0, -1], [0, 1, 0]]  # bot-Y wijst naar wereld +Z
    m[:3, 3] = (0, 0, 100)
    knie = [(3, 0, 60)]  # iets naar buiten, zoals een dij in A-houding
    c = botten.cursor_matrix(m, knie, 1, True, True)
    assert np.allclose(botten.cursor_matrix(m, knie, 1, True)[:3, 2], (0, 0, -1))  # zonder precies: alleen omgedraaid
    d = np.array(knie[0], dtype=float) - m[:3, 3]
    assert np.allclose(c[:3, 2], d / np.linalg.norm(d))
    assert abs(np.linalg.det(c[:3, :3]) - 1) < 1e-9
    assert abs(np.dot(c[:3, 0], (-1, 0, 0))) > 0.99  # scharnieras blijft (bijna) de X van het bot
    s = botten.cursor_matrix(m, knie, 1)
    assert np.allclose(s[:3, 2], (0, 0, 1))  # scharnier: ongewijzigd
    r = np.eye(4)
    assert np.allclose(botten.cursor_matrix(r, [(0, 10, 0)], 1, True), botten.cursor_matrix(r, [(0, 10, 0)], 1))


def test_kogel_maten():
    k = kogel.maten(8.0, 0.2, 1.0, "KOGEL", 30)
    assert k["r"] == 4.0 and k["open_r"] == pytest.approx(3.92)  # 0,98 x r sinds 14 dec (was 0,85: 3,4)
    assert k["grens_graden"] == pytest.approx(30.5, abs=1e-9)  # stand plus MARGE_STAND
    assert kogel.auto_diameter(14.0) == 8.5 and kogel.auto_diameter(1.0) == 2.0 and kogel.auto_diameter(200) == 50.0
    assert kogel.bodem(k) >= kogel.BODEM_MM - 1e-9
    assert kogel.kleur(0.5) == "rood" and kogel.kleur(1.0) == "oranje" and kogel.kleur(2.0) == "groen"


class Cilinder:
    """Gesloten cilinder om de Z-as (straal r, z van -h tot h) als `huid`, met exacte stralen."""

    def __init__(self, r, h):
        self.r, self.h = r, h

    def buiten(self, q):
        return math.hypot(q[0], q[1]) > self.r or abs(q[2]) > self.h

    def ray_cast(self, o, d):
        o, d = np.asarray(o, float), np.asarray(d, float)
        if self.buiten(o):
            return None
        uit = []
        a = d[0] ** 2 + d[1] ** 2
        if a > 1e-12:
            b = 2 * (o[0] * d[0] + o[1] * d[1])
            c = o[0] ** 2 + o[1] ** 2 - self.r ** 2
            uit.append((-b + math.sqrt(b * b - 4 * a * c)) / (2 * a))
        if abs(d[2]) > 1e-12:
            uit.append(((self.h if d[2] > 0 else -self.h) - o[2]) / d[2])
        return min(t for t in uit if t > 0)


@pytest.mark.parametrize("stand", scharnier.STANDEN)
def test_scharnier_op_cilinder(stand):
    huid = Cilinder(6.0, 40.0)
    frame = scharnier.frame_scharnier((0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1))
    m, reden = scharnier.maten(huid, frame, 0.2, stand, 1.0)
    assert reden == "" and m is not None
    assert m["wx"] == pytest.approx(6.0) and m["wy"] == pytest.approx(6.0)
    assert m["e"] == pytest.approx(1.8) and m["r"] == pytest.approx(2.1)
    assert scharnier.stop_graden(m["alfa"], m["theta_s"]) == pytest.approx(stand, abs=1e-6)
    m["lip"] = m["r_lip"]
    assert scharnier.reik(m) <= scharnier.snede_reik(m) <= 1.2 * scharnier.reik(m) + m["s"] + 1e-9
    for z in "AB":
        assert scharnier.reik(m) - 1e-9 <= scharnier.snede_reik_kant(m, z) <= scharnier.snede_reik(m) + 1e-9
    assert scharnier.kant(frame, m, (0, 0, -20)) == "A" and scharnier.kant(frame, m, (0, 0, 20)) == "B"


def test_scharnier_te_dun_en_buiten():
    frame = scharnier.frame_scharnier((0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1))
    assert scharnier.maten(Cilinder(1.0, 40.0), frame, 0.2, 115, 1.0) == (None, scharnier.TE_DUN)
    weg = scharnier.frame_scharnier((50, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1))
    assert scharnier.maten(Cilinder(6.0, 40.0), weg, 0.2, 115, 1.0) == (None, scharnier.BUITEN)


def test_schuif_uit_romp():
    # Romp van straal 20 tot t = 10, daarna een lid van straal 5: het vlak moet voorbij de romp.
    t = botten.schuif_uit_romp(lambda t: 20.0 if t < 10 else 5.0, 40.0, 0.5)
    assert 10.0 <= t <= 20.0
    assert botten.schuif_uit_romp(lambda t: 5.0, 40.0, 0.5) == 0.0
