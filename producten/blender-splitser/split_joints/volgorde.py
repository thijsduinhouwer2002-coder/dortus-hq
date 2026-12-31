"""Piece numbers as build order (issue #511): every next number touches a piece with a lower one. That is not yet a way to
glue them (a part can have pins in two directions): lijmstappen gives that.

Pure numpy, no bpy, so test_logica.py can test it without Blender.
Before: numbers went bottom to top, row by row (z, y, x). A hanging part (arm, hook, tail) then got a low
number while it only touches a piece with a higher one. Now: breadth-first over the pairs that really share a
cut face, starting at the lowest piece; ties as before on the lowest (z, y, x).
"""
import json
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


def _samen(groepen, pijlen, hinder):
    """Joins the groups (sets of parts) two by two along one axis. pijlen: (low part, high part) of the joints there.
    hinder: (low, high) of parts that do not touch but are in each other's way on that axis (a post under a roof).
    Two groups may join when no third one has to go in between: then all their pins point the same way and nothing is
    shut in. Returns (steps, groups that are left: one for every loose bunch), or None when they hold each other."""
    groepen, uit = [set(g) for g in groepen], []
    while True:
        waar = {k: i for i, g in enumerate(groepen) for k in g}
        naar = {}
        for a, b in (*pijlen, *hinder):
            if waar[a] != waar[b]:
                naar.setdefault(waar[a], set()).add(waar[b])
        raakt = {(waar[a], waar[b]) for a, b in pijlen if waar[a] != waar[b]}
        if not raakt:
            return uit, groepen

        def bereikt(start, doel):
            """True when doel can be reached from start with a stop in between."""
            gezien, rij = set(), [x for x in naar.get(start, ()) if x != doel]
            while rij:
                x = rij.pop()
                if x == doel:
                    return True
                if x not in gezien:
                    gezien.add(x)
                    rij += naar.get(x, ())
            return False

        paren = [(i, j) for i, j in raakt if i not in naar.get(j, ()) and not bereikt(i, j) and not bereikt(j, i)]
        if not paren:
            return None
        i, j = min(paren, key=lambda p: (len(groepen[p[0]]) + len(groepen[p[1]]), min(groepen[p[0]] | groepen[p[1]])))
        a, b = sorted((groepen[i], groepen[j]), key=min)
        uit.append((sorted(a), sorted(b)))
        groepen = [g for k, g in enumerate(groepen) if k not in (i, j)] + [a | b]


def lijmstappen(delen, randen, hinder=(), _al=None):
    """How to put the parts together: [(parts of one half, parts of the other half)], in order. Every step is one straight
    move along one axis, so all pins in it point the same way. Part by part in number order can't always be done: the
    fourth part of a 2 x 2 split has pins to the side and to the bottom at once (31 dec 2026).
    randen: (lower part, higher part, axis) per joint; hinder: the same for parts that only pass each other on that axis
    (brokken.hinder). None when there is no such order."""
    delen, _al = frozenset(delen), {} if _al is None else _al
    if delen not in _al:
        _al[delen] = _lijmstappen(delen, *({r for r in rij if r[0] in delen and r[1] in delen} for rij in (randen, hinder)), _al)
    return _al[delen]


def _lijmstappen(delen, randen, hinder, al):
    if len(delen) < 2 or not randen:
        return []
    for as_ in (2, 1, 0):
        ouder = {k: k for k in delen}

        def wortel(k):
            while ouder[k] != k:
                ouder[k] = ouder[ouder[k]]
                k = ouder[k]
            return k

        for a, b, x in randen:
            if x != as_:
                ouder[wortel(a)] = wortel(b)
        groepen = {}
        for k in delen:
            groepen.setdefault(wortel(k), set()).add(k)
        if len(groepen) < 2 or not any(x == as_ for _a, _b, x in randen):
            continue
        eerst = [lijmstappen(g, randen, hinder, al) for g in sorted(groepen.values(), key=min)]
        if None in eerst:
            continue
        rest = _samen(groepen.values(), *([(a, b) for a, b, x in rij if x == as_] for rij in (randen, hinder)))
        if rest is not None:
            return sum(eerst, []) + rest[0]
    return None


def nummers(scene):
    """All part numbers the last split gave out, also of parts that are gone."""
    return [int(k) for paar in json.loads(scene.get("sj_buren") or "[]") for k in paar] + \
           [int(k) for stap in json.loads(scene.get("sj_stappen") or "null") or [] for h in stap for k in h]


def lees(scene):
    """The stored steps, or [] when a part in them is gone. A part that touches nothing is in the scene, not in the steps."""
    try:
        stappen = json.loads(scene.get("sj_stappen") or "null") or []
    except ValueError:
        return []
    er = {int(o["sj_stuk"]) for o in scene.objects if o.get("sj_stuk")}
    return stappen if {k for stap in stappen for h in stap for k in h} <= er else []


def na_vrije_snede(stappen, deel, nieuw):
    """The steps after a free cut took part nieuw off part deel: first those two, then everything as before."""
    if stappen is None:
        return None
    return [([deel], [nieuw])] + [tuple(sorted([*h, nieuw]) if deel in h else list(h) for h in stap) for stap in stappen]
