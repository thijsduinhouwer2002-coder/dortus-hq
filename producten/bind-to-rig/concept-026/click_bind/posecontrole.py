"""Click Bind: pose check after binding.

Tests a few poses without changing the scene: arms raised, elbows and wrists bent, thigh forward with the knee bent.
The vertices are moved here with the new weights, like the Armature modifier does. For each edge we measure how much
longer it gets, as a share of the model height. Above REK it gives a warning that names the bone with the most weight
at that spot.
"""
import math

import numpy as np
from mathutils import Matrix, Vector

from . import skelet as _skelet
from .botten import _kanten

REK = 0.10          # warn when an edge gets longer by this share of the model height
HOEK_ARM, HOEK_DIJ, HOEK_KNIE = 65, 40, 80
HOEK_ELLEBOOG, HOEK_POLS = 90, 50


def _hoofdketen(b, hoogte, mw):
    """From a side bone, follow the child with the most descendants; the first long bone is the upper arm or thigh."""
    keten = [b]
    while keten[-1].children:
        keten.append(max(keten[-1].children, key=lambda c: len(c.children_recursive)))
    # length from joint to joint (the tail of a bone can point at a short helper bone)
    eind = [keten[i + 1].head_local if i + 1 < len(keten) else x.tail_local for i, x in enumerate(keten)]
    return [x for x, e in zip(keten, eind) if (mw @ e - mw @ x.head_local).length >= 0.06 * hoogte]


def ledematen(arm, botten, hoogte, gedeeld=False):
    """{'arm': [(side, [upper, lower]), ...], 'been' (leg): [...]} from the shape of the rig, not from names.
    gedeeld: also see limbs that are split into more bones; then a list can be [upper, lower, hand or foot]."""
    from .delen import STUUR
    mw = arm.matrix_world
    kant, _, _ = _kanten(arm, [b.name for b in arm.data.bones])
    k = dict(zip([b.name for b in arm.data.bones], kant))
    zs = [(mw @ p).z for b in arm.data.bones if b.use_deform and not STUUR.search(b.name)
          for p in (b.head_local, b.tail_local)]
    zlo, zr = min(zs), max(max(zs) - min(zs), 1e-6)
    uit = {"arm": [], "been": []}
    for b in arm.data.bones:
        if not k[b.name] or not b.use_deform or b.parent is None or k[b.parent.name] or STUUR.search(b.name):
            continue
        keten = [x for x in _hoofdketen(b, zr, mw) if not STUUR.search(x.name)]
        delen = _skelet.lid(b, mw) if gedeeld else None
        if len(keten) < 2 and not delen:
            continue
        keten = keten if len(keten) > 1 else delen
        kt = delen or keten[:2]
        kop, eind = mw @ keten[0].head_local, mw @ keten[-1].tail_local
        if delen and (mw @ delen[-1].tail_local).z < eind.z:
            eind = mw @ delen[-1].tail_local
        lengte = sum((mw @ x.tail_local - mw @ x.head_local).length for x in keten)
        if any(k[x.name] and k[x.name] != k[b.name] for x in b.children_recursive):
            continue  # carries bones of the other side: torso, not a limb
        if eind.z < zlo + 0.25 * zr and eind.z < kop.z - 0.25 * zr:
            uit["been"].append((int(k[b.name]), kt, (lengte, 0)))  # reaches down to the floor
        elif kop.z > zlo + 0.55 * zr:
            # high on the torso: an arm, also when it hangs straight down. The arm carries the most bones, which tells it
            # apart from hair and earrings
            uit["arm"].append((int(k[b.name]), kt, (len(b.children_recursive), lengte)))
    # only the best chain per side (no tail, skirt or hair)
    for d in uit:
        per = {}
        for s, kt, maat in uit[d]:
            if s not in per or maat > per[s][0]:
                per[s] = (maat, kt)
        uit[d] = [(s, v[1]) for s, v in sorted(per.items())]
    return uit


def _voor(arm):
    mw = arm.matrix_world
    for b in arm.data.bones:
        if b.use_deform and b.parent and not b.children and "toe" in b.name.lower():
            d = (mw @ b.tail_local) - (mw @ b.parent.head_local)
            d.z = 0
            if d.length > 1e-6:
                return d.normalized()
    return Vector((0, -1, 0))


def _draai(kop, staart, doel, graden):
    d = (staart - kop).normalized()
    as_ = d.cross(doel)
    if as_.length < 1e-6:
        return Matrix.Identity(4)
    return Matrix.Translation(kop) @ Matrix.Rotation(math.radians(graden), 4, as_.normalized()) @ Matrix.Translation(-kop)


def _bot_matrices(arm, botten, eigen):
    """World matrix per bone, with its own rotation (bone name -> 4x4 around its rest joint)."""
    M = {}

    def m(b):
        if b.name in M:
            return M[b.name]
        boven = m(b.parent) if b.parent else Matrix.Identity(4)
        M[b.name] = boven @ eigen.get(b.name, Matrix.Identity(4))
        return M[b.name]
    return np.array([np.array(m(arm.data.bones[n])) for n in botten])


def _plek(arm, botten, w):
    """Name for the spot: the heaviest bone that is not a control bone; a weapon or hand slot counts as its parent."""
    from .delen import STUUR
    for j in np.argsort(-w):
        if w[j] <= 0:
            break
        b = arm.data.bones[botten[int(j)]]
        if STUUR.search(b.name):
            continue
        while b.parent is not None and not b.children and any(x in b.name.lower() for x in ("slot", "socket", "prop", "weapon")):
            b = b.parent
        return b.name
    return botten[int(np.argmax(w))]


def _hand(onderarm, botten):
    """The bone after the forearm: the child with the most descendants, no control or socket bone."""
    from .hulp import HOUDER, STUUR
    kids = [c for c in onderarm.children if c.name in botten and not STUUR.search(c.name) and not HOUDER.search(c.name)]
    return max(kids, key=lambda c: len(c.children_recursive)) if kids else None


def controle(objs, Ws, arm, botten, hoogte):
    """objs and Ws (N x B) as they will be written. Returns (warnings, largest stretch)."""
    arm = _skelet.beweegt_als(arm)
    mw = arm.matrix_world
    led = ledematen(arm, botten, hoogte, gedeeld=True)
    voor = _voor(arm)
    links_x = Vector((0, 0, 1)).cross(voor).x  # the character's left lies on this side of X
    zij = lambda s: "left" if s * links_x > 0 else "right"  # noqa: E731
    proeven = []
    for s, kt in led["arm"]:
        b = kt[0]
        proeven.append((f"the {zij(s)} arm is raised",
                        {b.name: _draai(mw @ b.head_local, mw @ b.tail_local, Vector((0, 0, 1)), HOEK_ARM)}, kt))
        if len(kt) > 1:
            el = kt[1]
            proeven.append((f"the {zij(s)} elbow bends",
                            {el.name: _draai(mw @ el.head_local, mw @ el.tail_local, voor, HOEK_ELLEBOOG)}, kt[1:]))
            hand = kt[2] if len(kt) > 2 else _hand(el, botten)
            if hand is not None:
                proeven.append((f"the {zij(s)} wrist bends",
                                {hand.name: _draai(mw @ hand.head_local, mw @ hand.tail_local, voor, HOEK_POLS)}, [hand]))
    for s, kt in led["been"]:
        dij = kt[0]
        eigen = {dij.name: _draai(mw @ dij.head_local, mw @ dij.tail_local, voor, HOEK_DIJ)}
        if len(kt) > 1:
            knie = kt[1]
            eigen[knie.name] = _draai(mw @ knie.head_local, mw @ knie.tail_local, -voor, HOEK_KNIE)
        proeven.append((f"the {zij(s)} knee bends", eigen, kt))

    rust = []
    for o, W in zip(objs, Ws):
        co = np.zeros(len(o.data.vertices) * 3)
        o.data.vertices.foreach_get("co", co)
        m = np.array(o.matrix_world)
        P = co.reshape(-1, 3) @ m[:3, :3].T + m[:3, 3]
        e = np.zeros(len(o.data.edges) * 2, dtype=np.int64)
        o.data.edges.foreach_get("vertices", e)
        e = e.reshape(-1, 2)
        rust.append((P, e, np.linalg.norm(P[e[:, 0]] - P[e[:, 1]], axis=1), W))

    waarschuwingen, grootst = [], 0.0
    idx = {n: j for j, n in enumerate(botten)}
    for tekst, eigen, kt in proeven:
        kolommen = [idx[x.name] for x in kt if x.name in idx]
        if not any(W[:, kolommen].sum() > 1e-6 for _P, _e, _l, W in rust) and kolommen:
            # the rotating chain and everything below it has no weight at all: nothing would move
            onder = {c.name for x in kt for c in x.children_recursive} | {x.name for x in kt}
            if not any(W[:, [idx[n] for n in onder if n in idx]].sum() > 1e-6 for _P, _e, _l, W in rust):
                waarschuwingen.append(f"nothing moves when {tekst}: bones {kt[0].name} and below have no weight")
            continue
        M = _bot_matrices(arm, botten, eigen)
        beste = (0.0, None)
        for P, e, l0, W in rust:
            Ph = np.concatenate([P, np.ones((len(P), 1))], axis=1)
            Q = np.zeros_like(P)
            for j in np.flatnonzero(W.max(axis=0) > 0):
                Q += W[:, j:j + 1] * (Ph @ M[j].T)[:, :3]
            som = W.sum(axis=1, keepdims=True)
            Q = np.where(som > 1e-6, Q / np.maximum(som, 1e-6), P)
            rek = (np.linalg.norm(Q[e[:, 0]] - Q[e[:, 1]], axis=1) - l0) / hoogte
            i = int(rek.argmax()) if len(rek) else -1
            if i >= 0 and rek[i] > beste[0]:
                beste = (float(rek[i]), _plek(arm, botten, W[e[i, 0]] + W[e[i, 1]]))
        grootst = max(grootst, beste[0])
        if beste[0] > REK:
            waarschuwingen.append(f"check the area around {beste[1]} when {tekst} (stretches {beste[0] * 100:.0f}% of the height)")
    return waarschuwingen, round(grootst, 4)
