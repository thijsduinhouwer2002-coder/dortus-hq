# SPDX-License-Identifier: GPL-3.0-or-later
"""Cut the model along the route and note on every vertex how it moves.

The opening itself is done live by the node group. This file only stores, per
vertex, the full movement: a turn around the local centre of the model (so the
fabric follows the round shape) plus a lift.
"""

import bmesh
import bpy
import numpy as np
from mathutils import Vector
from mathutils.kdtree import KDTree

from . import route as rt

REACH = 2.7           # how far the fabric gives way, in opening half widths
FABRIC, LINING, TOOTH, PATH, TAPE, HELP = 0, 1, 2, 3, 4, 5
NORMALS = "uz_corner"  # shading of the original, carried along while cutting


def coords(bm):
    return np.array([v.co for v in bm.verts], dtype=float).reshape(-1, 3)


def falloff(u):
    """1 at the zipper, 0 at the edge of the reach, without a kink."""
    u = np.clip(np.abs(u), 0, 1)
    return (1 - u) ** 2 * (1 + 0.9 * u)


def taper(s, length, size, open_top=False):
    """The opening starts closed at the top stop and at the end stop."""
    a = np.clip(s / size, 0, 1)
    if open_top:
        a = np.ones_like(a)
    b = np.clip((length - s) / size, 0, 1)
    return (1 - (1 - a) ** 2) ** 0.8 * (1 - (1 - b) ** 2) ** 0.8


def deep_enough(f):
    """1 for the skin near the zipper, 0 for the far side of the model."""
    low = -np.maximum(f["half"] * 0.9, 0)
    return np.clip((f["h"] - low) / (0.45 * f["half"]), 0, 1)


def inside_reach(f, width):
    return (np.abs(f["d"]) < REACH * width * f["half"]) & (deep_enough(f) > 0)


def refine(bm, route, width, detail, begin, seam_step):
    """Smaller faces near the zipper only, so the fabric can bend."""
    limit = 70000 * detail
    # a long thin zipper does not need finer faces than its own length asks for
    med = max(float(np.median(route.half)), route.length / 25)
    for _round in range(14):
        bm.verts.ensure_lookup_table()
        bm.edges.ensure_lookup_table()
        co = coords(bm)
        idx = np.array([(e.verts[0].index, e.verts[1].index) for e in bm.edges], dtype=int).reshape(-1, 2)
        if not len(idx):
            return
        a, b = co[idx[:, 0]], co[idx[:, 1]]
        mid, long = (a + b) / 2, np.linalg.norm(b - a, axis=1)
        fine = med / (18.0 * detail)
        cand = np.nonzero(long > fine)[0]
        if not len(cand):
            return
        f = rt.field(route, mid[cand])
        gap = np.maximum(f["dist"] - long[cand] / 2, 0)
        half = np.maximum(f["half"] * width, route.length / 25)
        want = np.maximum(half / (6.0 * detail), med / (12 * detail)) * (1 + 1.6 * np.clip(gap / (REACH * half), 0, 1))
        want = np.where(gap < 0.35 * half, np.minimum(want, max(seam_step, med / 18.0)), want)
        front = (f["h"] > -np.maximum(1.1 * f["half"], 0) - long[cand] / 2)
        go = cand[(gap < REACH * half * 1.02) & (long[cand] > want * 1.35) & front]
        if not len(go) or len(bm.faces) + 3 * len(go) > limit + 2.5 * begin:
            return
        faces = {fc for i in go for fc in bm.edges[i].link_faces if len(fc.verts) > 3}
        edges = [bm.edges[i] for i in go]
        if faces:
            bmesh.ops.triangulate(bm, faces=list(faces))
        edges = [e for e in edges if e.is_valid]
        out = bmesh.ops.subdivide_edges(bm, edges=edges, cuts=1, use_grid_fill=False)
        ngons = {fc for e in out["geom_inner"] + out["geom_split"] if isinstance(e, bmesh.types.BMEdge)
                 for fc in e.link_faces if len(fc.verts) > 4}
        if ngons:
            bmesh.ops.triangulate(bm, faces=list(ngons))


def slit(bm, route, width):
    """Cut every face the route runs over. Returns the number of cut edges."""
    bm.verts.ensure_lookup_table()
    bm.verts.index_update()
    co = coords(bm)
    f = rt.field(route, co)
    med = float(np.median(route.half))
    last = len(route.p) - 1
    near = inside_reach(f, width) & (np.abs(f["d"]) < 1.6 * f["half"]) & (f["place"] > 0) & (f["place"] < last)
    d = f["d"].copy()
    snap = med * 0.012
    # points as good as on the line are put exactly on it
    on = near & (np.abs(d) < snap)
    for i in np.nonzero(on)[0]:
        co[i] -= f["b"][i] * d[i]
        bm.verts[i].co = co[i]
    d[on] = 0.0
    zero = {bm.verts[i] for i in np.nonzero(on)[0]}
    cross = []
    for e in bm.edges:
        i, j = e.verts[0].index, e.verts[1].index
        if near[i] and near[j] and d[i] * d[j] < 0:
            cross.append((e, e.verts[0], d[i] / (d[i] - d[j])))
    hit_faces = set()
    for e, v, fac in cross:
        hit_faces.update(e.link_faces)
        _ne, nv = bmesh.utils.edge_split(e, v, fac)
        zero.add(nv)
    for v in list(zero):
        hit_faces.update(v.link_faces)
    seam = set()
    for face in hit_faces:
        if not face.is_valid:
            continue
        vs = [v for v in face.verts if v in zero]
        if len(vs) < 2:
            continue
        done = False
        for x in range(len(vs)):
            for y in range(x + 1, len(vs)):
                if bm.edges.get((vs[x], vs[y])) is None and not done:
                    try:
                        new, loop = bmesh.utils.face_split(face, vs[x], vs[y])
                    except ValueError:
                        continue
                    if new is not None:
                        seam.add(loop.edge)
                        done = True
    bm.verts.index_update()

    maybe = list({e for v in zero for e in v.link_edges
                  if e.other_vert(v) in zero and e not in seam and len(e.link_faces) >= 2})
    if maybe:
        spots = np.array([fc.calc_center_median() for e in maybe for fc in e.link_faces]).reshape(-1, 3)
        sides, at = rt.field(route, spots)["d"], 0
        for e in maybe:
            own = sides[at:at + len(e.link_faces)]
            at += len(own)
            if own.min() < 0 < own.max():
                seam.add(e)
    seam = [e for e in seam if e.is_valid]
    if not seam:
        # flat shaded GLB files have loose faces: the line can run over a joint that is open already
        return sum(e.other_vert(v) in zero for v in zero for e in v.link_edges if e.is_boundary) // 2
    bmesh.ops.split_edges(bm, edges=seam)
    return len(seam)


def hollow_out(bm, route, bvh, width):
    """Take away what hides right behind the skin where the opening comes: a second layer, a loose part.

    The faces are small here already, so a part that also shows elsewhere keeps the piece that shows.
    """
    faces = list(bm.faces)
    centre = np.array([fc.calc_center_median() for fc in faces]).reshape(-1, 3)
    f = rt.field(route, centre)
    half = f["half"] * width
    maybe = (np.abs(f["d"]) < half * 1.2) & (np.abs(f["along"]) < half * 0.1) & (f["h"] < half) & (f["h"] > -1.6 * half)
    gone = []
    for i in np.nonzero(maybe)[0]:
        far = float(half[i])
        hit = bvh.ray_cast(Vector(centre[i] + f["n"][i] * far * 2.5), Vector(-f["n"][i]), far * 2.5)
        if hit[0] is not None and hit[3] < far * 2.46:
            gone.append(faces[i])
    if gone and len(gone) < len(faces):
        bmesh.ops.delete(bm, geom=gone, context="FACES")
        # new points would land in the holes this leaves in the list, and the notes per point go by order
        temp = bpy.data.meshes.new("Zipper Temp")
        bm.to_mesh(temp)
        bm.clear()
        bm.from_mesh(temp)
        bpy.data.meshes.remove(temp)


def build(source, route, look, name, bvh):
    """Mesh with fabric, lining, tape, tooth points and the slider path.

    source: a bpy mesh in place (scale and rotation applied), or None for a
    zipper on its own. look: settings dict.
    """
    bm = bmesh.new()
    uvs = None
    parts, mats = [], 0
    try:
        if source is not None:
            mats = max(1, len(source.materials))
            near, rest = set_aside(source, route, look["width"])
            try:
                uvs = fabric(bm, near, route, look, bvh, parts, mats)
                if rest is not None:
                    put_back(bm, rest, route, parts)
            finally:
                for temp in (near, rest):
                    if temp is not None and temp != source:
                        bpy.data.meshes.remove(temp)
            uvs = bm.loops.layers.uv.active or uvs
        else:
            uvs = bm.loops.layers.uv.new("UVMap")
        add = point_maker(bm, route, look["follow"])
        tape(bm, bvh, route, look, mats + 1 if source is not None else 0, uvs, parts, add)
        teeth(bvh, route, look, parts, add)
        track(bm, route, parts, add)
        mesh = bpy.data.meshes.new(name)
        bm.to_mesh(mesh)
    finally:
        bm.free()
    if source is not None:
        for m in source.materials:
            mesh.materials.append(m)
        while len(mesh.materials) < mats:
            mesh.materials.append(None)
    write(mesh, parts, look["follow"])
    old_shading(mesh)
    return mesh


BIG = 30000          # from this many faces on, the part that never moves is left alone


def set_aside(source, route, width):
    """(piece around the zipper, the rest or None). A scan has most of its faces far away from the zipper."""
    if len(source.polygons) < BIG:
        return source, None
    co = np.empty(len(source.vertices) * 3)
    source.vertices.foreach_get("co", co)
    _place, dist = rt.nearest(route, co.reshape(-1, 3))
    first, corner = np.empty(len(source.polygons), np.int32), np.empty(len(source.loops), np.int32)
    source.polygons.foreach_get("loop_start", first)
    source.loops.foreach_get("vertex_index", corner)
    # everything the fabric reaches along a round model, and a good margin
    near = np.minimum.reduceat(dist[corner], first) < (REACH + 0.6) * max(width, 1.0) * float(route.half.max())
    if near.sum() > 0.75 * len(near) or not near.any():
        return source, None
    had = NORMALS in source.attributes
    if not had:
        value = np.empty(len(source.loops) * 3, np.float32)
        source.corner_normals.foreach_get("vector", value)
        source.attributes.new(NORMALS, "FLOAT_VECTOR", "CORNER").data.foreach_set("vector", value)
    out = []
    for drop in (~near, near):
        bm = bmesh.new()
        try:
            bm.from_mesh(source)
            bm.faces.ensure_lookup_table()
            bmesh.ops.delete(bm, geom=[bm.faces[i] for i in np.nonzero(drop)[0]], context="FACES")
            me = source.copy()
            bm.to_mesh(me)
        finally:
            bm.free()
        out.append(me)
    if not had:
        source.attributes.remove(source.attributes[NORMALS])
    return out


def put_back(bm, rest, route, parts):
    """The faces that were set aside, with points that never move."""
    bm.from_mesh(rest)
    n = len(rest.vertices)
    co = np.empty(n * 3)
    rest.vertices.foreach_get("co", co)
    still = {k: np.zeros((n,) + v.shape[1:], v.dtype) for k, v in parts[0].items()}
    still["co"] = co.reshape(-1, 3)
    still["kind"][:] = FABRIC
    still["side"][:] = 1.0
    still["s"][:] = route.length
    for key, value in (("nrm", route.n), ("tan", route.t), ("fwd", route.fwd), ("cen", route.p)):
        still[key][:] = value[-1]
    parts.append(still)


def point_maker(bm, route, follow):
    """Adds points. With an armature they take the bone weights of the nearest skin point."""
    if not follow or not len(bm.verts):
        return lambda x, like=None: bm.verts.new(x)
    bm.verts.ensure_lookup_table()
    co = coords(bm)
    _place, dist = rt.nearest(route, co)
    near = np.nonzero(dist < 1.5 * float(np.median(route.half)))[0]
    if len(near) < 4:
        near = np.argsort(dist)[:200]
    tree = KDTree(len(near))
    for i in near:
        tree.insert(co[i], int(i))
    tree.balance()
    skin = [bm.verts[i] for i in range(len(bm.verts))]
    return lambda x, like=None: bm.verts.new(x, skin[tree.find(Vector(x if like is None else like))[1]])


def keep_shading(mesh):
    """Models from games and shops often bring their own shading. Note it on the corners."""
    if not mesh.has_custom_normals:
        return
    value = np.empty(len(mesh.loops) * 3, np.float32)
    mesh.corner_normals.foreach_get("vector", value)
    mesh.attributes.new(NORMALS, "FLOAT_VECTOR", "CORNER").data.foreach_set("vector", value)


def turn_shading(mesh, faces=None):
    """The noted shading of faces that were turned around. faces: True per turned face, or None for all."""
    layer = mesh.attributes.get(NORMALS)
    if layer is None:
        return
    value = np.empty(len(mesh.loops) * 3, np.float32)
    layer.data.foreach_get("vector", value)
    sign = np.full(len(mesh.loops), -1.0, np.float32)
    if faces is not None:
        first = np.empty(len(mesh.polygons), np.int32)
        mesh.polygons.foreach_get("loop_start", first)
        sign = np.repeat(np.where(faces, -1.0, 1.0), np.diff(np.append(first, len(mesh.loops)))).astype(np.float32)
    layer.data.foreach_set("vector", value * np.repeat(sign, 3))


def old_shading(mesh):
    layer = mesh.attributes.get(NORMALS)
    if layer is None:
        return
    value = np.empty(len(mesh.loops) * 3, np.float32)
    layer.data.foreach_get("vector", value)
    mesh.attributes.remove(layer)
    value = value.reshape(-1, 3)
    long = np.linalg.norm(value, axis=1, keepdims=True)
    value = np.where(long > 0.05, value / np.maximum(long, 1e-9), 0)
    mesh.normals_split_custom_set(value.tolist())


def fabric(bm, source, route, look, bvh, parts, lining_slot):
    """The model itself: finer near the zipper, cut open, with a lining behind the moving part."""
    width, lift, thick, detail = look["width"], look["lift"], look["thickness"], look["detail"]
    if NORMALS not in source.attributes:
        keep_shading(source)
    own = NORMALS in source.attributes
    bm.from_mesh(source)
    loose = [v for v in bm.verts if not v.link_faces]
    if loose:
        bmesh.ops.delete(bm, geom=loose, context="VERTS")
    # flat shaded models keep their look: sharp edges instead of flat faces
    for e in bm.edges:
        if not own and any(not fc.smooth for fc in e.link_faces) and e.calc_face_angle(0) > 0.01:
            e.smooth = False
    for fc in bm.faces:
        fc.smooth = True
    refine(bm, route, width, detail, len(bm.faces), max(look["size"] * 0.8, route.length / 400) / detail)
    if not slit(bm, route, width):
        raise rt.RouteError("The zipper line does not touch the surface. Draw it again, a bit longer")

    if look["inside"] != "NONE":
        hollow_out(bm, route, bvh, width)
    bm.normal_update()
    bm.faces.index_update()
    bm.verts.index_update()
    bm.verts.ensure_lookup_table()
    co = coords(bm)
    f = rt.field(route, co)
    med = float(np.median(route.half))
    side = np.sign(f["d"])
    # on the cut itself the neighbours tell the side
    unsure = np.nonzero(np.abs(f["d"]) < med * 0.02)[0]
    if len(unsure):
        need = sorted({fc for i in unsure for fc in bm.verts[i].link_faces}, key=lambda fc: fc.index)
        where = {fc.index: k for k, fc in enumerate(need)}
        centre = np.array([fc.calc_center_median() for fc in need]).reshape(-1, 3)
        fd = rt.field(route, centre)["d"] if len(need) else []
        for i in unsure:
            ds = [fd[where[fc.index]] for fc in bm.verts[i].link_faces]
            if ds:
                side[i] = 1.0 if sum(ds) > 0 else -1.0
    normal = np.array([v.normal for v in bm.verts], dtype=float).reshape(-1, 3)
    data = motion(route, f, side, width, lift, look)
    data.update(kind=np.zeros(len(co), int), off=np.zeros((len(co), 3)), nrm=f["n"], tan=f["t"], fwd=f["fwd"], co=co,
                place=f["place"])
    # models from games often have loose faces that only look joined: treat points
    # on the same spot (and the same side of the cut) as one
    at_cut = np.where(np.abs(f["d"]) < med * 0.02, side, 0)
    key = np.column_stack([np.round(co / (med * 1e-4)), at_cut]).astype(np.int64)
    _u, spot = np.unique(key, axis=0, return_inverse=True)
    spot = spot.reshape(-1)
    pairs = spot[np.array([(e.verts[0].index, e.verts[1].index) for e in bm.edges], int).reshape(-1, 2)]
    pairs = pairs[pairs[:, 0] != pairs[:, 1]]
    total = np.zeros((spot.max() + 1, 3))
    np.add.at(total, spot, normal)
    normal = rt.unit(total[spot])
    mend(data, pairs, spot, np.abs(f["d"]) > 1.1 * f["half"])
    keep_out(pairs, spot, bvh, data, med, thick)
    unfold(bm, pairs, spot, data, np.abs(f["d"]) > 0.25 * f["half"], med * 0.08)
    look["raised"] = raised(f, data, side, route, med)

    # a strand that the cut missed, for example in a deep fold, would hang across the opening
    pull = data["full"] * np.where(np.abs(data["full"]) > 0.12 * med, 1, 0)
    strands = [fc for fc in bm.faces
               if min(pull[v.index] for v in fc.verts) < 0 < max(pull[v.index] for v in fc.verts)]
    if strands:
        bmesh.ops.delete(bm, geom=strands, context="FACES_ONLY")
        bm.verts.ensure_lookup_table()

    # lining: a second layer under the moving part, joined at the cut
    parts.append(data)
    moving = (np.abs(data["full"]) > 1e-4 * med)
    # with nothing inside you look at the back of the model: then line all of it
    whole = look["inside"] == "NONE" and len(bm.faces) < 300000
    # models for printing have an inner wall that looks the other way: that needs no lining
    if not whole:
        # farther away nobody sees it, and in a sharp fold such as an armpit it would come out
        moving &= (np.abs(f["d"]) < 1.7 * f["half"] * width) & (np.abs(f["along"]) < f["half"])
    inner = moving & ((normal * f["n"]).sum(1) < -0.2)
    below = [fc for fc in bm.faces if whole or
             any(moving[v.index] for v in fc.verts) and not all(inner[v.index] for v in fc.verts)]
    border = edge_spots(bm, spot) if whole else set()
    seam_vert = np.abs(f["d"]) < med * 0.03
    rim = []
    for fc in below:
        for lp in fc.loops:
            a, b = lp.vert, lp.link_loop_next.vert
            if len(lp.edge.link_faces) == 1 and (seam_vert[a.index] and seam_vert[b.index] or lp.edge in border):
                rim.append((a, b))
    used = sorted({v.index for fc in below for v in fc.verts})
    low = {k: v[used].copy() for k, v in data.items()}
    low["kind"][:] = LINING
    depth = np.zeros(len(co))
    depth[used] = room_inside(bvh, co[used], normal[used], thick)
    shallower(below, co, normal, depth, spot)
    depth = np.maximum(depth, 0.08 * thick)      # two layers on the same spot flicker
    low["off"] = -normal[used] * depth[used][:, None]
    uvs = bm.loops.layers.uv.active or bm.loops.layers.uv.new("UVMap")
    old = {i: bm.verts[i] for i in used}
    twin = {i: bm.verts.new(co[i], old[i]) for i in used}
    parts.append(low)
    del old
    for fc in below:
        try:
            # same first point, so uneven quads fold over the same diagonal as the skin
            nf = bm.faces.new([twin[v.index] for v in (fc.verts[0], *reversed(fc.verts[1:]))])
        except ValueError:          # the model has the same face twice
            continue
        nf.material_index, nf.smooth = lining_slot, True
    for a, b in rim:
        try:
            nf = bm.faces.new([b, a, twin[a.index], twin[b.index]])
        except ValueError:
            continue
        nf.material_index, nf.smooth = lining_slot, False
    return uvs


def room_inside(bvh, co, normal, want):
    """How far a point can go inward without coming out on the other side of a thin part."""
    step = np.full(len(co), float(want))
    for i in range(len(co)):
        hit = bvh.ray_cast(Vector(co[i] - normal[i] * want * 0.02), Vector(-normal[i]), want * 3.4)
        if hit[0] is not None:
            step[i] = min(want, hit[3] * 0.3)
    return step


def shallower(faces, co, normal, depth, spot):
    """In sharp folds the layer inside would turn over and show on the outside. Bring it closer there."""
    tri = np.array([(fc.verts[0].index, fc.verts[i].index, fc.verts[i + 1].index)
                    for fc in faces for i in range(1, len(fc.verts) - 1)], int).reshape(-1, 3)
    if not len(tri):
        return
    a, b, c = co[tri[:, 0]], co[tri[:, 1]], co[tri[:, 2]]
    out = np.cross(b - a, c - a)
    size = (out * out).sum(1)
    # a sliver between points on one line turns over at the smallest rounding, and nobody sees it
    long = np.maximum(((b - a) ** 2).sum(1), ((c - a) ** 2).sum(1))
    real = size > 1e-4 * long * long
    for _ in range(8):
        low = co - normal * depth[:, None]
        a, b, c = low[tri[:, 0]], low[tri[:, 1]], low[tri[:, 2]]
        bad = (np.cross(b - a, c - a) * out).sum(1) < 0.1 * size
        bad &= real
        if not bad.any():
            return
        fold = np.zeros(spot.max() + 1, bool)
        fold[spot[tri[bad].ravel()]] = True
        depth[fold[spot]] *= 0.5


def edge_spots(bm, spot):
    """Real outer edges, such as a neck opening. Loose faces that only look joined do not count."""
    seen = {}
    for e in bm.edges:
        if len(e.link_faces) == 1:
            seen.setdefault(tuple(sorted((spot[e.verts[0].index], spot[e.verts[1].index]))), []).append(e)
    return {row[0] for row in seen.values() if len(row) == 1}


def soften(value, fixed, pairs, rounds):
    """Spread values per spot over the neighbours; never below the fixed values."""
    share = np.maximum(np.bincount(pairs.ravel(), minlength=len(value)), 1)
    a, b, n = pairs[:, 0], pairs[:, 1], len(value)
    for _ in range(rounds):
        total = np.bincount(a, value[b], n) + np.bincount(b, value[a], n)
        value = np.maximum(fixed, 0.4 * value + 0.6 * total / share)
    return value


def mend(data, pairs, spot, free):
    """Where neighbours would be pulled apart (a leg next to the belly), hold both back."""
    ax, ang = data["tan"], data["ang"]
    move = data["cen"] + turned(data["co"] - data["cen"], ax, ang) + turned(data["up"], ax, ang) - data["co"]
    first = np.zeros(spot.max() + 1, int)
    first[spot] = np.arange(len(spot))
    a, b = first[pairs[:, 0]], first[pairs[:, 1]]
    long = np.linalg.norm(data["co"][a] - data["co"][b], axis=1)
    torn = (np.linalg.norm(move[a] - move[b], axis=1) > 2.0 * long + 1e-9) & free[a] & free[b]
    if not torn.any():
        return
    fixed = np.zeros(len(first))
    fixed[pairs[torn].ravel()] = 1.0
    hold = soften(fixed.copy(), fixed, pairs, 25)
    keep = 1.0 - np.clip(hold[spot] * 1.3, 0, 1) * free
    for k in ("full", "ang", "lean"):
        data[k] = data[k] * keep
    data["up"] = data["up"] * keep[:, None]


def turned(v, axis, angle):
    """Turn vectors around unit axes (Rodrigues)."""
    c, s = np.cos(angle)[:, None], np.sin(angle)[:, None]
    return v * c + np.cross(axis, v) * s + axis * (axis * v).sum(1)[:, None] * (1 - c)


def keep_out(pairs, spot, bvh, data, med, thick):
    """Fabric that slides over a bump or into a hollow stays on the outside.

    Measures where every point ends up when fully open and adds just enough lift
    to stay clear of the original surface. The lift is spread over the neighbours.
    """
    go = np.nonzero(np.abs(data["full"]) > med * 0.01)[0]
    if not len(go):
        return
    ax, ang = data["tan"][go], data["ang"][go]
    end = data["cen"][go] + turned(data["co"][go] - data["cen"][go], ax, ang) + turned(data["up"][go], ax, ang)
    # only as far as the point really moves, so far away skin stays put
    free = np.minimum(thick * 0.9, np.abs(data["full"][go]) * 0.35)
    need = np.zeros(len(data["co"]))
    for k, i in enumerate(go):
        near, normal, _f, _d = bvh.find_nearest(Vector(end[k]), med * 2.0)
        if near is not None:
            below = float((Vector(end[k]) - near).dot(normal))
            need[i] = min(max(0.0, free[k] - below), med * 0.6)
    if need.max() <= 0:
        return
    fixed = np.zeros(spot.max() + 1)
    np.maximum.at(fixed, spot, need)
    soft = soften(fixed.copy(), fixed, pairs, 12)[spot]
    soft *= np.clip(np.abs(data["full"]) / (med * 0.15), 0, 1)
    data["up"] += data["nrm"] * soft[:, None]


def unfold(bm, pairs, spot, data, free, reach):
    """Where the moving fabric would crumple against skin that stays, such as an armpit, spread the move out."""
    moves = np.abs(data["full"]) > 1e-6
    tri = np.array([(fc.verts[0].index, fc.verts[i].index, fc.verts[i + 1].index)
                    for fc in bm.faces if any(moves[v.index] for v in fc.verts)
                    for i in range(1, len(fc.verts) - 1)], int).reshape(-1, 3)
    if not len(tri):
        return
    co, ax, ang, n = data["co"], data["tan"], data["ang"], spot.max() + 1
    base = data["cen"] + turned(co - data["cen"], ax, ang) - co

    def out(x):
        return np.cross(x[tri[:, 1]] - x[tri[:, 0]], x[tri[:, 2]] - x[tri[:, 0]])

    old = out(co)
    want = turned(old, ax[tri[:, 0]], ang[tri[:, 0]] * 0.5)
    size = np.maximum((old * old).sum(1), 1e-30)
    share = np.maximum(np.bincount(pairs.ravel(), minlength=n), 1)[:, None]
    fixed = np.bincount(spot, ~free, n) > 0
    first = np.zeros(n, int)
    first[spot] = np.arange(len(spot))
    a, b = pairs[:, 0], pairs[:, 1]
    zone, part, apart = np.zeros(n), None, set()
    before = data["up"].copy()

    def crumpled(up):
        """How much skin is folded over, per triangle, half way and fully open."""
        found = np.zeros(len(tri))
        for stand in (0.5, 1.0):
            way = (out(co + stand * (base + turned(up, ax, ang))) * want).sum(1)
            found += np.sqrt(size) * (way < 0)
        return found

    for _ in range(5):
        move = base + turned(data["up"], ax, ang)
        bad = (out(co + move) * want).sum(1) < 0
        if not bad.any():
            break
        zone[spot[tri[bad].ravel()]] = 1.0
        near = soften(zone.copy(), zone, pairs, 8)
        near = np.clip(near * 1.5, 0, 1) * ~fixed
        # loose parts that lie against each other must keep moving as one
        if part is None:
            part = np.arange(n)
            while True:
                low = np.minimum(part[a], part[b])
                if (part[a] == part[b]).all():
                    break
                np.minimum.at(part, a, low)
                np.minimum.at(part, b, low)
                part = part[part]
            # only what lies near the moving skin, a scan has far more points than that
            spots, mine = co[first], np.unique(tri)
            low, high = co[mine].min(0) - reach, co[mine].max(0) + reach
            close = np.nonzero(((spots > low) & (spots < high)).all(1))[0]
            tree = KDTree(len(close))
            for i in close:
                tree.insert(spots[i], int(i))
            tree.balance()
        for i in np.nonzero(near > 0.02)[0]:
            if part[i] not in apart and any(part[k] != part[i] for _x, k, _d in tree.find_range(co[first[i]], reach)):
                apart.add(part[i])
        if apart:
            near[np.isin(part, list(apart))] = 0
        went = move[first]
        calm = went.copy()
        for _k in range(15):
            total = np.stack([np.bincount(a, calm[b, c], n) + np.bincount(b, calm[a, c], n) for c in range(3)], 1)
            calm += (total / share - calm) * near[:, None]
        extra = (calm - went)[spot] * free[:, None]
        data["up"] = data["up"] + turned(extra, ax, -ang)
    # keep it only in the places where it really helped
    new = data["up"]
    went = np.bincount(spot, np.linalg.norm(new - before, axis=1), n) > 0
    group = np.arange(n)
    link = pairs[went[a] & went[b]]
    while True:
        low = group.copy()
        np.minimum.at(low, link[:, 0], group[link[:, 1]])
        np.minimum.at(low, link[:, 1], group[link[:, 0]])
        low = low[low]
        if (low == group).all():
            break
        group = low
    was, now = crumpled(before), crumpled(new)
    own = np.where(went[spot[tri]], group[spot[tri]], -1).max(1)
    hit = own >= 0
    gain = np.bincount(own[hit], (was - now)[hit], n)
    had = np.bincount(own[hit], was[hit], n)
    keep = went & (gain[group] > 0.5 * had[group])
    data["up"] = np.where(keep[spot][:, None], new, before)


def raised(f, data, side, route, med):
    """Extra lift of the two cut edges along the zipper, for the tape and teeth to follow."""
    grid = np.linspace(0, route.length, 121)
    out = {}
    lift = (data["up"] * f["n"]).sum(1)
    for sign in (1.0, -1.0):
        m = (np.abs(f["d"]) < med * 0.12) & (side == sign) & (f["place"] > 0) & (np.abs(f["h"]) < med)
        if m.sum() < 2:
            out[sign] = (grid, None)
            continue
        order = np.argsort(f["s"][m])
        out[sign] = (grid, rt.smooth(np.interp(grid, f["s"][m][order], lift[m][order]), 2))
    return out


def follow(route, look, bvh, s, d, sign, height):
    """Tape and teeth lie on the real surface and rise with the fabric edge."""
    f, co = strip_field(route, s, d, np.zeros(len(s)))
    ground = np.zeros(len(s))
    if bvh is not None:
        far = float(np.median(route.half)) * 0.8
        for i in range(len(s)):
            hit = bvh.ray_cast(Vector(co[i] + f["n"][i] * far), Vector(-f["n"][i]), far * 1.6)
            if hit[0] is not None:
                ground[i] = far - hit[3]
        ground = rt.smooth(ground, 3)
    f, co = strip_field(route, s, d, ground + height)
    f["h"] = np.zeros(len(s))
    data = motion(route, f, np.full(len(s), sign), look["width"], look["lift"], look)
    grid, extra = look.get("raised", {}).get(sign, (None, None))
    if extra is not None:
        own = (data["up"] * f["n"]).sum(1)
        want = np.interp(s, grid, extra)
        data["up"] = f["n"] * np.maximum(own, want)[:, None]
    data.update(off=np.zeros((len(s), 3)), nrm=f["n"], tan=f["t"], fwd=f["fwd"], co=co, place=f["place"])
    return data, co


def motion(route, f, side, width, lift, look):
    """Full movement for points described by a field."""
    half = f["half"] * width
    # parts that stick out far from the zipper line move less
    u = np.hypot(f["d"], np.maximum(f["h"], 0) * 1.4) / np.maximum(REACH * half, 1e-9)
    ends = taper(f["s"], route.length, max(look["taper"] * route.length, 1e-9), look["ends"] == "OPEN")
    w = falloff(u) * deep_enough(f) * ends
    beyond = (f["place"] <= 0) | (f["place"] >= len(route.p) - 1)
    away = np.abs(f["along"]) / np.maximum(half, 1e-9)
    w = np.where(beyond, w * np.clip(1 - away, 0, 1), w)
    full = side * half * w
    raise_ = lift * half * w * w
    # the edge of the fabric leans outward as much as the lift climbs
    lean = side * np.arctan(lift * 1.1) * w
    return {
        "full": full, "s": f["s"], "ang": full / f["r"], "lean": lean,
        "cen": f["c"], "up": f["n"] * raise_[:, None], "side": side,
    }


def strip_field(route, s, d, h=0.0):
    """Field for points placed at (s, d) near the zipper."""
    place = np.interp(s, route.s, np.arange(len(route.s)))
    p, t, n = rt.at(route.p, place), rt.unit(rt.at(route.t, place)), rt.at(route.n, place)
    n = rt.unit(n - (n * t).sum(1)[:, None] * t)
    fwd = rt.at(route.fwd, place)
    fwd = rt.unit(fwd - (fwd * n).sum(1)[:, None] * n)
    b = np.cross(fwd, n)
    r = 1.0 / rt.at(route.curv, place)
    c = p - n * r[:, None]
    a = d / r
    nn = n * np.cos(a)[:, None] + b * np.sin(a)[:, None]
    co = c + nn * (r + h)[:, None]
    zero = np.zeros(len(s))
    return {"place": place, "dist": np.abs(d), "s": s, "along": zero, "p": p, "t": t, "n": nn, "fwd": fwd,
            "b": b, "c": c, "r": r, "half": rt.at(route.half, place), "d": d, "h": zero + h}, co


def tape(bm, bvh, route, look, mat, uvs, parts, add):
    size = look["size"]
    rows = max(40, min(600, int(route.length / (size * 0.7))))
    cols = (0.0, 0.5, 1.0)
    ss = np.linspace(0, route.length, rows)
    for side in (1.0, -1.0):
        grid = []
        for layer in (1, 0):
            for c in cols:
                d = np.full(rows, side * (size * 0.12 + c * look["tape"]))
                h = np.full(rows, size * 0.10 * layer - size * 0.02 * (1 - layer))
                data, co = follow(route, look, bvh, ss, d, side, h)
                data["kind"] = np.full(rows, TAPE)
                parts.append(data)
                grid.append([add(x) for x in co])
        # top layer 0..2, bottom 3..5
        order = [grid[0], grid[1], grid[2], grid[5], grid[4], grid[3]]
        for q in range(6):
            A, B = order[q], order[(q + 1) % 6]
            for i in range(rows - 1):
                quad = [A[i], B[i], B[i + 1], A[i + 1]]
                if side > 0:
                    quad.reverse()
                nf = bm.faces.new(quad)
                nf.material_index, nf.smooth = mat, False
                for lp, uv in zip(nf.loops, ((0, i), (1, i), (1, i + 1), (0, i + 1))):
                    lp[uvs].uv = uv


def teeth(bvh, route, look, parts, add):
    size = look["size"]
    pitch = size * 0.82
    count = max(4, int(route.length / pitch))
    margin = pitch * 1.0
    for side, shift in ((1.0, 0.0), (-1.0, 0.5)):
        s = margin + (np.arange(count) + shift) * (route.length - 2 * margin) / count
        d = np.full(count, side * size * 0.30)
        data, co = follow(route, look, bvh, s, d, side, np.full(count, size * 0.22))
        data["kind"] = np.full(count, TOOTH)
        for x in co:
            add(x)
        parts.append(data)


def track(bm, route, parts, add):
    """The line the slider runs over: in threes, with a point ahead and one outward to measure bending."""
    n = len(route.p)
    f, co = strip_field(route, route.s, np.zeros(n), np.zeros(n))
    data = motion(route, f, np.zeros(n), 1.0, 0.0, {"taper": 0.1, "ends": "CLOSED"})
    data.update(off=np.zeros((n, 3)), nrm=f["n"], tan=f["t"], fwd=f["fwd"], co=co, place=f["place"])
    arm = float(np.median(route.half)) * 0.3
    data = {k: np.repeat(v, 3, axis=0) for k, v in data.items()}
    data["co"][1::3] += f["t"] * arm
    data["co"][2::3] += f["n"] * arm
    data["kind"] = np.tile((PATH, HELP, HELP), n)
    prev = None
    for i, x in enumerate(data["co"]):
        if not i % 3:
            home = x
            v = add(x)
            if prev is not None:
                bm.edges.new((prev, v))
            prev = v
        else:
            add(x, home)
    parts.append(data)


def join(parts):
    return {k: np.concatenate([p[k] for p in parts]) for k in parts[0]}


NAMES = {"s": ("uz_s", "FLOAT"), "ang": ("uz_ang", "FLOAT"), "lean": ("uz_lean", "FLOAT"),
         "side": ("uz_side", "FLOAT"), "kind": ("uz_kind", "INT"), "cen": ("uz_cen", "FLOAT_VECTOR"),
         "up": ("uz_up", "FLOAT_VECTOR"), "off": ("uz_off", "FLOAT_VECTOR"),
         "nrm": ("uz_nrm", "FLOAT_VECTOR"), "tan": ("uz_tan", "FLOAT_VECTOR"),
         "fwd": ("uz_fwd", "FLOAT_VECTOR")}


BENT = {"co": ("uz_co", "FLOAT_VECTOR"), "place": ("uz_place", "FLOAT"), "base": ("uz_base", "FLOAT")}


def write(mesh, parts, follow):
    data = join(parts)
    names = dict(NAMES)
    if follow:                                   # only needed for models that bend
        data["base"] = np.full(len(data["s"]), len(data["s"]) - len(parts[-1]["s"]))
        data["place"] = np.minimum(data["place"], len(parts[-1]["s"]) // 3 - 1.001)
        names.update(BENT)
    if len(data["s"]) != len(mesh.vertices):
        raise RuntimeError("Zipper: %d points noted, %d in the mesh" % (len(data["s"]), len(mesh.vertices)))
    for key, (name, kind) in names.items():
        old = mesh.attributes.get(name)
        if old:
            mesh.attributes.remove(old)
        layer = mesh.attributes.new(name, kind, "POINT")
        value = data[key]
        if kind == "FLOAT_VECTOR":
            layer.data.foreach_set("vector", np.asarray(value, np.float32).ravel())
        elif kind == "INT":
            layer.data.foreach_set("value", np.asarray(value, np.int32))
        else:
            layer.data.foreach_set("value", np.asarray(value, np.float32))
    mesh.update()
