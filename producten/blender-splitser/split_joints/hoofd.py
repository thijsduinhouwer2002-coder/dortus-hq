"""Where is the head? A cut through a face is the first thing a buyer sees, so Clean cuts stays out of it when the bed
leaves room (uit_hoofd.py). Only the shape counts, no rig: a head is a compact lump at the top of the model, on a
narrower neck, or, without a neck (a hood, a robot), right on top of shoulders that are much wider. Other things look
like that too (a pawn, a lamp, the knob on a lid): then the cuts stay out of that knob, which does no harm, because
plan.maak only takes a few more parts or glued joints for it. A thin shell, like a helmet, has no head: None.
numpy only, no bpy, so test_logica checks it without Blender."""
import numpy as np

from .doorsnede import samen

VOXELS = 64           # along the longest side: enough for a neck, and quick
HOOG = (0.05, 0.50)   # height of a head as a share of the model (big heads on small figures too)
HOOG_BREED = 0.35     # at most this for a model wider than it is high: a big lump on that is a loose head, not a figure
NEK = 0.88            # the neck is at most this share of the widest layer of the head
SCHOUDER = 2.0        # no neck: the shoulders are at least this many times as wide as the head
RANK = 1.9            # a head is at most this many times as long as it is wide, in any direction
RANK_PLAT = 2.5       # without a neck the lump starts higher up, so it looks flatter
KIN = 0.10            # a level cut this low in the head (share of its height) goes through the neck or under the chin
RAND = 0.04           # an upright cut has to stay this far beside the head (share of its width), or it shaves off a slice
MIN_WAND = 0.013      # a wall thinner than this share of the model: a shell


def _wand(punten, driehoeken):
    """Average wall (twice the volume over the surface) as a share of the longest side."""
    v = np.asarray(punten, dtype=np.float64).reshape(-1, 3)
    p = v[np.asarray(driehoeken, dtype=np.int64).reshape(-1, 3)] - v.mean(axis=0)
    kruis = np.cross(p[:, 1] - p[:, 0], p[:, 2] - p[:, 0])
    dik = 2.0 / 3.0 * abs(float(np.einsum("ij,ij->", p[:, 0], kruis))) / max(float(np.linalg.norm(kruis, axis=1).sum()), 1e-9)
    return dik / max(float((v.max(axis=0) - v.min(axis=0)).max()), 1e-9)


def zoek(punten, driehoeken):
    """(lo, hi) in mm of the head as two arrays, or None. Z is up."""
    from .schoon import voxels
    if _wand(punten, driehoeken) < MIN_WAND:
        return None
    vol, lo, h = voxels(punten, driehoeken, VOXELS)
    nz = vol.shape[0]
    n = int(vol.sum())
    if n == 0 or nz < 12:
        return None
    nr = np.full(vol.shape, -1, dtype=np.int64)
    nr[vol] = np.arange(n)  # numbered layer by layer, from the bottom up
    z, y, x = np.nonzero(vol)
    a, b = [], []
    for as_ in range(3):
        m = np.moveaxis(nr, as_, 0)
        p, q = m[:-1].ravel(), m[1:].ravel()
        s = (p >= 0) & (q >= 0)
        a.append(p[s])
        b.append(q[s])
    a, b = np.concatenate(a), np.concatenate(b)
    midden = np.array([np.median(x), np.median(y)])
    breed = np.array([np.ptp(x), np.ptp(y)]) + 1.0
    hoog = HOOG[1] if nz >= breed.max() else HOOG_BREED
    beste = None
    for k in range(int(nz * (1.0 - hoog)), nz - max(3, int(nz * HOOG[0]))):
        eerste = int(np.searchsorted(z, k))  # everything from layer k up
        s = (a >= eerste) & (b >= eerste)
        lab = samen(n - eerste, a[s] - eerste, b[s] - eerste)
        for stuk in np.unique(lab[z[eerste:] == k]):
            wie = np.nonzero(lab == stuk)[0] + eerste
            per_laag = np.bincount(z[wie] - k)
            top = int(np.argmax(per_laag))
            nek = 1.0 - per_laag[0] / per_laag[top]
            # without the thin tips: horns and feathers do not make a head bigger
            doos = np.array([[np.percentile(q[wie], 2), np.percentile(q[wie], 98) + 1] for q in (x, y)] + [[k, np.percentile(z[wie], 98) + 1]])
            maat = doos[:, 1] - doos[:, 0]
            if maat[2] < HOOG[0] * nz or maat.max() > (RANK if nek >= 1.0 - NEK else RANK_PLAT) * maat.min():
                continue
            if np.abs((doos[:2].mean(axis=1) - midden) / breed).max() > 0.25:  # a raised hand or a wing, not a head
                continue
            if nek >= 1.0 - NEK:
                soort = 1
            else:
                onder = (z < k) & (z >= k - 3)
                schouders = max(np.ptp(q[onder]) + 1 for q in (x, y)) if onder.any() else 0
                if schouders < SCHOUDER * maat[:2].max():
                    continue
                soort = 0
            cijfer = (soort, nek if soort else len(wie))
            if beste is None or cijfer > beste[0]:
                beste = (cijfer, doos)
    if beste is None:
        return None
    d = beste[1] * h
    return lo + d[:, 0], lo + d[:, 1]


def raakt(hoofd, as_, pos):
    """True when a cut on this axis takes a part off the head. Through the neck, under the chin, is fine."""
    if hoofd is None:
        return False
    lo, hi = hoofd[0][as_], hoofd[1][as_]
    if as_ == 2:
        return bool(lo + KIN * (hi - lo) < pos < hi)
    rand = RAND * (hi - lo)
    return bool(lo - rand < pos < hi + rand)


def weerszijden(hoofd, as_, posities):
    """These cuts, with the two around the middle of the head just beside it: a start for the search in uit_hoofd.py."""
    lo, hi = hoofd[0][as_], hoofd[1][as_]
    onder = [p for p in posities if p < (lo + hi) / 2]
    boven = [p for p in posities if p >= (lo + hi) / 2]
    rand = 2 * RAND * (hi - lo)
    if as_ == 2 or not onder or not boven:
        return list(posities)
    uit = onder[:-1] + [min(onder[-1], float(lo - rand)), max(boven[0], float(hi + rand))] + boven[1:]
    return uit if all(a < b for a, b in zip(uit, uit[1:])) else list(posities)
