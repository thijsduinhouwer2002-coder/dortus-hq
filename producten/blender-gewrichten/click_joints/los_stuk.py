"""Nakijken na de snede (23 dec): liggen er losse stukken in de delen, en steekt de kogel in deel B?

Een gewricht maakt van elk doorgesneden stuk van het figuur er twee. Komen er meer, dan sneed de spleet of het
omhulsel (een_lid) een brok los dat nergens aan vastzit. Elk deel is dan nog steeds een gesloten mesh, dus is_gesloten
ziet het niet. Een kruimel gaat weg; een groter brok is een reden om niet te snijden (gewricht.py)."""
import math

import bmesh
import bpy
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree

LATER = [False]    # Pro-knop per lichaamsdeel: die kijkt zelf na, en noemt eerst een te kleine kogel
KRUIMEL_MM3 = 2.0  # kleiner dan ongeveer 1,3 x 1,3 x 1,3 mm: niet te printen, niet te missen
DUN_MM = 0.15      # volume / oppervlak: een plaatje dunner dan ongeveer 0,3 mm (zelfde grens als Pro)
MELD_LOS = ("The cut would leave a loose piece here, so nothing was cut. Try a spot a little further along the limb, "
            "or a smaller ball.")
MELD_PEN = ("The hole for the pin could not be cut free here, so nothing was cut. Try a spot a little further along the "
            "limb, or a smaller pin.")
MELD_VAST = ("The ball would end up inside the other part here, so nothing was cut. Try a spot a little further along "
             "the limb, or a smaller ball.")


def _labels(me):
    """Per hoekpunt het laagste hoekpunt van zijn stuk (randen volgen, met numpy: ook snel bij 400.000 vlakken)."""
    e = np.empty(len(me.edges) * 2, dtype=np.int32)
    me.edges.foreach_get("vertices", e)
    a, b = e[0::2], e[1::2]
    lab = np.arange(len(me.vertices))
    while True:
        la, lb = lab[a], lab[b]
        if (la == lb).all():
            return lab
        laag = np.minimum(la, lb)
        np.minimum.at(lab, la, laag)
        np.minimum.at(lab, lb, laag)
        while True:
            hoger = lab[lab]
            if (hoger == lab).all():
                break
            lab = hoger


def _stukken(me):
    """[(label, volume, oppervlak, midden)] per los stuk, in de maat van de mesh, en de labels."""
    lab = _labels(me)
    me.calc_loop_triangles()
    p = np.empty(len(me.vertices) * 3)
    me.vertices.foreach_get("co", p)
    p = p.reshape(-1, 3)
    t = np.empty(len(me.loop_triangles) * 3, dtype=np.int32)
    me.loop_triangles.foreach_get("vertices", t)
    t = t.reshape(-1, 3)
    wie, plek = np.unique(lab[t[:, 0]], return_inverse=True)
    aantal = np.bincount(plek)
    nul = np.stack([np.bincount(plek, weights=p[t[:, 0]][:, i]) for i in range(3)], 1) / aantal[:, None]
    q = p[t] - nul[plek][:, None, :]  # vanaf het stuk zelf: ver van de oorsprong gaat float32 mis
    kruis = np.cross(q[:, 1] - q[:, 0], q[:, 2] - q[:, 0])
    vol = np.abs(np.bincount(plek, weights=np.einsum("ij,ij->i", q[:, 0], kruis) / 6))
    opp = np.bincount(plek, weights=np.linalg.norm(kruis, axis=1) / 2)
    kader = [(p[lab == w].min(0), p[lab == w].max(0)) for w in wie] if len(wie) < 200 else [(m, m) for m in nul]
    return [(int(w), float(v), float(o), k) for w, v, o, k in zip(wie, vol, opp, kader)], lab


def _zelfde(x, y, tol):
    return abs(x[1] - y[1]) <= 1e-3 * max(x[1], y[1]) and all(np.abs(a - b).max() <= tol for a, b in zip(x[3], y[3]))


def ruim(werk, deel_a, deel_b, u):
    """Haalt kruimels van de snede weg. Geeft (aantal weg, volumes in mm3 van grotere losse stukken)."""
    bron, _ = _stukken(werk.data)
    tol = 1e-4 * max(werk.dimensions)
    nieuw, over, labels = [], list(bron), {}
    for deel in (deel_a, deel_b):
        st, lab = _stukken(deel.data)
        labels[deel.name] = lab
        for s in st:
            gelijk = next((b for b in over if _zelfde(s, b, tol)), None)
            if gelijk is not None:
                over.remove(gelijk)  # een eigen los onderdeel van het figuur dat de snede niet raakt
            else:
                nieuw.append((s, deel))
    # Een kruimel uit het model zelf die in de snede verdween, is geen doorgesneden lichaam (24 dec: Seed-san hield
    # daardoor een los brok van 13 mm3 met Good fit).
    lijven = sum(1 for b in over if b[1] > KRUIMEL_MM3 * u ** 3)
    te_veel = len(nieuw) - 2 * max(lijven, 1)
    if te_veel <= 0:
        return 0, []
    nieuw.sort(key=lambda x: x[0][1])
    weg, groot = {}, []
    for s, deel in nieuw[:te_veel]:
        if s[1] <= KRUIMEL_MM3 * u ** 3 or (s[2] > 0 and s[1] / s[2] < DUN_MM * u and s[1] <= 10 * KRUIMEL_MM3 * u ** 3):
            weg.setdefault(deel.name, (deel, []))[1].append(s[0])
        else:
            groot.append(round(s[1] / u ** 3, 1))
    if groot:
        return 0, groot
    for deel, lijst in weg.values():
        bm = bmesh.new()
        bm.from_mesh(deel.data)
        masker = np.isin(labels[deel.name], lijst)
        bmesh.ops.delete(bm, geom=[v for v, m in zip(bm.verts, masker) if m], context="VERTS")
        bm.to_mesh(deel.data)
        bm.free()
    return te_veel, []


def pen_in_b(bvh_b, frame, maat, vlak_z, u):
    """True als een punt van de pen boven het snijvlak in deel B ligt: het gat is daar niet uitgesneden."""
    for i in range(1, 6):
        z = vlak_z + (maat["top_z"] - vlak_z) * i / 6
        for k in range(24):
            h = (k + 0.38) * math.pi / 12
            p = frame @ Vector((maat["r"] * math.cos(h), maat["r"] * math.sin(h), z))
            plek, normaal, _i, afstand = bvh_b.find_nearest(p)
            if plek is not None and afstand > 0.02 * u and (p - plek).dot(normaal) < 0:
                return True
    return False


def kogel_in_b(bvh_b, centrum, r, as_, u):
    """True als een punt van de kogel in het lijf van deel B ligt: de kom is daar niet uitgesneden."""
    from . import passing
    for d in passing.richtingen(120):
        if d.dot(Vector(as_)) < -0.4:
            continue  # de kant van de nek
        p = centrum + d * r
        plek, normaal, _i, afstand = bvh_b.find_nearest(p)
        if plek is not None and afstand > 0.02 * u and (p - plek).dot(normaal) < 0:
            return True
    return False
