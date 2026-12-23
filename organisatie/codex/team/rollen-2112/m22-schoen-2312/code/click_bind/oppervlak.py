"""Click Bind v0.2.3: gewicht alleen langs het oppervlak van het eigen ledemaat.

Bij een figuur waarvan de hand tegen de heup ligt (Meshy Survivor), smelt de grove huid hand en heup samen en
krijgt een stuk heup gewicht van de hand. In de mesh zelf ligt dat stuk heup dichtbij de hand (in rechte lijn)
maar ver weg langs het oppervlak (via arm, schouder en romp). Per bot: de stukken van de mesh waar het bot gewicht
geeft, en het stuk dat het dichtst bij het bot ligt houdt het. Een ander stuk op dezelfde aaneengesloten mesh dat in
rechte lijn dichtbij ligt maar langs het oppervlak veel verder, verliest dat gewicht. Losse stukken (haarlokken,
knopen, losse delen) raakt deze stap niet: daar is geen weg langs het oppervlak.
"""
import heapq

import numpy as np
from mathutils import Vector
from mathutils.kdtree import KDTree

from .huid import stukken

DREMPEL = 0.02      # een punt hoort bij het gebied van een bot vanaf dit gewicht
VERHOUDING = 3.0    # langs het oppervlak meer dan zo vaak verder dan in rechte lijn: een lek
MIN_WEG = 0.12      # en minstens dit deel van de modelhoogte langs het oppervlak


def _graaf(obj, hoogte):
    """Wereldpunten, randen (ook tussen punten op dezelfde plek) en randlengtes."""
    me = obj.data
    n = len(me.vertices)
    co = np.zeros(n * 3)
    me.vertices.foreach_get("co", co)
    mw = np.array(obj.matrix_world)
    P = co.reshape(-1, 3) @ mw[:3, :3].T + mw[:3, 3]
    e = np.zeros(len(me.edges) * 2, dtype=np.int64)
    me.edges.foreach_get("vertices", e)
    e = e.reshape(-1, 2)
    _, eerste = np.unique(np.round(P / max(hoogte * 1e-5, 1e-7)).astype(np.int64), axis=0, return_inverse=True)
    eerste = eerste.reshape(-1)
    vert = np.full(eerste.max() + 1, -1, dtype=np.int64)
    for i, k in enumerate(eerste.tolist()):
        if vert[k] < 0:
            vert[k] = i
    extra = np.stack([np.arange(n), vert[eerste]], axis=1)
    extra = extra[extra[:, 0] != extra[:, 1]]
    if len(extra):
        e = np.concatenate([e, extra])
    return P, e, np.linalg.norm(P[e[:, 0]] - P[e[:, 1]], axis=1)


def _buren(n, e, lengte):
    buren = [[] for _ in range(n)]
    for (a, b), d in zip(e.tolist(), lengte.tolist()):
        buren[a].append((b, d))
        buren[b].append((a, d))
    return buren


def _weg(buren, bron, grens):
    """Kortste weg langs de randen vanaf de punten in bron, tot grens."""
    dist = {int(i): 0.0 for i in bron}
    rij = [(0.0, int(i)) for i in bron]
    heapq.heapify(rij)
    while rij:
        d, u = heapq.heappop(rij)
        if d > dist.get(u, np.inf) or d > grens:
            continue
        for v, w in buren[u]:
            if d + w < dist.get(v, np.inf):
                dist[v] = d + w
                heapq.heappush(rij, (d + w, v))
    return dist


def _segafstand(P, a, b):
    ab = b - a
    t = np.clip((P - a) @ ab / max(float(ab @ ab), 1e-12), 0, 1)
    return np.linalg.norm(P - (a + t[:, None] * ab), axis=1)


def _vullen(W, leeg, e, keer=60):
    """Punten zonder gewicht nemen het gemiddelde van hun buren over, stap voor stap."""
    for _ in range(keer):
        if not leeg.any():
            break
        som = np.zeros_like(W)
        tel = np.zeros(len(W))
        vol = ~leeg
        for a, b in ((0, 1), (1, 0)):
            m = vol[e[:, b]] & leeg[e[:, a]]
            np.add.at(som, e[m, a], W[e[m, b]])
            np.add.at(tel, e[m, a], 1)
        nu = tel > 0
        W[nu] = som[nu] / tel[nu, None]
        leeg = leeg & ~nu
    return W


def langs_oppervlak(objs, arm, botten, Ws, hoogte):
    """Geeft (nieuwe Ws, aantal punten waar een bot gewicht verloor)."""
    mw = arm.matrix_world
    seg = [(np.array((mw @ arm.data.bones[b].head_local)[:]), np.array((mw @ arm.data.bones[b].tail_local)[:]))
           for b in botten]
    uit, weg_tot = [], 0
    for obj, W in zip(objs, Ws):
        W = W.copy()
        n = len(W)
        P, e, lengte = _graaf(obj, hoogte)
        stuk = stukken(n, e)
        buren = None
        geraakt = np.zeros(n, dtype=bool)
        for j in np.flatnonzero(W.max(axis=0) > DREMPEL):
            sel = W[:, j] > DREMPEL
            es = e[sel[e[:, 0]] & sel[e[:, 1]]]
            gebied = stukken(n, es)
            for s in np.unique(stuk[sel]):
                hier = sel & (stuk == s)
                gs = np.unique(gebied[hier])
                if len(gs) < 2:
                    continue
                idx = np.flatnonzero(hier)
                d = _segafstand(P[idx], *seg[j])
                eigen = gebied[idx[int(d.argmin())]]
                bron = np.flatnonzero(hier & (gebied == eigen))
                kd = KDTree(len(bron))
                for k, i in enumerate(bron.tolist()):
                    kd.insert(Vector(P[i]), k)
                kd.balance()
                andere = []
                for g in gs:
                    if g == eigen:
                        continue
                    gi = np.flatnonzero(hier & (gebied == g))
                    recht = min(kd.find(Vector(P[i]))[2] for i in gi.tolist())
                    andere.append((gi, recht))
                grens = max(max(VERHOUDING * r, MIN_WEG * hoogte) for _gi, r in andere) * 1.01
                if buren is None:
                    buren = _buren(n, e, lengte)
                dist = _weg(buren, bron, grens)
                for gi, recht in andere:
                    langs = min(dist.get(int(i), np.inf) for i in gi.tolist())
                    if langs > VERHOUDING * recht and langs > MIN_WEG * hoogte:
                        W[gi, j] = 0.0
                        geraakt[gi] = True
        if geraakt.any():
            som = W.sum(axis=1)
            leeg = geraakt & (som < 1e-6)
            houd = geraakt & ~leeg
            W[houd] /= som[houd, None]
            W = _vullen(W, leeg, e)
            weg_tot += int(geraakt.sum())
        uit.append(W)
    return uit, weg_tot
