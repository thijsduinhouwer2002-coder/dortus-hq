"""Pro: kogel na Shift + rechtsklik (issue 410 en 419). Uit betaald/cursor_lid.py van Pro 1.2.21; de gratis basis
(op_huid, diepte_midden, naar_midden) staat sinds gratis 0.1.8 in ../cursor_lid.py en blijft daar ongewijzigd."""

import math

from mathutils import Vector

from ..cursor_lid import (STAPPEN, _basis, _breedte, diepte_midden, lid_uit_vorm, naar_midden,  # noqa: F401
                         op_huid)


ROND = 1.5  # breedste / smalste doorsnede in het schermvlak onder dit getal: je kijkt langs het lid


def kogel_bijstellen(bvh, punt, kijk, u, centrum=None, preset=False):
    """Issue 410 (kopersreis Iris 28 nov): (punt, as, wat) voor een kogel met as-bron View direction na Shift + rechtsklik.

    Shift + rechtsklik zet de cursor op de huid. De kogelpresets (Shoulder, Hip, Neck) zeiden daar "Too thin" op een
    arm van 36 mm. Erger: met de cursor midden in de arm en een vooraanzicht liep de as van de kogel langs de
    kijkrichting, dus dwars door de arm, en sneed hij het hele figuur in een voor- en achterhelft (GEZIEN, delen
    238 x 65 x 238 en 238 x 49 x 238 mm, toch Good fit). Een kogel hoort dwars op het lid te staan.
    Daarom, alleen als het punt op de huid ligt:
    1. naar het midden tussen voorkant en achterkant langs de kijkrichting;
    2. ligt het lid in het schermvlak (breedste doorsnede minstens ROND keer de smalste), dan wordt de as de lidas
       uit het figuur, gericht van centrum (midden van het figuur) naar het punt, zodat deel B het lid is (arm, been,
       hoofd) en de kogel aan de kant van het lijf zit; anders (je kijkt langs het lid) blijft de kijkrichting;
    3. dwars op het lid naar het midden van de doorsnede.
    Een cursor binnen het figuur blijft zoals hij was, behalve bij een preset (preset=True, issue 419): zie
    _binnen_lid. wat: lege tekst als er niets veranderde."""
    if kijk is None:
        return punt, kijk, ""
    punt, kijk = Vector(punt), Vector(kijk).normalized()
    if not op_huid(bvh, punt, u):
        if preset:
            return _binnen_lid(bvh, punt, kijk, centrum)
        return punt, kijk, ""
    start = diepte_midden(bvh, punt, kijk, u)
    if start is None:
        return punt, kijk, ""
    e1, e2 = _basis(kijk)
    breedtes = []
    for i in range(STAPPEN):
        a = math.pi * i / STAPPEN
        d = (e1 * math.cos(a) + e2 * math.sin(a)).normalized()
        b = _breedte(bvh, start, d)
        if b is not None:
            breedtes.append((b[0], d))
    if not breedtes:
        return punt, kijk, ""
    smal, breed = min(breedtes, key=lambda b: b[0]), max(breedtes, key=lambda b: b[0])
    wat = []
    if breed[0] >= ROND * smal[0]:
        lid = kijk.cross(smal[1]).normalized()
        if centrum is not None and lid.dot(start - Vector(centrum)) < 0:
            lid = -lid
        nieuw = naar_midden(bvh, punt, lid, kijk, u)
        wat.append("joint axis along the limb")
        as_ = lid
    else:
        nieuw = start
        for d in (e1, e2):
            b = _breedte(bvh, nieuw, d)
            if b is not None:
                nieuw = nieuw + d * b[1]
        as_ = kijk
    if (nieuw - punt).length > 1e-9:
        punt = nieuw
        wat.append("centred in the limb")
    return punt, as_, " and ".join(wat)


BINNEN_TEKST = "Axis turned along the limb (you look at it from the side)"


def _binnen_lid(bvh, punt, kijk, centrum):
    """Issue 419: preset Shoulder, Hip of Neck met de cursor midden in het lid en een vooraanzicht. De kern zette de
    as langs de kijkrichting, dus dwars door de arm, en sneed het hele figuur in een voor- en achterhelft (GEZIEN,
    238 x 65 x 238 en 238 x 49 x 238 mm, toch Good fit). Ligt het lid in het schermvlak (breedste doorsnede door het
    punt minstens ROND keer de smalste), dan wordt de as de lidas, gericht van het midden van het figuur naar het punt
    (deel B is het lid). Het punt zelf blijft waar de maker het zette. Kijk je langs het lid, of mist een straal
    (cursor buiten het figuur), dan verandert er niets. Place joint zelf blijft de kern volgen ("Axis along the view
    direction"), en Figure from rig roept deze weg niet aan (die zet de cursor langs het bot)."""
    e1, e2 = _basis(kijk)
    breedtes = []
    for i in range(STAPPEN):
        a = math.pi * i / STAPPEN
        d = (e1 * math.cos(a) + e2 * math.sin(a)).normalized()
        b = _breedte(bvh, punt, d)
        if b is not None:
            breedtes.append((b[0], d))
    if len(breedtes) < STAPPEN // 2:
        return punt, kijk, ""
    smal, breed = min(breedtes, key=lambda b: b[0]), max(breedtes, key=lambda b: b[0])
    if breed[0] < ROND * smal[0]:
        return punt, kijk, ""
    lid = kijk.cross(smal[1]).normalized()
    if centrum is not None and lid.dot(punt - Vector(centrum)) < 0:
        lid = -lid
    return punt, lid, BINNEN_TEKST
