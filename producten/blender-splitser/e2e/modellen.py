"""Test models in a scene with 1 unit = 1 mm. Free licenses only:
- Suzanne: Blender's own monkey (bmesh.ops.create_monkey), scaled to 330 mm wide.
- Vase: GlassAlpha from GlassVaseFlowers (KhronosGroup glTF-Sample-Assets, CC0 1.0, Eric Chadwick), 600 mm high
  (a floor vase; the glass wall is then about 6.5 mm, at 320 mm it was 3.5 mm: too thin for any pin).
- Skull: ScatteringSkull (KhronosGroup glTF-Sample-Assets, CC0 1.0, Vladimir Petkovic), 300 mm long.
- Tube: a thin tube (2 mm wall) for the "too small for a pin" message.
Every model is made watertight with the add-on's own Make watertight (voxel remesh) before the split."""
import math

import bmesh
import bpy
from mathutils import Matrix, Vector


def mm_scene():
    """Empties the current scene (read_factory_settings would switch the add-on off) and sets 1 unit = 1 mm."""
    s = bpy.context.scene
    for ob in list(bpy.data.objects):
        bpy.data.objects.remove(ob)
    for col in list(bpy.data.collections):
        bpy.data.collections.remove(col)
    for me in list(bpy.data.meshes):
        if me.users == 0:
            bpy.data.meshes.remove(me)
    s.split_joints.bron = ""
    s.split_joints.meldingen = ""
    s.unit_settings.system = "METRIC"
    s.unit_settings.scale_length = 0.001
    s.unit_settings.length_unit = "MILLIMETERS"
    return s


def meter_scene():
    """Empty scene in Blender's default unit: 1 unit = 1 m (where a model in mm lands after an STL import)."""
    s = mm_scene()
    s.unit_settings.scale_length = 1.0
    s.unit_settings.length_unit = "METERS"
    return s


def doos(dx, dy, dz, naam="Box"):
    """Bare closed box (8 vertices, 6 faces) standing on z = 0, in scene units. No voxel."""
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    bm.transform(Matrix.Translation((0, 0, dz / 2)) @ Matrix.Diagonal((dx, dy, dz, 1.0)))
    return _object(naam, bm)


def doos_kapot(dx, dy, dz, naam="Broken box"):
    """Box with the top face gone (a hole) and a loose fin on a bottom edge (an edge with 3 faces): filling the hole
    alone does not make it watertight, so Make watertight must fall back to the voxel copy (#569). No voxel."""
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    bm.transform(Matrix.Translation((0, 0, dz / 2)) @ Matrix.Diagonal((dx, dy, dz, 1.0)))
    bm.faces.ensure_lookup_table()
    boven = max(bm.faces, key=lambda f: f.calc_center_median().z)
    bm.faces.remove(boven)
    rand = min((e for e in bm.edges if not e.is_boundary),
               key=lambda e: (sum(v.co.z for v in e.verts), -abs(e.verts[0].co.x - e.verts[1].co.x)))
    a, b = rand.verts
    c = bm.verts.new((b.co.x, b.co.y - dy * 0.3, b.co.z))
    d = bm.verts.new((a.co.x, a.co.y - dy * 0.3, a.co.z))
    bm.faces.new((a, b, c, d))
    return _object(naam, bm)


def doos_naden(dx, dy, dz, naam="Seam box"):
    """Box split at every edge like a glTF/OBJ import splits at UV seams (#923): each face has its own points, two
    points on the same spot, so every edge is open although the box is closed. Joining the seams makes it whole."""
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    bm.transform(Matrix.Translation((0, 0, dz / 2)) @ Matrix.Diagonal((dx, dy, dz, 1.0)))
    bmesh.ops.split_edges(bm, edges=list(bm.edges))
    return _object(naam, bm)


def dozen_naden(d, naam="Seam boxes"):
    """Two closed cubes of size d that touch along one edge (4 faces there, not watertight, no hole), split at
    every edge like a glTF import (#935 M2). Before joining the seams every edge looks open; after joining none is
    open, so Make watertight must make the plain voxel copy as in 1.1.16, without the 2 mm wall. No voxel."""
    bm = bmesh.new()
    for dx, dz in ((0.0, 0.0), (d, d)):
        g = bmesh.ops.create_cube(bm, size=1.0)["verts"]
        bmesh.ops.transform(bm, verts=g, matrix=Matrix.Translation((d / 2 + dx, 0, d / 2 + dz)) @ Matrix.Diagonal((d, d, d, 1.0)))
    bmesh.ops.split_edges(bm, edges=list(bm.edges))
    return _object(naam, bm)


def koepel(r, naam="Dome"):
    """Open dome of one layer of faces, like a game helmet (#923, DamagedHelmet): a UV sphere of radius r without
    its bottom half, plus a small flap on one edge (3 faces there, like many game meshes), so filling the rim does not
    make it watertight and Make watertight goes to the voxel copy. No thickness at all: that copy used to be a
    skin of one voxel. No voxel."""
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=48, v_segments=24, radius=r)
    bm.faces.ensure_lookup_table()
    bmesh.ops.delete(bm, geom=[f for f in bm.faces if f.calc_center_median().z < -1e-6], context="FACES")
    rand = max((e for e in bm.edges if not e.is_boundary and len(e.link_faces) == 2),
               key=lambda e: min(v.co.z for v in e.verts) - abs(e.verts[0].co.z - e.verts[1].co.z) * 10)
    a, b = rand.verts
    c = bm.verts.new((b.co.x, b.co.y, b.co.z + r * 0.15))
    d = bm.verts.new((a.co.x, a.co.y, a.co.z + r * 0.15))
    bm.faces.new((a, b, c, d))
    return _object(naam, bm)


def suzanne_open(breedte):
    """Suzanne as Blender makes her: not watertight, 4 open loops at the eyes (42 open edges, no edge with more than
    2 faces, GEZIEN in 4.2 for #569). No voxel."""
    bm = bmesh.new()
    bmesh.ops.create_monkey(bm)
    ob = _object("Suzanne open", bm)
    schaal_naar(ob, 0, breedte)
    return ob


def haak(breedte=400.0):
    """Hook seen from the front (issue #511): a column up at the left, a row across the top and a part hanging
    down at the right that only touches the top row. Closed prism, concave caps as one n-gon each. No voxel."""
    omtrek = [(10, 10), (90, 10), (90, 210), (210, 210), (210, 110), (290, 110), (290, 290), (10, 290)]
    bm = bmesh.new()
    voor = [bm.verts.new((x, 10.0, z)) for x, z in omtrek]
    achter = [bm.verts.new((x, 90.0, z)) for x, z in omtrek]
    bm.faces.new(list(reversed(voor)))
    bm.faces.new(achter)
    n = len(omtrek)
    for i in range(n):
        j = (i + 1) % n
        bm.faces.new((voor[i], voor[j], achter[j], achter[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    ob = _object("Hook", bm)
    schaal_naar(ob, 0, breedte)
    return ob


def _object(naam, bm):
    me = bpy.data.meshes.new(naam)
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new(naam, me)
    bpy.context.scene.collection.objects.link(ob)
    return ob


def schaal_naar(ob, as_, mm):
    """Scales the object (applied to the mesh) so its size along as_ is mm, standing on z = 0, centered."""
    me = ob.data
    me.transform(ob.matrix_world)
    ob.matrix_world = Matrix.Identity(4)
    xs = [v.co for v in me.vertices]
    lo = Vector([min(p[i] for p in xs) for i in range(3)])
    hi = Vector([max(p[i] for p in xs) for i in range(3)])
    f = mm / (hi[as_] - lo[as_])
    midden = (lo + hi) / 2
    me.transform(Matrix.Translation((0, 0, -lo.z * f)) @ Matrix.Scale(f, 4)
                 @ Matrix.Translation((-midden.x, -midden.y, 0)))
    me.update()
    return ob


def actief(ob):
    bpy.context.view_layer.update()
    for o in bpy.context.view_layer.objects:
        if o is not None:
            o.select_set(False)
    ob.select_set(True)
    bpy.context.view_layer.objects.active = ob


def waterdicht(ob, voxel):
    """Make watertight with the add-on; returns the new object."""
    actief(ob)
    bpy.context.scene.split_joints.voxel_mm = voxel
    r = bpy.ops.split_joints.maak_gesloten()
    nieuw = bpy.context.view_layer.objects.active
    print(f"[sj-e2e] waterdicht {ob.name}: {r} -> {nieuw.name} {len(nieuw.data.polygons)} vlakken", flush=True)
    return nieuw


def suzanne_overlap(breedte=420.0):
    """Closed Suzanne whose parts pass through each other (eyes in the head), like many models from model
    sites: subdivided twice, Solidify 0.06 applied, 420 mm wide (#426, Iris's bust). No voxel."""
    bm = bmesh.new()
    bmesh.ops.create_monkey(bm)
    ob = _object("Bust", bm)
    ob.modifiers.new("sub", "SUBSURF").levels = 2
    ob.modifiers.new("dik", "SOLIDIFY").thickness = 0.06
    dg = bpy.context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(ob.evaluated_get(dg))
    oud = ob.data
    ob.modifiers.clear()
    ob.data = me
    bpy.data.meshes.remove(oud)
    schaal_naar(ob, 0, breedte)
    return ob


def suzanne(breedte=330.0):
    """Suzanne 330 mm wide; breedte in scene units (0.33 in a meter scene gives the same 330 mm)."""
    bm = bmesh.new()
    bmesh.ops.create_monkey(bm)
    ob = _object("Suzanne", bm)
    sub = ob.modifiers.new("sub", "SUBSURF")
    sub.levels = 1
    schaal_naar(ob, 0, breedte)
    return waterdicht(ob, 2.5)


def gltf(pad, naam_bevat):
    voor = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=pad)
    nieuw = [o for o in bpy.data.objects if o not in voor and o.type == "MESH"]
    kies = [o for o in nieuw if naam_bevat.lower() in o.name.lower()] or nieuw
    ob = max(kies, key=lambda o: len(o.data.vertices))
    for o in nieuw:
        if o is not ob:
            bpy.data.objects.remove(o)
    mw = ob.matrix_world.copy()
    ob.parent = None
    ob.matrix_world = mw
    return ob


def vaas(pad):
    ob = gltf(pad, "GlassAlpha")
    schaal_naar(ob, 2, 600.0)
    return waterdicht(ob, 2.0)


def schedel(pad):
    ob = gltf(pad, "")
    schaal_naar(ob, 1, 300.0)
    return waterdicht(ob, 2.0)


def buis():
    """Tube 60 mm across, 2 mm wall, 300 mm high: the cut face is too thin for any pin."""
    bm = bmesh.new()
    n = 96
    ringen = []
    for r in (30.0, 28.0):
        for z in (0.0, 300.0):
            ringen.append([bm.verts.new((r * math.cos(2 * math.pi * k / n), r * math.sin(2 * math.pi * k / n), z))
                           for k in range(n)])
    ob_, ot, ib, it = ringen
    for k in range(n):
        j = (k + 1) % n
        bm.faces.new((ob_[k], ob_[j], ot[j], ot[k]))
        bm.faces.new((ib[k], it[k], it[j], ib[j]))
        bm.faces.new((ot[k], ot[j], it[j], it[k]))
        bm.faces.new((ob_[k], ib[k], ib[j], ob_[j]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return _object("Tube", bm)
