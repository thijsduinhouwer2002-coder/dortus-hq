"""Maten van het kogelgewricht zonder Blender: kogel, nek per hoekstand, klikopening, bodem, trechter en de
Auto-diameter. Overgenomen uit Pro 1.2.16 (click_joints/maat.py en passing.py), uitkomst gelijk
(kern/tests/test_pro_gelijk.py). Maten in eenheden van het model; u = eenheden per mm.
"""
import math

import numpy as np

SCHUIF_MM = 0.0137
BODEM_MM = 1.55  # minimale bodem van deel B naast de klikopening: net boven de grens van Good fit (1,5 mm)
OPENING = 0.98   # klikopening van de kom: 0,98 keer de kogeldiameter (was 0,85; zie click_joints/maat.py)
HOEKEN = (30, 25, 20)  # vaste hoekstanden per gewricht (regel Daan, 8 nov)
NEK_PEN = 0.40
MARGE_HOEK = 3.0
MARGE_STAND = 0.5  # graden: berekende grens = stand + 0,5
NAAD_MARGE_MM = 0.5

AUTO_FACTOR = 0.6     # standaard kogelmaat: 60% van de smalste breedte op de snede
AUTO_STAP_MM = 0.5
AUTO_MIN_MM = 2.0
AUTO_MAX_MM = 50.0

GRENS_ROOD_MM = 0.8    # dunner dan dit: te dun om te printen
GRENS_ORANJE_MM = 1.5  # dunner dan dit: krap


def maten(kogel_mm, speling_mm, u=1.0, soort="KOGEL", hoek=HOEKEN[0]):
    """Maten van kogel en kom voor een kogeldiameter (mm), speling (mm) en hoekstand (graden).
    Zelfde sleutels als Pro: r, s, nek_r, open_r, schuif, onder_z, midden_z, top_z, en bij een kogel ook lip_d,
    hoek, grens_graden en trechter_graden. soort "PEN" geeft een pen (draaipunt) in plaats van een kogel."""
    r = kogel_mm / 2 * u
    s = speling_mm * u
    maat = {"r": r, "s": s, "nek_r": NEK_PEN * r, "open_r": OPENING * r, "schuif": SCHUIF_MM * u,
            "onder_z": -0.4 * r, "midden_z": 1.4 * r, "top_z": 2.2 * r}
    if soort == "PEN":
        maat["midden_z"] = maat["top_z"] / 2
        return maat
    rk, open_r = r + s, maat["open_r"]
    d_lip = math.sqrt(max(rk * rk - open_r * open_r, 0.0))
    maat["midden_z"] = max(maat["midden_z"], d_lip + maat["schuif"] + BODEM_MM * u)
    maat["nek_r"] = rk * math.cos(math.radians(hoek + MARGE_STAND) + math.atan2(d_lip, open_r))
    grens = math.degrees(math.acos(min(maat["nek_r"] / rk, 1.0)) - math.atan2(d_lip, open_r))
    maat["lip_d"] = d_lip
    maat["klik_r"] = OPENING * r  # klikrand (vorm dik van Pro: trechter begint op de klikrand)
    maat["klik_d"] = math.sqrt(max(rk * rk - maat["klik_r"] ** 2, 0.0))
    maat["dik"] = True
    maat["hoek"] = hoek
    maat["grens_graden"] = grens
    maat["trechter_graden"] = grens + MARGE_HOEK
    return maat


def zet_naad(maat, straal, u=1.0):
    """Bolnaad uit de grootste afstand van de as tot de huid (straal, of None zonder treffer), zoals maat.zet_naad."""
    if straal is None:
        return maat
    maat["naad_r"] = max(straal + (NAAD_MARGE_MM * u) + maat["s"], maat["r"] + maat["s"] + 1.0 * u)
    maat["onder_z"] = min(maat["onder_z"], maat["midden_z"] - maat["naad_r"] - 0.4 * maat["r"])
    return maat


def auto_diameter(breedte_mm):
    """0,6 keer de smalste breedte, afgerond op 0,5 mm, tussen 2 en 50 mm."""
    d = round(AUTO_FACTOR * breedte_mm / AUTO_STAP_MM) * AUTO_STAP_MM
    return min(max(d, AUTO_MIN_MM), AUTO_MAX_MM)


def bodem(maat):
    """Dikte van de rand van deel B tussen snijvlak en kom (met bolnaad: de schil tussen kom en naad)."""
    rk = maat["r"] + maat["s"]
    if "naad_r" in maat:
        return maat["naad_r"] - maat["s"] / 2 - rk
    return maat["midden_z"] - math.sqrt(max(rk * rk - maat["open_r"] ** 2, 0.0)) - maat["schuif"]


def trechter_eind(open_r, lip, tan_a, grens):
    """Afstand t langs de trechter (vanaf de klikrand) waar de trechter de bolnaad raakt:
    (open_r + t tan a)^2 + (lip + t)^2 = grens^2, de positieve wortel."""
    qa = tan_a * tan_a + 1.0
    qb = 2.0 * (open_r * tan_a + lip)
    qc = open_r * open_r + lip * lip - grens * grens
    D = qb * qb - 4.0 * qa * qc
    if D < 0:
        return 0.0
    return max(0.0, (-qb + math.sqrt(D)) / (2.0 * qa))


def richtingen(n):
    """n richtingen gelijk verdeeld over een bol (Fibonacci), als array n x 3."""
    gouden = math.pi * (3 - math.sqrt(5))
    i = np.arange(n)
    z = 1 - 2 * (i + 0.5) / n
    r = np.sqrt(1 - z * z)
    return np.stack((r * np.cos(i * gouden), r * np.sin(i * gouden), z), axis=1)


def kleur(wand_mm):
    """"groen", "oranje" of "rood" voor de dunste wand in mm (grenzen van de passing)."""
    if wand_mm < GRENS_ROOD_MM:
        return "rood"
    return "oranje" if wand_mm < GRENS_ORANJE_MM else "groen"
