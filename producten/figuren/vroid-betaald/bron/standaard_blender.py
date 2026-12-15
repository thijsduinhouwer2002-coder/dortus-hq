"""Bouwt de standaard uit stand_info.json (van standaard.py) als één gesloten lichaam (Blender).

    blender -b --python standaard_blender.py -- <map>

Voet (schijf), paal achter de figuur, arm naar voren, schoor onder de arm en de C-klem om de taille, samengevoegd met
een boolean union (solver Exact). Schrijft <map>/stand_standing.stl (215 mm hoog: past op printers met 220 mm bouwhoogte en meer).
"""
import json
import os
import sys

import bmesh
import bpy

MAP = sys.argv[sys.argv.index("--") + 1:][0]
I = json.load(open(os.path.join(MAP, "stand_info.json")))
M = I["maten"]
Z0, Z1 = I["klem_z"]


def prisma(naam, punten, z0, z1):
    """Gesloten prisma van een 2D-veelhoek (x, y) tussen z0 en z1."""
    me = bpy.data.meshes.new(naam)
    bm = bmesh.new()
    vs = [bm.verts.new((x, y, z0)) for x, y in punten]
    f = bm.faces.new(vs)
    f.normal_update()
    if f.normal.z > 0:
        f.normal_flip()
    r = bmesh.ops.extrude_face_region(bm, geom=[f])
    nieuw = [e for e in r["geom"] if isinstance(e, bmesh.types.BMVert)]
    bmesh.ops.translate(bm, verts=nieuw, vec=(0, 0, z1 - z0))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(me)
    bm.free()
    o = bpy.data.objects.new(naam, me)
    bpy.context.scene.collection.objects.link(o)
    return o


def doos(naam, x0, x1, y0, y1, z0, z1):
    return prisma(naam, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], z0, z1)


def yz_prisma(naam, punten_yz, breedte):
    """Prisma met een driehoek in het yz-vlak, breedte langs x (gecentreerd)."""
    me = bpy.data.meshes.new(naam)
    bm = bmesh.new()
    a = [bm.verts.new((-breedte / 2, y, z)) for y, z in punten_yz]
    b = [bm.verts.new((breedte / 2, y, z)) for y, z in punten_yz]
    bm.faces.new(a)
    bm.faces.new(list(reversed(b)))
    n = len(punten_yz)
    for i in range(n):
        j = (i + 1) % n
        bm.faces.new([a[i], a[j], b[j], b[i]])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(me)
    bm.free()
    o = bpy.data.objects.new(naam, me)
    bpy.context.scene.collection.objects.link(o)
    return o


def maak(soort, dz):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.mesh.primitive_cylinder_add(vertices=128, radius=M["VOET_R"], depth=M["VOET_H"],
                                        location=(M["VOET_C"][0], M["VOET_C"][1], -M["VOET_H"] / 2))
    voet = bpy.context.active_object
    # afgeschuinde bovenrand van de voet (1,2 mm), voelt afgewerkt en print zonder overhang
    bv = voet.modifiers.new("schuin", "BEVEL")
    bv.width = 1.2
    bv.segments = 2
    bv.limit_method = "ANGLE"
    bpy.context.view_layer.objects.active = voet
    bpy.ops.object.modifier_apply(modifier=bv.name)
    py, pb, pd, ab = M["PAAL_Y"], M["PAAL_B"], M["PAAL_D"], M["ARM_B"]
    delen = [
        doos("paal", -pb / 2, pb / 2, py - pd / 2, py + pd / 2, -M["VOET_H"] + 0.5, Z1 + dz),
        doos("arm", -ab / 2, ab / 2, py, I["y_klem_achter"] - 0.8, Z0 + dz, Z1 + dz),
        yz_prisma("schoor", [(py + pd / 2 - 0.5, Z0 + dz - 22), (py + pd / 2 + 22, Z0 + dz + 0.5),
                             (py + pd / 2 - 0.5, Z0 + dz + 0.5)], ab),
        prisma("klem", I["klem"][:-1], Z0 + dz, Z1 + dz),
    ]
    # voetplaat onder de paal: breder aanzetstuk zodat de paal niet afbreekt bij de voet
    delen.append(yz_prisma("voetschoor_v", [(py + pd / 2 - 0.5, -0.5), (py + pd / 2 + 16, -0.5),
                                            (py + pd / 2 - 0.5, 16)], pb))
    delen.append(yz_prisma("voetschoor_a", [(py - pd / 2 + 0.5, -0.5), (py - pd / 2 + 0.5, 12),
                                            (py - pd / 2 - 7, -0.5)], pb))
    for o in delen:
        m = voet.modifiers.new("u", "BOOLEAN")
        m.operation = "UNION"
        m.solver = "EXACT"
        m.object = o
        bpy.context.view_layer.objects.active = voet
        bpy.ops.object.modifier_apply(modifier=m.name)
        bpy.data.objects.remove(o)
    bpy.ops.object.select_all(action="DESELECT")
    voet.select_set(True)
    uit = os.path.join(MAP, f"stand_{soort}.stl")
    bpy.ops.wm.stl_export(filepath=uit, export_selected_objects=True, apply_modifiers=True)
    print("[stand] KLAAR", uit, len(voet.data.polygons), flush=True)


maak("standing", 0.0)
