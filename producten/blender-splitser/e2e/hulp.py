"""Measurements for the e2e test, independent of the add-on: everything measured on the meshes and files."""
import json
import math
import os
import struct
import zipfile

import bmesh
import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree

fouten = []
SCHAAL = [1.0]  # mm per Blender unit of the scene under test (1 in a mm scene, 1000 in a meter scene)


def log(t):
    print(f"[sj-e2e] {t}", flush=True)


def stap(naam, ok, extra=""):
    log(f"{'OK  ' if ok else 'FOUT'} {naam} {extra}")
    if not ok:
        fouten.append(naam)
    return ok


def as_vec(a):
    v = Vector((0.0, 0.0, 0.0))
    v[a] = 1.0
    return v


def maat(ob):
    """Size in mm of the mesh in world coordinates without the exploded view (scene in mm)."""
    ps = [v.co for v in ob.data.vertices]
    return [(max(p[i] for p in ps) - min(p[i] for p in ps)) * SCHAAL[0] for i in range(3)]


def past(m, bed):
    return all(a <= b + 1e-6 for a, b in zip(sorted(m), sorted(bed)))


def dicht(ob):
    """(watertight, bad edges, volume) measured with bmesh."""
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    slecht = sum(1 for e in bm.edges if len(e.link_faces) != 2)
    vol = bm.calc_volume(signed=True)
    bm.free()
    return slecht == 0 and vol > 0, slecht, vol


def boom(ob):
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    b = BVHTree.FromBMesh(bm)
    bm.free()
    return b


def gat_maten(ob, g):
    """(smallest radius, depth) of one hole, measured with rays in the finished piece. For a D-hole (#695) the
    radius is measured on the round side only (rays at least 60 degrees away from the flat); gat_vlak measures
    the flat."""
    b = boom(ob)
    k = SCHAAL[0]
    n = as_vec(g["as"])
    richting = -n * g["teken"]
    p = Vector(g["p"]) / k
    e1, e2 = as_vec((g["as"] + 1) % 3), as_vec((g["as"] + 2) % 3)
    vlak_dir = as_vec(g["vlak_as"]) if g.get("vorm") == "D" else None
    straal = math.inf
    for z in (0.25, 0.5, 0.75):
        midden = p + richting * (g["diepte"] * z / k)
        for j in range(64):
            hoek = 2 * math.pi * (j + 0.5) / 64
            d = e1 * math.cos(hoek) + e2 * math.sin(hoek)
            if vlak_dir is not None and d.dot(vlak_dir) > 0.5:
                continue
            hit = b.ray_cast(midden, d, 50.0 / k)
            if hit[0] is None:
                return None, None
            straal = min(straal, hit[3] * k)
    hit = b.ray_cast(p + richting * (0.01 / k), richting, 200.0 / k)
    diepte = hit[3] * k + 0.01 if hit[0] is not None else None
    return straal, diepte


def gat_vlak(ob, g):
    """Distance (mm) from the axis of a D-hole to its flat side, with rays toward the flat at three depths
    (smallest of the three), or None when a ray finds nothing."""
    b = boom(ob)
    k = SCHAAL[0]
    richting = -as_vec(g["as"]) * g["teken"]
    p = Vector(g["p"]) / k
    vlak_dir = as_vec(g["vlak_as"])
    uit = math.inf
    for z in (0.25, 0.5, 0.75):
        hit = b.ray_cast(p + richting * (g["diepte"] * z / k), vlak_dir, 50.0 / k)
        if hit[0] is None:
            return None
        uit = min(uit, hit[3] * k)
    return uit


def pen_vormen(ob):
    """Per loose pin: (radius, distance from the axis to the side facing +x). For a round pin the second is
    about the radius, for a D-pin (#695) it is the flat. The axis is found from three points of the full ring:
    the point with the smallest x (right opposite the flat) and the highest and lowest y."""
    uit = []
    for groep in _groepen(ob):
        a = min(groep, key=lambda p: p.x)
        b2 = max(groep, key=lambda p: p.y)
        c = min(groep, key=lambda p: p.y)
        cy = (b2.y + c.y) / 2.0
        dy = b2.y - cy
        cx = (b2.x ** 2 + dy ** 2 - a.x ** 2) / (2.0 * (b2.x - a.x))
        uit.append(((cx - a.x) * SCHAAL[0], (max(p.x for p in groep) - cx) * SCHAAL[0]))
    return uit


def _groepen(ob):
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    bm.verts.ensure_lookup_table()
    gezien, uit = set(), []
    for v0 in bm.verts:
        if v0.index in gezien:
            continue
        groep, rij = [], [v0]
        gezien.add(v0.index)
        while rij:
            v = rij.pop()
            groep.append(v.co.copy())
            for e in v.link_edges:
                w = e.other_vert(v)
                if w.index not in gezien:
                    gezien.add(w.index)
                    rij.append(w)
        uit.append(groep)
    bm.free()
    return uit


def pennen(ob):
    """Per loose pin: (largest radius from its axis, length). The axis comes from pen_vormen, so a D-pin
    (center not in the middle of its bounding box) is measured right too."""
    return [(r, lengte) for (r, _v), lengte in zip(pen_vormen(ob), _lengtes(ob))]


def _lengtes(ob):
    return [(max(p.z for p in g) - min(p.z for p in g)) * SCHAAL[0] for g in _groepen(ob)]


def label_punten(ob, lb, diepte):
    """Number of vertices of the piece at the bottom of the engraved number (depth +-0.02 mm) inside the
    circle around the text box (pixel font: (4n - 1) / 5 x h wide, h high)."""
    k = SCHAAL[0]
    n = as_vec(lb["as"])
    p = Vector(lb["p"]) / k
    binnen = -n * lb["teken"]
    breed = (4 * len(lb["tekst"]) - 1) * lb["h"] / 5.0
    straal = math.hypot(breed / 2.0, lb["h"] / 2.0) + 0.3
    teller = 0
    for v in ob.data.vertices:
        d = (v.co - p) * k
        z = d.dot(binnen)
        vlak = (d - binnen * z).length
        if abs(z - diepte) < 0.02 and vlak < straal:
            teller += 1
    return teller


def raakvlak(ob, as_, c):
    """True if the piece has faces (over 0.01 mm2) lying in the plane coordinate[as_] == c (mm)."""
    import numpy as np
    k = SCHAAL[0]
    me = ob.data
    co = np.empty(len(me.vertices) * 3)
    me.vertices.foreach_get("co", co)
    op = np.abs(co.reshape(-1, 3)[:, as_] * k - c) < 0.003
    lv = np.empty(len(me.loops), dtype=np.int64)
    me.loops.foreach_get("vertex_index", lv)
    start = np.empty(len(me.polygons), dtype=np.int64)
    me.polygons.foreach_get("loop_start", start)
    opp = np.empty(len(me.polygons))
    me.polygons.foreach_get("area", opp)
    if len(start) == 0:
        return False
    alle = np.minimum.reduceat(op[lv].astype(np.int8), start) == 1
    return bool(np.any(alle & (opp * k * k > 0.01)))


def vlak_driehoeken(ob, as_, c, kant):
    """(k, 3, 3) triangles in mm of ob that lie in the plane coordinate[as_] == c and look along kant (+1, -1)."""
    import numpy as np
    me = ob.data
    me.calc_loop_triangles()
    co = np.empty(len(me.vertices) * 3)
    me.vertices.foreach_get("co", co)
    t = np.empty(len(me.loop_triangles) * 3, dtype=np.int64)
    me.loop_triangles.foreach_get("vertices", t)
    d = co.reshape(-1, 3)[t.reshape(-1, 3)] * SCHAAL[0]
    n = np.cross(d[:, 1] - d[:, 0], d[:, 2] - d[:, 0])[:, as_]
    return d[(np.abs(d[:, :, as_] - c) < 0.003).all(axis=1) & (n * kant > 0.0)]


def raak_mm2(a, b, as_, c):
    """Area (mm2) where piece a (below the plane) and piece b (above it) lie against each other in the plane
    coordinate[as_] == c. Measured on both meshes: middles of the faces of one that lie in a face of the other."""
    import numpy as np
    onder, boven = vlak_driehoeken(a, as_, c, 1.0), vlak_driehoeken(b, as_, c, -1.0)
    if not len(onder) or not len(boven):
        return 0.0
    uit = 0.0
    for een, ander in ((onder, boven), (boven, onder)):
        b_ = BVHTree.FromPolygons(ander.reshape(-1, 3).tolist(), np.arange(len(ander) * 3).reshape(-1, 3).tolist())
        opp = np.linalg.norm(np.cross(een[:, 1] - een[:, 0], een[:, 2] - een[:, 0]), axis=1) / 2.0
        uit = max(uit, sum(o for m, o in zip(een.mean(axis=1), opp) if b_.find_nearest(Vector(m), 0.02)[0] is not None))
    return float(uit)


def snijvlakken():
    """(axis, position mm) of the planes the pieces were cut on, from the cut plane objects in the scene."""
    col = bpy.data.collections.get("Click Cuts cut planes")
    return [(int(o["sj_as"]), o.location[int(o["sj_as"])] * SCHAAL[0] + 0.0137) for o in (col.objects if col else [])
            if "sj_as" in o]


def buren_gemeten(ob, lijst):
    """Numbers of the pieces that really lie against ob on a cut plane (over 4 mm2), measured on the meshes. Not
    from the grid: a part can go on past a cut, and one cell can hold several parts (brokken.py)."""
    return {int(o["sj_stuk"]) for o in lijst if o is not ob for as_, c in snijvlakken()
            if raak_mm2(ob, o, as_, c) > 4.0 or raak_mm2(o, ob, as_, c) > 4.0}


def losse_brokken(ob, minstens=50.0):
    """Volumes (mm3) of the separate closed shells of a piece, only those of at least this size."""
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    gezien, uit = set(), []
    for f0 in bm.faces:
        if f0 in gezien:
            continue
        gezien.add(f0)
        rij, vol = [f0], 0.0
        while rij:
            f = rij.pop()
            ps = [l.vert.co for l in f.loops]
            vol += sum(ps[0].dot(ps[i].cross(ps[i + 1])) for i in range(1, len(ps) - 1)) / 6.0
            for v in f.verts:
                for g in v.link_faces:
                    if g not in gezien:
                        gezien.add(g)
                        rij.append(g)
        uit.append(abs(vol) * SCHAAL[0] ** 3)
    bm.free()
    return sorted((v for v in uit if v >= minstens), reverse=True)


def lees_stl(pad):
    with open(pad, "rb") as f:
        data = f.read()
    n = struct.unpack("<I", data[80:84])[0]
    ps = []
    for i in range(n):
        vals = struct.unpack("<12f", data[84 + 50 * i:84 + 50 * i + 48])
        ps += [vals[3:6], vals[6:9], vals[9:12]]
    m = [max(p[i] for p in ps) - min(p[i] for p in ps) for i in range(3)] if ps else [0, 0, 0]
    return n, m, len(data) == 84 + 50 * n


def lees_3mf(pad):
    with zipfile.ZipFile(pad) as z:
        namen = set(z.namelist())
        model = z.read("3D/3dmodel.model").decode()
    import re
    xyz = [tuple(float(x) for x in m) for m in re.findall(r'<vertex x="([^"]+)" y="([^"]+)" z="([^"]+)"', model)]
    maat_ = [max(p[i] for p in xyz) - min(p[i] for p in xyz) for i in range(3)] if xyz else [0, 0, 0]
    return {"delen": {"[Content_Types].xml", "_rels/.rels", "3D/3dmodel.model"} <= namen,
            "mm": 'unit="millimeter"' in model, "driehoeken": model.count("<triangle "), "maat": maat_}


def gaten(ob):
    return json.loads(ob.get("sj_gaten", "[]"))


def labels(ob):
    return json.loads(ob.get("sj_labels", "[]"))


def stukken():
    return sorted((o for o in bpy.context.scene.objects if o.get("sj_stuk")), key=lambda o: o["sj_stuk"])


def pen_objecten():
    return [o for o in bpy.context.scene.objects if o.get("sj_pennen")]


def bestaat(pad):
    return os.path.exists(pad) and os.path.getsize(pad) > 84


def lijmplan_fout(lijst):
    """Does the glue plan (scene["sj_stappen"]) work on the real holes? Returns (what is wrong or "", the plan).
    Per step: the holes that meet between the two halves must all point the same way, seen from the first half."""
    import json
    stappen = json.loads(bpy.context.scene.get("sj_stappen") or "null")
    if stappen is None:
        return "geen lijmplan", ""
    plek = {}
    for ob in lijst:
        for g in json.loads(ob.get("sj_gaten") or "[]"):
            as_ = tuple(round(x, 2) + 0.0 for x in g["n"]) if "n" in g else tuple(1.0 * (i == g["as"]) for i in range(3))
            plek.setdefault(tuple(round(x, 1) for x in g["p"]), []).append((int(ob["sj_stuk"]), as_, g["teken"]))
    paren = [v for v in plek.values() if len(v) == 2 and v[0][0] != v[1][0]]
    groep = {int(o["sj_stuk"]): {int(o["sj_stuk"])} for o in lijst}
    for a, b in stappen:
        if groep.get(a[0]) != set(a) or groep.get(b[0]) != set(b):
            return f"stap {a} + {b}: die helft is er nog niet", stappen
        kant = set()
        for v in paren:
            for (p, as_, teken), (q, _as, _t) in (v, v[::-1]):
                if p in a and q in b:
                    kant.add((as_, teken))
        if len(kant) > 1:
            return f"stap {a} + {b}: gaten wijzen naar {kant}", stappen
        for k in a + b:
            groep[k] = set(a) | set(b)
    los = [(v[0][0], v[1][0]) for v in paren if groep[v[0][0]] != groep[v[1][0]]]
    return (f"niet samengevoegd: {los}" if los else ""), stappen
