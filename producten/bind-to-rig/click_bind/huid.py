"""Click Bind: build the clean skin (all meshes through one voxel remesh, inner bubbles removed)."""
import bmesh
import bpy
import numpy as np
from mathutils import Vector

DOEL_VLAKKEN = 120000   # upper limit for the coarse skin (time and memory)
FIJNHEID = 150          # coarse voxel size = longest side / FIJNHEID


def _randen(me):
    e = np.zeros(len(me.edges) * 2, dtype=np.int32)
    me.edges.foreach_get("vertices", e)
    return e.reshape(-1, 2)


def _wereld_bmesh(objs, bol=None, vlak=None):
    """All meshes in one bmesh, in world space (rest shape). bol=(center, radius): only faces with a vertex inside
    that sphere. vlak=(point, normal): also cut away everything behind that plane (the wrist)."""
    bm = bmesh.new()
    for o in objs:
        me = o.data.copy()
        me.transform(o.matrix_world)
        if bol is not None:
            c, r = bol
            tmp = bmesh.new()
            tmp.from_mesh(me)
            weg = [f for f in tmp.faces if all((v.co - c).length > r for v in f.verts)]
            bmesh.ops.delete(tmp, geom=weg, context="FACES_ONLY")
            bmesh.ops.delete(tmp, geom=[v for v in tmp.verts if not v.link_faces], context="VERTS")
            if vlak is not None and tmp.faces:  # a flat cut through the wrist closes cleanly
                bmesh.ops.bisect_plane(tmp, geom=tmp.verts[:] + tmp.edges[:] + tmp.faces[:], dist=1e-6,
                                       plane_co=vlak[0], plane_no=vlak[1], clear_inner=True)
            rand = [e for e in tmp.edges if e.is_boundary]
            if rand:  # close the cut, so the remesh knows what is inside
                bmesh.ops.holes_fill(tmp, edges=rand, sides=0)
            tmp.to_mesh(me)
            tmp.free()
        bm.from_mesh(me)
        bpy.data.meshes.remove(me)
    return bm


def voxelmaat(bm, fijnheid=FIJNHEID, max_vlakken=DOEL_VLAKKEN):
    lo = Vector((min(v.co[i] for v in bm.verts) for i in range(3)))
    hi = Vector((max(v.co[i] for v in bm.verts) for i in range(3)))
    v = max(hi - lo) / fijnheid
    opp = sum(f.calc_area() for f in bm.faces) * 0.5
    while opp / (v * v) > max_vlakken:
        v *= 1.25
    return v


def stukken(n, randen):
    """Label per vertex: which connected piece it belongs to (union-find over the edges)."""
    ouder = list(range(n))

    def wortel(i):
        while ouder[i] != i:
            ouder[i] = ouder[ouder[i]]
            i = ouder[i]
        return i
    for a, b in randen.tolist():
        a, b = wortel(a), wortel(b)
        if a != b:
            ouder[a] = b
    return np.array([wortel(i) for i in range(n)], dtype=np.int64)


def _eilanden(me, botpunten, minimum_deel=None):
    """Choose which pieces of the skin stay. Inner bubbles (eyes, mouth) see no bone and make heat weighting fail,
    so they are removed. A separate piece outside the rest stays only if a bone lies in it."""
    n = len(me.vertices)
    lab = stukken(n, _randen(me))
    namen, tel = np.unique(lab, return_counts=True)
    if len(namen) <= 1:
        return len(namen)
    co = np.zeros(n * 3, dtype=np.float32)
    me.vertices.foreach_get("co", co)
    co = co.reshape(-1, 3)
    doos = {k: (co[lab == k].min(axis=0), co[lab == k].max(axis=0)) for k in namen}
    groot = namen[tel.argmax()]
    volgorde = sorted(zip(tel.tolist(), namen.tolist()), reverse=True)
    houd = {groot}
    for c, k in volgorde:
        if k == groot:  # with equal sizes, skip only the chosen largest piece
            continue
        lo, hi = doos[k]
        if minimum_deel is not None:
            if c >= minimum_deel * tel.max():
                houd.add(k)
            continue
        if c < 0.005 * tel.max():
            continue
        binnen = any(np.all(lo >= doos[g][0]) and np.all(hi <= doos[g][1]) for t, g in volgorde if t > c)
        bot = any(np.all(p >= lo) and np.all(p <= hi) for p in botpunten)
        if not binnen and bot:
            houd.add(k)
    if len(houd) < len(namen):
        bm = bmesh.new()
        bm.from_mesh(me)
        bm.verts.ensure_lookup_table()
        bmesh.ops.delete(bm, geom=[bm.verts[i] for i in np.flatnonzero(~np.isin(lab, list(houd))).tolist()],
                         context="VERTS")
        bm.to_mesh(me)
        bm.free()
    return len(namen)


def _huid(bm, v, naam, botpunten=(), minimum_deel=None, dik=0.0):
    """dik: give every face this thickness first, for open meshes that do not enclose a volume."""
    me = bpy.data.meshes.new(naam + "_bron")
    bm.to_mesh(me)
    bm.free()
    tmp = bpy.data.objects.new(naam, me)
    bpy.context.scene.collection.objects.link(tmp)
    if dik > 0:
        md = tmp.modifiers.new("cb_dik", "SOLIDIFY")
        md.thickness, md.offset = dik, 0.0
    mod = tmp.modifiers.new("cb_voxel", "REMESH")
    mod.mode, mod.voxel_size, mod.adaptivity = "VOXEL", v, 0.0
    dg = bpy.context.evaluated_depsgraph_get()
    nm = bpy.data.meshes.new_from_object(tmp.evaluated_get(dg))
    tmp.modifiers.clear()
    tmp.data = nm
    bpy.data.meshes.remove(me)
    eil = _eilanden(nm, botpunten, minimum_deel)
    return tmp, eil
