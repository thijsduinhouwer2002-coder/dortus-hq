# SPDX-License-Identifier: GPL-3.0-or-later
"""From a chosen object to a finished zipper. The original is never changed, only hidden."""

import bmesh
import bpy
import numpy as np
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree

from . import hardware, nodes, route as rt, shell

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


def zip_up(context, obj, look=None, line=None):
    """Put a zipper on obj. line: optional (points, normals) in world space."""
    look = {**DEFAULTS, **(look or {})}
    mesh, place = plain_mesh(obj, context.evaluated_depsgraph_get())
    try:
        clean_attributes(mesh)
        bvh, lo, hi = tree_of(mesh)
        diag = float(np.linalg.norm(hi - lo))
        if diag < 1e-6:
            raise rt.RouteError('"%s" is too small to work on. Scale it up first' % obj.name)
        top = look["ends"] == "OPEN"
        if line is not None:
            p = np.asarray(line[0], float) - np.array(place)
            route = rt.finish(bvh, p, np.asarray(line[1], float), lo, hi, 0.0, look["width"], top)
        else:
            p, n = rt.from_view(bvh, lo, hi, look["where"])
            route = rt.finish(bvh, p, n, lo, hi, look["trim"], look["width"], top)
        med = float(np.median(route.half))
        sizes(look, med, route)
        if top:
            route = rt.stretch_start(route, look["size"] * 0.2)
        out = shell.build(mesh, route, look, obj.name + " Zipper", bvh)
        out.materials.append(hardware.material(obj.name + " Lining", look["lining_color"], 0.0, 0.75, 0.3))
        new = assemble(context, obj, out, route, look, med, place)
        inner = None
        if look["inside"] == "COPY":
            inner = shrunk_copy(mesh, bvh, route, look, med, obj.name + " Inside")
            inner.location = place
        elif look["inside"] == "OBJECT" and look["inside_object"] is not None:
            inner = fitted(look["inside_object"], lo, hi, place, obj.name + " Inside", context)
        if inner is not None:
            new.users_collection[0].objects.link(inner)
            inner[INSIDE] = new.name
            inner.parent = new
            inner.matrix_parent_inverse = Matrix.Translation(-Vector(place))
        return new
    finally:
        if mesh.users == 0:
            bpy.data.meshes.remove(mesh)


def zip_line(context, curve, look=None):
    """A zipper on its own along a curve."""
    look = {**DEFAULTS, **(look or {})}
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
                        ("Tooth Size", size), ("Pull Swing", 0.0)):
        nodes.put(mod, name, value)
    new[TAG] = obj.name
    new["uz_original"] = obj
    return new


def shrunk_copy(mesh, bvh, route, look, med, name):
    """The same model a little smaller, in one clear colour."""
    me = mesh.copy()
    me.name = name
    n = len(me.vertices)
    co = np.empty(n * 3)
    me.vertices.foreach_get("co", co)
    co = co.reshape(-1, 3)
    nor = np.empty(n * 3)
    me.vertices.foreach_get("normal", nor)
    nor = nor.reshape(-1, 3)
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
    step = gap + u * u * (3 - 2 * u) * half * 0.55
    for i in range(n):          # thin parts shrink less
        hit = bvh.ray_cast(Vector(co[i] - nor[i] * gap * 0.02), Vector(-nor[i]), float(step[i]) * 3.4)
        if hit[0] is not None:
            step[i] = min(step[i], hit[3] * 0.3)
    me.vertices.foreach_set("co", (co - nor * step[:, None]).ravel())
    # only what can be seen through the opening
    hide = (np.abs(f["d"]) > half * 1.8) | (shell.deep_enough(f) <= 0)
    if not hide.all():
        bm = bmesh.new()
        bm.from_mesh(me)
        bm.faces.ensure_lookup_table()
        gone = [fc for fc in bm.faces if all(hide[v.index] for v in fc.verts)]
        bmesh.ops.delete(bm, geom=gone, context="FACES")
        bm.to_mesh(me)
        bm.free()
    me.materials.clear()
    me.materials.append(hardware.material(name, look["inside_color"], 0.0, 0.35))
    me.polygons.foreach_set("material_index", np.zeros(len(me.polygons), int))
    me.update()
    return bpy.data.objects.new(name, me)


def fitted(thing, lo, hi, place, name, context):
    """A linked copy of the chosen object, sized to sit inside the model."""
    ev = thing.evaluated_get(context.evaluated_depsgraph_get())
    box = np.array([tuple(c) for c in ev.bound_box])
    turn = np.array(thing.matrix_world.to_3x3().normalized())
    box = box * np.array(thing.scale)
    box = box @ turn.T
    blo, bhi = box.min(0), box.max(0)
    room = (hi - lo) * 0.74
    f = float(np.min(room / np.maximum(bhi - blo, 1e-9)))
    new = thing.copy()
    new.name = name
    new.animation_data_clear()
    new.parent = None
    new.matrix_world = Matrix.Translation(Vector(place) + Vector((lo + hi) / 2) - Vector((blo + bhi) / 2 * f)) @ \
        Matrix(turn.tolist()).to_4x4() @ Matrix.Diagonal((*(Vector(thing.scale) * f), 1.0))
    return new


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
