"""Check and repair a mesh for 3D printing (bmesh, no operators, so the tests can call it directly).

Hole loops and fill are taken over from Click Cuts (split_joints/gesloten.py, #569), the flat-plane search
from Click Cuts (split_joints/plat.py). Nothing here uses voxels: the model keeps every detail."""
import bmesh
import numpy as np

ILAND_DEEL = 0.02  # an island smaller than 2 % of the whole model (box diagonal) counts as loose debris


def _diagonaal(punten):
    co = np.array([v.co[:] for v in punten])
    return float(np.linalg.norm(co.max(axis=0) - co.min(axis=0))) if len(co) else 0.0


def _klein(bm, eil):
    """Islands smaller than ILAND_DEEL of the whole model, never the biggest one."""
    heel = _diagonaal(bm.verts)
    return [d for d in eil if _diagonaal({v for f in d for v in f.verts}) < ILAND_DEEL * heel]


def _eilanden(bm):
    """List of face lists, one per connected part (faces that share an edge)."""
    bm.faces.ensure_lookup_table()
    gezien = set()
    uit = []
    for f in bm.faces:
        if f.index in gezien:
            continue
        stapel, deel = [f], []
        gezien.add(f.index)
        while stapel:
            g = stapel.pop()
            deel.append(g)
            for e in g.edges:
                for h in e.link_faces:
                    if h.index not in gezien:
                        gezien.add(h.index)
                        stapel.append(h)
        uit.append(deel)
    return uit


def _omgedraaid(bm):
    """Number of faces that point inward. Closed model: compared to the outward way (positive volume).
    Open model: compared to the neighbours, the smaller group counts as wrong."""
    if not bm.faces:
        return 0
    kopie = bm.copy()
    try:
        kopie.normal_update()
        voor = [f.normal.copy() for f in kopie.faces]
        bmesh.ops.recalc_face_normals(kopie, faces=kopie.faces)
        if kopie.calc_volume(signed=True) < 0:
            bmesh.ops.reverse_faces(kopie, faces=kopie.faces)
        kopie.normal_update()
        anders = sum(1 for a, b in zip(voor, (f.normal for f in kopie.faces)) if a.dot(b) < 0)
        if any(e.is_boundary for e in kopie.edges):
            return min(anders, len(voor) - anders)
        return anders
    finally:
        kopie.free()


def meet(me, mm_per_eenheid=1.0):
    """Facts about a mesh: open edges (1 face), bad edges (not exactly 2 faces), islands, faces inside out,
    loose points and edges, volume in cm3 (only meaningful when watertight) and size in mm."""
    bm = bmesh.new()
    bm.from_mesh(me)
    try:
        bm.normal_update()
        telling = [len(e.link_faces) for e in bm.edges]
        open_r = sum(1 for n in telling if n == 1)
        fout = sum(1 for n in telling if n != 2)
        los = sum(1 for v in bm.verts if not v.link_faces)  # same count as Fix removes
        eil = _eilanden(bm)
        klein = len(_klein(bm, eil)) if len(eil) > 1 else 0
        om = _omgedraaid(bm)
        vol = bm.calc_volume(signed=True) * mm_per_eenheid ** 3 / 1000.0
        if bm.verts:
            co = np.array([v.co[:] for v in bm.verts])
            maat = tuple(float(x) * mm_per_eenheid for x in co.max(axis=0) - co.min(axis=0))
        else:
            maat = (0.0, 0.0, 0.0)
        gesloten = fout == 0 and len(bm.faces) > 0 and vol > 0 and los == 0
        return {"open": open_r, "fout": fout, "eilanden": len(eil), "klein": klein, "omgedraaid": om,
                "los": los, "volume_cm3": vol, "maat_mm": maat, "gesloten": gesloten, "vlakken": len(bm.faces)}
    finally:
        bm.free()


def _gat_lussen(bm):
    """Loops of open edges (as in Click Cuts gesloten.gat_lussen). A point where holes touch is skipped."""
    rand = {e for e in bm.edges if e.is_boundary}
    lussen, gezien = [], set()
    for start in rand:
        if start in gezien:
            continue
        lus, e, v = [start], start, start.verts[1]
        gezien.add(start)
        kapot = False
        while v is not start.verts[0]:
            verder = [x for x in v.link_edges if x in rand and x is not e]
            if len(verder) != 1:
                kapot = True
                break
            e = verder[0]
            if e in gezien:
                kapot = True
                break
            gezien.add(e)
            lus.append(e)
            v = e.other_vert(v)
        if not kapot and len(lus) >= 3:
            lussen.append(lus)
    return lussen


def herstel(me, eilandjes_weg=True, gaten_dicht=True):
    """Repairs me in place. Steps, each counted: join points on the same spot, remove loose points and edges and
    faces without area, remove tiny islands, close holes, point all faces outward.
    Returns a dict with the counts per step."""
    bm = bmesh.new()
    bm.from_mesh(me)
    uit = {"samengevoegd": 0, "rommel": 0, "eilandjes": 0, "gaten": 0, "omgedraaid": 0}
    try:
        if not bm.verts:
            return uit
        co = np.array([v.co[:] for v in bm.verts])
        afstand = float((co.max(axis=0) - co.min(axis=0)).max()) * 1e-6
        voor = len(bm.verts)
        bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=afstand)
        uit["samengevoegd"] = voor - len(bm.verts)

        bmesh.ops.dissolve_degenerate(bm, edges=bm.edges, dist=afstand)
        uit["rommel"] = sum(1 for v in bm.verts if not v.link_faces)
        losse_e = [e for e in bm.edges if not e.link_faces]
        if losse_e:
            bmesh.ops.delete(bm, geom=losse_e, context="EDGES")
        losse_v = [v for v in bm.verts if not v.link_faces]
        if losse_v:
            bmesh.ops.delete(bm, geom=losse_v, context="VERTS")

        if eilandjes_weg:
            eil = _eilanden(bm)
            weg = _klein(bm, eil) if len(eil) > 1 else []
            if weg:
                vlakken = [f for d in weg for f in d]
                punten = list({v for f in vlakken for v in f.verts})
                bmesh.ops.delete(bm, geom=punten, context="VERTS")
            uit["eilandjes"] = len(weg)

        if gaten_dicht:
            for lus in _gat_lussen(bm):
                r = bmesh.ops.triangle_fill(bm, edges=lus, use_beauty=True, use_dissolve=False)
                if r["geom"]:
                    uit["gaten"] += 1
                    continue
                vl = list(bmesh.ops.holes_fill(bm, edges=lus, sides=0)["faces"])
                if vl:
                    bmesh.ops.triangulate(bm, faces=vl)
                    uit["gaten"] += 1

        bm.normal_update()
        uit["omgedraaid"] = _omgedraaid(bm)
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        if bm.calc_volume(signed=True) < 0:  # recalc can leave a closed part fully inside out
            bmesh.ops.reverse_faces(bm, faces=bm.faces)
        bm.to_mesh(me)
        me.update()
        return uit
    finally:
        bm.free()


def grootste_vlak(normalen, punten, oppervlak, hoek=1e-3, afstand=0.02):
    """Normal (3,) of the flat plane with the largest total area, or None (as Click Cuts plat.grootste_vlak)."""
    nrm = np.asarray(normalen, dtype=np.float64).reshape(-1, 3)
    pts = np.asarray(punten, dtype=np.float64).reshape(-1, 3)
    opp = np.asarray(oppervlak, dtype=np.float64).reshape(-1)
    lengte = np.linalg.norm(nrm, axis=1)
    goed = (lengte > 1e-9) & (opp > 0.0)
    if not goed.any():
        return None
    nrm = nrm[goed] / lengte[goed, None]
    pts, opp = pts[goed], opp[goed]
    d = np.einsum("ij,ij->i", nrm, pts)
    sleutel = np.column_stack([np.round(nrm / hoek), np.round(d / afstand)]).astype(np.int64)
    _, groep = np.unique(sleutel, axis=0, return_inverse=True)
    groep = groep.reshape(-1)
    som = np.bincount(groep, weights=opp)
    lid = groep == int(np.argmax(som))
    n = (nrm[lid] * opp[lid, None]).sum(axis=0)
    return n / np.linalg.norm(n)


def draai_naar_beneden(n):
    """3 x 3 rotation that turns unit vector n to (0, 0, -1) along the shortest way."""
    n = np.asarray(n, dtype=np.float64)
    n = n / np.linalg.norm(n)
    c = float(n[2] * -1.0)
    if c > 1.0 - 1e-12:
        return np.eye(3)
    if c < -1.0 + 1e-12:
        return np.diag([1.0, -1.0, -1.0])
    v = np.cross(n, [0.0, 0.0, -1.0])
    k = np.array([[0.0, -v[2], v[1]], [v[2], 0.0, -v[0]], [-v[1], v[0], 0.0]])
    return np.eye(3) + k + k @ k / (1.0 + c)
