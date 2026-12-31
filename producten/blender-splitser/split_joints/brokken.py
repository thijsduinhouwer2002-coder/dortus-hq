"""One solid part per number.

A grid cell can hold several loose chunks of the model: the body and the tip of an ear, or four separate legs.
Before, they were one "piece" with one number, green, and fell apart after printing (69 of 150 test models,
25 dec 2026). Now every chunk is looked at on its own:
 1. a chunk that fits the bed together with a neighbor stays on that neighbor (no cut there at all);
 2. else it becomes a part of its own, with its own number, pins and color;
 3. a bit that touches no cut was already loose in the model: it stays with the part of its cell, with a note.
Joining is only done when the parts can still be put together: every pin slides in along its own axis, so there
must be an order of straight moves (te_monteren), and nothing may be in the way of that move (vrije_weg). And only
when the joined part can still lie on a cut face, or stand the way the model stands (staat), so Lay parts flat
keeps working."""
from itertools import combinations

import bmesh
import bpy
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree

from .gesloten import foute_randen
from .printers import past
from .doorsnede import samen as samenhang

VLAK_MM = 2e-3      # a point this close to a cut plane lies on it
RAAK_MM = 0.02      # two cut faces this close are the same face
PLAT_DEEL = 0.25    # a joined part keeps a cut face to stand on, at least this much of the biggest it had
KRUIMEL_MM3 = 50.0  # a chunk smaller than this never gets a number of its own
MONSTERS = 800      # points per chunk for the free path


class Brok:
    """One solid chunk in one cell: shells that touch or pass through each other count as one."""

    def __init__(self, ijk, ob, v, f, u):
        self.ijk, self.ob, self.v, self.f, self.u = ijk, ob, v, f, u
        gebruikt = v[np.unique(f)]
        self.lo, self.hi = gebruikt.min(axis=0), gebruikt.max(axis=0)
        self.vol = _volume(v, f)
        self._boom = None

    @property
    def boom(self):
        if self._boom is None:
            self._boom = BVHTree.FromPolygons(self.v.tolist(), self.f.tolist())
        return self._boom

    def kap(self, as_, pos):
        """Triangles of this chunk that lie on the plane."""
        return self.f[np.all(np.abs(self.v[self.f, as_] - pos) < VLAK_MM, axis=1)]


def _volume(v, f):
    if len(f) == 0:
        return 0.0
    p = v[f] - v[f[0, 0]]
    return float(np.einsum("ij,ij->i", p[:, 0], np.cross(p[:, 1], p[:, 2])).sum() / 6.0)


def _oppervlak(v, f):
    p = v[f]
    return np.linalg.norm(np.cross(p[:, 1] - p[:, 0], p[:, 2] - p[:, 0]), axis=1) / 2.0


def lees(ob, u):
    """(points in mm, triangles, polygon of each triangle) of a baked mesh."""
    me = ob.data
    me.calc_loop_triangles()
    v = np.empty(len(me.vertices) * 3)
    me.vertices.foreach_get("co", v)
    f = np.empty(len(me.loop_triangles) * 3, dtype=np.int64)
    me.loop_triangles.foreach_get("vertices", f)
    vlak = np.empty(len(me.loop_triangles), dtype=np.int64)
    me.loop_triangles.foreach_get("polygon_index", vlak)
    return v.reshape(-1, 3) / u, f.reshape(-1, 3), vlak


def schil_per_driehoek(v, f):
    """Shell number (0..n-1) per triangle, joined over shared points."""
    lab = samenhang(len(v), np.concatenate([f[:, 0], f[:, 1]]), np.concatenate([f[:, 1], f[:, 2]]))
    _, nr = np.unique(lab[f[:, 0]], return_inverse=True)
    return nr.reshape(-1)


def _binnen(boom, punt):
    """Point inside a closed shell: odd number of hits along a slanted ray."""
    richting = Vector((0.3127, 0.5391, 0.7821)).normalized()
    p, n = Vector(punt), 0
    for _ in range(500):
        hit = boom.ray_cast(p, richting)
        if hit[0] is None:
            break
        n += 1
        p = hit[0] + richting * 1e-4
    return n % 2 == 1


def punt_binnen(v, f, punt):
    return _binnen(BVHTree.FromPolygons(v[f].reshape(-1, 3).tolist(), np.arange(len(f) * 3).reshape(-1, 3).tolist()), punt)


def _schillen_samen(v, f, nr):
    """Joins shells that pass through each other or lie inside one another (eyes in a head, a hollow): one solid
    for a slicer. Returns a new number per triangle."""
    n = int(nr.max()) + 1
    deel = [f[nr == k] for k in range(n)]
    bomen, kader = [], []
    for d in deel:
        p = v[np.unique(d)]
        kader.append((p.min(axis=0), p.max(axis=0)))
        bomen.append(None)

    def boom(k):
        if bomen[k] is None:
            bomen[k] = BVHTree.FromPolygons(v.tolist(), deel[k].tolist())
        return bomen[k]

    a, b = [], []
    for i in range(n):
        for j in range(i + 1, n):
            if np.any(kader[i][0] > kader[j][1]) or np.any(kader[j][0] > kader[i][1]):
                continue
            if boom(i).overlap(boom(j)) or _binnen(boom(i), v[deel[j][0, 0]]) or _binnen(boom(j), v[deel[i][0, 0]]):
                a.append(i)
                b.append(j)
    lab = samenhang(n, np.array(a, dtype=np.int64), np.array(b, dtype=np.int64))
    _, nieuw = np.unique(lab, return_inverse=True)
    return nieuw.reshape(-1)[nr]


def door_elkaar(v, f):
    """True when separate shells of the model cut through each other (an eye pushed into a head)."""
    nr = schil_per_driehoek(v, f)
    n = int(nr.max()) + 1
    if n < 2:
        return False
    delen = [f[nr == k] for k in range(n)]
    kader = [(v[d].min(axis=(0, 1)), v[d].max(axis=(0, 1))) for d in delen]
    bomen = {}
    for i in range(n):
        for j in range(i + 1, n):
            if np.any(kader[i][0] > kader[j][1]) or np.any(kader[j][0] > kader[i][1]):
                continue
            for k in (i, j):
                if k not in bomen:
                    bomen[k] = BVHTree.FromPolygons(v[delen[k]].reshape(-1, 3).tolist(),
                                                    np.arange(len(delen[k]) * 3).reshape(-1, 3).tolist())
            if bomen[i].overlap(bomen[j]):
                return True
    return False


def schil_kwijt(v, f, v2, f2):
    """True when a shell of the model (v, f) is gone from its cleaned copy (v2, f2): points of that shell that lie
    outside every other shell must still be on the skin of the copy."""
    nr = schil_per_driehoek(v, f)
    n = int(nr.max()) + 1
    huid = BVHTree.FromPolygons(v2.tolist(), f2.tolist())
    bomen = [BVHTree.FromPolygons(v[d].reshape(-1, 3).tolist(), np.arange(len(d) * 3).reshape(-1, 3).tolist())
             for d in (f[nr == k] for k in range(n))]
    kader = [(v[d].min(axis=(0, 1)), v[d].max(axis=(0, 1))) for d in (f[nr == k] for k in range(n))]
    for k in range(n):
        idx = np.unique(f[nr == k])
        buiten = weg = 0
        for p in v[idx[np.linspace(0, len(idx) - 1, min(100, len(idx))).astype(np.int64)]]:
            if any(j != k and np.all(p >= kader[j][0]) and np.all(p <= kader[j][1]) and _binnen(bomen[j], p)
                   for j in range(n)):
                continue
            buiten += 1
            weg += huid.find_nearest(Vector(p), 0.05)[0] is None
        if weg > 0.1 * buiten:
            return True
    return False


def _deel_object(ob, vlakken, naam, col):
    """Copy of ob with only these polygons."""
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    houd = np.zeros(len(bm.faces), dtype=bool)
    houd[vlakken] = True
    bm.faces.ensure_lookup_table()
    bmesh.ops.delete(bm, geom=[bm.faces[i] for i in np.flatnonzero(~houd).tolist()], context="FACES")
    me = bpy.data.meshes.new(naam)
    bm.to_mesh(me)
    bm.free()
    uit = bpy.data.objects.new(naam, me)
    col.objects.link(uit)
    return uit


def zoek(ruw, u, hulp):
    """All chunks of the raw cells, biggest first per cell: {ijk: [Brok, ...]}."""
    uit = {}
    for ijk, ob in ruw.items():
        v, f, vlak = lees(ob, u)
        nr = schil_per_driehoek(v, f)
        if nr.max() > 0:
            nr = _schillen_samen(v, f, nr)
        if nr.max() == 0:
            uit[ijk] = [Brok(ijk, ob, v, f, u)]
            continue
        lijst = []
        for k in range(int(nr.max()) + 1):
            deel = _deel_object(ob, np.unique(vlak[nr == k]), "sj_brok", hulp)
            lijst.append(Brok(ijk, deel, *lees(deel, u)[:2], u))
        uit[ijk] = sorted(lijst, key=lambda b: (-abs(b.vol), tuple(b.lo)))
    return uit


class Raak:
    """Which chunks touch each other on which cut plane, and which chunk lies at a point of a cut face."""

    def __init__(self, brokken, grenzen):
        self.brokken, self.grenzen = brokken, grenzen
        self.kappen = {}
        self.paren = {}  # (i, j) with i < j, numbers in self.alle -> {axis: area mm2}
        self.alle = [b for lijst in brokken.values() for b in lijst]
        self.nr = {id(b): i for i, b in enumerate(self.alle)}
        for ijk in brokken:
            for as_ in range(3):
                buur = tuple(x + (a == as_) for a, x in enumerate(ijk))
                if buur in brokken:
                    self._vlak(ijk, buur, as_, grenzen[as_][ijk[as_] + 1])

    def _kap(self, ijk, as_, pos):
        """(tree, owner per triangle, middles, areas) of all chunks of a cell on this plane, or None."""
        sleutel = (ijk, as_, pos)
        if sleutel not in self.kappen:
            punten, drie, van, n = [], [], [], 0
            for b in self.brokken[ijk]:
                k = b.kap(as_, pos)
                if len(k):
                    punten.append(b.v[k].reshape(-1, 3))
                    drie.append(np.arange(len(k) * 3).reshape(-1, 3) + n)
                    van += [self.nr[id(b)]] * len(k)
                    n += len(k) * 3
            if not punten:
                self.kappen[sleutel] = None
            else:
                p, d = np.concatenate(punten), np.concatenate(drie)
                self.kappen[sleutel] = (BVHTree.FromPolygons(p.tolist(), d.tolist()), van,
                                        p[d].mean(axis=1), _oppervlak(p, d))
        return self.kappen[sleutel]

    def _vlak(self, p, q, as_, pos):
        kp, kq = self._kap(p, as_, pos), self._kap(q, as_, pos)
        if kp is None or kq is None:
            return
        som = {}
        for een, ander in ((kp, kq), (kq, kp)):
            tel = {}
            for i in np.argsort(-een[3])[:2000].tolist():
                hit = ander[0].find_nearest(Vector(een[2][i]), RAAK_MM)
                if hit[0] is not None:
                    s = tuple(sorted((een[1][i], ander[1][hit[2]])))
                    tel[s] = tel.get(s, 0.0) + float(een[3][i])
            for s, opp in tel.items():
                som[s] = max(som.get(s, 0.0), opp)
        for s, opp in som.items():
            self.paren.setdefault(s, {})[as_] = opp

    def brok_op(self, ijk, as_, pos, punt):
        """Number of the chunk of this cell whose cut face holds this point (mm), or None."""
        kap = self._kap(ijk, as_, pos)
        if kap is None:
            return None
        hit = kap[0].find_nearest(Vector(punt))
        return None if hit[0] is None else kap[1][hit[2]]


def te_monteren(knopen, randen):
    """True when the parts can be put together with straight moves. randen: (part, part, axis of the pins).
    Along one axis every joint of that axis opens at once: cut the set there and look at both halves."""
    knopen = set(knopen)
    if len(knopen) < 2:
        return True
    randen = [r for r in randen if r[0] in knopen and r[1] in knopen]
    for as_ in (None, 0, 1, 2):  # None: loose groups first
        ouder = {k: k for k in knopen}

        def wortel(k):
            while ouder[k] != k:
                ouder[k] = ouder[ouder[k]]
                k = ouder[k]
            return k

        for a, b, x in randen:
            if as_ is None or x != as_:
                ouder[wortel(a)] = wortel(b)
        groepen = {}
        for k in knopen:
            groepen.setdefault(wortel(k), set()).add(k)
        if len(groepen) > 1:
            return all(te_monteren(g, randen) for g in groepen.values())
    return False


def vrije_weg(brok, ander, as_, teken):
    """True when brok can move along teken * axis without running into ander (same cell)."""
    richting = Vector([float(teken) if a == as_ else 0.0 for a in range(3)])
    for een, doel, r in ((brok, ander, richting), (ander, brok, -richting)):
        idx = np.unique(een.f)
        for p in een.v[idx[np.linspace(0, len(idx) - 1, min(MONSTERS, len(idx))).astype(np.int64)]]:
            if doel.boom.ray_cast(Vector(p) + r * 1e-3, r)[0] is not None:
                return False
    return True


def _plak(a, b, solver, u, hulp):
    """Union of two raw parts that share a cut face, or None when the result is not one clean solid."""
    from .controle import volume_mm3
    from .splitsen import verschil, weg
    uit, _telling = verschil(a, b, solver, "sj_ruw", hulp, u, actie="UNION")
    va, vb = volume_mm3(a, u), volume_mm3(b, u)
    goed = foute_randen(uit.data) == 0 and abs(volume_mm3(uit, u) - va - vb) < 1.0 + 1e-3 * (va + vb)
    if goed:
        schillen = [int(schil_per_driehoek(*lees(o, u)[:2]).max()) + 1 for o in (a, b, uit)]
        goed = schillen[2] < schillen[0] + schillen[1]
    if not goed:
        weg(uit)
        return None
    return uit


class Delen:
    """The parts after joining. ruw: key -> raw object; gewoon: keys that are exactly one whole cell;
    paren: pairs of keys that share a cut face; van(ijk, as_, pos, punt): key of the part at that point."""

    def __init__(self):
        self.ruw, self.cel, self.gewoon, self.paren, self.los = {}, {}, set(), set(), []
        self.alleen = []  # parts that touch no other part
        self.randen = set()   # {(lower part, higher part, axis)} per joint
        self.geplakt = set()  # {(axis, mm)}: cuts that did nothing, all parts stayed together
        self._raak, self._sleutel = None, {}

    def in_cel(self, ijk):
        """Keys of the parts with a chunk in this cell."""
        return sorted({self._sleutel[self._raak.nr[id(b)]] for b in self._raak.brokken[ijk]})

    def van(self, ijk, as_, pos, punt):
        n = self._raak.brok_op(ijk, as_, pos, punt)
        return None if n is None else self._sleutel[n]


def regel(ruw, grenzen, bed, u, hulp, solver, automatisch):
    """Turns the raw cells into solid parts. automatisch: the cuts are ours, so any two parts that fit the bed
    together may stay one. A set {(axis, mm)} (snedes.mag_plakken): only there. All other cuts are kept, only a crumb (KRUIMEL_MM3) next to a bigger part in the same cell stays on its neighbor.
    Returns Delen, or None when every cell already is one solid part and nothing can be joined."""
    brokken = zoek(ruw, u, hulp)
    raak = Raak(brokken, grenzen)
    alle = raak.alle
    groep = {i: [i] for i in range(len(alle))}  # group number -> chunks
    van = list(range(len(alle)))                # chunk -> group number
    ob = {i: b.ob for i, b in enumerate(alle)}
    kader = {i: (b.lo, b.hi) for i, b in enumerate(alle)}
    vol = {i: abs(b.vol) for i, b in enumerate(alle)}
    geprobeerd = set()

    def buren(g):
        uit = {}
        for (i, j), assen in raak.paren.items():
            a, b = van[i], van[j]
            if a != b and g in (a, b):
                ander = b if a == g else a
                for as_, opp in assen.items():
                    uit[(ander, as_)] = uit.get((ander, as_), 0.0) + opp
        return sorted(uit.items(), key=lambda x: (-x[1], x[0]))

    bodem = min(b.lo[2] for b in alle)

    def op_bed(maat, as_):
        """Fits the bed with this axis pointing up (a quarter turn on the bed is fine)."""
        x, y = (maat[a] for a in range(3) if a != as_)
        return maat[as_] <= bed[2] + 1e-6 and past((x, y), bed[:2])

    def staat(leden, lo, hi):
        """How well these chunks can lie on the bed as one part: the area (mm2) of the biggest cut face with
        nothing sticking out past it, inf when the part has the foot of the model and stands as the model does,
        0 when neither fits the bed."""
        if lo[2] <= bodem + 1.0 and op_bed(hi - lo, 2):
            return np.inf
        som = {}
        for (i, j), assen in raak.paren.items():
            if (i in leden) == (j in leden):
                continue
            i, j = (i, j) if i in leden else (j, i)
            for as_, opp in assen.items():
                boven = alle[j].ijk[as_] > alle[i].ijk[as_]  # the cut face is on the high side of this part
                pos = grenzen[as_][max(alle[i].ijk[as_], alle[j].ijk[as_])]
                if ((hi[as_] < pos + 0.01) if boven else (lo[as_] > pos - 0.01)) and op_bed(hi - lo, as_):
                    som[(as_, pos)] = som.get((as_, pos), 0.0) + opp
        return max(som.values(), default=0.0)

    geplakt = set()

    def tussen(g, h):
        """{(axis, mm)} of the cuts where these parts touch."""
        return {(as_, grenzen[as_][max(alle[i].ijk[as_], alle[j].ijk[as_])]) for (i, j), assen in raak.paren.items()
                if {van[i], van[j]} == {g, h} for as_ in assen}

    def van_ons(g, h):
        return automatisch is True or all(any(a == as_ and abs(p - pos) < 0.02 for a, p in automatisch)
                                          for as_, pos in tussen(g, h))

    def mag(g, h, as_):
        lo, hi = np.minimum(kader[g][0], kader[h][0]), np.maximum(kader[g][1], kader[h][1])
        if not past(tuple(hi - lo), bed):
            return False
        if not van_ons(g, h) and not any(vol[x] < KRUIMEL_MM3 and len(groep[x]) == 1
                                       and brokken[alle[x].ijk][0] is not alle[x] for x in (g, h)):
            return False
        samen = set(groep[g]) | set(groep[h])
        nu = [x for x in (staat(set(groep[k]), *kader[k]) for k in (g, h)) if np.isfinite(x)]
        straks = staat(samen, lo, hi)
        if straks < PLAT_DEEL * max(nu, default=0.0) or straks == 0.0 and len(nu) < 2:
            return False
        # the joints that stay, as if g and h are one part
        randen = [(min(g, h) if van[i] in (g, h) else van[i], min(g, h) if van[j] in (g, h) else van[j], x)
                  for (i, j), assen in raak.paren.items() for x in assen]
        randen = [r for r in randen if r[0] != r[1]]
        if not te_monteren({k for k in groep if k != max(g, h)}, randen):
            return False
        # a chunk that now belongs to the other side of the cut must be able to leave its own cell
        for x, y in ((g, h), (h, g)):
            for i in groep[x]:
                for j in groep[y]:
                    if as_ not in raak.paren.get((min(i, j), max(i, j)), {}):
                        continue
                    teken = 1 if alle[j].ijk[as_] > alle[i].ijk[as_] else -1
                    for b in brokken[alle[i].ijk]:
                        k = raak.nr[id(b)]
                        if k not in samen and raak_ergens(k) and not vrije_weg(alle[i], b, as_, teken):
                            return False
        return True

    contact = {i for s in raak.paren for i in s}

    def raak_ergens(k):
        return k in contact

    bezig = True
    while bezig:
        bezig = False
        for g in sorted(groep, key=lambda k: (vol[k], k)):
            for (h, as_), _opp in buren(g):
                s = (min(g, h), max(g, h), as_, len(groep[g]), len(groep[h]))
                if s in geprobeerd:
                    continue
                geprobeerd.add(s)
                if not mag(g, h, as_):
                    continue
                nieuw = _plak(ob[h], ob[g], solver, u, hulp)
                if nieuw is None:
                    continue
                geplakt |= tussen(g, h)
                groep[h] += groep.pop(g)
                for i in groep[h]:
                    van[i] = h
                ob[h] = nieuw
                kader[h] = (np.minimum(kader[g][0], kader[h][0]), np.maximum(kader[g][1], kader[h][1]))
                vol[h] += vol[g]
                bezig = True
                break
            if bezig:
                break
    if len(alle) == len(ruw) == len(groep):
        return None
    uit = Delen()
    uit._raak = raak
    # what touches no cut, or is only a crumb, stays with the biggest part of its cell
    for g in sorted(groep, key=lambda k: (vol[k], k)):
        cel = alle[groep[g][0]].ijk
        eerste = raak.nr[id(brokken[cel][0])]
        if len(groep[g]) == 1 and van[eerste] != g and (g not in contact or vol[g] < KRUIMEL_MM3):
            h = van[eerste]
            lo, hi = np.minimum(kader[g][0], kader[h][0]), np.maximum(kader[g][1], kader[h][1])
            if past(tuple(kader[h][1] - kader[h][0]), bed) and not past(tuple(hi - lo), bed):
                continue  # together too large for the bed: this chunk keeps its own number
            kader[h] = (lo, hi)
            ob[h] = _erbij(ob[h], ob[g], hulp)
            if g not in contact and vol[g] >= 1.0:
                uit.los.append(h)
            groep[h] += groep.pop(g)
            vol[h] += vol[g]
            for i in groep[h]:
                van[i] = h
    namen = {}
    for g in sorted(groep, key=lambda k: (-vol[k], k)):
        ijk = alle[max(groep[g], key=lambda i: (abs(alle[i].vol), -i))].ijk
        sleutel, k = ijk, 0
        while sleutel in namen.values():
            k += 1
            sleutel = ijk + (k,)
        namen[g] = sleutel
        uit.ruw[sleutel], uit.cel[sleutel] = ob[g], ijk
        if len({alle[i].ijk for i in groep[g]}) == 1 and set(groep[g]) == {raak.nr[id(b)] for b in brokken[ijk]}:
            uit.gewoon.add(sleutel)
            uit.ruw[sleutel] = ruw[ijk]
    for sleutel, o in uit.ruw.items():
        if "sj_fout" not in o:
            o["sj_fout"] = [foute_randen(o.data)] * 2
    uit._sleutel = {i: namen[van[i]] for i in range(len(alle))}
    uit.paren = {tuple(sorted((uit._sleutel[i], uit._sleutel[j]))) for i, j in raak.paren
                 if uit._sleutel[i] != uit._sleutel[j]}
    uit.geplakt = geplakt.difference(*(tussen(van[i], van[j]) for i, j in raak.paren if van[i] != van[j]))
    uit.randen = {(*((uit._sleutel[i], uit._sleutel[j]) if alle[i].ijk[as_] < alle[j].ijk[as_] else (uit._sleutel[j], uit._sleutel[i])), as_)
                  for (i, j), assen in raak.paren.items() if uit._sleutel[i] != uit._sleutel[j] for as_ in assen}
    uit.alleen = [namen[g] for g in groep if not contact & set(groep[g])]
    uit.los = [namen[g] for g in uit.los if g in namen]
    return uit


def hinder(ruw, randen, u):
    """{(lower part, higher part, axis)}: parts that are in each other's way when one moves along the axis, looked up with
    rays from their faces. Parts that only meet on a plain cut need no look: their joint already says which is lower."""
    kader, bomen, uit = {}, {}, set()
    for k, o in ruw.items():
        v = _kader_punten(o, u)
        kader[k] = v.min(axis=0), v.max(axis=0)
    rechts = {(p, q, a) for p, q, a in randen}
    for p, q in combinations(sorted(ruw), 2):
        for as_ in range(3):
            if any(min(kader[p][1][k], kader[q][1][k]) - max(kader[p][0][k], kader[q][0][k]) < RAAK_MM for k in range(3) if k != as_):
                continue
            for laag, hoog in ((p, q), (q, p)):
                if (laag, hoog, as_) in rechts and kader[laag][1][as_] - kader[hoog][0][as_] < RAAK_MM:
                    break  # flat against each other on one cut
                if kader[laag][0][as_] < kader[hoog][1][as_] and _onder(laag, hoog, as_, ruw, bomen, u):
                    uit.add((laag, hoog, as_))
    return uit


def _kader_punten(o, u):
    v = np.empty(len(o.data.vertices) * 3)
    o.data.vertices.foreach_get("co", v)
    return v.reshape(-1, 3) / u


def _onder(laag, hoog, as_, ruw, bomen, u):
    """True when some of hoog is straight above laag (above: further along the axis)."""
    for k in (laag, hoog):
        if k not in bomen:
            v, f = lees(ruw[k], u)[:2]
            v = np.asarray(v, dtype=float)
            bomen[k] = v, f, np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]), \
                BVHTree.FromPolygons(v.tolist(), f.tolist())
    for een, ander, teken in ((laag, hoog, 1.0), (hoog, laag, -1.0)):
        v, f, normaal, _boom = bomen[een]
        schaduw = np.abs(normaal[:, as_])
        idx = np.flatnonzero(schaduw > 1e-3 * np.linalg.norm(normaal, axis=1) + 1e-9)
        if len(idx) > 2 * MONSTERS:  # the biggest ones, and some everywhere
            idx = np.unique(np.concatenate((idx[np.argsort(-schaduw[idx])[:MONSTERS]],
                                            idx[np.linspace(0, len(idx) - 1, MONSTERS).astype(np.int64)])))
        hoek = v[f[idx]]
        midden = hoek.mean(axis=1)
        richting = Vector([teken if a == as_ else 0.0 for a in range(3)])
        for punten in (midden, *(hoek[:, k] * 0.98 + midden * 0.02 for k in range(3))):
            for x in punten:
                if bomen[ander][3].ray_cast(Vector(x) + richting * RAAK_MM, richting)[0] is not None:
                    return True
    return False


def _erbij(a, b, hulp):
    """One object with both meshes, not touched otherwise."""
    bm = bmesh.new()
    bm.from_mesh(a.data)
    bm.from_mesh(b.data)
    me = bpy.data.meshes.new("sj_ruw")
    bm.to_mesh(me)
    bm.free()
    uit = bpy.data.objects.new("sj_ruw", me)
    hulp.objects.link(uit)
    return uit
