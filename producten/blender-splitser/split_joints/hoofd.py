"""Where is the head? A cut through a face is the first thing a buyer sees, so Clean cuts stays out of it when the bed
leaves room (schoon.py). Only the shape counts, no rig: a head is a compact lump at the top of the model, on a
narrower neck, or, without a neck (a hood, a robot), right on top of shoulders that are much wider. No lump like that
(a vase, a sword, a helmet): None, and the cuts go where they went before.
numpy only, no bpy, so test_logica checks it without Blender."""
import numpy as np

from .doorsnede import samen

VOXELS = 64           # along the longest side: enough for a neck, and quick
HOOG = (0.05, 0.50)   # height of a head as a share of the model (big heads on small figures too)
NEK = 0.88            # the neck is at most this share of the widest layer of the head
SCHOUDER = 2.0        # no neck: the shoulders are at least this many times as wide as the head
RANK = 1.9            # a head is at most this many times as long as it is wide, in any direction
RANK_PLAT = 2.5       # without a neck the lump starts higher up, so it looks flatter
KERN = 0.10           # a cut this far inside the box of the head (share of its size) still only takes the edge


def zoek(punten, driehoeken):
    """(lo, hi) in mm of the head as two arrays, or None. Z is up."""
    from .schoon import voxels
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
    beste = None
    for k in range(int(nz * (1.0 - HOOG[1])), nz - max(3, int(nz * HOOG[0]))):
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
    """True when a cut on this axis goes through the head, not just past its edge or through the neck."""
    if hoofd is None:
        return False
    lo, hi = hoofd[0][as_], hoofd[1][as_]
    rand = KERN * (hi - lo)
    return bool(lo + rand < pos < hi - rand)
