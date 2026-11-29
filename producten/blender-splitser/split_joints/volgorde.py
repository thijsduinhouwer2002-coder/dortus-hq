"""Piece numbers as build order (issue #511): every next number fits onto a piece you already have.

Pure numpy, no bpy, so test_logica.py can test it without Blender.
Before: numbers went bottom to top, row by row (z, y, x). A hanging part (arm, hook, tail) then got a low
number while it only touches a piece with a higher one. Now: breadth-first over the pairs that really share a
cut face, starting at the lowest piece; ties as before on the lowest (z, y, x).
"""
from collections import deque

import numpy as np

from . import doorsnede


def sleutel(ijk):
    return (ijk[2], ijk[1], ijk[0])


def buren(punten, driehoeken, cellen, grenzen):
    """Pairs (ijk_p, ijk_q) of cells with a piece that share a cut face with material on it.

    Same test as verbind_3d.plan_alles (cut lines of the model inside the shared rectangle of the two cells),
    so a pair here is a pair that gets pins or magnets there. cellen: ijk -> (mn, mx) in mm."""
    paren = set()
    for as_ in range(3):
        ua, va = doorsnede.assen(as_)
        for t in range(1, len(grenzen[as_]) - 1):
            segs = doorsnede.snijlijnen(punten, driehoeken, as_, grenzen[as_][t])
            if len(segs) == 0:
                continue
            smin, smax = segs.reshape(-1, 2).min(axis=0), segs.reshape(-1, 2).max(axis=0)
            for ijk_p in cellen:
                if ijk_p[as_] != t - 1:
                    continue
                ijk_q = tuple(t if i == as_ else ijk_p[i] for i in range(3))
                if ijk_q not in cellen:
                    continue
                mn_p, mx_p = cellen[ijk_p]
                rect = (max(mn_p[ua], smin[0]), max(mn_p[va], smin[1]), min(mx_p[ua], smax[0]), min(mx_p[va], smax[1]))
                if rect[2] - rect[0] <= 0 or rect[3] - rect[1] <= 0:
                    continue
                h = min(2.0, max(0.3, max(rect[2] - rect[0], rect[3] - rect[1]) / 150.0))
                _us, _vs, binnen = doorsnede.raster(segs, rect, h)
                if np.any(binnen):
                    paren.add((ijk_p, ijk_q))
    return paren


def bouwvolgorde(cellen, paren):
    """List of all cells in build order: breadth-first over paren from the lowest (z, y, x) cell.

    Neighbours of a piece are taken lowest (z, y, x) first. A loose piece (no cut face with the rest)
    only starts a new group when everything reachable is numbered."""
    naast = {c: [] for c in cellen}
    for p, q in paren:
        if p in naast and q in naast:
            naast[p].append(q)
            naast[q].append(p)
    for c in naast:
        naast[c].sort(key=sleutel)
    gehad, uit = set(), []
    for start in sorted(cellen, key=sleutel):
        if start in gehad:
            continue
        gehad.add(start)
        rij = deque([start])
        while rij:
            c = rij.popleft()
            uit.append(c)
            for b in naast[c]:
                if b not in gehad:
                    gehad.add(b)
                    rij.append(b)
    return uit
