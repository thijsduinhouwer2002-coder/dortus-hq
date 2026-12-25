"""One skin: a model whose parts pass through each other (a head pushed into a body, eyes in a head) as one closed
surface. The cutting, and the search for room for pins, magnets and rods, need that: with loose shells the middle
of the overlap looks like the outside, and a hole through two shells stays closed."""
import hashlib

import bpy
import numpy as np
from mathutils import Vector

from . import brokken

GRENS_VLAKKEN = 400_000  # Manifold cuts loose shells too; above this the Exact joining costs more than it gives
MAX_SCHILLEN = 80  # more loose shells than this: one step for all of them together
_laatste = {"sleutel": None, "uit": None}  # Plan cuts and Split ask for the same model right after each other


def een_huid(ob, punten, tri, u, solver):
    """(points in mm, triangles) of the model with its shells joined, or None when they do not pass through each
    other or when joining does not give a closed skin with every shell in it."""
    if (solver != "EXACT" and len(tri) > GRENS_VLAKKEN) or not _dicht(tri):
        return None  # an open model (every face loose, as in a GLB) gets its watertight copy first
    sleutel = hashlib.sha1(np.ascontiguousarray(punten).tobytes() + np.ascontiguousarray(tri).tobytes()).hexdigest()
    if _laatste["sleutel"] != sleutel:
        _laatste["uit"] = _maak(ob, punten, tri, u, solver) if brokken.door_elkaar(punten, tri) else None
        _laatste["sleutel"] = sleutel
    return _laatste["uit"]


def _dicht(tri):
    """True when every edge has an even number of triangles."""
    k = np.sort(np.concatenate([tri[:, [0, 1]], tri[:, [1, 2]], tri[:, [2, 0]]]), axis=1).astype(np.int64)
    _, n = np.unique(k[:, 0] * (int(tri.max()) + 1) + k[:, 1], return_counts=True)
    return bool(np.all(n % 2 == 0))


def _maak(ob, punten, tri, u, solver):
    from .splitsen import foute_randen, mesh_mm_kaal, weg, zonder_overlap
    hulp = bpy.data.collections.new("sj_huid")
    bpy.context.scene.collection.children.link(hulp)
    try:
        for manier in (_een_voor_een, zonder_overlap):
            if manier is _een_voor_een:
                schoon = _een_voor_een(punten, tri, u, hulp, solver)
            else:
                schoon = zonder_overlap(ob, punten.min(axis=0), punten.max(axis=0), u, hulp)
            if schoon is None:
                continue
            v, f = mesh_mm_kaal(schoon, u)
            if not brokken.schil_kwijt(punten, tri, v, f) and not foute_randen(als_object(v, f, u, hulp).data):
                return v, f
        return None
    finally:
        for o in list(hulp.objects):
            weg(o)
        bpy.data.collections.remove(hulp)


def _een_voor_een(punten, tri, u, hulp, solver):
    """Joins the shells one after another with a Union. Asking Exact to sort out all shells at once (zonder_overlap)
    lost a head on some runs. A hollow inside (a shell that is inside out) stays with the shell around it. Returns
    an object, or None when a step fails or there are too many shells."""
    from .splitsen import verschil, weg
    nr = brokken.schil_per_driehoek(punten, tri)
    n = int(nr.max()) + 1
    if n > MAX_SCHILLEN:
        return None
    delen = [tri[nr == k] for k in range(n)]
    vol = [brokken._volume(punten, d) for d in delen]
    vol_vormen = sorted((k for k in range(n) if vol[k] > 0), key=lambda k: -vol[k])
    if not vol_vormen:
        return None
    groep = {k: [delen[k]] for k in vol_vormen}
    for k in range(n):
        if vol[k] <= 0:
            p = Vector(punten[delen[k][0, 0]])
            om = [g for g in vol_vormen if brokken.punt_binnen(punten, delen[g], p)]
            if not om:
                return None
            groep[om[-1]].append(delen[k])  # the smallest shell around it
    werk = None
    for k in vol_vormen:
        f = np.concatenate(groep[k])
        wie, nieuw = np.unique(f, return_inverse=True)
        een = als_object(punten[wie], nieuw.reshape(-1, 3), u, hulp)
        if werk is None:
            werk = een
            continue
        samen, fout = verschil(werk, een, solver, "sj_schoon", hulp, u, actie="UNION")
        weg(werk)
        weg(een)
        if min(fout):
            return None
        werk = samen
    return werk


def als_object(v, f, u, hulp):
    me = bpy.data.meshes.new("sj_schoon")
    me.from_pydata((v * u).tolist(), [], f.tolist())
    me.update()
    ob = bpy.data.objects.new("sj_schoon", me)
    hulp.objects.link(ob)
    return ob
