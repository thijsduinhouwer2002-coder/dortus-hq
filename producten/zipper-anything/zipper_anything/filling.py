# SPDX-License-Identifier: GPL-3.0-or-later
"""The smooth body behind the opening.

It is not a copy of the model but a new skin: a grid along the zipper, laid on the model from the outside, calmed
down and pressed inward. So holes, loose parts and rough scans never show in it, and its size does not depend on
the number of faces of the model.
"""

import bmesh
import bpy
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from mathutils.kdtree import KDTree

from . import hardware, nodes, route as rt, shell

ROWS, SIDES = 72, 33
SPAN = 1.75          # how far it goes sideways, in half widths of the opening
OVER = 0.6           # and past both ends of the zipper


def lowest(a, reach, axis):
    out = a.copy()
    for k in range(1, reach + 1):
        for sign in (1, -1):
            b = np.roll(a, sign * k, axis)
            cut = [slice(None)] * 2
            cut[axis] = slice(0, k) if sign > 0 else slice(-k, None)
            b[tuple(cut)] = np.inf
            out = np.minimum(out, b)
    return out


def blur(a, rounds):
    for _ in range(rounds):
        for axis in (0, 1):
            b = np.pad(a, [(1, 1) if k == axis else (0, 0) for k in (0, 1)], mode="edge")
            a = 0.25 * np.take(b, range(0, b.shape[axis] - 2), axis) + 0.5 * a + \
                0.25 * np.take(b, range(2, b.shape[axis]), axis)
    return a


def fill_gaps(a):
    """Missing places get the mean of their neighbours."""
    a = a.copy()
    for _ in range(sum(a.shape)):
        gone = ~np.isfinite(a)
        if not gone.any() or gone.all():
            break
        b = np.pad(a, 1, constant_values=np.nan)
        near = np.stack([b[:-2, 1:-1], b[2:, 1:-1], b[1:-1, :-2], b[1:-1, 2:]])
        ok = np.isfinite(near)
        count = ok.sum(0)
        mean = np.where(ok, near, 0).sum(0) / np.maximum(count, 1)
        a = np.where(gone & (count > 0), mean, a)
    return np.where(np.isfinite(a), a, 0.0)


def keep_hidden(context, new, inner, route, look, med):
    """Beside the opening the body has to stay under the skin, whatever the skin does while it slides aside.

    Looks at the real result at a few positions of the slider. What sticks out is pressed in, or left out.
    """
    mod = nodes.modifier(new)
    was, bent = nodes.read(mod, "Open"), [m for m in new.modifiers if m != mod and m.show_viewport]
    me = inner.data
    co = np.empty(len(me.vertices) * 3)
    me.vertices.foreach_get("co", co)
    co = co.reshape(-1, 3)
    f = rt.field(route, co)
    half = f["half"] * look["width"]
    ends = shell.taper(f["s"], route.length, max(look["taper"] * route.length, 1e-9), look["ends"] == "OPEN")
    vee, trees = float(nodes.read(mod, "V Length")), []
    spread = min(1.0, float(nodes.read(mod, "Spread")))
    try:
        for m in bent:
            m.show_viewport = False
        for stand in (0.0, 0.3, 0.6, 1.0):
            nodes.put(mod, "Open", stand)
            new.update_tag()
            context.view_layer.update()
            ev = new.evaluated_get(context.evaluated_depsgraph_get())
            skin = ev.to_mesh()
            p, first = np.empty(len(skin.vertices) * 3), np.empty(len(skin.polygons), np.int32)
            corner = np.empty(len(skin.loops), np.int32)
            skin.vertices.foreach_get("co", p)
            skin.polygons.foreach_get("loop_start", first)
            skin.loops.foreach_get("vertex_index", corner)
            ev.to_mesh_clear()
            p = p.reshape(-1, 3)
            _w, dist = rt.nearest(route, p)
            near = np.minimum.reduceat(dist[corner], first) < 3.2 * float(route.half.max()) * look["width"]
            stop = np.append(first[1:], len(corner))
            faces = [corner[a:b].tolist() for a, b in zip(first[near], stop[near])]
            g = np.clip((stand * route.length - f["s"]) / max(vee, 1e-9), 0, 1)
            edge = half * ends * g * g * (3 - 2 * g) * spread
            trees.append((BVHTree.FromPolygons(p.tolist(), faces), np.abs(f["d"]) > edge * 1.12 + look["size"] * 1.0))
    finally:
        for m in bent:
            m.show_viewport = True
        nodes.put(mod, "Open", was)
        new.update_tag()
        context.view_layer.update()

    def sticks_out(ids):
        out = []
        for i in ids:
            for tree, covered in trees:
                # three rays close together, one alone can slip through a seam
                if covered[i] and all(tree.ray_cast(Vector(co[i] + f["n"][i] * med * 0.002 + f["t"][i] * x * med
                                                           + f["b"][i] * x * 0.6 * med), Vector(f["n"][i]),
                                                    med * 2.5)[0] is None for x in (0.0, 0.013, -0.017)):
                    out.append(i)
                    break
        return out

    pairs = np.empty(len(me.edges) * 2, np.int32)
    me.edges.foreach_get("vertices", pairs)
    pairs = pairs.reshape(-1, 2)
    bad = sticks_out(range(len(co)))
    for _ in range(6):
        if not bad:
            break
        push = np.zeros(len(co))
        push[bad] = 0.15 * med
        push = shell.soften(push.copy(), push, pairs, 14)
        co -= f["n"] * push[:, None]
        bad = sticks_out(range(len(co)))
    if inner.data.shape_keys is None:
        me.vertices.foreach_set("co", co.ravel())
    if bad:
        # only at the outer rim, a hole in the middle would be worse
        rim = [i for i in bad if abs(f["d"][i]) > 0.9 * half[i] or abs(f["along"][i]) > 0.05 * half[i]]
        bm = bmesh.new()
        bm.from_mesh(me)
        bm.verts.ensure_lookup_table()
        bmesh.ops.delete(bm, geom=[bm.verts[i] for i in rim], context="VERTS")
        bm.to_mesh(me)
        bm.free()
    me.update()


def even_weights(bm, verts, shape):
    """Bone weights and shape key moves flow over from point to point, else the body creases when it bends."""
    layer = bm.verts.layers.deform.active
    if layer is not None:
        had = [dict(v[layer].items()) for v in verts]
        groups = sorted({g for d in had for g in d})
        soft = {g: blur(np.array([d.get(g, 0.0) for d in had]).reshape(shape), 10).ravel() for g in groups}
        for i, v in enumerate(verts):
            v[layer].clear()
            for g in groups:
                if soft[g][i] > 0.001:
                    v[layer][g] = float(soft[g][i])
    for name in bm.verts.layers.float_vector.keys():
        move = bm.verts.layers.float_vector[name]
        value = np.array([v[move] for v in verts]).reshape(*shape, 3)
        value = np.stack([blur(value[:, :, k], 6) for k in range(3)], -1).reshape(-1, 3)
        for v, x in zip(verts, value):
            v[move] = x


def make(mesh, bvh, route, look, med, name, thin=False):
    """thin: one layer close behind the opening, for cups and clothes, where a body inside would show."""
    width = look["width"]
    middle = np.linspace(0, route.length, ROWS)
    past = OVER * med * width
    count = 7
    before, after = -np.linspace(past, 0, count, endpoint=False), route.length + np.linspace(0, past, count + 1)[1:]
    s = np.concatenate([before, middle, after])
    inner = np.clip(s, 0, route.length)
    extra = s - inner
    # sideways in half widths; at the narrow ends of the opening it stays wide enough to look round
    side = np.linspace(-SPAN, SPAN, SIDES)
    S, D = np.meshgrid(inner, side, indexing="ij")
    base, _co = rt_field(route, S.ravel(), np.zeros(S.size), 0.0)
    half = np.maximum(base["half"] * width, 0.55 * med * width)
    d = D.ravel() * half
    f, co = rt_field(route, S.ravel(), d, 0.0)
    co = co + f["t"] * np.repeat(extra, SIDES)[:, None]
    n = f["n"]
    up, reach = 0.8 * med, 2.4 * med
    ground, room = np.full(len(co), np.nan), np.full(len(co), np.inf)
    wall = np.zeros(len(co))
    near = look["thickness"]
    for i in range(len(co)):
        way = Vector(-n[i])
        hit = bvh.ray_cast(Vector(co[i] + n[i] * up), way, reach)
        if hit[0] is None:
            continue
        ground[i] = up - hit[3]
        behind = bvh.ray_cast(hit[0] + way * near * 0.05, way, 4 * med)
        if behind[0] is None:
            continue
        room[i] = behind[3]
        if behind[3] < 0.9 * med and not thin:
            # a thin wall with space behind it: the body goes behind the wall
            more = bvh.ray_cast(behind[0] + way * near * 0.05, way, 4 * med)
            if more[0] is not None and more[3] > 0.5 * med:
                wall[i], room[i] = behind[3], behind[3] + more[3]
    shape = S.shape
    seen = np.isfinite(ground).reshape(shape)
    ground = fill_gaps(ground.reshape(shape))
    room, wall = room.reshape(shape), wall.reshape(shape)
    gap = look["thickness"] * 2.2 + look["size"] * 0.12
    if thin:
        deep = np.full(shape, look["thickness"] * 2.2)
    else:
        u = np.clip((np.abs(D) - 0.72) / (SPAN - 0.72), 0, 1)
        out = np.clip(np.abs(extra) / past, 0, 1)[:, None]
        deep = gap + (u * u * (3 - 2 * u) * 0.75 + out * out * 0.5) * med
        deep = deep + blur(-lowest(lowest(-wall, 3, 0), 3, 1), 6)
    level = blur(lowest(lowest(ground, 2, 0), 1, 1), 5)
    level = np.minimum(level, blur(ground, 2) + gap * 0.3)
    # not out of the back of something thin
    most = np.where(np.isfinite(room), room * (0.35 if thin else 0.55), np.inf)
    most = np.minimum(most, 4 * med)
    # a button or an eye that sticks through the skin is not a thin place: only wide thin places count
    most = -lowest(lowest(-most, 5, 0), 3, 1)
    most = blur(lowest(lowest(most, 7, 0), 4, 1), 6)
    deep = np.minimum(deep, np.maximum(most, near * 0.4))
    if thin:
        deep = deep + np.clip((np.abs(D) - 0.8) / 0.5, 0, 1) ** 2 * 0.3 * med
    height = level - deep
    new = co + n * height.ravel()[:, None]
    use = np.ones(shape, bool)                   # what would show beside the opening is caught in keep_hidden
    if thin:
        use = seen & (np.abs(D) < 1.3) & (np.abs(extra)[:, None] < 0.3 * past)
    bm = bmesh.new()
    try:
        like = None
        if look["follow"]:
            bm.from_mesh(mesh)
            for e in [k for k in bm.loops.layers.float_vector.keys() if k == shell.NORMALS]:
                bm.loops.layers.float_vector.remove(bm.loops.layers.float_vector[e])
            bm.verts.ensure_lookup_table()
            old = list(bm.verts)
            tree = KDTree(len(old))
            for i, v in enumerate(old):
                tree.insert(v.co, i)
            tree.balance()
            like = [old[tree.find(Vector(x))[1]] for x in new]
        verts = [bm.verts.new(x, like[i]) if like else bm.verts.new(x) for i, x in enumerate(new)]
        if like:
            bmesh.ops.delete(bm, geom=old, context="VERTS")
            even_weights(bm, verts, shape)
        for r in range(shape[0] - 1):
            for c in range(shape[1] - 1):
                ring = [(r, c), (r, c + 1), (r + 1, c + 1), (r + 1, c)]
                if all(use[q] for q in ring):
                    fc = bm.faces.new([verts[a * shape[1] + b] for a, b in ring])
                    fc.smooth, fc.material_index = True, 0
        lone = [v for v in bm.verts if not v.link_faces]
        bmesh.ops.delete(bm, geom=lone, context="VERTS")
        if not bm.faces:
            return None
        bm.normal_update()
        fc = next(iter(bm.faces))
        turned = sum(float(np.array(q.normal) @ route.n[len(route.n) // 2]) for q in bm.faces) < 0
        if turned:
            bmesh.ops.reverse_faces(bm, faces=list(bm.faces))
        me = bpy.data.meshes.new(name)
        bm.to_mesh(me)
    finally:
        bm.free()
    me.materials.clear()
    me.materials.append(hardware.material(name, look["inside_color"], 0.0, 0.35, one_sided=thin))
    me.materials[-1]["uz_role"] = "inside"
    return bpy.data.objects.new(name, me)


def rt_field(route, s, d, h):
    return shell.strip_field(route, s, d, h)
