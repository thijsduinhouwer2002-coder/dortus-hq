"""Eigen voorbeeldmodellen voor beelden en toetsen: een toilettas, een jas en een badeend. Alles hier zelf gemaakt."""
import math

import bmesh
import bpy
import numpy as np
from mathutils import Matrix, Vector


def stof(name, color, rough=.85, weave=0.0, scale=260.0, sheen=.3):
    m = bpy.data.materials.new(name)
    if not m.use_nodes:
        m.use_nodes = True
    nt = m.node_tree
    b = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    b.inputs["Base Color"].default_value = (*color, 1)
    b.inputs["Roughness"].default_value = rough
    if "Sheen Weight" in b.inputs:
        b.inputs["Sheen Weight"].default_value = sheen
    m.diffuse_color = (*color, 1)
    if weave:
        co = nt.nodes.new("ShaderNodeTexCoord")
        w = [nt.nodes.new("ShaderNodeTexWave") for _ in range(2)]
        for n, d in zip(w, ("DIAGONAL", "Z")):
            n.bands_direction = d
            n.inputs["Scale"].default_value = scale / 10
            nt.links.new(co.outputs["Object"], n.inputs["Vector"])
        add = nt.nodes.new("ShaderNodeMath")
        nt.links.new(w[0].outputs["Fac"], add.inputs[0])
        nt.links.new(w[1].outputs["Fac"], add.inputs[1])
        bump = nt.nodes.new("ShaderNodeBump")
        bump.inputs["Strength"].default_value = weave
        bump.inputs["Distance"].default_value = .004
        nt.links.new(add.outputs[0], bump.inputs["Height"])
        nt.links.new(bump.outputs["Normal"], b.inputs["Normal"])
    return m


def zet(name, bm, mat, smooth=True):
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new(name, me)
    bpy.context.collection.objects.link(ob)
    if mat:
        me.materials.append(mat)
    me.polygons.foreach_set("use_smooth", [smooth] * len(me.polygons))
    me.update()
    return ob


def buis(name, pts, r, mat, closed=False, flat=None):
    cu = bpy.data.curves.new(name, "CURVE")
    cu.dimensions = "3D"
    s = cu.splines.new("POLY")
    s.points.add(len(pts) - 1)
    for p, q in zip(s.points, pts):
        p.co = (*q, 1)
    s.use_cyclic_u = closed
    if flat:
        cu.extrude, cu.bevel_depth = flat, r
    else:
        cu.bevel_depth = r
    cu.bevel_resolution = 3
    ob = bpy.data.objects.new(name, cu)
    bpy.context.collection.objects.link(ob)
    cu.materials.append(mat)
    for q in cu.splines:
        q.use_smooth = True
    return ob


def tas(kleur=(.045, .16, .17), rand=(.42, .17, .05)):
    """Toilettas: breed, bol, van boven smaller. Geeft (tas, rits-lijn, losse delen)."""
    L, W, H = 2.0, .92, 1.15
    nu, nv = 120, 96

    def huid(u, v):
        """u langs de lengte (-1..1), v rond de doorsnede (0..2pi, 0 = boven)."""
        e = 5.0
        eind = (1 - abs(u) ** 7) ** (1 / 7)
        c, s = math.cos(v), math.sin(v)
        z = math.copysign(abs(c) ** (2 / 3.2), c)
        y = math.copysign(abs(s) ** (2 / 3.2), s)
        smal = 1 - .30 * (z * .5 + .5)
        bol = 1 + .05 * math.cos(u * math.pi / 2)
        zak = .02 * math.sin(u * 7 + v) + .012 * math.sin(u * 15 - 2 * v + 1)
        return Vector((u * L * (1 + .0 * e) * (1 - .06 * (z * .5 + .5)),
                       y * W * smal * eind * (bol + zak), z * H * .62 * (.55 + .45 * eind) * (bol + zak * .5)))
    bm = bmesh.new()
    us = [math.sin(math.pi / 2 * t) * .35 + t * .65 for t in np.linspace(-1, 1, nu)]
    rows = [[bm.verts.new(huid(max(-.9995, min(.9995, u)), 2 * math.pi * j / nv)) for j in range(nv)] for u in us]
    for a, b in zip(rows, rows[1:]):
        for j in range(nv):
            k = (j + 1) % nv
            bm.faces.new((a[j], a[k], b[k], b[j]))
    for r, flip in ((rows[0], False), (rows[-1], True)):
        # eindvlak met een raster van ringen
        mid = sum((v.co for v in r), Vector()) / nv
        prev = r
        for f in (.75, .5, .25):
            ring = [bm.verts.new(mid.lerp(v.co, f)) for v in r]
            for j in range(nv):
                k = (j + 1) % nv
                q = (prev[j], prev[k], ring[k], ring[j])
                bm.faces.new(q if flip else q[::-1])
            prev = ring
        m = bm.verts.new(mid)
        for j in range(nv):
            q = (prev[j], prev[(j + 1) % nv], m)
            bm.faces.new(q if flip else q[::-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    ob = zet("Bag", bm, stof("Canvas", kleur, .9, .5))
    leer = stof("Leather", rand, .5, 0, sheen=0)
    delen = []
    for u in (-.985, .985):                                           # bies langs de zijkanten
        pts = [huid(u, 2 * math.pi * j / 160) * 1.004 for j in range(160)]
        delen.append(buis("Piping", pts, .022, leer, closed=True))
    # hengsel aan de zijkant: een lus van leer
    x = L * .97
    pts = [Vector((x + .02 + .34 * math.sin(t) ** .8, 0, .16 + .26 * math.cos(t))) for t in np.linspace(.0, math.pi, 40)]
    lus = buis("Handle", pts, .014, leer, flat=.09)
    delen.append(lus)
    # onderkant van leer: schil net buiten de tas
    lijn = np.array([huid(u, 0) for u in np.linspace(-.86, .86, 90)]) + (0, 0, .001)
    return ob, (lijn, np.tile((0.0, 0.0, 1.0), (90, 1))), delen


def klomp(delen, korrel, glad):
    """Ellipsoiden (plek, maat, matrix) samensmelten tot een huid: voxels en daarna gladstrijken."""
    bm = bmesh.new()
    for p, s, r in delen:
        m = Matrix.Translation(p) @ (r or Matrix()).to_4x4() @ Matrix.Diagonal((*s, 1))
        bmesh.ops.create_uvsphere(bm, u_segments=48, v_segments=32, radius=1, matrix=m)
    ob = zet("klomp", bm, None)
    mod = ob.modifiers.new("r", "REMESH")
    mod.mode, mod.voxel_size = "VOXEL", korrel
    bpy.context.view_layer.update()
    me = bpy.data.meshes.new_from_object(ob.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    oud = ob.data
    bpy.data.objects.remove(ob)
    bpy.data.meshes.remove(oud)
    bm = bmesh.new()
    bm.from_mesh(me)
    bpy.data.meshes.remove(me)
    for _ in range(glad):
        bmesh.ops.smooth_vert(bm, verts=bm.verts, factor=.5, use_axis_x=True, use_axis_y=True, use_axis_z=True)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.normal_update()
    return bm


def snij(bm, co, no, waar, weg=True):
    geom = [f for f in bm.faces if waar(f.calc_center_median())]
    es = {e for f in geom for e in f.edges}
    vs = {v for f in geom for v in f.verts}
    bmesh.ops.bisect_plane(bm, geom=list(vs) + list(es) + geom, plane_co=co, plane_no=no, clear_outer=weg)


def jas(kleur=(.30, .055, .035)):
    """Bomberjack zonder mens erin: romp en mouwen aan een stuk, open aan onder en boven. Geeft (jas, lijn, delen)."""
    d = []
    for z in np.linspace(-1.0, .55, 9):
        w = .80 + .10 * math.sin((z + 1.2) * 1.5)
        d.append(((0, 0, z), (w, .46 + .03 * math.sin((z + 1) * 2), .40), None))
    d.append(((0, 0, .72), (.80, .38, .22), None))
    d.append(((0, .03, .95), (.36, .32, .42), None))
    for s in (-1, 1):
        a, b = Vector((s * .70, 0, .56)), Vector((s * 1.36, -.14, -1.05))
        for i in range(16):
            t = i / 15
            p = a.lerp(b, t) + Vector((s * .10 * math.sin(t * math.pi), 0, 0))
            r = .345 - .085 * t
            d.append((p, (r, r, r), None))
    bm = klomp(d, .032, 14)
    zetten = []
    for v in bm.verts:                                               # plooien
        x, y, z = v.co
        arm = min(1, max(0, (abs(x) - .85) / .25))
        pl = .013 * math.sin(z * 19 + 3 * math.sin(x * 5) + y * 4 + 1.5 * math.sin(z * 7)) * arm
        onder = math.exp(-((z + .92) / .22) ** 2) * (1 - arm)
        pl += .014 * math.sin(math.atan2(y, x) * 34 + 2 * math.sin(z * 5)) * onder * min(1, abs(x) / .25)
        zetten.append(v.co + v.normal * pl)
    for v, p in zip(bm.verts, zetten):
        v.co = p

    def hals(c): return abs(c.x) < .55 and c.z > .8
    def zoom(c): return abs(c.x) < .99 and c.z < -.85 and (abs(c.x) < .93)
    snij(bm, (0, 0, 1.12), (0, -.22, 1), hals)
    snij(bm, (0, 0, .93), (0, -.18, 1), hals, False)
    snij(bm, (0, 0, -1.24), (0, 0, -1), zoom)
    snij(bm, (0, 0, -1.04), (0, 0, -1), zoom, False)
    pols = {}
    for s in (-1, 1):
        r = (Vector((s * 1.36, -.14, -1.05)) - Vector((s * 1.1, -.08, -.3))).normalized()
        p = Vector((s * 1.36, -.14, -1.08))
        def bij(c, s=s): return c.x * s > .99 and c.z < -.5
        snij(bm, p, r, bij)
        snij(bm, p - r * .17, r, bij, False)
        pols[s] = (p - r * .17, r)
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context="VERTS")
    ob = zet("Jacket", bm, stof("Nylon", kleur, .42, 0, sheen=.1))
    ob.data.materials.append(stof("Rib", (.03, .03, .035), .95))
    for p in ob.data.polygons:                                       # boorden: hals, zoom en polsen in ribstof
        c = p.center
        q, r = pols[1 if c.x > 0 else -1]
        if (hals(c) and (c - Vector((0, 0, .93))).dot(Vector((0, -.18, 1))) > 0) or (zoom(c) and c.z < -1.04) \
                or (abs(c.x) > .99 and c.z < -.5 and (c - q).dot(r) > 0):
            p.material_index = 1
    from mathutils.bvhtree import BVHTree
    boom = BVHTree.FromPolygons([v.co for v in ob.data.vertices], [tuple(p.vertices) for p in ob.data.polygons])
    lijn = [boom.ray_cast(Vector((0, -2, z)), Vector((0, 1, 0)))[0] for z in np.linspace(1.05, -1.2, 100)]
    lijn = np.array([p for p in lijn if p is not None and p.y < 0])
    return ob, (lijn, np.tile((0.0, -1.0, 0.0), (len(lijn), 1))), []


def badeend(kleur=(1.0, .55, .012)):
    """Eigen badeend. Geeft (lijf, losse delen: snavel en ogen)."""
    def draai(h): return Matrix.Rotation(h, 3, "X")
    d = [((0, .1, 0), (1.0, 1.28, .80), None), ((0, -.35, .15), (.86, .80, .80), None),
         ((0, -.50, .75), (.52, .52, .5), None), ((0, -.55, 1.25), (.74, .74, .72), None),
         ((0, 1.18, .42), (.42, .52, .20), draai(.75))]
    for s in (-1, 1):
        d.append(((s * .84, .30, .10), (.20, .66, .36), draai(.22)))
    bm = klomp(d, .034, 16)
    from mathutils.bvhtree import BVHTree
    boom = BVHTree.FromBMesh(bm)
    lijf = zet("Duck", bm, stof("Rubber", kleur, .3, 0, sheen=0))
    los = []

    def bol(name, p, s, mat, rot=(0, 0, 0)):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=40, ring_count=24, location=p, rotation=rot)
        o = bpy.context.object
        o.name, o.scale = name, s
        bpy.ops.object.shade_smooth()
        o.data.materials.append(mat)
        los.append(o)
    snavel = stof("Beak", (.95, .13, .015), .3, 0, sheen=0)
    wit, zwart = stof("White", (.9, .9, .9), .2, 0, sheen=0), stof("Black", (.01, .01, .01), .12, 0, sheen=0)
    bol("Beak", (0, -1.28, 1.13), (.31, .30, .075), snavel, (.14, 0, 0))
    bol("Beak low", (0, -1.24, 1.04), (.24, .24, .055), snavel, (-.05, 0, 0))
    hart = Vector((0, -.55, 1.25))
    for s in (-1, 1):
        r = Vector((s * .50, -.78, .30)).normalized()
        p, n, _, _ = boom.ray_cast(hart + r * 3, -r)
        rot = n.to_track_quat("Z", "Y").to_euler()
        bol("Eye", p, (.14, .17, .04), wit, rot)
        bol("Pupil", p + n * .022 + Vector((-s * .015, 0, 0)), (.08, .10, .035), zwart, rot)
    return lijf, los


def beer(kleur=(.42, .20, .075)):
    """Eigen knuffelbeer. Geeft (lijf, losse delen)."""
    d = [((0, .05, -.35), (.86, .74, .92), None), ((0, -.04, .95), (.80, .72, .70), None),
         ((0, -.02, .42), (.52, .46, .42), None)]
    for s in (-1, 1):
        d.append(((s * .60, .06, 1.52), (.27, .16, .27), None))
        d.append(((s * .58, 0, .36), (.34, .34, .30), None))
        d.append(((s * .95, -.18, -.02), (.27, .29, .58), Matrix.Rotation(-s * .55, 3, "Y")))
        d.append(((s * .56, -.62, -1.02), (.36, .62, .36), None))
    bm = klomp(d, .034, 14)
    from mathutils.bvhtree import BVHTree
    boom = BVHTree.FromBMesh(bm)
    lijf = zet("Bear", bm, stof("Plush", kleur, .95, 0, sheen=1.0))
    los = []
    licht, zwart = stof("Snout", (.80, .56, .32), .9, 0, sheen=.8), stof("Black", (.012, .01, .01), .15, 0, sheen=0)

    def bol(name, p, s, mat, rot=(0, 0, 0)):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=24, location=p, rotation=rot)
        o = bpy.context.object
        o.name, o.scale = name, s
        bpy.ops.object.shade_smooth()
        o.data.materials.append(mat)
        los.append(o)
    bol("Snout", (0, -.66, .80), (.34, .24, .25), licht)
    bol("Nose", (0, -.89, .90), (.12, .07, .08), zwart)
    for s in (-1, 1):
        r = Vector((s * .36, -.80, .20)).normalized()
        p, n, _, _ = boom.ray_cast(Vector((0, -.04, .95)) + r * 3, -r)
        bol("Eye", p, (.075, .085, .05), zwart, n.to_track_quat("Z", "Y").to_euler())
        p, n, _, _ = boom.ray_cast(Vector((s * .60, -3, 1.54)), Vector((0, 1, 0)))
        bol("Ear in", p + Vector((0, .02, 0)), (.17, .05, .17), licht)
        p, n, _, _ = boom.ray_cast(Vector((s * .56, -5, -1.02)), Vector((0, 1, 0)))
        bol("Foot pad", p + Vector((0, .02, 0)), (.24, .06, .24), licht)
    return lijf, los
