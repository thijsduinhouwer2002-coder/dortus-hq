"""Click Bind: posecontrole na het binden.

Zonder iets in de scène te veranderen: bovenarmen 65 graden omhoog, dan per been de dij 40 graden naar voren
met de knie 80 graden terug. De punten bewegen we zelf (lineair, zoals de Armature-modifier) met de nieuwe
gewichten. Per rand meten we hoeveel langer hij wordt, gedeeld door de hoogte van het model (meting van Codex:
eigen gewichten van een model 0,7 tot 1,8 procent, een mislukte binding 11 tot 17 procent). Boven REK een
waarschuwing met de plek: het bot dat daar het meeste gewicht heeft.
"""
import math

import numpy as np
from mathutils import Matrix, Vector

from .botten import _kanten
from .botten import staart as _staart

REK = 0.10          # waarschuwen vanaf deze verlenging van een rand, als deel van de modelhoogte
HOEK_ARM, HOEK_DIJ, HOEK_KNIE = 65, 40, 80
HOEK_ELLEBOOG, HOEK_POLS = 90, 50


def _hoofdketen(b, hoogte, mw):
    """Van een zijbot langs het kind met de meeste nakomelingen; het eerste lange bot is de bovenarm of dij."""
    keten = [b]
    while keten[-1].children:
        keten.append(max(keten[-1].children, key=lambda c: len(c.children_recursive)))
    # lengte van gewricht tot gewricht (de staart van een bot wijst soms naar een kort hulpbot)
    eind = [keten[i + 1].head_local if i + 1 < len(keten) else _staart(x) for i, x in enumerate(keten)]
    return [x for x, e in zip(keten, eind) if (mw @ e - mw @ x.head_local).length >= 0.06 * hoogte]


def ledematen(arm, botten, hoogte):
    """{'arm': [(kant, [boven, onder]), ...], 'been': [...]} uit de vorm van de rig, niet uit de namen."""
    from .delen import STUUR
    mw = arm.matrix_world
    kant, _, _ = _kanten(arm, [b.name for b in arm.data.bones])
    k = dict(zip([b.name for b in arm.data.bones], kant))
    zs = [(mw @ p).z for b in arm.data.bones if b.use_deform and not STUUR.search(b.name)
          for p in (b.head_local, _staart(b))]
    zlo, zr = min(zs), max(max(zs) - min(zs), 1e-6)
    uit = {"arm": [], "been": []}
    for b in arm.data.bones:
        if not k[b.name] or not b.use_deform or b.parent is None or k[b.parent.name] or STUUR.search(b.name):
            continue
        keten = [x for x in _hoofdketen(b, zr, mw) if not STUUR.search(x.name)]
        if len(keten) < 2:
            continue
        kop, eind = mw @ keten[0].head_local, mw @ _staart(keten[-1])
        lengte = sum((mw @ _staart(x) - mw @ x.head_local).length for x in keten)
        if any(k[x.name] and k[x.name] != k[b.name] for x in b.children_recursive):
            continue  # draagt botten van de andere kant: romp, geen ledemaat
        if eind.z < zlo + 0.25 * zr and eind.z < kop.z - 0.25 * zr:
            uit["been"].append((int(k[b.name]), keten[:2], (lengte, 0)))  # loopt tot bij de grond
        elif kop.z > zlo + 0.55 * zr:
            # hoog aan de romp: een arm, ook als hij recht naar beneden hangt. Van haar en oorbellen onderscheiden
            # door de hand: de arm draagt de meeste botten
            uit["arm"].append((int(k[b.name]), keten[:2], (len(b.children_recursive), lengte)))
    # per kant alleen de beste keten (geen staart, rok of haar)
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
            d = (mw @ _staart(b)) - (mw @ b.parent.head_local)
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
    """Wereldmatrix per bot in botten, met de eigen draaiingen (bot -> 4x4 om zijn rustgewricht)."""
    M = {}

    def m(b):
        if b.name in M:
            return M[b.name]
        boven = m(b.parent) if b.parent else Matrix.Identity(4)
        M[b.name] = boven @ eigen.get(b.name, Matrix.Identity(4))
        return M[b.name]
    return np.array([np.array(m(arm.data.bones[n])) for n in botten])


def _plek(arm, botten, w):
    """Naam voor de plek: het zwaarste bot dat geen stuurbot is; een wapen- of handslot telt als zijn ouder."""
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
    """Het bot na de onderarm in de keten: het kind met de meeste nakomelingen (geen stuur- of slotbot)."""
    from .hulp import HOUDER, STUUR
    kids = [c for c in onderarm.children if c.name in botten and not STUUR.search(c.name) and not HOUDER.search(c.name)]
    return max(kids, key=lambda c: len(c.children_recursive)) if kids else None


def controle(objs, Ws, arm, botten, hoogte):
    """objs en Ws (N x B) zoals ze geschreven worden. Geeft (waarschuwingen, grootste rek)."""
    mw = arm.matrix_world
    led = ledematen(arm, botten, hoogte)
    voor = _voor(arm)
    links_x = Vector((0, 0, 1)).cross(voor).x  # de linkerkant van het figuur ligt aan deze kant van X
    zij = lambda s: "left" if s * links_x > 0 else "right"  # noqa: E731
    proeven = []
    for s, kt in led["arm"]:
        b = kt[0]
        proeven.append((f"the {zij(s)} arm is raised",
                        {b.name: _draai(mw @ b.head_local, mw @ _staart(b), Vector((0, 0, 1)), HOEK_ARM)}, kt))
        if len(kt) > 1:
            el = kt[1]
            proeven.append((f"the {zij(s)} elbow bends",
                            {el.name: _draai(mw @ el.head_local, mw @ _staart(el), voor, HOEK_ELLEBOOG)}, kt[1:]))
            hand = _hand(el, botten)
            if hand is not None:
                proeven.append((f"the {zij(s)} wrist bends",
                                {hand.name: _draai(mw @ hand.head_local, mw @ _staart(hand), voor, HOEK_POLS)}, [hand]))
    for s, kt in led["been"]:
        dij = kt[0]
        eigen = {dij.name: _draai(mw @ dij.head_local, mw @ _staart(dij), voor, HOEK_DIJ)}
        if len(kt) > 1:
            knie = kt[1]
            eigen[knie.name] = _draai(mw @ knie.head_local, mw @ _staart(knie), -voor, HOEK_KNIE)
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
            # de draaiende keten (met alles eronder) heeft geen enkel gewicht: dan beweegt er niets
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
