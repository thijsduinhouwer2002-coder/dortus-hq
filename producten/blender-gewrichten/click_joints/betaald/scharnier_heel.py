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
    """(punten in de wereld, driehoeken) van het deel, alleen wat met een hoekpunt binnen de bol ligt."""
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
    tri = tri[(np.linalg.norm(co - np.array(midden), axis=1) <= bol)[tri].any(axis=1)]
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


def heel(context, fig, doel, nieuw):
    """True als elk scharnier dat aan doel vastzat na de kogelsnede (nieuw: deel A en B) nog hetzelfde doet."""
    from . import afstand
    delen = [d for d in nieuw or [] if d.type == "MESH" and d.get("cj_deel") in ("A", "B")]
    punten = [p for p, _reik, _k in afstand.scharnieren(doel)]
    for b in context.scene.objects:
        if (b.type != "MESH" or not b.visible_get() or b in delen or b.get("cj_figuur") != fig or b.get("cj_deel") != "B"
                or b.get("cj_soort") != "SCHARNIER" or "cj_scharnier_punt" not in b):
            continue
        plek = Vector(b["cj_snijpunt"])
        if not any((plek - p).length < 1e-3 * max(1.0, plek.length) for p in punten):
            continue  # dit scharnier zit aan een ander deel
        punt = Vector(b["cj_scharnier_punt"])
        bol = 1.5 * math.sqrt(2) * float(b["cj_breedte"]) + float(b["cj_naad_r"])
        as_ = Vector(b["cj_as"]).cross(Vector(b["cj_buigkant"])).normalized()
        top, los = float(b["cj_bereik_graden"]), _bij(b, punt, bol)
        voor = grens([_bij(doel, punt, bol)], los, punt, as_, top)
        na = grens([_bij(d, punt, bol) for d in delen], los, punt, as_, top)
        if not zelfde(voor, na):
            print(f"[cj-rig] ball next to {b.get('cj_lid') or b.name}: bends to {na} instead of {voor}, undone", flush=True)
            return False
    return True
