# SPDX-License-Identifier: GPL-3.0-or-later
"""From a chosen object to a finished zipper. The original is never changed, only hidden."""

import bmesh
import bpy
import numpy as np
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree
from mathutils.kdtree import KDTree
from mathutils.interpolate import poly_3d_calc

from . import filling, hardware, nodes, place as spot_finder, route as rt, shell

TAG = "uz_result"         # on a result: name of the original
INSIDE = "uz_inside"

DEFAULTS = {
    "where": "AUTO", "width": 1.0, "lift": 0.22, "thickness": 0.0, "size": 0.0, "scale": 1.0, "tape": 0.0,
    "taper": 0.17, "detail": 1.0, "teeth": "METAL", "slider": "TAB", "metal": "GOLD",
    "tape_color": (0.03, 0.03, 0.04, 1.0), "lining_color": (0.55, 0.05, 0.08, 1.0),
    "inside": "COPY", "inside_color": (1.0, 0.55, 0.08, 1.0), "inside_object": None, "trim": 0.05, "ends": "CLOSED",
}


def plain_mesh(obj, depsgraph):
    """The object as you see it now, as a mesh with rotation and scale applied.

    Returns (mesh, location). Works for meshes, text, curves, surfaces and metaballs.
    """
    ev = obj.evaluated_get(depsgraph)
    if obj.type == "MESH" and obj.mode == "EDIT":
        obj.update_from_editmode()
    try:
        mesh = bpy.data.meshes.new_from_object(ev, preserve_all_data_layers=True, depsgraph=depsgraph)
    except RuntimeError:
        mesh = None
    if mesh is None or not len(mesh.polygons):
        if mesh:
            bpy.data.meshes.remove(mesh)
        raise rt.RouteError('"%s" has no surface to put a zipper on' % obj.name)
    m = ev.matrix_world.copy()
    place = m.to_translation()
    m.translation = (0, 0, 0)
    if abs(m.determinant()) < 1e-18:
        bpy.data.meshes.remove(mesh)
        raise rt.RouteError('"%s" is scaled to nothing. Give it a normal size first' % obj.name)
    mesh.transform(m)
    if m.determinant() < 0:
        mesh.flip_normals()
    if mesh.shape_keys:
        mesh.shape_keys.name = mesh.shape_keys.name
    # materials set on the object instead of the mesh
    for i, slot in enumerate(obj.material_slots):
        if i < len(mesh.materials):
            mesh.materials[i] = slot.material
        else:
            mesh.materials.append(slot.material)
    return mesh, place


def bends(obj):
    """Modifiers that bend the model while it plays. The result gets its own copy of these."""
    if obj.type != "MESH":
        return []
    return [m for m in obj.modifiers if m.type in {"ARMATURE", "LATTICE"} and m.show_viewport and m.object]


# modifiers that move a model but can't be taken along
STAY = {"CAST", "CLOTH", "CORRECTIVE_SMOOTH", "CURVE", "DISPLACE", "HOOK", "LAPLACIANDEFORM", "MESH_CACHE", "MESH_DEFORM",
        "MESH_SEQUENCE_CACHE", "OCEAN", "SHRINKWRAP", "SIMPLE_DEFORM", "SOFT_BODY", "SURFACE_DEFORM", "WARP", "WAVE"}
MOVE = "uz_key_"                                     # how far a shape key moves each point
PART_MOVE = "part_key_"                              # the same, on a model of several parts


def standing_still(obj):
    """Names of what moves the original but not the result."""
    names = [m.name for ob in parts_of(obj) + [obj] for m in ob.modifiers if m.show_viewport and m.type in STAY]
    if obj.parent is not None and obj.parent_type in {"ARMATURE", "LATTICE"}:
        names.append("%s (as parent, use a modifier instead)" % obj.parent.name)
    return names


def note_keys(context, obj, mesh):
    """Write on every point of the straight mesh where each shape key takes it.

    Returns ([(object, key name, value now)], all of them worked). Measured on a copy, so it also works below a Mirror
    or Subdivision modifier.
    """
    joined = parts_of(obj)
    if joined:                                       # as_one wrote them down already
        names, now = obj.get("uz_keys") or [], obj.get("uz_keys_now") or []
        for i in range(len(names)):
            mesh.attributes[PART_MOVE + str(i)].name = MOVE + str(i)
        return [(obj.get("uz_part_%d" % int(n.split(":", 1)[0])), n.split(":", 1)[1], v) for n, v in zip(names, now)], \
            not obj.get("uz_keys_lost")
    keys = obj.data.shape_keys if obj.type == "MESH" else None
    if keys is None or len(keys.key_blocks) < 2:
        return [], True
    if not keys.use_relative:
        return [], False
    copy = obj.copy()
    copy.data = obj.data.copy()
    copy.animation_data_clear()
    copy.data.shape_keys.animation_data_clear()
    context.scene.collection.objects.link(copy)
    found, fine = [], True
    try:
        copy.hide_viewport = False
        copy.show_only_shape_key = False
        for m in bends(copy):
            m.show_viewport = False
        blocks = copy.data.shape_keys.key_blocks

        def points():
            context.view_layer.update()
            ev = copy.evaluated_get(context.evaluated_depsgraph_get())
            me = ev.to_mesh()
            co = np.empty(len(me.vertices) * 3)
            me.vertices.foreach_get("co", co)
            ev.to_mesh_clear()
            return co.reshape(-1, 3) @ np.array(copy.matrix_world)[:3, :3].T

        for real, k in zip(keys.key_blocks, blocks):
            k.slider_min, k.slider_max = -10, 10
            k.value = real.value
        base = points()
        if len(base) != len(mesh.vertices):
            return [], False
        size = float(np.linalg.norm(np.ptp(base, axis=0)))
        for real, k in list(zip(keys.key_blocks, blocks))[1:]:
            k.value = real.value + 1
            move = points() - base if not k.mute else np.zeros((0, 3))
            k.value = real.value
            if len(move) != len(base):
                fine = fine and k.mute
                continue
            if np.abs(move).max() < size * 1e-6:
                continue
            layer = mesh.attributes.new(MOVE + str(len(found)), "FLOAT_VECTOR", "POINT")
            layer.data.foreach_set("vector", move.astype(np.float32).ravel())
            found.append((obj, real.name, real.value))
    finally:
        data = copy.data
        bpy.data.objects.remove(copy)
        bpy.data.meshes.remove(data)
        context.view_layer.update()
    return found, fine


def keys_along(new, keys):
    """The noted moves become shape keys of the result, driven by those of the original."""
    if not keys:
        return
    mesh = new.data
    base = coords_of(mesh)
    moves = []
    for i in range(len(keys)):
        value = np.empty(len(mesh.vertices) * 3, np.float32)
        mesh.attributes[MOVE + str(i)].data.foreach_get("vector", value)
        moves.append(value.reshape(-1, 3))
    for i in range(len(keys)):
        mesh.attributes.remove(mesh.attributes[MOVE + str(i)])
    new.shape_key_add(name="Basis", from_mix=False)
    for (owner, name, now), move in zip(keys, moves):
        if owner is None or not np.any(move):
            continue
        k = new.shape_key_add(name=name, from_mix=False)
        k.data.foreach_set("co", (base + move).ravel())
        k.slider_min, k.slider_max = -10, 10
        drive = k.driver_add("value").driver
        var = drive.variables.new()
        var.targets[0].id_type = "KEY"
        var.targets[0].id = owner.data.shape_keys
        var.targets[0].data_path = 'key_blocks["%s"].value' % bpy.utils.escape_identifier(name)
        drive.expression = "%s - %.6f" % (var.name, now)      # the zipper was made on the shape of that moment


def straight_mesh(context, obj, line=None):
    """The model without its armature: (mesh, place, line laid on that straight model)."""
    mods = bends(obj)
    posed, place = plain_mesh(obj, context.evaluated_depsgraph_get())
    if not mods:
        return posed, place, line
    try:
        for m in mods:
            m.show_viewport = False
        mesh, place = plain_mesh(obj, context.evaluated_depsgraph_get())
    finally:
        for m in mods:
            m.show_viewport = True
        context.view_layer.update()
    if line is not None and len(mesh.polygons) == len(posed.polygons):
        line = moved_line(posed, mesh, place, line)
    bpy.data.meshes.remove(posed)
    return mesh, place, line


def moved_line(a, b, place, line):
    """Take a line on mesh a to the same spots on mesh b (same faces, other pose)."""
    tree, _lo, _hi = tree_of(a)
    p, n = [], []
    for x, m in zip(np.asarray(line[0], float) - np.array(place), line[1]):
        spot, normal, i, _d = tree.find_nearest(Vector(x))
        ids = a.polygons[i].vertices
        w = poly_3d_calc([a.vertices[v].co for v in ids], spot)
        p.append(sum((b.vertices[v].co * k for v, k in zip(ids, w)), Vector()))
        turn = normal.rotation_difference(b.polygons[i].normal)
        n.append(turn @ Vector(m))
    return np.array(p) + np.array(place), np.array(n)


def as_one(context, parts, first):
    """All parts of a model as one new object, or None when they hang on different bones.

    The parts themselves are not changed. first: the part that gives the name.
    """
    rigs = [bends(ob) for ob in parts]
    used = {tuple(m.object.name for m in r) for r in rigs if r}
    if len(used) > 1 or any(ob.parent_type == "BONE" for ob in parts):
        return None
    made, copies, keys, all_keys = [], [], [], True
    try:
        for i, ob in enumerate(parts):
            try:
                mesh, place, _line = straight_mesh(context, ob)
            except rt.RouteError:
                continue                                    # a part without a surface
            clean_attributes(mesh)
            found, fine = note_keys(context, ob, mesh)
            all_keys = all_keys and fine
            for k, (_ob, name, now) in enumerate(found):
                mesh.attributes[MOVE + str(k)].name = PART_MOVE + str(len(keys))
                keys.append(("%d:%s" % (i, name), now))
            copy = bpy.data.objects.new(first.name + " Parts", mesh)
            copies.append(mesh)
            made.append(copy)
            context.scene.collection.objects.link(copy)
            copy.location = place
            for g in ob.vertex_groups:
                copy.vertex_groups.new(name=g.name)
        if not made:
            raise rt.RouteError('"%s" has no surface to put a zipper on' % first.name)
        context.view_layer.update()
        whole = made[0]
        if len(made) > 1:
            with context.temp_override(active_object=whole, object=whole, selected_objects=made,
                                       selected_editable_objects=made):
                bpy.ops.object.join()
        # the middle of the first part stays the middle of the whole
        shift = first.matrix_world.to_translation() - whole.location
        whole.data.transform(Matrix.Translation(-shift))
        whole.location = first.matrix_world.to_translation()
        for m in next((r for r in rigs if r), []):
            copy_modifier(m, whole)
        made = [whole]
        home = first.users_collection
        if home and home[0] != context.scene.collection:
            home[0].objects.link(whole)
            context.scene.collection.objects.unlink(whole)
        if first.parent is not None:
            whole.parent = first.parent
            whole.matrix_parent_inverse = first.parent.matrix_world.inverted_safe()
        for i, ob in enumerate(parts):
            whole["uz_part_%d" % i] = ob
        if keys:
            whole["uz_keys"], whole["uz_keys_now"] = [k[0] for k in keys], [float(k[1]) for k in keys]
        whole["uz_keys_lost"] = not all_keys
        context.view_layer.update()
        for mesh in copies:
            if mesh != whole.data and mesh.users == 0:
                bpy.data.meshes.remove(mesh)
        return whole
    except Exception:
        for ob in made:
            bpy.data.objects.remove(ob, do_unlink=True)
        raise


def area_of(obj):
    """Surface in square meters, to compare parts."""
    if obj.type != "MESH":
        return 0.0
    area = np.empty(len(obj.data.polygons))
    obj.data.polygons.foreach_get("area", area)
    return float(area.sum()) * abs(obj.matrix_world.determinant()) ** (2 / 3)


def parts_of(obj):
    """The parts that as_one put together, empty for a normal object."""
    if obj is None:
        return []
    return [ob for ob in (obj.get(k) for k in list(obj.keys()) if k.startswith("uz_part_"))
            if isinstance(ob, bpy.types.Object) and ob.name in bpy.data.objects]


def outward(mesh, bvh, run):
    """True when the faces under the zipper look inward, so the model is inside out."""
    p, n = run
    back = 0
    for x, m in zip(p[::4], n[::4]):
        _s, normal, _i, _d = bvh.find_nearest(Vector(x))
        back += normal is not None and np.array(normal) @ m < 0
    return back > 0.6 * len(p[::4])


def hollow(bvh, route, med):
    """True for cloth, cups and lampshades: right behind the surface there is no room for something inside."""
    need = 0.35 * med
    far = float(np.linalg.norm(np.ptp(route.p, axis=0))) * 4
    thin = count = 0
    for i in range(10, len(route.p) - 9, 6):
        for d in (-0.5, 0.0, 0.5):
            p = route.p[i] + route.b[i] * route.half[i] * d + route.n[i] * med * 0.5
            hit = rt.shoot(bvh, p, -route.n[i], med * 1.5)
            if hit is None:
                continue
            inner = bvh.ray_cast(Vector(hit[0] - route.n[i] * med * 0.01), Vector(-route.n[i]), far)
            count += 1
            thin += inner[0] is None or inner[3] < need
    return count > 0 and thin > 0.5 * count


def closed_in(bvh, route, med):
    """True for a barrel or a hollow egg: a thin wall, but nobody can look in, so a body inside is fine."""
    way = 1 - 2 * (np.arange(26) + 0.5) / 26
    turn = (np.arange(26) + 0.5) * np.pi * (1 + 5 ** 0.5)
    ways = [Vector((np.cos(a) * np.sqrt(1 - z * z), np.sin(a) * np.sqrt(1 - z * z), z)) for a, z in zip(turn, way)]
    good = count = 0
    for i in range(20, len(route.p) - 19, 40):
        hit = bvh.ray_cast(Vector(route.p[i] + route.n[i] * med * 0.3), Vector(-route.n[i]), med)
        if hit[0] is None:
            continue
        count += 1
        middle = hit[0] - Vector(route.n[i]) * med * 0.7
        good += sum(bvh.ray_cast(middle, w)[0] is not None for w in ways) >= 25
    return count > 0 and good >= 0.75 * count


def clear_out(mesh, bvh, route, width, other):
    """Take away what sits hidden right behind the opening, such as a second wall or the back of an eye.

    Only faces that are covered on both sides, so nothing you could see before is gone.
    other: True per face that is not part of the skin with the zipper. Folds in that skin itself stay.
    """
    n = len(mesh.polygons)
    centre, normal = np.empty(n * 3), np.empty(n * 3)
    mesh.polygons.foreach_get("center", centre)
    mesh.polygons.foreach_get("normal", normal)
    centre, normal = centre.reshape(-1, 3), normal.reshape(-1, 3)
    _place, dist = rt.nearest(route, centre)
    maybe = np.nonzero(dist < 2.2 * width * float(route.half.max()))[0]
    if not len(maybe):
        return 0
    f = rt.field(route, centre[maybe])
    half = f["half"] * width
    go = (np.abs(f["d"]) < half * 1.5) & (f["h"] < 0) & (f["h"] > -1.5 * half) & (np.abs(f["along"]) < half * 0.5)
    go &= other[maybe] | ((normal[maybe] * f["n"]).sum(1) < -0.2)
    gone = []
    # directions evenly spread, fewer for a model with many small faces
    count = 92 if go.sum() < 4000 else 42
    k = np.arange(count) + 0.5
    down, turn = 1 - 2 * k / count, k * np.pi * (1 + 5 ** 0.5)
    ways = np.stack([np.cos(turn) * np.sqrt(1 - down ** 2), np.sin(turn) * np.sqrt(1 - down ** 2), down], 1)
    ways = [(way, Vector(way)) for way in ways[np.random.default_rng(1).permutation(count)]]

    def hidden(x, way, out, wide):
        spot = np.array(bvh.find_nearest(Vector(x))[0])          # the middle of a bent face can lie beside it
        front, back = Vector(spot + way * wide * 0.01), Vector(spot - way * wide * 0.01)
        return bvh.ray_cast(front, Vector(out), wide * 1.6)[0] is not None and all(
            bvh.ray_cast(front if d @ way > 0 else back, vec)[0] is not None for d, vec in ways)

    for i, out, wide in zip(maybe[go], f["n"][go], half[go]):
        way = normal[i] if normal[i] @ out > 0 else -normal[i]
        if bvh.ray_cast(Vector(centre[i] + way * wide * 0.01), Vector(out), wide * 1.6)[0] is None:
            continue                                                 # plain skin, by far the most faces
        corners = [np.array(mesh.vertices[v].co) for v in mesh.polygons[i].vertices]
        small = max(np.linalg.norm(c - centre[i]) for c in corners) < wide * 0.06
        points = [centre[i]] if small else [centre[i]] + [0.94 * c + 0.06 * centre[i] for c in corners] + [
            0.47 * (a + b) + 0.06 * centre[i] for a, b in zip(corners, corners[1:] + corners[:1])]
        if all(hidden(x, way, out, wide) for x in points):
            gone.append(i)
    if not gone or len(gone) == n:
        return 0
    bm = bmesh.new()
    bm.from_mesh(mesh)
    bm.faces.ensure_lookup_table()
    bmesh.ops.delete(bm, geom=[bm.faces[i] for i in gone], context="FACES")
    bm.to_mesh(mesh)
    bm.free()
    return len(gone)


def open_top(mesh, part, here, lo, hi):
    """True for boxes, bowls and vases: you can look in from above, so a copy inside would show.

    part: loose part number per face, here: the one with the zipper.
    """
    corner = np.empty(len(mesh.loops), np.int32)
    mesh.loops.foreach_get("edge_index", corner)
    co = coords_of(mesh)
    size = max(float(np.max(hi - lo)), 1e-12)
    _u, spot = np.unique(np.round(co / (size * 1e-5)).astype(np.int64), axis=0, return_inverse=True)
    ends = np.empty(len(mesh.edges) * 2, np.int32)
    mesh.edges.foreach_get("vertices", ends)
    ends = np.sort(spot.reshape(-1)[ends.reshape(-1, 2)], axis=1)
    _u, same = np.unique(ends, axis=0, return_inverse=True)
    faces = np.bincount(same.reshape(-1)[corner])            # faces per edge, split points taken together
    _u, first = np.unique(same.reshape(-1), return_index=True)
    rim = first[:len(faces)][faces == 1]
    if not len(rim):
        return False
    pair = np.empty(len(mesh.edges) * 2, np.int32)
    mesh.edges.foreach_get("vertices", pair)
    pair = co[pair.reshape(-1, 2)[rim]]
    owner = np.empty(len(mesh.edges), np.int64)
    first = np.empty(len(mesh.polygons), np.int32)
    mesh.polygons.foreach_get("loop_start", first)
    count = np.diff(np.append(first, len(mesh.loops)))
    owner[corner] = np.repeat(part, count)
    keep = (owner[rim] == here) & (pair[:, :, 2].mean(1) > (lo[2] + hi[2]) / 2)
    pair, links = pair[keep], ends[rim][keep]
    if len(pair) < 3:
        return False
    # every hole on its own: a monkey has two eye sockets, a vase has one wide mouth
    names, links = np.unique(links, return_inverse=True)
    links, hole = links.reshape(-1, 2), np.arange(len(names))
    for _ in range(len(names)):
        low = np.minimum(hole[links[:, 0]], hole[links[:, 1]])
        old = hole.copy()
        np.minimum.at(hole, links[:, 0], low)
        np.minimum.at(hole, links[:, 1], low)
        if (old == hole).all():
            break
    own = np.maximum(np.ptp(co[np.unique(spot_of(mesh, part == here))], axis=0), 1e-12)
    for h in np.unique(hole):
        wide = np.ptp(pair[hole[links[:, 0]] == h].reshape(-1, 3), axis=0) / own
        if min(wide[0], wide[1]) > 0.5:
            return True
    return False


def spot_of(mesh, faces):
    """Point numbers of the chosen faces."""
    first, corner = np.empty(len(mesh.polygons), np.int32), np.empty(len(mesh.loops), np.int32)
    mesh.polygons.foreach_get("loop_start", first)
    mesh.loops.foreach_get("vertex_index", corner)
    return corner[np.repeat(faces, np.diff(np.append(first, len(corner))))]


def tree_of(mesh):
    co = np.empty(len(mesh.vertices) * 3)
    mesh.vertices.foreach_get("co", co)
    co = co.reshape(-1, 3)
    if not np.isfinite(co).all():
        raise rt.RouteError("This model has broken points (not a number). Use Mesh > Clean Up first")
    faces = [tuple(p.vertices) for p in mesh.polygons]
    return BVHTree.FromPolygons(co.tolist(), faces), co.min(0), co.max(0)


def clean_attributes(mesh):
    for a in list(mesh.attributes):
        if a.name.startswith("uz_"):
            mesh.attributes.remove(a)


def seen_line(context, obj, look):
    """The automatic line, found on the model as it stands now, for a model that is bent by bones."""
    mesh, place = plain_mesh(obj, context.evaluated_depsgraph_get())
    try:
        part = rt.islands(mesh)
        bvh, lo, hi = tree_of(mesh)
        found = spot_finder.best(bvh, lo, hi, look["where"], front_of(mesh, lo, hi, look), look["width"], part)
    finally:
        bpy.data.meshes.remove(mesh)
    return None if found is None else (found[0] + np.array(place), found[1])


def front_of(mesh, lo, hi, look):
    """The side to look at first."""
    eye = look.get("eye")
    if eye is None or rt.has_front(coords_of(mesh), lo, hi):
        return "FRONT"
    # no real front: take the side that the user is looking at
    sides = {"FRONT": -eye[1], "BACK": eye[1], "RIGHT": eye[0], "LEFT": -eye[0]}
    return max(sides, key=sides.get)


def zip_up(context, obj, look=None, line=None):
    """Put a zipper on obj. line: optional (points, normals) in world space."""
    look = {**DEFAULTS, **(look or {})}
    if line is None and bends(obj) and look["ends"] != "OPEN":
        line = seen_line(context, obj, look)
    mesh, place, line = straight_mesh(context, obj, line)
    look["follow"] = bool(bends(obj))
    whole = None
    try:
        clean_attributes(mesh)
        keys, all_keys = note_keys(context, obj, mesh)
        look["follow"] = look["follow"] or bool(keys)
        part = rt.islands(mesh)
        shell.keep_shading(mesh)
        turned = rt.turn_parts(mesh, part)
        bvh, lo, hi = tree_of(mesh)
        diag = float(np.linalg.norm(hi - lo))
        if diag < 1e-6:
            raise rt.RouteError('"%s" is too small to work on. Scale it up first' % obj.name)
        top = look["ends"] == "OPEN"
        if line is not None:
            p, n = np.asarray(line[0], float) - np.array(place), np.asarray(line[1], float)
            route = rt.finish(bvh, p, n, lo, hi, 0.0, look["width"], top)
        else:
            first = front_of(mesh, lo, hi, look)
            found = None if top else spot_finder.best(bvh, lo, hi, look["where"], first, look["width"], part)
            if found is not None:
                p, n = found
                route = rt.finish(bvh, p, n, lo, hi, 0.0, look["width"], top)
            else:
                p, n = rt.from_view(bvh, part, lo, hi, look["where"], first, rt.bulk(mesh), look.get("least", 1.0))
                route = rt.finish(bvh, p, n, lo, hi, look["trim"], look["width"], top)
        if outward(mesh, bvh, (route.p, route.n)):
            mesh.flip_normals()
            shell.turn_shading(mesh)
            bvh, lo, hi = tree_of(mesh)
        med = float(np.median(route.half))
        sizes(look, med, route)
        look["told"] = ["Parts of this model were inside out (flipped normals). They are fixed in the result"] \
            if turned else []
        still = standing_still(obj) + ([] if all_keys else ["Shape Keys"])
        if still:
            look["told"].append("The result keeps the shape of this moment, it does not move along with: " + ", ".join(still))
        if look["size"] < diag * 0.006:
            look["told"].append("The zipper came out very small, because there is little room here. "
                                "Try another Side or a bigger Zipper Size")
        under = [part[bvh.find_nearest(Vector(x))[2]] for x in route.p[::6]]
        here = max(set(under), key=under.count)
        bowl = open_top(mesh, part, here, lo, hi)
        if look["inside"] == "BALLS" and not bowl and not look["follow"]:
            whole = fused(mesh, bvh, route, look["width"], med)
        if look["inside"] in {"COPY", "BALLS"} and not bowl and clear_out(mesh, bvh, route, look["width"], part != here):
            bvh, _lo, _hi = tree_of(mesh)
        if look["inside"] == "COPY" and (bowl or hollow(bvh, route, med) and not closed_in(bvh, route, med)):
            look["inside"] = "THIN"
            look["told"].append("This model is hollow or has thin walls, so there is one plain layer behind the zipper. "
                                "Set Inside to Empty if you don't want it")
        if top:
            route = rt.stretch_start(route, look["size"] * 0.2)
        out = shell.build(mesh, route, look, obj.name + " Zipper", bvh)
        out.materials.append(hardware.material(obj.name + " Lining", look["lining_color"], 0.0, 0.75, 0.3,
                                               one_sided=True))
        out.materials[-1]["uz_role"] = "lining"
        new = assemble(context, obj, out, route, look, med, place)
        new["uz_place"] = place
        new.parent = obj                     # moves along with the original, also when that is animated
        new.matrix_parent_inverse = obj.matrix_world.inverted_safe()
        bend_along(obj, new)
        keys_along(new, keys)
        inner = None
        core, core_bvh = (mesh, bvh) if whole is None else (whole, tree_of(whole)[0])
        if look["inside"] in {"COPY", "THIN"}:
            inner = filling.make(core, core_bvh, route, look, med, obj.name + " Inside", look["inside"] == "THIN")
            if inner is not None:
                filling.keep_hidden(context, new, inner, route, look, med)
                inner.location = place
                bend_along(obj, inner)
                keys_along(inner, keys)
        elif look["inside"] == "BALLS":
            inner = balls(core, core_bvh, route, look, med, obj.name + " Inside")
            if inner is None:
                look["told"].append("There is no room for balls in this model")
            else:
                inner.location = place
                bend_along(obj, inner)
                keys_along(inner, keys)
        elif look["inside"] == "OBJECT" and look["inside_object"] is not None:
            inner = fitted(look["inside_object"], lo, hi, place, obj.name + " Inside", context, route,
                           look["thickness"] * 2)
        if inner is not None:
            new.users_collection[0].objects.link(inner)
            inner[INSIDE] = new.name
            inner.parent = new
            inner.matrix_parent_inverse = Matrix.Translation(-Vector(place))
        new["uz_told"] = look["told"]
        return new
    finally:
        for temp in (mesh, whole):
            if temp is not None and temp.users == 0:
                bpy.data.meshes.remove(temp)


def bend_along(obj, new):
    """Bone weights and armature of the original on the result."""
    mods = bends(obj)
    if not mods:
        return
    for g in obj.vertex_groups:
        new.vertex_groups.new(name=g.name)
    for ball in RIDES.pop(new.name, ()):
        for group, weight, points in ball:
            new.vertex_groups[group].add(points, weight, "REPLACE")
    for i, m in enumerate(mods):
        copy_modifier(m, new)
        new.modifiers.move(len(new.modifiers) - 1, i)


def copy_modifier(m, new):
    copy = new.modifiers.new(m.name, m.type)
    for prop in m.bl_rna.properties:
        if not prop.is_readonly and prop.identifier not in {"name", "rna_type"}:
            try:
                setattr(copy, prop.identifier, getattr(m, prop.identifier))
            except (AttributeError, TypeError):
                pass


def zip_line(context, curve, look=None):
    """A zipper on its own along a curve."""
    look = {**DEFAULTS, **(look or {}), "follow": False}
    p, n = curve_line(context, curve)
    place = curve.matrix_world.to_translation()
    p = p - np.array(place)
    length = float(np.linalg.norm(np.diff(p, axis=0), axis=1).sum())
    look["size"] = look["size"] or length / 45 * look["scale"]
    route = rt.free_line(p, n, look["size"], look["width"])
    med = float(np.median(route.half))
    sizes(look, med, route)
    look["tape"] = look["size"] * 2.4
    out = shell.build(None, route, look, curve.name + " Zipper", None)
    return assemble(context, curve, out, route, look, med, place)


def curve_line(context, curve):
    """Points and normals of the longest strand of a curve object, in world space."""
    copy = curve.copy()
    copy.data = curve.data.copy()
    try:
        copy.data.bevel_depth = 0.0
        copy.data.extrude = 0.0
        copy.data.bevel_object = None
        me = bpy.data.meshes.new_from_object(copy)
        pts = [np.array(curve.matrix_world @ v.co) for v in me.vertices]
        chains = chain([tuple(e.vertices) for e in me.edges])
        bpy.data.meshes.remove(me)
    finally:
        data = copy.data
        bpy.data.objects.remove(copy)
        bpy.data.curves.remove(data)
    if not chains:
        raise rt.RouteError('"%s" has no line to follow' % curve.name)
    best = max(chains, key=len)
    p = np.array([pts[i] for i in best])
    up = np.array(curve.matrix_world.to_3x3() @ Vector((0, 0, 1)))
    t = rt.unit(np.gradient(p, axis=0))
    if np.abs(t @ rt.unit(up)).mean() > 0.8:          # a line along its own up axis
        up = np.array(curve.matrix_world.to_3x3() @ Vector((0, -1, 0)))
    return p, rt.carried_normals(p, up)


def chain(edges):
    """Loose edges to ordered rows of points."""
    links = {}
    for a, b in edges:
        links.setdefault(a, []).append(b)
        links.setdefault(b, []).append(a)
    left, rows = set(links), []
    while left:
        ends = [v for v in left if len(links[v]) == 1]
        start = ends[0] if ends else next(iter(left))
        row, here = [start], start
        left.discard(start)
        while True:
            step = next((v for v in links[here] if v in left), None)
            if step is None:
                break
            row.append(step)
            left.discard(step)
            here = step
        rows.append(row)
    return rows


def edge_line(obj):
    """Selected edges in edit mode as a line, highest end first."""
    bm = bmesh.from_edit_mesh(obj.data)
    edges = [e for e in bm.edges if e.select]
    if len(edges) < 2:
        raise rt.RouteError("Select a row of edges where the zipper should go")
    links = {}
    for e in edges:
        for v in e.verts:
            links[v.index] = links.get(v.index, 0) + 1
    if max(links.values()) > 2:
        raise rt.RouteError("The selected edges split up. Select one single row of edges")
    rows = chain([(e.verts[0].index, e.verts[1].index) for e in edges])
    if len(rows) > 1:
        raise rt.RouteError("The selected edges are not connected. Select one single row of edges")
    bm.verts.ensure_lookup_table()
    m = obj.matrix_world
    turn = m.to_3x3().inverted_safe().transposed()
    p = np.array([tuple(m @ bm.verts[i].co) for i in rows[0]])
    n = np.array([tuple((turn @ bm.verts[i].normal).normalized()) for i in rows[0]])
    if p[-1][2] > p[0][2] + 1e-6:
        p, n = p[::-1], n[::-1]
    return p, n


def line_on(context, obj, p, n):
    """Lay a line from a curve on the nearest surface of the model."""
    mesh, place = plain_mesh(obj, context.evaluated_depsgraph_get())
    bvh, lo, hi = tree_of(mesh)
    bpy.data.meshes.remove(mesh)
    p = rt.resample(np.asarray(p, float) - np.array(place), 160)
    q, m = [], []
    mid = (lo + hi) / 2
    for x in p:
        spot, normal, _i, _d = bvh.find_nearest(Vector(x))
        normal = np.array(normal)
        q.append(np.array(spot))
        away = x - np.array(spot)
        if away @ normal < -1e-6 * np.linalg.norm(hi - lo) and (np.array(spot) - mid) @ normal < 0:
            normal = -normal
        m.append(normal)
    return np.array(q) + np.array(place), np.array(m)


def sizes(look, med, route):
    look["size"] = look["size"] or min(med * 0.30, route.length / 24) * look["scale"]
    look["thickness"] = look["thickness"] or med * 0.055
    look["tape"] = look["tape"] or look["size"] * 1.25


def assemble(context, obj, mesh, route, look, med, place):
    """Object, node group, hardware and materials around a finished mesh."""
    size = look["size"]
    metal = hardware.material("Zipper Metal " + look["metal"].title(), *hardware.METALS[look["metal"]], keep=True)
    mesh.materials.append(hardware.material(obj.name + " Zipper Tape", look["tape_color"], 0.0, 0.85, 0.2))
    mesh.materials[-1]["uz_role"] = "tape"
    new = bpy.data.objects.new(obj.name + " Zipper", mesh)
    new.location = place
    home = next((c for c in obj.users_collection if c.library is None), context.scene.collection)
    home.objects.link(new)
    mod = new.modifiers.new("Zipper Anything", "NODES")
    mod.node_group = nodes.group()
    tooth = hardware.part_object("tooth", look["teeth"], metal)
    slider = hardware.part_object("slider", look["slider"], metal)
    for name, value in (("Open", 0.6), ("Spread", 1.0), ("V Length", max(med * 2.6, size * 3)),
                        ("Length", route.length), ("Teeth", tooth), ("Slider", slider),
                        ("Tooth Size", size), ("Pull Swing", 0.0), ("Follow", bool(look.get("follow")))):
        nodes.put(mod, name, value)
    new[TAG] = obj.name
    new["uz_original"] = obj
    return new


def crossed(mesh, bvh, route, width):
    """Only the parts you cut through: a wheel or a button next to the opening stays on the outside.

    Gives the part number per face, and the numbers of those parts.
    """
    part = rt.islands(mesh)
    votes = {}
    for i in range(0, len(route.p), 6):
        for side in (-0.3, 0.0, 0.3):
            wide = float(route.half[i]) * width
            hit = bvh.ray_cast(Vector(route.p[i] + route.b[i] * side * wide + route.n[i] * wide),
                               Vector(-route.n[i]), wide * 2.5)
            if hit[0] is not None:
                votes[part[hit[2]]] = votes.get(part[hit[2]], 0) + (1 if side else 3)
    seen = {k for k, v in votes.items() if v > 0.05 * sum(votes.values())}
    return part, seen


def fused(mesh, bvh, route, width, med):
    """Closed parts that stick into each other, such as a bottle with a separate neck, as one skin.

    None when there is one part, or when a part is open: then there is no inside to work with.
    """
    part, seen = crossed(mesh, bvh, route, width)
    if len(seen) < 2:
        return None
    bm = bmesh.new()
    bm.from_mesh(mesh)
    bm.faces.ensure_lookup_table()
    bmesh.ops.delete(bm, geom=[bm.faces[i] for i in np.nonzero(~np.isin(part, list(seen)))[0]], context="FACES")
    size = max((max(v.co[k] for v in bm.verts) - min(v.co[k] for v in bm.verts) for k in range(3)), default=0)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=size * 1e-5)
    closed = len(bm.faces) and all(len(e.link_faces) == 2 for e in bm.edges)
    before = bm.calc_volume() if closed else 0
    raw = bpy.data.meshes.new("Zipper Temp")
    bm.to_mesh(raw)
    bm.free()
    if not closed:
        bpy.data.meshes.remove(raw)
        return None
    ob = bpy.data.objects.new("Zipper Temp", raw)
    bpy.context.scene.collection.objects.link(ob)
    try:
        mod = ob.modifiers.new("Fuse", "REMESH")
        mod.mode, mod.voxel_size, mod.use_smooth_shade = "VOXEL", max(med * 0.12, size / 220), True
        graph = bpy.context.evaluated_depsgraph_get()
        graph.update()
        new = bpy.data.meshes.new_from_object(ob.evaluated_get(graph))
    finally:
        bpy.data.objects.remove(ob)
        bpy.data.meshes.remove(raw)
    bm = bmesh.new()
    bm.from_mesh(new)
    after = bm.calc_volume() if len(bm.faces) else 0
    bm.free()
    if after < 0.3 * before:
        bpy.data.meshes.remove(new)
        return None
    return new


def real_edge(e, bvh, up, far):
    """Points on an open edge, or nothing when the model just goes on in a loose neighbour."""
    mid = (e.verts[0].co + e.verts[1].co) / 2
    face = e.link_faces[0]
    along = (e.verts[1].co - e.verts[0].co).normalized()
    out = mid - face.calc_center_median()
    out = (out - along * out.dot(along)).normalized()
    way = Vector(up[e.verts[0].index])
    for reach in (0.15, 0.5):
        if bvh.ray_cast(mid + out * far * reach + way * far * 0.6, -way, far * 1.2)[0] is not None:
            return []
    count = max(2, min(40, int((e.verts[1].co - e.verts[0].co).length / max(far, 1e-9)) + 2))
    return [e.verts[0].co.lerp(e.verts[1].co, k / (count - 1)) for k in range(count)]


def shrunk_copy(mesh, bvh, route, look, med, name, thin=False):
    """The same model a little smaller, in one clear colour. Only the part you can see through the opening.

    thin: one layer close behind the opening, for a model with nothing in it. You only see it from the outside.
    """
    f = rt.field(route, coords_of(mesh))
    half = f["half"] * look["width"]
    near = (np.abs(f["d"]) < half * 1.8) & (shell.deep_enough(f) > 0)
    reach = f["dist"] < half * 2.5
    part, seen = crossed(mesh, bvh, route, look["width"])
    other = np.nonzero(~np.isin(part, list(seen)))[0] if seen else []
    bm = bmesh.new()
    try:
        bm.from_mesh(mesh)
        if len(other):
            bm.faces.ensure_lookup_table()
            bmesh.ops.delete(bm, geom=[bm.faces[i] for i in other], context="FACES_ONLY")
            mine = np.isin(part, list(seen))
            bvh = BVHTree.FromPolygons(coords_of(mesh).tolist(),
                                       [tuple(p.vertices) for p, own in zip(mesh.polygons, mine) if own])
        for e in [k for k in bm.loops.layers.float_vector.keys() if k == shell.NORMALS]:
            bm.loops.layers.float_vector.remove(bm.loops.layers.float_vector[e])
        bm.faces.ensure_lookup_table()
        if len(bm.faces) > 5000:                     # far away faces are never seen
            keep = near | reach
            bmesh.ops.delete(bm, geom=[fc for fc in bm.faces if not any(keep[v.index] for v in fc.verts)],
                             context="FACES")
        bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=med * 1e-4)
        shell.refine(bm, route, look["width"], 0.5, len(bm.faces), med / 6)
        bm.normal_update()
        bm.verts.index_update()
        co = shell.coords(bm)
        nor = np.array([v.normal for v in bm.verts], float).reshape(-1, 3)
        # neighbours pull along, so split corners of low poly models stay together
        keys = np.round(co / max(med * 1e-4, 1e-9)).astype(np.int64)
        _u, back = np.unique(keys, axis=0, return_inverse=True)
        back = back.reshape(-1)
        total = np.zeros((back.max() + 1, 3))
        np.add.at(total, back, nor)
        nor = rt.unit(total[back])
        gap = look["thickness"] * 2.2 + look["size"] * 0.12
        # beside the opening it sinks away deeper, there the fabric needs the room
        f = rt.field(route, co)
        half = f["half"] * look["width"]
        u = np.clip((np.abs(f["d"]) - half * 0.75) / half, 0, 1)
        want = gap + u * u * (3 - 2 * u) * half * 0.55
        if thin:
            want = np.full(len(co), look["thickness"] * 2.2)
        step = want.copy()
        flat = np.zeros(len(co), bool)               # no room behind this point
        most = np.full(len(co), np.inf)
        for i in range(len(co)):
            hit = bvh.ray_cast(Vector(co[i] - nor[i] * gap * 0.02), Vector(-nor[i]), float(want[i]) * 3.4)
            if hit[0] is not None:
                step[i] = min(want[i], hit[3] * 0.3)
                # a fin or an ear moves away with the fabric, so its copy would be left in plain view
                flat[i] = not thin and (step[i] < look["thickness"] * 0.8 or hit[3] < half[i] * 0.3)
                most[i] = hit[3] * 0.4
        new = co - nor * step[:, None]
        # a point that still comes out of the model is not used
        beside = (np.abs(f["d"]) > half * 0.7) & (np.abs(f["d"]) < half * 2.4)      # behind the opening it does no harm
        for i in np.nonzero(beside & (not thin))[0]:
            spot, normal, _i, _d = bvh.find_nearest(Vector(new[i]))
            if spot is not None and (Vector(new[i]) - spot).dot(normal) > -gap * 0.1:
                flat[i] = True
        flat &= np.abs(f["d"]) > half * 0.7
        step = np.minimum(even(bm, step), most)
        new = co - nor * step[:, None]
        far = (np.abs(f["d"]) > half * 1.8) | (shell.deep_enough(f) <= 0) | (np.abs(f["along"]) > half * 0.8)
        if thin:
            far |= (np.abs(f["d"]) > half * 1.25) | ((nor * f["n"]).sum(1) < 0.1)
        # under the hem of a skirt or the edge of a sheet it would peep out
        rim = [i for e in bm.edges if e.is_boundary and not all(far[v.index] for v in e.verts)
               for i in real_edge(e, bvh, f["n"], float(np.max(step)) * 3)]
        if rim:
            tree = KDTree(len(rim))
            for i, x in enumerate(rim):
                tree.insert(x, i)
            tree.balance()
            aside = (np.abs(f["d"]) > half * 0.95) | (np.abs(f["along"]) > half * 0.02)
            for i in np.nonzero(aside & ~far)[0]:
                flat[i] |= tree.find(Vector(co[i]))[2] < step[i] * 2.5
        for v, x in zip(bm.verts, new):
            v.co = x
        gone = [fc for fc in bm.faces if all(far[v.index] for v in fc.verts) or any(flat[v.index] for v in fc.verts)]
        bmesh.ops.delete(bm, geom=gone, context="FACES")
        if not bm.faces:
            return None
        for fc in bm.faces:
            fc.material_index, fc.smooth = 0, True
        me = bpy.data.meshes.new(name)
        bm.to_mesh(me)
    finally:
        bm.free()
    if me.has_custom_normals:                        # those belong to the uncut model
        old = me.attributes.get("custom_normal")
        if old is not None:
            me.attributes.remove(old)
        else:                                        # Blender 4.2 to 4.4
            me.normals_split_custom_set(np.zeros((len(me.loops), 3)).tolist())
    me.materials.append(hardware.material(name, look["inside_color"], 0.0, 0.35, one_sided=thin))
    me.materials[-1]["uz_role"] = "inside"
    return bpy.data.objects.new(name, me)


BALL_COLORS = (("Red", (0.85, 0.05, 0.06, 1)), ("Yellow", (0.98, 0.62, 0.02, 1)), ("Blue", (0.03, 0.22, 0.80, 1)),
               ("Green", (0.05, 0.50, 0.12, 1)), ("Pink", (0.95, 0.22, 0.48, 1)))


def balls(mesh, bvh, route, look, med, name):
    """Colorful balls packed behind the opening. They stay inside the model."""
    rng = np.random.default_rng(3)
    half = float(np.median(route.half)) * look["width"]
    big = min(half * 0.30, route.length / 14)
    skin = look["thickness"] * 1.6
    lo, hi = route.p.min(0) - half * 2.4, route.p.max(0) + half * 2.4

    floor, top = float(coords_of(mesh)[:, 2].min()), float(coords_of(mesh)[:, 2].max())

    def room(p):
        """Space around a point up to the skin; below zero is outside."""
        spot, normal, _i, dist = bvh.find_nearest(Vector(p))
        if spot is None:
            return -1.0
        if (Vector(p) - spot).dot(normal) >= 0:
            return -1.0
        # a cup without a bottom or a jacket: the balls lie on something, or are held on the sides
        if bvh.ray_cast(Vector(p), Vector((0, 0, -1)))[0] is None:
            held = sum(bvh.ray_cast(Vector(p), Vector(d))[0] is not None
                       for d in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0)))
            if held < 3:
                return -1.0
            dist = min(dist, float(p[2]) - floor)
        if p[2] > top + big:                         # a small heap on top of a cup, no tower
            return -1.0
        return dist - skin

    def close(points):
        f = rt.field(route, points)
        wide = f["half"] * look["width"]
        return (f["dist"] < wide * 2.3) & (f["h"] < 0) & (f["h"] > -wide * 1.7)

    # stacked like oranges in a shop, turned a little so no rows show
    n = np.ceil((hi - lo) / (2 * big)).astype(int) + 3
    if n.prod() > 400000:
        return None
    i, j, k = np.meshgrid(*[np.arange(-1, x) for x in (n * (1, 1.2, 1.3)).astype(int)], indexing="ij")
    grid = np.stack([2 * i + (j + k) % 2, np.sqrt(3) * (j + (k % 2) / 3), 2 * np.sqrt(6) / 3 * k], -1)
    grid = grid.reshape(-1, 3) * big * 0.99
    turn = np.array(Matrix.Rotation(0.5, 3, "X") @ Matrix.Rotation(0.35, 3, "Z"))
    middle = (lo + hi) / 2
    grid = (grid - grid.mean(0)) @ turn.T + middle
    grid = grid[close(grid)]
    put, size = [], []
    for p in grid:
        free = room(p)
        if free > big * 0.80:
            put.append(p)
            size.append(min(big * 0.97, free))
    # smaller ones fill the gaps along the skin
    tries = rng.uniform(lo, hi, (6000, 3))
    tries = tries[close(tries)]
    for p in tries:
        if len(put) > 700:
            break
        free = room(p)
        if free < big * 0.35:
            continue
        if put:
            free = min(free, float((np.linalg.norm(np.array(put) - p, axis=1) - np.array(size)).min()))
        if free > big * 0.35:
            put.append(p)
            size.append(min(free, big * 0.9))
    if len(put) < 3:
        return None
    # a ball or two on their own, in a handle or under a lampshade, look like a mistake
    spots, wide = np.array(put), np.array(size)
    group = np.arange(len(put))
    for i in range(len(put)):
        touch = np.linalg.norm(spots - spots[i], axis=1) < wide + wide[i] + big * 0.35
        group[np.isin(group, group[touch])] = group[touch].min()
    stay = np.bincount(group)[group] >= max(3, len(put) * 0.1)
    put, size = [x for x, y in zip(put, stay) if y], [x for x, y in zip(size, stay) if y]
    if len(put) < 3:
        return None
    one = bmesh.new()
    bmesh.ops.create_icosphere(one, subdivisions=3 if len(put) < 250 else 2, radius=1.0)
    ball = np.array([v.co for v in one.verts])
    tri = np.array([[v.index for v in fc.verts] for fc in one.faces])
    one.free()
    put, size = np.array(put), np.array(size)
    co = (ball[None] * size[:, None, None] + put[:, None]).reshape(-1, 3)
    faces = (tri[None] + (np.arange(len(put)) * len(ball))[:, None, None]).reshape(-1, 3)
    me = bpy.data.meshes.new(name)
    me.from_pydata(co.tolist(), [], faces.tolist())
    for color, value in BALL_COLORS:
        me.materials.append(hardware.material("Zipper Ball " + color, value, 0.0, 0.28, keep=True))
    kind = np.repeat(rng.integers(0, len(BALL_COLORS), len(put)), len(tri))
    me.polygons.foreach_set("material_index", kind.astype(np.int32))
    me.polygons.foreach_set("use_smooth", np.ones(len(faces), bool))
    new = bpy.data.objects.new(name, me)
    if look["follow"]:
        ride(mesh, new, put, len(ball))
    return new


def ride(mesh, new, put, each):
    """Every ball follows the bones of the skin point nearest to it. Groups get their names in bend_along."""
    tree = KDTree(len(mesh.vertices))
    for v in mesh.vertices:
        tree.insert(v.co, v.index)
    tree.balance()
    weights = []
    skin = [tree.find(Vector(p))[1] for p in put]
    for a in [a for a in mesh.attributes if a.name.startswith(MOVE)]:
        value = np.empty(len(mesh.vertices) * 3, np.float32)
        a.data.foreach_get("vector", value)
        new.data.attributes.new(a.name, "FLOAT_VECTOR", "POINT").data.foreach_set(
            "vector", np.repeat(value.reshape(-1, 3)[skin], each, axis=0).ravel())
    for n in range(len(put)):
        near = mesh.vertices[skin[n]]
        weights.append([(g.group, g.weight, list(range(n * each, (n + 1) * each))) for g in near.groups])
    RIDES[new.name] = weights


RIDES = {}


def even(bm, step):
    """Spread depth over the neighbours, so the copy inside has no dents."""
    pairs = np.array([(e.verts[0].index, e.verts[1].index) for e in bm.edges], int).reshape(-1, 2)
    n = len(step)
    share = np.maximum(np.bincount(pairs.ravel(), minlength=n), 1)
    low = step.copy()
    for _ in range(12):
        near = (np.bincount(pairs[:, 0], step[pairs[:, 1]], n) + np.bincount(pairs[:, 1], step[pairs[:, 0]], n)) / share
        step = np.minimum(low * 1.15, 0.5 * step + 0.5 * near)
    return step


def coords_of(mesh):
    co = np.empty(len(mesh.vertices) * 3)
    mesh.vertices.foreach_get("co", co)
    return co.reshape(-1, 3)


def fitted(thing, lo, hi, place, name, context, route, back):
    """A linked copy of the chosen object, sized to sit inside the model, right behind the opening."""
    ev = thing.evaluated_get(context.evaluated_depsgraph_get())
    box = np.array([tuple(c) for c in ev.bound_box])
    turn = np.array(thing.matrix_world.to_3x3().normalized())
    box = box * np.array(thing.scale)
    box = box @ turn.T
    blo, bhi = box.min(0), box.max(0)
    size = np.maximum(bhi - blo, 1e-9)
    k = int(len(route.p) * 0.48)
    along, out = np.abs(route.t[k]), route.n[k]
    f = min(float(np.min((hi - lo) * 0.74 / size)), route.length * 0.8 / float(along @ size))
    front = f * float(np.abs(out) @ size) / 2 + back           # half its depth, and a little room
    centre = route.p[k] - out * front
    # not further back than the middle of the model
    middle = (lo + hi) / 2
    if (centre - middle) @ out < 0:
        centre = centre - out * ((centre - middle) @ out)
    new = thing.copy()
    new.name = name
    new.animation_data_clear()
    new.parent = None
    new.matrix_world = Matrix.Translation(Vector(place) + Vector(centre) - Vector((blo + bhi) / 2 * f)) @ \
        Matrix(turn.tolist()).to_4x4() @ Matrix.Diagonal((*(Vector(thing.scale) * f), 1.0))
    return new


def dress(new, look):
    """Other teeth, slider or colours on a zipper that is already there."""
    mod = nodes.modifier(new)
    metal = hardware.material("Zipper Metal " + look["metal"].title(), *hardware.METALS[look["metal"]], keep=True)
    nodes.put(mod, "Teeth", hardware.part_object("tooth", look["teeth"], metal))
    nodes.put(mod, "Slider", hardware.part_object("slider", look["slider"], metal))
    for mat in new.data.materials:
        for key, color in (("tape", "tape_color"), ("lining", "lining_color")):
            if mat is not None and mat.get("uz_role") == key:
                hardware.recolor(mat, look[color])
    for child in new.children:
        if INSIDE in child and child.type == "MESH":
            for mat in child.data.materials:
                if mat is not None and mat.get("uz_role") == "inside":
                    hardware.recolor(mat, look["inside_color"])
    new.update_tag()


def result_of(obj):
    if obj is None:
        return None
    if nodes.modifier(obj) is not None and TAG in obj:
        return obj
    if INSIDE in obj and obj.parent and TAG in obj.parent:
        return obj.parent
    return None


def original_of(new):
    old = new.get("uz_original")
    if isinstance(old, bpy.types.Object) and old.name in bpy.data.objects:
        return old
    return None


def take_off(new):
    """Remove the zipper and everything made for it. Returns the original."""
    old = original_of(new)
    for child in list(new.children):
        if INSIDE in child:
            mesh = child.data
            shared = mesh is None or mesh.users > 1
            bpy.data.objects.remove(child, do_unlink=True)
            if not shared and mesh.users == 0:
                bpy.data.meshes.remove(mesh)
    mesh = new.data
    bpy.data.objects.remove(new, do_unlink=True)
    if mesh.users == 0:
        bpy.data.meshes.remove(mesh)
    return old


def animate(new, start, end, back=False, hold=12):
    """Keyframes on Open: closed to open, and back again if wanted."""
    mod = nodes.modifier(new)
    path = nodes.data_path(mod, "Open")
    ad = new.animation_data
    if ad and ad.action:
        try:
            new.animation_data_clear()
        except RuntimeError:
            pass
    keys = [(start, 0.0), (end, 1.0)]
    if back:
        mid = (start + end) // 2
        keys = [(start, 0.0), (mid - hold // 2, 1.0), (mid + hold // 2, 1.0), (end, 0.0)]
    for frame, value in keys:
        nodes.put(mod, "Open", value)
        new.keyframe_insert(data_path=path, frame=frame)
    return keys


def store_line(new, line, place):
    """Remember a drawn line, so changing a setting later keeps it."""
    if line is not None:
        p = np.asarray(line[0], float) - np.array(place)
        new["uz_line"] = [float(x) for x in np.hstack([p, np.asarray(line[1], float)]).ravel()]


def stored_line(new, place):
    flat = new.get("uz_line")
    if flat is None:
        return None
    a = np.array(list(flat), float).reshape(-1, 6)
    return a[:, :3] + np.array(place), a[:, 3:]


def freeze(context, new):
    """A plain mesh of what you see now, without the node group. For exporting."""
    mod = nodes.modifier(new)
    nodes.put(mod, "One Mesh", True)
    new.update_tag()
    depsgraph = context.evaluated_depsgraph_get()
    depsgraph.update()
    mesh = bpy.data.meshes.new_from_object(new.evaluated_get(depsgraph), preserve_all_data_layers=True, depsgraph=depsgraph)
    nodes.put(mod, "One Mesh", False)
    clean_attributes(mesh)
    ob = bpy.data.objects.new(new.name + " Mesh", mesh)
    ob.matrix_world = new.matrix_world.copy()
    new.users_collection[0].objects.link(ob)
    return ob
