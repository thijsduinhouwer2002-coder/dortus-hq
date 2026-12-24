# SPDX-License-Identifier: GPL-3.0-or-later
"""2D work on the cut: find the outline of a slice, also when the model is open or in loose parts."""
import numpy as np


def slice_segments(verts, tris, eps):
    """Segments (n, 2, 2) where triangles cross the plane z = 0."""
    z = verts[:, 2].copy()
    z[np.abs(z) < eps] = eps
    s = z[tris] > 0
    n = s.sum(1)
    hit = (n == 1) | (n == 2)
    t, s = tris[hit], s[hit]
    if not len(t):
        return np.zeros((0, 2, 2))
    lone = np.where(s.sum(1) == 1, s.argmax(1), (~s).argmax(1))
    r = np.arange(len(t))
    a, b, c = t[r, lone], t[r, (lone + 1) % 3], t[r, (lone + 2) % 3]

    def cross(i, j):
        f = z[i] / (z[i] - z[j])
        return verts[i, :2] + (verts[j, :2] - verts[i, :2]) * f[:, None]
    return np.stack([cross(a, b), cross(a, c)], 1)


def dilate(m, n=1):
    for _ in range(n):
        o = m.copy()
        o[1:] |= m[:-1]
        o[:-1] |= m[1:]
        o[:, 1:] |= m[:, :-1]
        o[:, :-1] |= m[:, 1:]
        m = o
    return m


def erode(m, n=1):
    return ~dilate(~m, n)


def flood(free, seed):
    """Everything in free that can be reached from seed."""
    cur = seed & free
    while True:
        new = cur
        for _ in range(8):
            new = dilate(new) & free
        if (new == cur).all():
            return cur
        cur = new


class Slice:
    """Filled raster of a slice. mask[ix, iy]; cell centre = lo + (i + .5) * px."""

    def __init__(self, segs, res=200):
        self.ok = False
        if len(segs) < 3:
            return
        lo, hi = segs.min((0, 1)), segs.max((0, 1))
        size = (hi - lo).max()
        if size <= 0:
            return
        pad = 10
        self.px = px = size / res
        self.lo = lo - pad * px
        shape = np.ceil((hi - lo) / px).astype(int) + 2 * pad
        d = segs[:, 1] - segs[:, 0]
        steps = np.maximum(np.ceil(np.abs(d).max(1) / px * 1.6).astype(int), 1)
        rep = np.repeat(np.arange(len(segs)), steps + 1)
        start = np.concatenate([[0], np.cumsum(steps + 1)[:-1]])
        f = (np.arange(len(rep)) - start[rep]) / steps[rep]
        p = segs[rep, 0] + d[rep] * f[:, None]
        ij = np.clip(((p - self.lo) / px).astype(int), 0, shape - 1)
        line = np.zeros(shape, bool)
        line[ij[:, 0], ij[:, 1]] = True
        best = None
        for close in (1, 4, 8):          # close small gaps first, larger ones only when it pays off
            wall = dilate(line, close)
            border = np.zeros_like(wall)
            border[0] = border[-1] = border[:, 0] = border[:, -1] = True
            full = erode(~flood(~wall, border), close)
            if best is None or full.sum() > best.sum() * 1.6:
                best = full
        self.mask = erode(best | line, 0)
        self.ok = self.mask.sum() > 12

    def area(self):
        return float(self.mask.sum()) * self.px ** 2

    def largest(self):
        """Keep only the biggest island."""
        left, best = self.mask.copy(), None
        while left.any():
            seed = np.zeros_like(left)
            seed[np.unravel_index(left.argmax(), left.shape)] = True
            isl = flood(left, seed)
            left &= ~isl
            if best is None or isl.sum() > best.sum():
                best = isl
            if best.sum() >= left.sum():
                break
        self.mask = best
        return self

    def solid(self):
        """How much of its own box the slice fills: 1 for a square, little for a U or a ring of posts."""
        x, y = self.mask.any(1), self.mask.any(0)
        nx, ny = len(x) - x.argmax() - x[::-1].argmax(), len(y) - y.argmax() - y[::-1].argmax()
        return float(self.mask.sum()) / (nx * ny)

    def near(self, pts, cells):
        """True for points in the slice, or at most so many cells next to it."""
        m = dilate(self.mask, cells)
        ij = np.floor((pts - self.lo) / self.px).astype(int)
        ok = ((ij >= 0) & (ij < m.shape)).all(1)
        ij = np.clip(ij, 0, np.array(m.shape) - 1)
        return ok & m[ij[:, 0], ij[:, 1]]

    def points(self, n, seed=0):
        ij = np.argwhere(self.mask)
        r = np.random.default_rng(seed)
        ij = ij[r.permutation(len(ij))[:n]]
        return self.lo + (ij + .5) * self.px

    def contour(self, spacing, inset=0.0):
        """Smooth closed outline, counter clockwise, evenly spaced points."""
        m = self.mask.astype(float)
        for _ in range(2):
            q = np.pad(m, 1)
            m = (q[1:-1, 1:-1] * 4 + q[:-2, 1:-1] + q[2:, 1:-1] + q[1:-1, :-2] + q[1:-1, 2:]) / 8
        loops = trace(m, .5)
        if not loops:
            return None
        p = max(loops, key=lambda q: abs(poly_area(q)))
        p = self.lo + (p + .5) * self.px
        if poly_area(p) < 0:
            p = p[::-1]
        p = resample(p, spacing)
        for _ in range(1):
            p = p * .5 + (np.roll(p, 1, 0) + np.roll(p, -1, 0)) * .25
        if inset:
            p = p - normals2(p) * inset
        return p


def trace(f, lvl):
    """Marching squares, returns closed loops of index coordinates."""
    a, b, c, d = f[:-1, :-1] > lvl, f[1:, :-1] > lvl, f[1:, 1:] > lvl, f[:-1, 1:] > lvl
    code = a * 1 + b * 2 + c * 4 + d * 8
    table = {1: [(3, 0)], 2: [(0, 1)], 3: [(3, 1)], 4: [(1, 2)], 5: [(3, 0), (1, 2)], 6: [(0, 2)], 7: [(3, 2)],
             8: [(2, 3)], 9: [(2, 0)], 10: [(0, 1), (2, 3)], 11: [(2, 1)], 12: [(1, 3)], 13: [(1, 0)], 14: [(0, 3)]}

    def key(i, j, e):
        return ((i, j, 0), (i + 1, j, 1), (i, j + 1, 0), (i, j, 1))[e]
    nxt = {}
    for i, j in np.argwhere((code > 0) & (code < 15)):
        for s, t in table[int(code[i, j])]:
            nxt[key(i, j, s)] = key(i, j, t)
    loops = []
    while nxt:
        s, k = nxt.popitem()
        loop = [s]
        while k in nxt:
            loop.append(k)
            k = nxt.pop(k)
        if len(loop) < 8:
            continue
        pts = []
        for i, j, ax in loop:
            i2, j2 = (i + 1, j) if ax == 0 else (i, j + 1)
            u, v = f[i, j], f[i2, j2]
            t = (lvl - u) / (v - u) if v != u else .5
            pts.append((i + (i2 - i) * t, j + (j2 - j) * t))
        loops.append(np.array(pts))
    return loops


def poly_area(p):
    q = np.roll(p, -1, 0)
    return float((p[:, 0] * q[:, 1] - q[:, 0] * p[:, 1]).sum() / 2)


def resample(p, spacing):
    q = np.vstack([p, p[:1]])
    s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))])
    n = int(np.clip(round(s[-1] / spacing), 24, 260))
    t = np.linspace(0, s[-1], n, endpoint=False)
    return np.stack([np.interp(t, s, q[:, k]) for k in (0, 1)], 1)


def normals2(p):
    t = np.roll(p, -1, 0) - np.roll(p, 1, 0)
    n = np.stack([t[:, 1], -t[:, 0]], 1)
    return n / np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-12)


def inside(poly, pts):
    x, y = pts[:, 0:1], pts[:, 1:2]
    a, b = poly, np.roll(poly, -1, 0)
    up = (a[:, 1] > y) != (b[:, 1] > y)
    dy = np.where(b[:, 1] == a[:, 1], 1e-12, b[:, 1] - a[:, 1])
    return ((up & (x < (b[:, 0] - a[:, 0]) * (y - a[:, 1]) / dy + a[:, 0])).sum(1) % 2).astype(bool)


def dist_to(poly, pts):
    a, b = poly[None], np.roll(poly, -1, 0)[None]
    d = b - a
    q = pts[:, None]
    t = np.clip(((q - a) * d).sum(2) / np.maximum((d * d).sum(2), 1e-18), 0, 1)
    return np.linalg.norm(q - a - d * t[..., None], axis=2).min(1)


def scatter(co, tris, step):
    """Points spread over triangles, at most step apart. Returns points and their triangle."""
    p = co[tris]
    long = np.linalg.norm(p - np.roll(p, 1, 1), axis=2).max(1)
    n = np.clip(np.ceil(long / step).astype(int), 1, 200)
    out, idx = [], []
    for k in np.unique(n):
        i, j = np.meshgrid(np.arange(k + 1), np.arange(k + 1), indexing='ij')
        keep = i + j <= k
        a, b = i[keep] / k, j[keep] / k
        t = np.flatnonzero(n == k)
        q = p[t]
        out.append((q[:, None, 0] * (1 - a - b)[None, :, None] + q[:, None, 1] * a[None, :, None] + q[:, None, 2] * b[None, :, None]).reshape(-1, 3))
        idx.append(np.repeat(t, len(a)))
    return np.vstack(out), np.concatenate(idx)


def one_key(k):
    """One whole number for each row, the same for equal rows."""
    k = k - k.min(0)
    out = np.zeros(len(k), np.int64)
    for c, size in zip(k.T, k.max(0) + 1):
        out = np.unique(out * size + c, return_inverse=True)[1].ravel() if size > 2 ** 20 else out * size + c
    return np.unique(out, return_inverse=True)[1].ravel()
