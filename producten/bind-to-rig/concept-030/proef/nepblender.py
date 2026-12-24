"""Doet net genoeg Blender na om kern.bind van de add-on in gewone Python te draaien (alleen de snelle weg).
De klassieke weg wordt vervangen door een teller: zo is te zien wanneer hij terugvalt."""
import os
import sys
import types
from types import SimpleNamespace as N

import numpy as np

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HIER, "nep"), os.path.dirname(HIER)]
import mathutils  # noqa: E402
from mathutils import Matrix, Vector  # noqa: E402


def _module(naam, **k):
    m = types.ModuleType(naam)
    m.__dict__.update(k)
    sys.modules[naam] = m
    return m


class Alles:
    """Geeft op alles een lege klasse terug, voor bpy.types en bpy.props."""
    def __getattr__(self, n):
        return type(n, (), {})


class Props:
    def __getattr__(self, n):
        return lambda **k: k


bpy = _module("bpy", types=Alles(), props=Props(), context=N(mode="OBJECT"), data=N(objects=[], meshes=[]), ops=N())
_module("bmesh")
mathutils.__path__ = []
_module("mathutils.bvhtree", BVHTree=None)
_module("mathutils.interpolate", poly_3d_calc=None)
_module("mathutils.kdtree", KDTree=None)


class Rij(list):
    """Lijst met foreach_get, zoals de verzamelingen van Blender."""
    def __init__(self, x, **velden):
        super().__init__(x)
        self.velden = velden

    def foreach_get(self, veld, uit):
        uit[:] = np.asarray(self.velden[veld]).reshape(-1)


class Groep:
    def __init__(self, naam, slot=False):
        self.name, self.lock_weight, self.w, self.index = naam, slot, {}, 0

    def add(self, idx, w, soort):
        self.w.update(dict.fromkeys(idx, w))


class Groepen(list):
    def get(self, n):
        return next((g for g in self if g.name == n), None)

    def __contains__(self, n):
        return self.get(n) is not None

    def __getitem__(self, n):
        return self.get(n) if isinstance(n, str) else list.__getitem__(self, n)

    def new(self, name):
        self.append(Groep(name))
        self._tel()
        return self[-1]

    def remove(self, g):
        del self[next(i for i, x in enumerate(self) if x is g)]
        self._tel()

    def _tel(self):
        for i, g in enumerate(self):
            g.index = i


class Punten(Rij):
    """me.vertices; de groepen per punt komen uit de groepen van het object."""
    def __iter__(self):
        per = [[] for _ in range(len(self))]
        for g in self.obj.vertex_groups:
            for i, w in g.w.items():
                per[i].append(N(group=g.index, weight=w))
        return iter([N(groups=p) for p in per])


class Mods(list):
    def new(self, naam, soort):
        self.append(N(name=naam, type=soort, object=None))
        return self[-1]


def mesh(naam, P, T, m=None):
    m = np.eye(4) if m is None else m
    Mi = np.linalg.inv(m)
    lok = np.asarray(P) @ Mi[:3, :3].T + Mi[:3, 3]
    e = np.unique(np.sort(np.concatenate([T[:, [0, 1]], T[:, [1, 2]], T[:, [2, 0]]]), axis=1), axis=0) if len(T) else np.zeros((0, 2), int)
    lo, hi = lok.min(axis=0), lok.max(axis=0)
    me = N(vertices=Punten(range(len(P)), co=lok), edges=Rij(range(len(e)), vertices=e), loop_triangles=Rij(range(len(T)), vertices=T),
           calc_loop_triangles=lambda: None, users=1, use_fake_user=False)
    o = N(name=naam, type="MESH", data=me, matrix_world=Matrix(m), vertex_groups=Groepen(), modifiers=Mods(), parent=None,
          bound_box=[(a, b, c) for a in (lo[0], hi[0]) for b in (lo[1], hi[1]) for c in (lo[2], hi[2])])
    me.vertices.obj = o
    return o


class Botten(list):
    def __getitem__(self, n):
        return next(b for b in self if b.name == n) if isinstance(n, str) else list.__getitem__(self, n)

    def __contains__(self, n):
        return any(b.name == n for b in self)


class Bot(N):
    __hash__ = object.__hash__
    __eq__ = object.__eq__

    @property
    def children_recursive(self):
        return [x for c in self.children for x in [c] + c.children_recursive]

    @property
    def parent_recursive(self):
        return [self.parent] + self.parent.parent_recursive if self.parent else []

    @property
    def vector(self):
        return self.tail_local - self.head_local


def rig(namen, ouder, kop, staart, m=None):
    m = np.eye(4) if m is None else m
    Mi = np.linalg.inv(m)
    lok = lambda p: Vector(Mi[:3, :3] @ p + Mi[:3, 3])  # noqa: E731
    b = Botten(Bot(name=n, use_deform=True, head_local=lok(k), tail_local=lok(s), children=[], parent=None)
               for n, k, s in zip(namen, kop, staart))
    for x, o in zip(list(b), ouder):
        if o >= 0:
            x.parent = list.__getitem__(b, o)
            x.parent.children.append(x)
    return N(type="ARMATURE", name="Rig", data=N(bones=b), matrix_world=Matrix(m))


def gewichten(objs, namen):
    uit = []
    for o in objs:
        W = np.zeros((len(o.data.vertices), len(namen)), dtype=np.float32)
        for g in o.vertex_groups:
            if g.name in namen and g.w:
                W[list(g.w), namen.index(g.name)] = list(g.w.values())
        uit.append(W)
    return np.concatenate(uit)
