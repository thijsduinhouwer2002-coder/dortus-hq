"""Clean cuts: move the planned cuts to a better spot, inside the room the bed leaves (numpy, no bpy).

plan.py spreads the cuts evenly, so a cut can land anywhere: through a hand, or just through the tips of two
ears. Test on 150 models (25 dec 2026): in 69 of them a "piece" was really a few loose chunks. A model of
400 mm on a 256 mm bed leaves more than 100 mm to choose from. Here the model becomes a small voxel grid;
per possible plane we know the cut area, the number of separate faces and the length of the seam, and per set of
cuts the number of loose chunks. The number of cuts per axis stays what plan.py chose, every cell still fits."""
import itertools

import numpy as np

from .doorsnede import samen
from .printers import past

VOXELS = 112        # along the longest side
MAX_VOXELS = 6e6    # a thin model gets smaller voxels, as long as its box holds no more than this
MIN_DIKTE = 2.5     # the average wall must be this many voxels, else the count of loose chunks is noise
SPELING_MM = 0.05   # room for the small shift of splitsen.SCHUIF_MM
MIN_PLAK_MM = 20.0  # never plan a slab thinner than this (or than a quarter of the even slab)
KANDIDATEN = 7      # per cut: this many promising planes get the full count of loose chunks
MIN_WINST = 0.05    # a cut only moves when the price drops by this much: a loose chunk costs 1.0, and the whole cut
#                     area of the even plan 1.0. A dome cut a little beside its middle gains nothing worth it.
SCHERF_MM3 = 2000.0  # a chunk this small counts double: no room for a pin, and easy to lose
DUN_MM3 = 4000.0    # a part smaller than this (a cube of 16 mm) is a sliver nobody wants to print
LOS_DEEL = 0.02     # a part from this share of the model (and SCHERF_MM3) has to hold a connector (Model.zonder)
W_BROK, W_VLAK, W_NAAD, W_EILAND, W_AFSTAND = 1.0, 1.0, 0.5, 0.25, 0.15


def voxels(punten, driehoeken, n=VOXELS, doos=None):
    """(solid[z, y, x], lo, h): voxel middles inside the mesh (winding number, so parts that pass through each
    other count as solid). Without Python loops: every triangle gives a segment per layer, every segment a
    crossing per row, and a running sum along x tells inside from outside.
    doos: (lo, hi, h), only the voxels of this box, h mm each (naad.py); the mesh may go on past it."""
    v = np.asarray(punten, dtype=np.float64).reshape(-1, 3)
    f = np.asarray(driehoeken, dtype=np.int64).reshape(-1, 3)
    lo, hi = v.min(axis=0), v.max(axis=0)
    h = max(float((hi - lo).max()) / n, 1e-9)
    if doos is not None:
        lo, hi, h = np.asarray(doos[0], dtype=np.float64), np.asarray(doos[1], dtype=np.float64), float(doos[2])
    nx, ny, nz = (max(1, int(np.ceil((hi[a] - lo[a]) / h - 1e-9))) for a in range(3))
    # middles a hair off the round positions, so no point lies exactly on a layer or row
    q = (v - lo) / h - 0.5 - np.array([0.0, 0.00137, 0.00171])
    t = q[f]
    z = t[:, :, 2]
    k0 = np.maximum(np.ceil(z.min(axis=1)), 0).astype(np.int64)
    k1 = np.minimum(np.floor(z.max(axis=1)), nz - 1).astype(np.int64)
    aantal = np.maximum(k1 - k0 + 1, 0)
    som = np.zeros((nz, ny, nx + 1), dtype=np.int32)
    wie = np.repeat(np.arange(len(f)), aantal)
    if len(wie) == 0:
        return som[:, :, :nx] > 0, lo, h
    laag = k0[wie] + np.arange(len(wie)) - np.repeat(np.cumsum(aantal) - aantal, aantal)
    d = z[wie] - laag[:, None]
    boven = d > 0
    alleen = np.where((boven.sum(axis=1) == 1)[:, None], boven, ~boven)
    goed = alleen.sum(axis=1) == 1
    wie, laag, d, boven, alleen = wie[goed], laag[goed], d[goed], boven[goed], alleen[goed]
    k = np.argmax(alleen, axis=1)
    rij = np.arange(len(wie))
    pa, pb, pc = (t[wie, (k + i) % 3] for i in range(3))
    da, db, dc = (d[rij, (k + i) % 3] for i in range(3))
    p1 = pa[:, :2] + (pb - pa)[:, :2] * (da / (da - db))[:, None]
    p2 = pa[:, :2] + (pc - pa)[:, :2] * (da / (da - dc))[:, None]
    # the lone corner above or below decides which way the segment runs around the solid
    om = ~boven[rij, k]
    p1[om], p2[om] = p2[om].copy(), p1[om].copy()
    y0, y1 = p1[:, 1], p2[:, 1]
    j0 = np.maximum(np.floor(np.minimum(y0, y1)) + 1, 0).astype(np.int64)
    j1 = np.minimum(np.floor(np.maximum(y0, y1)), ny - 1).astype(np.int64)
    aantal = np.maximum(j1 - j0 + 1, 0)
    s = np.repeat(np.arange(len(j0)), aantal)
    if len(s) == 0:
        return som[:, :, :nx] > 0, lo, h
    j = j0[s] + np.arange(len(s)) - np.repeat(np.cumsum(aantal) - aantal, aantal)
    x = p1[s, 0] + (p2[s, 0] - p1[s, 0]) * (j - y0[s]) / (y1[s] - y0[s])
    i = np.clip(np.floor(x) + 1, 0, nx).astype(np.int64)
    teken = np.where(y1[s] > y0[s], 1, -1)
    np.add.at(som, (laag[s], j, i), teken)
    return np.cumsum(som, axis=2)[:, :, :nx] != 0, lo, h


def _paren(nr, as_):
    """Pairs of solid voxels next to each other along this array axis."""
    a = np.moveaxis(nr, as_, 0)
    x, y = a[:-1].ravel(), a[1:].ravel()
    m = (x >= 0) & (y >= 0)
    return x[m], y[m]


class Model:
    """The voxel model with, per axis (0, 1, 2 = x, y, z) and per layer, area, seam length and separate faces."""

    def __init__(self, punten, driehoeken, n=VOXELS):
        self.vol, self.lo, self.h = voxels(punten, driehoeken, n)
        self.nr = np.full(self.vol.shape, -1, dtype=np.int64)
        self.n = int(self.vol.sum())
        self.nr[self.vol] = np.arange(self.n)
        plek = np.nonzero(self.vol)
        self.plek = [plek[2 - a] for a in range(3)]  # voxel index along x, y, z
        self.paren = [_paren(self.nr, 2 - a) for a in range(3)]
        self.vlak, self.naad, self.eiland = [], [], []
        for a in range(3):
            lagen = self.vol.shape[2 - a]
            self.vlak.append(np.bincount(self.plek[a], minlength=lagen) * self.h ** 2)
            u, w = (self.paren[b] for b in range(3) if b != a)
            binnen = np.bincount(self.plek[a][np.concatenate([u[0], w[0]])], minlength=lagen)
            self.naad.append((4 * np.bincount(self.plek[a], minlength=lagen) - 2 * binnen) * self.h)
            lab = samen(self.n, np.concatenate([u[0], w[0]]), np.concatenate([u[1], w[1]]))
            self.eiland.append(np.bincount(self.plek[a][np.unique(lab)], minlength=lagen) if self.n
                               else np.zeros(lagen, dtype=np.int64))

    def laag(self, as_, pos):
        """Layer whose middle is nearest to a plane."""
        return int(np.clip(round((pos - self.lo[as_]) / self.h - 0.5), 0, len(self.vlak[as_]) - 1))

    def _cel(self, grenzen):
        """Per solid voxel the number of its grid cell."""
        nr = 0
        for as_ in range(3):
            midden = self.lo[as_] + (np.arange(len(self.vlak[as_])) + 0.5) * self.h
            plak = np.searchsorted(np.asarray(grenzen[as_], dtype=np.float64), midden)
            nr = nr * (len(grenzen[as_]) + 1) + plak[self.plek[as_]]
        return nr

    def _brok(self, grenzen):
        """Per solid voxel the number of the chunk it is in when the model is cut on these planes."""
        cel = self._cel(grenzen)
        a, b = [], []
        for x, y in self.paren:
            heel = cel[x] == cel[y]
            a.append(x[heel])
            b.append(y[heel])
        return samen(self.n, np.concatenate(a), np.concatenate(b))

    def _tel(self, nr, klein):
        inhoud = np.bincount(nr, minlength=1) * self.h ** 3
        inhoud = inhoud[inhoud > 0]
        return len(inhoud), int(np.count_nonzero(inhoud < klein))

    def cellen(self, grenzen):
        """(cells of the grid with part of the model, how many of them hold less than DUN_MM3)."""
        return self._tel(self._cel(grenzen), DUN_MM3)

    def brokken(self, grenzen):
        """(number of loose chunks, how many of them are slivers under SCHERF_MM3) when the model is cut on these planes (per axis the sorted positions)."""
        return self._tel(self._brok(grenzen), SCHERF_MM3)

    def zonder(self, grenzen, plekken, schillen):
        """How many parts of some size (LOS_DEEL) hold no connector at all. plekken: [(axis, place in mm)] of the connectors."""
        nr = self._cel(grenzen) if schillen else self._brok(grenzen)
        vast = set()
        for as_, p in plekken:
            for kant in (-0.75, 0.75):  # the solid voxel on both sides of the cut
                k = [int(np.clip((p[a] + kant * self.h * (a == as_) - self.lo[a]) / self.h, 0, self.vol.shape[2 - a] - 1)) for a in range(3)]
                i = self.nr[k[2], k[1], k[0]]
                if i >= 0:
                    vast.add(int(nr[i]))
        groot = np.nonzero(np.bincount(nr, minlength=1) * self.h ** 3 >= max(SCHERF_MM3, LOS_DEEL * self.n * self.h ** 3))[0]
        return sum(1 for x in groot if int(x) not in vast)


def fijnheid(punten, driehoeken):
    """Voxels along the longest side for this model, or None when its wall is too thin to judge (a helmet of
    2 mm): then the even cuts stay. The average wall is twice the volume over the surface."""
    v = np.asarray(punten, dtype=np.float64).reshape(-1, 3)
    p = v[np.asarray(driehoeken, dtype=np.int64).reshape(-1, 3)] - v.mean(axis=0)
    kruis = np.cross(p[:, 1] - p[:, 0], p[:, 2] - p[:, 0])
    dikte = abs(float(np.einsum("ij,ij->", p[:, 0], kruis))) / 3.0 / max(float(np.linalg.norm(kruis, axis=1).sum()) / 2.0, 1e-9)
    maat = v.max(axis=0) - v.min(axis=0)
    lang = float(maat.max())
    n = max(float(VOXELS), MIN_DIKTE * lang / max(dikte, 1e-9))
    return n if n == VOXELS or float(np.prod(np.ceil(maat * n / lang))) <= MAX_VOXELS else None


def ruimte(cel, n, bed):
    """Longest slab per axis so that every cell still fits the bed: the way to lay the bed along the axes that
    leaves the most room on the axes with a cut. A piece that fits the way the model stands goes first."""
    beste = None
    staand = [(bed[0], bed[1], bed[2]), (bed[1], bed[0], bed[2])]
    for perm in staand + sorted(set(itertools.permutations(bed)) - set(staand)):
        if any(c > b + 1e-6 for c, b in zip(cel, perm)):
            continue
        if beste is not None and perm not in staand and beste[1] in staand:
            break
        over = sum(b / c - 1.0 for c, b, k in zip(cel, perm, n) if k > 1)
        if beste is None or over > beste[0]:
            beste = (over, perm)
    return beste[1] if beste else tuple(cel)


def _marge(nu, as_, j, lo, hi, cel, lang):
    """(from, to): where cut j on this axis can go, so that the slabs on both sides stay thick enough and fit."""
    dun = min(max(MIN_PLAK_MM, 0.25 * cel[as_]), cel[as_])
    links = nu[as_][j - 1] if j else lo[as_]
    rechts = nu[as_][j + 1] if j + 1 < len(nu[as_]) else hi[as_]
    return max(links + dun, rechts - lang[as_]), min(rechts - dun, links + lang[as_])


def _verspreid(plek, kosten, h):
    """The KANDIDATEN cheapest places, cheap ones first and not all next to each other."""
    gekozen = []
    for x in np.argsort(kosten, kind="stable"):
        if all(abs(plek[x] - plek[y]) > 2.5 * h for y in gekozen):
            gekozen.append(int(x))
        if len(gekozen) == KANDIDATEN:
            break
    return gekozen


def verschuif(punten, driehoeken, uit, bed, verbindt=None):
    """Better positions for the cuts of a plan.maak result. Returns per axis the sorted positions (mm), or None
    when there is nothing to choose. verbindt (verbindt.Verbindt) adds the price of cuts without room for a pin."""
    n, cel = uit["n"], uit["cel"]
    lo, hi = uit["lo"], uit["hi"]
    if max(n) < 2:
        return None
    lang = [r - SPELING_MM for r in ruimte(cel, n, bed)]
    fijn = fijnheid(punten, driehoeken)
    if fijn is None:
        return None
    m = Model(punten, driehoeken, fijn)
    if m.n == 0:
        return None
    nu = [sorted(p for a, p in uit["snedes"] if a == as_) for as_ in range(3)]
    ref_vlak = max(sum(m.vlak[a][m.laag(a, p)] for a in range(3) for p in nu[a]), m.h ** 2)
    ref_naad = max(sum(m.naad[a][m.laag(a, p)] for a in range(3) for p in nu[a]), m.h)

    def los(as_, p, even):
        """Price of one plane, without the loose chunks."""
        k = m.laag(as_, p)
        return (W_VLAK * m.vlak[as_][k] / ref_vlak + W_NAAD * m.naad[as_][k] / ref_naad
                + W_EILAND * max(m.eiland[as_][k] - 1, 0) + W_AFSTAND * abs(p - even) / cel[as_])

    even = [list(g) for g in nu]

    def prijs(grenzen):
        return W_BROK * sum(m.brokken(grenzen)) + sum(los(a, p, e) for a in range(3) for p, e in zip(grenzen[a], even[a]))

    def leeg(grenzen, genoeg=float("inf")):
        return verbindt.prijs(grenzen, genoeg) if verbindt is not None else 0.0

    beste = prijs(nu) + leeg(nu)
    for _ronde in range(2):
        voor = beste
        for as_ in range(3):
            for j in range(len(nu[as_])):
                van, tot = _marge(nu, as_, j, lo, hi, cel, lang)
                k = np.arange(len(m.vlak[as_]))
                plek = m.lo[as_] + (k + 0.5) * m.h
                plek = plek[(plek >= van) & (plek <= tot)]
                if len(plek) == 0:
                    continue
                kosten = np.array([los(as_, p, even[as_][j]) for p in plek])
                stap = None
                for x in _verspreid(plek, kosten, m.h):
                    proef = [list(g) for g in nu]
                    proef[as_][j] = float(plek[x])
                    p = prijs(proef)
                    if p < beste - MIN_WINST and (stap is None or p < stap[0]):
                        p += leeg(proef, min(beste - MIN_WINST, stap[0] if stap else beste) - p)  # slower, so only for a cut that is worth it
                    if p < beste - MIN_WINST and (stap is None or p < stap[0]):
                        stap = (p, proef)
                if stap is not None:
                    beste, nu = stap
        if beste > voor - 1e-6:
            break
    for as_ in range(3):  # belt and braces: every slab within the room
        rand = [lo[as_]] + nu[as_] + [hi[as_]]
        if max(b - a for a, b in zip(rand, rand[1:])) > max(lang[as_], cel[as_]) + 1e-6:
            return None
    if verbindt is not None and nu != even:  # never fewer joined faces than with the even cuts
        (n_nu, leeg_nu), (n_even, leeg_even) = verbindt.aantal(nu), verbindt.aantal(even)
        if leeg_nu > leeg_even or n_nu == 0 < n_even:
            return None
    grootste = [max(b - a for a, b in zip(r, r[1:])) for r in ([lo[a]] + nu[a] + [hi[a]] for a in range(3))]
    return nu if past(grootste, bed) else None
