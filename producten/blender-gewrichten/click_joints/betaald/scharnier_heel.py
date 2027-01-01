"""Buigt een scharnier na een kogelsnede vlak ernaast nog net zo ver, en houdt het zijn eindstop?

1 jan 2027. Op korte dijen en bovenarmen mag Figure from rig een kogel dichter bij de knie of elleboog zetten dan de
afstandsregel toelaat (afstand.dicht_op). De regel rekent met een bol; hier de echte vorm: het onderbeen draait om zijn
as tegen het deel van voor de snede en tegen de twee delen erna. De hoek waarop het raakt moet gelijk blijven. Raakt het
eerder, dan zit de kogel in de weg; raakt het later of nergens, dan heeft de kogel de eindstop weggesneden."""
import math

import numpy as np
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree

STAP = 5.0  # graden, daarna op FIJN nauwkeurig
FIJN = 0.5
VERSCHIL = 2.0  # graden: zoveel mag de hoek verschuiven (rekenruis van de snede)
VOORBIJ = 15.0  # graden: zo ver voorbij het eigen bereik zoeken we de eindstop
MEER = 3  # vlakparen die er in rechte stand nog niet waren; een los paar is rekenruis


def _bij(ob, midden, bol):
    """(punten in de wereld, driehoeken) van het deel, alleen wat bij de bol in de buurt komt."""
    from ..uit_elkaar import echte_matrix
    me = ob.data
    me.calc_loop_triangles()
    co = np.empty(len(me.vertices) * 3)
    me.vertices.foreach_get("co", co)
    m = np.array(echte_matrix(ob))
    co = co.reshape(-1, 3) @ m[:3, :3].T + m[:3, 3]
    tri = np.empty(len(me.loop_triangles) * 3, dtype=np.int64)
    me.loop_triangles.foreach_get("vertices", tri)
    tri = tri.reshape(-1, 3)
    m = np.array(midden)
    hoek = co[tri]  # op het kader: een groot vlak door de bol telt ook als zijn hoekpunten erbuiten liggen
    tri = tri[((hoek.min(axis=1) <= m + bol) & (hoek.max(axis=1) >= m - bol)).all(axis=1)]
    gebruikt, om = np.unique(tri, return_inverse=True)
    return co[gebruikt], om.reshape(-1, 3)


def grens(vast, los, punt, as_, top):
    """Hoek waarop het losse deel een van de vaste delen raakt, of None als dat tot VOORBIJ de top niet gebeurt.
    vast: lijst van (punten, driehoeken); los: (punten, driehoeken)."""
    bomen = [BVHTree.FromPolygons(p.tolist(), t.tolist()) for p, t in vast if len(t)]
    punten, drie = los
    if not bomen or not len(drie):
        return None
    drie = drie.tolist()

    def raak(graden):
        m = np.array(Matrix.Translation(punt) @ Matrix.Rotation(math.radians(graden), 4, as_) @ Matrix.Translation(-punt))
        boom = BVHTree.FromPolygons((punten @ m[:3, :3].T + m[:3, 3]).tolist(), drie)
        return sum(len(b.overlap(boom)) for b in bomen)
    nul, laag, hoog = raak(0.0), 0.0, None
    while hoog is None and laag < top + VOORBIJ:
        if raak(laag + STAP) > nul + MEER:
            hoog = laag + STAP
        else:
            laag += STAP
    if hoog is None:
        return None
    while hoog - laag > FIJN:
        mid = (hoog + laag) / 2
        if raak(mid) > nul + MEER:
            hoog = mid
        else:
            laag = mid
    return laag


def zelfde(voor, na):
    return (voor is None) == (na is None) and (voor is None or abs(voor - na) <= VERSCHIL)


WAND_MM = 1.5  # GOK: minstens zoveel tussen de knokkel om de echte draai-as en de kom van de kogel


def heel(context, fig, doel, nieuw, u):
    """True als elk scharnier waar de nieuwe kogel (nieuw: deel A en B) dichter bij zit dan de afstandsregel nog hetzelfde
    doet, naar voren en naar achteren. Is zo'n scharnier niet te vinden, dan is er niets bewezen: False."""
    from . import afstand
    delen = [d for d in nieuw or [] if d.type == "MESH" and d.get("cj_deel") in ("A", "B")]
    kogel = next((d for d in delen if "cj_centrum" in d), None)
    if kogel is None:
        return False
    midden, _reik = afstand.kogel_van(kogel, u)
    kom = float(kogel["cj_kogel_r"]) + float(kogel.get("cj_speling_mm", 0.2)) * u
    onder = [b for b in context.scene.objects if b.type == "MESH" and b.visible_get() and b not in delen
             and b is not doel and b.get("cj_figuur") == fig and b.get("cj_deel") in ("A", "B")
             and b.get("cj_soort") == "SCHARNIER" and "cj_scharnier_punt" in b]
    for p, reik, knokkel in afstand.scharnieren(doel):
        if reik >= 0 and (p - midden).length >= reik + afstand.kogel_van(kogel, u, p)[1]:
            continue  # ver genoeg volgens de gewone regel
        b = next((b for b in onder if (Vector(b["cj_snijpunt"]) - p).length < 0.01 * u), None)
        if b is None:
            print("[cj-rig] ball next to a hinge that can not be measured, undone", flush=True)
            return False
        punt = Vector(b["cj_scharnier_punt"])
        if (punt - midden).length < knokkel + kom + WAND_MM * u:
            print(f"[cj-rig] ball next to {b.get('cj_lid') or b.name}: wall too thin, undone", flush=True)
            return False
        bol = 1.5 * math.sqrt(2) * float(b["cj_breedte"]) + float(b["cj_naad_r"])
        as_ = Vector(b["cj_as"]).cross(Vector(b["cj_buigkant"])).normalized()
        if b["cj_deel"] == "A":  # botten die omhoog wijzen (Meebit): het onderbeen heet dan A en draait andersom tegen B
            as_ = -as_
        los, heel_, nu = _bij(b, punt, bol), [_bij(doel, punt, bol)], [_bij(d, punt, bol) for d in delen]
        for richting, top in ((as_, float(b["cj_bereik_graden"])), (-as_, float(b.get("cj_achter_graden", 0.0)))):
            voor, na = grens(heel_, los, punt, richting, top), grens(nu, los, punt, richting, top)
            if not zelfde(voor, na):
                print(f"[cj-rig] ball next to {b.get('cj_lid') or b.name}: bends to {na} instead of {voor}, undone", flush=True)
                return False
    return True
