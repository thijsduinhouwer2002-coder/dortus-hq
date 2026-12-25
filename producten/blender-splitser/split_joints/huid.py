"""One skin: a model whose parts pass through each other (a head pushed into a body, eyes in a head) as one closed
surface. The search for room for pins, magnets and rods needs that: with loose shells the middle of the overlap looks
like the outside, and a hole through two shells stays closed.

Kept small on purpose (review of 25 dec 2026). Only Manifold (Blender 4.5 and later) joins, and only shells that are
all solid. A hollow model, and overlapping shells that cannot be joined, get the even cuts and one part per cell of
version 1.1.21: joining filled a hollow now and then, and Exact (4.2) lost cells of a joined skin while cutting."""
import hashlib

import bpy
import numpy as np

from . import brokken

GRENS_VLAKKEN = 400_000  # above this the joining costs more than it gives
MAX_SCHILLEN = 80        # and so do more loose shells than this
HOLTE_MM3 = 1.0          # an inside-out shell from this size counts as a hollow
_laatste = {"sleutel": None, "uit": None}  # Plan cuts and Split ask for the same model right after each other


def bekijk(punten, tri, u, solver):
    """(skin, gewoon). skin: (points in mm, triangles) of the model with its overlapping shells joined, or None when
    there is nothing to join or it does not work. gewoon: "" or the reason why this model gets
    even cuts and one part per cell: "hol" (it has a hollow) or "los" (overlapping shells that stay loose)."""
    if not len(tri) or not _dicht(tri):
        return None, ""  # an open model (every face loose, as in a GLB) gets its watertight copy first
    sleutel = solver + hashlib.sha1(np.ascontiguousarray(punten).tobytes() + np.ascontiguousarray(tri).tobytes()).hexdigest()
    if _laatste["sleutel"] != sleutel:
        nr = brokken.schil_per_driehoek(punten, tri)
        vol = _volumes(punten, tri, nr)
        if vol.min() < -HOLTE_MM3 < 0.0 < vol.max():
            uit = None, "hol"
        elif len(vol) > 1 and brokken.door_elkaar(punten, tri):
            een = _maak(punten, tri, nr, vol, u, solver)
            uit = een, "los" if een is None else ""
        else:
            uit = None, ""
        _laatste["sleutel"], _laatste["uit"] = sleutel, uit
    return _laatste["uit"]


def _volumes(punten, tri, nr):
    """Signed volume (mm3) per shell; negative when a shell is inside out."""
    p = punten - punten.mean(axis=0)
    a, b, c = p[tri[:, 0]], p[tri[:, 1]], p[tri[:, 2]]
    return np.bincount(nr, weights=np.einsum("ij,ij->i", a, np.cross(b, c)) / 6.0)


def volume_klopt(punten, tri, v, f):
    """True when a cleaned copy (v, f) holds as much material as the model (punten, tri), counted on a grid, so a
    hollow that got filled is noticed. The grid is coarse: 10 percent off is still good."""
    from .schoon import voxels
    vol, _lo, h = voxels(punten, tri, 200)
    heel = float(vol.sum()) * h ** 3
    return abs(abs(brokken._volume(v, f)) - heel) <= 0.1 * heel


def _dicht(tri):
    """True when every edge has an even number of triangles."""
    k = np.sort(np.concatenate([tri[:, [0, 1]], tri[:, [1, 2]], tri[:, [2, 0]]]), axis=1).astype(np.int64)
    _, n = np.unique(k[:, 0] * (int(tri.max()) + 1) + k[:, 1], return_counts=True)
    return bool(np.all(n % 2 == 0))


def _maak(punten, tri, nr, vol, u, solver):
    """Joins the shells one after another with a Union, the biggest first. None when there are too many of them, when
    a step fails, or when the result is not closed or misses a shell."""
    from .splitsen import foute_randen, mesh_mm_kaal, verschil, weg
    if solver != "MANIFOLD" or len(tri) > GRENS_VLAKKEN or len(vol) > MAX_SCHILLEN or vol.min() <= 0.0:
        return None
    hulp = bpy.data.collections.new("sj_huid")
    bpy.context.scene.collection.children.link(hulp)
    try:
        werk = None
        for k in np.argsort(-vol, kind="stable"):
            wie, nieuw = np.unique(tri[nr == k], return_inverse=True)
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
        v, f = mesh_mm_kaal(werk, u)
        if brokken.schil_kwijt(punten, tri, v, f) or foute_randen(als_object(v, f, u, hulp).data):
            return None
        return v, f
    finally:
        for o in list(hulp.objects):
            weg(o)
        bpy.data.collections.remove(hulp)


def als_object(v, f, u, hulp):
    me = bpy.data.meshes.new("sj_schoon")
    me.from_pydata((v * u).tolist(), [], f.tolist())
    me.update()
    ob = bpy.data.objects.new("sj_schoon", me)
    hulp.objects.link(ob)
    return ob
