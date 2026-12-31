"""Follow the shape: a seam that runs through the grooves of the model instead of straight across it (1.1.26).

Why: a straight cut through a belt, a collar or a muscle leaves a line right across the detail. A sculptor puts the
seam in the groove next to it, where nobody sees it. How (ontwerp.md, the last part):
- the free cut plane stays the start and the direction: the seam may wander at most `reik` mm to both sides of it;
- the seam is the cheapest closed loop over the skin around the body part. A step in a groove is cheap, over a bulge it
  is expensive, and far from the plane it gets dearer (Dijkstra over the points of the mesh);
- the cut face is a height map on the plane, stretched through that loop like a drum skin. A height map has no
  overhang along the direction of the pins, so the two parts always slide straight together at the seam;
- the model minus a sheet of DIK_MM in that shape falls apart in loose parts. The sheet only reaches a little past the
  loop, so a nose or an arm beside the neck stays whole.
Everything here is in the frame of the cut: mm, the straight cut at z = 0, the pins along z."""
import heapq

import numpy as np
from mathutils import Vector

from .schoon import voxels
from .verbind_3d import Plaatser, as_vec, NUMMER_BODEM_MM

DIK_MM = 0.02        # the sheet that cuts: this much is lost, less than a printer can show
# how far the sheet reaches past the loop, and if it goes around other body parts there: the next only when the one
# before does not cut through (a gap between a neck and a collar looks like another body part)
RANDEN = ((1.8, True), (1.8, False), (3.5, False))
RAND_MM = max(r for r, _om in RANDEN)
KORTER = (1.0, 0.7, 0.5, 0.35)  # no seam that lets go with the full reach: try again closer to the plane
GROEF_MM = 1.5       # how wide the measuring box for grooves is (half of it, before smoothing)
SCHERP = 14.0        # how much cheaper a groove is
MIDDEN = 0.5         # how much dearer it gets toward the edge of the reach
MAX_AF_MM = 1.2      # the loop may lie this far from the height map (95th percentile): more is an overhang
MAX_HEL = 0.7        # steepest cut face under a pin (0.7 = 35 degrees)
MAX_HEL_NR = 0.85    # and under a number
KRUIMEL_MM3 = 1.0    # a loose crumb up to this size along the seam is left out
MAX_PUNTEN = 25000   # more points than this around the part: search on a thinned copy (2 million faces: 27 s became 13 s)


class NietGelukt(Exception):
    """The seam can not follow the shape here; the text says why (English, translated by the caller)."""


GEEN_LUS = "it finds no closed line around this part. Scale the plane up (S) so it goes around the whole part, or give it more reach"
OVERHANG = "the shape hangs over the seam here (like a chin over a neck), so the parts would not slide together"
NIET_LOS = "the part does not come loose along the seam"
BROKKEN = "loose chunks would come off along the seam"


def _uniek(e, n):
    """np.unique of the rows of e (two point numbers below n), much faster than axis=0. (rows, index per row, count)."""
    k, waar, tel = np.unique(e[:, 0].astype(np.int64) * n + e[:, 1], return_inverse=True, return_counts=True)
    return np.stack([k // n, k % n], axis=1), waar, tel


def _zijden(T):
    """The three edges of every triangle, lowest point number first: (3 M x 2), edge i of triangle t in row 3 t + i."""
    return np.sort(np.stack([T[:, [0, 1]], T[:, [1, 2]], T[:, [2, 0]]], axis=1).reshape(-1, 2), axis=1)


def fijner(P, T, lang, band, a, b, rondes=9):
    """Splits edges longer than lang near the plane, so the seam can also run over big faces. The shape stays the same."""
    for _ in range(rondes):
        # split every edge that is too long and belongs to a triangle in the band, in every triangle that has it
        q = P[T]
        lengte = np.stack([np.linalg.norm(q[:, k] - q[:, (k + 1) % 3], axis=1) for k in range(3)], axis=1)
        lo, hi = np.minimum(np.minimum(q[:, 0], q[:, 1]), q[:, 2]), np.maximum(np.maximum(q[:, 0], q[:, 1]), q[:, 2])
        raak = ((lo < (a, b, band)) & (hi > (-a, -b, -band))).all(axis=1) & (lengte > lang).any(axis=1)
        if not raak.any():
            break
        n = len(P)
        e, _w, _t = _uniek(_zijden(T[raak])[lengte[raak].ravel() > lang], n)
        sleutel = e[:, 0] * n + e[:, 1]
        alle = _zijden(T)
        alle = alle[:, 0] * n + alle[:, 1]
        plek = np.minimum(np.searchsorted(sleutel, alle), len(sleutel) - 1)
        m = np.where(sleutel[plek] == alle, n + plek, -1).reshape(-1, 3)
        P = np.concatenate([P, (P[e[:, 0]] + P[e[:, 1]]) / 2.0])
        tel = (m >= 0).sum(axis=1)
        uit = [T[tel == 0]]
        for aantal in (1, 2, 3):
            t, k = T[tel == aantal], m[tel == aantal]
            if len(t) == 0:
                continue
            # turn each triangle so the split edges come first
            eerst = np.argmax(k >= 0, axis=1) if aantal == 1 else (np.argmax(k < 0, axis=1) + 1) % 3 if aantal == 2 else 0 * t[:, 0]
            rij = np.arange(len(t))
            A, B, C = (t[rij, (eerst + i) % 3] for i in range(3))
            ab, bc, ca = (k[rij, (eerst + i) % 3] for i in range(3))
            stukken = {1: ((A, ab, C), (ab, B, C)), 2: ((ab, B, bc), (A, ab, bc), (A, bc, C)),
                       3: ((A, ab, ca), (ab, B, bc), (ca, bc, C), (ab, bc, ca))}[aantal]
            uit += [np.stack(s, axis=1) for s in stukken]
        T = np.concatenate(uit)
    return P, T


def groepen(T, n):
    """Label per point: the lowest point number of the loose part it belongs to."""
    lab = np.arange(n)
    while len(T):
        m = np.minimum(np.minimum(lab[T[:, 0]], lab[T[:, 1]]), lab[T[:, 2]])
        k = lab.copy()
        for i in range(3):
            np.minimum.at(k, T[:, i], m)
            np.minimum.at(k, lab[T[:, i]], m)  # the whole group follows, not only this point: far fewer rounds
        k = k[k]
        k = k[k]
        if (k == lab).all():
            break
        lab = k
    return lab


def _gemiddelde(a, r, as_):
    """Running mean over 2r + 1 cells along one axis; the edges repeat."""
    p = [(0, 0)] * 3
    p[as_] = (r + 1, r)
    c = np.cumsum(np.pad(a, p, mode="edge"), axis=as_, dtype=np.float64)
    n = c.shape[as_]
    return ((np.take(c, range(2 * r + 1, n), as_) - np.take(c, range(0, n - 2 * r - 1), as_)) / (2 * r + 1)).astype(np.float32)


def _kortste(st, nb, kost, start, doelen, dicht=None, grens=1e30):
    """Dijkstra. start: {point: price}. Stops at the first target; (price, path) or None."""
    d, van, klaar = dict(start), {}, set()
    rij = [(c, k) for k, c in start.items()]
    heapq.heapify(rij)
    while rij:
        c, x = heapq.heappop(rij)
        if x in klaar:
            continue
        if c > grens:
            return None
        klaar.add(x)
        if x in doelen:
            pad = [x]
            while x in van:
                x = van[x]
                pad.append(x)
            return c, pad[::-1]
        for q in range(st[x], st[x + 1]):
            v = nb[q]
            if v in klaar or (dicht is not None and v in dicht):
                continue
            t = c + kost[q]
            if t < d.get(v, 1e30):
                d[v] = t
                van[v] = x
                heapq.heappush(rij, (t, v))
    return None


def _randen(P, T, band):
    """(points of the longest edge curve below, above) of a band of skin; the hole of an ear or finger is shorter."""
    e, _w, tel = _uniek(_zijden(T), len(P))
    e = e[tel == 1]
    if not len(e):
        return [], []
    lab = np.arange(len(P))
    while True:
        m = np.minimum(lab[e[:, 0]], lab[e[:, 1]])
        k = lab.copy()
        np.minimum.at(k, e[:, 0], m)
        np.minimum.at(k, e[:, 1], m)
        if (k == lab).all():
            break
        lab = k
    p = np.unique(e)

    def langste(w):
        return w[lab[w] == np.bincount(lab[w]).argmax()].tolist() if len(w) else []
    return langste(p[P[p, 2] < -0.6 * band]), langste(p[P[p, 2] > 0.6 * band])


def goedkoopste_lus(P, T, prijs, band):
    """Cheapest closed loop around a tube of skin: cut the tube open along the shortest path from below to above, and
    look for the cheapest way round from points of that path back to themselves. Point numbers, or None."""
    n = len(P)
    e = _uniek(_zijden(T), n)[0]
    e = _uniek(np.concatenate([e, e[:, ::-1]]), n)[0]
    st, nb = np.searchsorted(e[:, 0], np.arange(n + 1)).tolist(), e[:, 1].tolist()
    lang = np.linalg.norm(P[e[:, 0]] - P[e[:, 1]], axis=1)
    kost = (lang * (prijs[e[:, 0]] + prijs[e[:, 1]]) / 2.0).tolist()
    onder, boven = _randen(P, T, band)
    if not onder or not boven:
        return None
    r = _kortste(st, nb, lang.tolist(), {k: 0.0 for k in onder}, set(boven))
    if r is None:
        return None
    pad = r[1]
    in_pad = set(pad)
    rond = {v: {} for v in pad}  # per point of the path: next neighbor, going around
    for t in T[np.isin(T, pad).any(axis=1)].tolist():
        for k in range(3):
            if t[k] in rond:
                rond[t[k]][t[(k + 1) % 3]] = t[(k + 2) % 3]

    def zijden(i):
        """The neighbors left and right of the path, walked from triangle to triangle: {point: price} twice."""
        v = pad[i]
        heen = rond[v]
        terug = {b: a for a, b in heen.items()}
        op, af = pad[i + 1] if i + 1 < len(pad) else None, pad[i - 1] if i else None

        def loop(kaart, x):
            uit = []
            while x is not None and len(uit) < 60:
                x = kaart.get(x)
                if x is None or x in in_pad:
                    break
                uit.append(x)
            return uit
        een, ander = set(loop(heen, op)) | set(loop(terug, af)), set(loop(terug, op)) | set(loop(heen, af))
        prijs_ = {nb[q]: kost[q] for q in range(st[v], st[v + 1])}
        return {x: prijs_[x] for x in een - ander}, {x: prijs_[x] for x in ander - een}

    beste = None

    def probeer(i):
        nonlocal beste
        links, rechts = zijden(i)
        if not links or not rechts:
            return
        r = _kortste(st, nb, kost, links, set(rechts), in_pad, beste[0] if beste else 1e30)
        if r and (beste is None or r[0] + rechts[r[1][-1]] < beste[0]):
            beste = (r[0] + rechts[r[1][-1]], [pad[i]] + r[1], i)

    m = len(pad) // 2
    stap = max(4, len(pad) // 24)
    for i in sorted(range(0, len(pad), stap), key=lambda i: abs(i - m)):
        probeer(i)
    if beste:
        for i in range(max(0, beste[2] - stap + 1), min(len(pad), beste[2] + stap)):
            probeer(i)
    return beste[1] if beste else None


def dunner(P, T):
    """A piece of skin with at most about MAX_PUNTEN points (Decimate): only to find the way of the seam on a heavy model."""
    if len(P) <= MAX_PUNTEN:
        return P, T
    import bpy
    me = bpy.data.meshes.new("sj_band")
    me.from_pydata(P.tolist(), [], T.tolist())
    ob = bpy.data.objects.new("sj_band", me)
    bpy.context.scene.collection.objects.link(ob)
    m = ob.modifiers.new("sj_dunner", "DECIMATE")
    m.ratio = MAX_PUNTEN / len(P)
    uit = ob.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh()
    uit.calc_loop_triangles()
    p, t = np.empty(len(uit.vertices) * 3), np.empty(len(uit.loop_triangles) * 3, dtype=np.int64)
    uit.vertices.foreach_get("co", p)
    uit.loop_triangles.foreach_get("vertices", t)
    bpy.data.objects.remove(ob)
    bpy.data.meshes.remove(me)
    return p.reshape(-1, 3), t.reshape(-1, 3)


def in_lus(L, Q):
    """Which points Q (x, y) lie inside the loop L, seen along the pins."""
    uit = np.zeros(len(Q), dtype=bool)
    for p, q in zip(L, np.roll(L, -1, axis=0)):
        k = (p[1] > Q[:, 1]) != (q[1] > Q[:, 1])
        if k.any():
            uit ^= k & (Q[:, 0] < (q[0] - p[0]) * (Q[:, 1] - p[1]) / ((q[1] - p[1]) or 1e-12) + p[0])
    return uit


def _dikker(m, n=1):
    for _ in range(n):
        p = np.pad(m, 1)
        m = p[1:-1, 1:-1] | p[:-2, 1:-1] | p[2:, 1:-1] | p[1:-1, :-2] | p[1:-1, 2:]
    return m


def _glad(L, stap, n=12):
    """The loop as points about stap mm apart, smoothed: it ran from mesh point to mesh point."""
    d = np.concatenate([[0.0], np.cumsum(np.linalg.norm(np.roll(L, -1, axis=0) - L, axis=1))])
    s = np.linspace(0.0, d[-1], max(24, int(d[-1] / stap)), endpoint=False)
    rond = np.concatenate([L, L[:1]])
    L = np.stack([np.interp(s, d, rond[:, k]) for k in range(3)], axis=1)
    for _ in range(n):
        L = (np.roll(L, 1, axis=0) + 2.0 * L + np.roll(L, -1, axis=0)) / 4.0
    return L


class Naad:
    """The curved cut face: height map H over the grid xs, ys (h mm), the loop lus (K x 3), masker = the cells inside it.
    P, T: the mesh with the finer faces near the seam, in the frame of the cut."""

    def __init__(self, xs, ys, h, H, lus, masker, vol, P, T):
        self.xs, self.ys, self.h, self.H, self.lus, self.masker, self.vol, self.P, self.T = xs, ys, h, H, lus, masker, vol, P, T
        gy, gx = np.gradient(H, h)
        self.hel = np.hypot(gx, gy)

    def _cel(self, x, y):
        fx = np.clip((np.asarray(x, dtype=float) - self.xs[0]) / self.h, 0, len(self.xs) - 1.000001)
        fy = np.clip((np.asarray(y, dtype=float) - self.ys[0]) / self.h, 0, len(self.ys) - 1.000001)
        ix, iy = fx.astype(int), fy.astype(int)
        return ix, iy, fx - ix, fy - iy

    def hoogte(self, x, y):
        """Height of the cut face above the plane; the same triangles as the sheet."""
        ix, iy, fx, fy = self._cel(x, y)
        a, b, d, e = self.H[iy, ix], self.H[iy, ix + 1], self.H[iy + 1, ix + 1], self.H[iy + 1, ix]
        return np.where(fx >= fy, a + fx * (b - a) + fy * (d - b), a + fy * (e - a) + fx * (d - e))

    def op(self, p):
        """A point planned on the straight plane, moved onto the cut face."""
        return Vector((p[0], p[1], p[2] + float(self.hoogte(p[0], p[1]))))

    def binnen(self, x, y, rand=0.0):
        """Inside the loop, or at most rand mm outside it (whole cells)."""
        m = _dikker(self.masker, int(np.ceil(rand / self.h)))
        i = np.round((np.asarray(x, dtype=float) - self.xs[0]) / self.h).astype(int)
        j = np.round((np.asarray(y, dtype=float) - self.ys[0]) / self.h).astype(int)
        goed = (i >= 0) & (j >= 0) & (i < len(self.xs)) & (j < len(self.ys))
        return goed & m[np.clip(j, 0, len(self.ys) - 1), np.clip(i, 0, len(self.xs) - 1)]

    def helling(self, p):
        ix, iy, _fx, _fy = self._cel(p[0], p[1])
        return float(self.hel[iy:iy + 2, ix:ix + 2].max())

    def plat(self, P):
        """The points as if the cut face were flat: the planner of the straight cuts can work on that."""
        uit = np.array(P, dtype=float)
        uit[:, 2] -= self.hoogte(uit[:, 0], uit[:, 1])
        return uit

    def recht(self, c):
        """(points, triangles) for the planner: bent flat, without other body parts that cross the plane."""
        P = self.plat(self.P)
        z = P[self.T][:, :, 2]
        mid = P[self.T].mean(axis=1)
        weg = (z.min(axis=1) <= c) & (z.max(axis=1) >= c) & ~self.binnen(mid[:, 0], mid[:, 1], 2 * self.h)
        return P, self.T[~weg]

    def blad(self, c, rand, eromheen=True):
        """(points, faces) of the thin closed sheet that cuts, its middle c mm above the height map. Cells of the rim that
        lie in another body part (an arm close to the waist) are left out with eromheen: no slit there."""
        ruim = _dikker(self.masker, max(2, int(np.ceil(rand / self.h))))
        vast = self.masker.copy()
        while eromheen:
            q = _dikker(vast) & ((ruim & self.vol) | vast)
            if (q == vast).all():
                break
            vast = q
        m = ruim & (vast | ~_dikker(self.vol & ~vast & ruim)) if eromheen else ruim
        c_ = m[:-1, :-1] & m[1:, :-1] & m[:-1, 1:] & m[1:, 1:]
        while True:  # cells that touch at one corner only would give an edge with four faces: fill them
            d1 = c_[:-1, :-1] & c_[1:, 1:] & ~c_[:-1, 1:] & ~c_[1:, :-1]
            d2 = c_[:-1, 1:] & c_[1:, :-1] & ~c_[:-1, :-1] & ~c_[1:, 1:]
            if not (d1.any() or d2.any()):
                break
            c_[:-1, 1:] |= d1
            c_[:-1, :-1] |= d2
        X, Y = np.meshgrid(self.xs, self.ys)
        n = X.size
        g = np.arange(n).reshape(X.shape)
        P = np.concatenate([np.stack([X, Y, self.H + c + s * DIK_MM / 2.0], axis=-1).reshape(-1, 3) for s in (-1, 1)])
        A, B, D, E = g[:-1, :-1], g[:-1, 1:], g[1:, 1:], g[1:, :-1]
        a, b, d, e = A[c_], B[c_], D[c_], E[c_]
        F = [np.stack(f, axis=1) for f in ((a, d, b), (a, e, d))] + [np.stack(f, axis=1) + n for f in ((a, b, d), (a, d, e))]
        q = np.pad(c_, 1)
        for buur, van, naar in ((q[:-2, 1:-1], A, B), (q[1:-1, 2:], B, D), (q[2:, 1:-1], D, E), (q[1:-1, :-2], E, A)):
            k = c_ & ~buur
            v, w = van[k], naar[k]
            F += [np.stack([v, w, w + n], axis=1), np.stack([v, w + n, v + n], axis=1)]
        F = np.concatenate(F)
        ids, F = np.unique(F, return_inverse=True)
        return P[ids], F.reshape(-1, 3)

    def raakt(self, P, c):
        """Per point: 1 on the upper side of the sheet (the new part), -1 on the lower side, 0 not on the cut face."""
        z = np.asarray(P)[:, 2] - self.hoogte(P[:, 0], P[:, 1]) - c
        in_ = self.binnen(P[:, 0], P[:, 1], 1.2 * RAND_MM)
        tol = DIK_MM / 4.0
        return np.where(in_ & (np.abs(z - DIK_MM / 2) < tol), 1, 0) - np.where(in_ & (np.abs(z + DIK_MM / 2) < tol), 1, 0)

    def verdeel(self, P, T, c):
        """After cutting: per triangle 1 (new part), 0 (the rest) or -1 (crumb, leave out). Raises NietGelukt."""
        lab = groepen(T, len(P))
        ids, lab = np.unique(lab, return_inverse=True)
        raak = self.raakt(P, c)
        binnen_ = self.binnen(P[:, 0], P[:, 1])
        boven = np.bincount(lab, (raak > 0) & binnen_, len(ids))
        onder = np.bincount(lab, (raak < 0) & binnen_, len(ids))
        ergens = np.bincount(lab, raak != 0, len(ids))
        q = P[T]
        volume = np.bincount(lab[T[:, 0]], np.einsum("ij,ij->i", q[:, 0], np.cross(q[:, 1], q[:, 2])) / 6.0, len(ids))
        kant = np.full(len(ids), 9)
        kant[(volume >= 0) & (volume < KRUIMEL_MM3) & (ergens > 0)] = -1
        groot = (kant == 9) & (boven + onder > 0)
        if (groot & (np.minimum(boven, onder) > 0.05 * (boven + onder))).any():
            raise NietGelukt(NIET_LOS)
        kant[groot & (boven > onder)] = 1
        kant[groot & (boven < onder)] = 0
        if not (kant == 1).any() or not (kant == 0).any():
            raise NietGelukt(NIET_LOS)
        for k in (0, 1):
            v = np.sort(np.abs(volume[kant == k]))[::-1]
            if len(v) > 1 and v[1] < 0.02 * v[0]:  # a sliver of the skin, not a second shell of the model
                raise NietGelukt(BROKKEN)
        if ((kant == 9) & (ergens > 0) & (volume > 0)).any():  # cut off by the rim only
            raise NietGelukt(BROKKEN)
        rest = np.nonzero(kant == 9)[0]  # a hollow, or a shape that was loose already: with the part it is closest to
        if len(rest):
            from mathutils.bvhtree import BVHTree
            per_t = kant[lab[T[:, 0]]]
            bomen = [BVHTree.FromPolygons(P.tolist(), T[per_t == k].tolist()) for k in (0, 1)]
            for r in rest:
                pts = P[lab == r]
                pts = pts[:: max(1, len(pts) // 40)]
                d = [sum(b.find_nearest(Vector(p))[3] or 0.0 for p in pts) for b in bomen]
                kant[r] = int(d[1] < d[0])
        return kant[lab[T[:, 0]]]

    def licht(self):
        """(which triangles of P, T come off, do they really let go): an estimate before cutting, for the light in the
        viewport and to skip a seam that would not work. The mesh is taken apart along the triangles the face crosses."""
        s = self.P[:, 2] - self.hoogte(self.P[:, 0], self.P[:, 1])
        dichtbij = self.binnen(self.P[:, 0], self.P[:, 1], RANDEN[0][0]) & (np.abs(s) < 6 * self.h)
        t = s[self.T]
        heel = ~(dichtbij[self.T].any(axis=1) & (t.min(axis=1) < 0) & (t.max(axis=1) >= 0))
        lab = groepen(self.T[heel], len(self.P))
        strak = self.binnen(self.P[:, 0], self.P[:, 1], self.h) & dichtbij
        boven = np.bincount(lab, strak & (s >= 0), len(self.P))
        onder = np.bincount(lab, strak & (s < 0), len(self.P))
        g = int(boven.argmax())
        return heel & (boven > onder)[lab[self.T[:, 0]]], bool(boven[g] > 0 and onder[g] <= 0.1 * boven[g])


def zoek(P, T, a, b, reik):
    """The seam around the body part at the middle of the free cut. P (mm, frame of the cut), T triangles, a and b half
    the rectangle, reik: how far the seam may go from the plane. Raises NietGelukt."""
    fout = None
    for deel in KORTER:
        if fout is not None and reik * deel < 1.5:
            break
        try:
            return _zoek(P, T, a, b, reik * deel)
        except NietGelukt as e:
            fout = fout or e
    raise fout


def _zoek(P, T, a, b, reik):
    """One try of zoek with this reach."""
    P, T = np.asarray(P, dtype=float), np.asarray(T, dtype=np.int64)
    band = float(reik)

    def in_band(P):
        return (np.abs(P[:, 2]) < band) & (np.abs(P[:, 0]) < a) & (np.abs(P[:, 1]) < b)
    q = P[T]
    raak = (q[:, :, 2].min(axis=1) < band) & (q[:, :, 2].max(axis=1) > -band)
    if not raak.any():
        raise NietGelukt(GEEN_LUS)
    lo = np.maximum(q[raak].min(axis=(0, 1))[:2], (-a, -b)) - 2.0
    hi = np.minimum(q[raak].max(axis=(0, 1))[:2], (a, b)) + 2.0
    h = min(2.0, max(0.5, float((hi - lo).max()) / 150.0, band / 40.0))
    P, T = fijner(P, T, 2.0 * h, band, a, b)
    binnen = in_band(P)[T].all(axis=1)
    if not binnen.any():
        raise NietGelukt(GEEN_LUS)
    ids, Tb = np.unique(T[binnen], return_inverse=True)
    Tb, Q = Tb.reshape(-1, 3), P[ids]
    r = max(1, int(round(GROEF_MM / h)))
    nz = int(np.ceil(band / h)) + 3 * r
    doos = (np.array([lo[0], lo[1], -nz * h]), np.array([hi[0], hi[1], nz * h]), h)
    vast, _lo, _h = voxels(P, T, doos=doos)  # [z, y, x]
    xs, ys = (lo[k] + (np.arange(vast.shape[2 - k]) + 0.5) * h for k in (0, 1))
    f = vast.astype(np.float32)
    for _ in range(2):
        for k in range(3):
            f = _gemiddelde(f, r, k)

    def in_kaart(p, k):
        return np.clip(np.floor((p[:, k] - doos[0][k]) / h).astype(int), 0, vast.shape[2 - k] - 1)

    def prijs(p):  # more than half solid around a point of the skin = a groove, less = a bulge
        hol = f[in_kaart(p, 2), in_kaart(p, 1), in_kaart(p, 0)] - 0.5
        return (0.2 + np.exp(-np.clip(hol, -0.15, 0.35) * SCHERP)) * (1.0 + MIDDEN * (p[:, 2] / band) ** 2)

    lab = groepen(Tb, len(Q))
    z = Q[:, 2][Tb]
    kruist = (z.min(axis=1) < 0) & (z.max(axis=1) >= 0)
    kandidaten = []
    for l in np.unique(lab[Tb[kruist][:, 0]]):
        t = Tb[lab[Tb[:, 0]] == l]
        e = Q[t[kruist[lab[Tb[:, 0]] == l]]].mean(axis=1)[:, :2]
        nrm = np.cross(Q[t[:, 1]] - Q[t[:, 0]], Q[t[:, 2]] - Q[t[:, 0]])[:, :2]
        mid = Q[t].mean(axis=1)[:, :2]
        if (nrm * (mid - mid.mean(axis=0))).sum() <= 0:  # the skin of a hollow
            continue
        om = np.ptp(e, axis=0)
        in_ = bool((e.min(axis=0) < 0).all() and (e.max(axis=0) > 0).all())
        afstand = float(np.hypot(e[:, 0], e[:, 1]).min())
        kandidaten.append(((0, -float(om.prod())) if in_ else (1, afstand), t))
    lus = None
    for _sleutel, t in sorted(kandidaten, key=lambda k: k[0])[:4]:  # the part at the middle of the plane, else the closest
        nrs, t = np.unique(t, return_inverse=True)
        p, t = dunner(Q[nrs], t.reshape(-1, 3))
        L = goedkoopste_lus(p, t, prijs(p), band)
        if L is not None:
            lus = _glad(p[L], h)
            break
    if lus is None:
        raise NietGelukt(GEEN_LUS)

    # the drum skin: pull the cells under the loop to its height and let the rest settle, coarse to fine
    H = np.zeros((len(ys), len(xs)))
    W, S = np.zeros_like(H), np.zeros_like(H)
    D = np.concatenate([lus + (np.roll(lus, -1, axis=0) - lus) * k / 4.0 for k in range(4)])
    fx, fy = np.clip((D[:, 0] - xs[0]) / h, 0, len(xs) - 1.001), np.clip((D[:, 1] - ys[0]) / h, 0, len(ys) - 1.001)
    ix, iy = fx.astype(int), fy.astype(int)
    fx, fy = fx - ix, fy - iy
    for dj, di, g in ((0, 0, (1 - fx) * (1 - fy)), (0, 1, fx * (1 - fy)), (1, 0, (1 - fx) * fy), (1, 1, fx * fy)):
        np.add.at(W, (iy + dj, ix + di), g)
        np.add.at(S, (iy + dj, ix + di), g * D[:, 2])
    doel, w = np.where(W > 0, S / np.maximum(W, 1e-9), 0.0), np.minimum(W, 1.0) * 4.0
    H[:] = S.sum() / W.sum()
    for stap in (16, 8, 4, 2, 1):
        for _ in range(60 if stap > 1 else 150):
            p = np.pad(H, stap, mode="edge")
            som = p[:-2 * stap, stap:-stap] + p[2 * stap:, stap:-stap] + p[stap:-stap, :-2 * stap] + p[stap:-stap, 2 * stap:]
            H = (w * doel + som) / (w + 4.0)
    X, Y = np.meshgrid(xs, ys)
    masker = in_lus(lus[:, :2], np.stack([X.ravel(), Y.ravel()], axis=1)).reshape(H.shape)
    if masker.sum() < 4:
        raise NietGelukt(GEEN_LUS)
    J, I = np.indices(H.shape)
    vol = vast[np.clip(np.floor((H - doos[0][2]) / h).astype(int), 0, len(vast) - 1), J, I]
    n = Naad(xs, ys, h, H, lus, masker, vol, P, T)
    n.af = float(np.percentile(np.abs(n.hoogte(lus[:, 0], lus[:, 1]) - lus[:, 2]), 95))
    if n.af > MAX_AF_MM:
        raise NietGelukt(OVERHANG)
    n.reik = band
    n.eraf, los = n.licht()
    if not los:
        raise NietGelukt(NIET_LOS)
    return n


class GebogenPlaatser(Plaatser):
    """The 3D checks of the pins and numbers for a cut that follows the shape. The planner thinks the face is flat; here
    each spot is moved onto the curved face and measured in the real model. The pins stay along the normal of the plane."""

    def __init__(self, naad, opties):
        super().__init__(naad.P, naad.T, opties)
        self.naad = naad

    def toets(self, punt, as_, r_gat, diepte, cellen):
        if not self.naad.binnen(punt[0], punt[1]) or self.naad.helling(punt) > MAX_HEL:
            return False
        return super().toets(self.naad.op(punt), as_, r_gat, diepte, cellen)

    def voeg_toe(self, punt, as_, r_gat, diepte, cellen):
        super().voeg_toe(self.naad.op(punt), as_, r_gat, diepte, cellen)

    def nummer_past(self, punt, as_, breed, h, diepte, richting=None, buursnedes=()):
        n = as_vec(as_)
        lang = Vector(richting) if richting else as_vec((as_ + 1) % 3)
        dwars = n.cross(lang)
        for a in np.linspace(-0.5, 0.5, 7):
            for b in np.linspace(-0.5, 0.5, 4):
                p = punt + lang * float(a * breed) + dwars * float(b * h)
                if not self.naad.binnen(p[0], p[1]) or self.naad.helling(p) > MAX_HEL_NR:
                    return False
                p = self.naad.op(p)
                for teken in (1.0, -1.0):
                    hit = self.bvh.ray_cast(p, n * teken)
                    if hit[0] is None or hit[3] < diepte + NUMMER_BODEM_MM:
                        return False
        return True
