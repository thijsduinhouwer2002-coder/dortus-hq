# SPDX-License-Identifier: GPL-3.0-or-later
"""Teeth, slider and materials. One unit is one zipper size; X runs along the
zipper, Y to the seam, Z away from the model."""

import math

import bmesh
import bpy
from mathutils import Matrix, Vector

MARK = "uz_part"


def outline(points, low, high, bevel=0.06, name="part"):
    """Rounded plate from a flat outline."""
    bm = bmesh.new()
    vs = [bm.verts.new((x, y, low)) for x, y in points]
    face = bm.faces.new(vs)
    face.normal_update()
    if face.normal.z > 0:
        face.normal_flip()
    up = bmesh.ops.extrude_face_region(bm, geom=[face])
    top = [g for g in up["geom"] if isinstance(g, bmesh.types.BMVert)]
    bmesh.ops.translate(bm, verts=top, vec=(0, 0, high - low))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    if bevel:
        edges = [e for e in bm.edges if e.calc_face_angle(0) > 0.6]
        bmesh.ops.bevel(bm, geom=edges, offset=bevel, segments=3, profile=0.6, affect="EDGES", clamp_overlap=True)
    return bm


def circle(cx, cy, r, count=28, start=0.0, stop=math.tau, squash=1.0):
    return [(cx + r * math.cos(start + (stop - start) * i / count),
             cy + squash * r * math.sin(start + (stop - start) * i / count)) for i in range(count)]


def slot_plate(outer, inner, low, high, bevel):
    """Plate with one hole: two rings joined."""
    bm = bmesh.new()
    n = len(outer)
    rings = [[bm.verts.new((x, y, z)) for x, y in ring] for ring, z in
             ((outer, low), (outer, high), (inner, high), (inner, low))]
    for a in range(4):
        A, B = rings[a], rings[(a + 1) % 4]
        for i in range(n):
            bm.faces.new((A[i], A[(i + 1) % n], B[(i + 1) % n], B[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    if bevel:
        edges = [e for e in bm.edges if e.calc_face_angle(0) > 0.9]
        bmesh.ops.bevel(bm, geom=edges, offset=bevel, segments=2, profile=0.6, affect="EDGES", clamp_overlap=True)
    return bm


def rounded(x0, x1, y0, y1, r, k=6):
    pts = []
    for cx, cy, a in ((x1 - r, y1 - r, 0), (x0 + r, y1 - r, 1), (x0 + r, y0 + r, 2), (x1 - r, y0 + r, 3)):
        for i in range(k + 1):
            t = (a + i / k) * math.pi / 2
            pts.append((cx + r * math.cos(t), cy + r * math.sin(t)))
    return pts


def merge(parts):
    out = bmesh.new()
    for bm, matrix in parts:
        me = bpy.data.meshes.new("uz_tmp")
        bm.transform(matrix)
        bm.to_mesh(me)
        bm.free()
        out.from_mesh(me)
        bpy.data.meshes.remove(me)
    return out


def tooth_mesh(style):
    if style == "PLASTIC":          # chunky moulded tooth with a round head
        pts = [(-0.17, -0.62), (0.17, -0.62), (0.17, -0.10)] + \
              circle(0, 0.18, 0.25, 14, -0.75, math.pi + 0.75) + [(-0.17, -0.10)]
        return outline(pts, -0.20, 0.22, 0.05)
    if style == "COIL":             # nylon coil: a small bent wire
        bm = bmesh.new()
        ring, last = 8, None
        for i in range(17):
            t = i / 16 * math.pi
            mid = Vector((0.30 * (i / 16 - 0.5), -0.42 + 0.80 * math.sin(t), 0.20 * math.cos(t)))
            nxt = Vector((0.30 / 16, 0.80 * math.cos(t) * math.pi / 16, -0.20 * math.sin(t) * math.pi / 16)).normalized()
            side = nxt.cross(Vector((1, 0, 0))).normalized()
            up = nxt.cross(side)
            now = [bm.verts.new(mid + 0.115 * (side * math.cos(a) + up * math.sin(a)))
                   for a in (k / ring * math.tau for k in range(ring))]
            if last:
                for k in range(ring):
                    bm.faces.new((last[k], last[(k + 1) % ring], now[(k + 1) % ring], now[k]))
            else:
                bm.faces.new(now)
            last = now
        bm.faces.new(last)
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        return bm
    # METAL: a jaw that clamps the tape and a narrower head
    pts = [(-0.20, -0.66), (0.20, -0.66), (0.21, -0.20), (0.15, 0.02), (0.19, 0.22), (0.13, 0.38),
           (-0.13, 0.38), (-0.19, 0.22), (-0.15, 0.02), (-0.21, -0.20)]
    return outline(pts, -0.17, 0.19, 0.045)


def slider_mesh(style):
    """Body, bridge and pull tab. The wide end points to the closed side (+X)."""
    shield = [(-1.15, -0.62), (-0.5, -0.78), (0.35, -1.12), (0.85, -1.12), (1.12, -0.80), (1.12, 0.80),
              (0.85, 1.12), (0.35, 1.12), (-0.5, 0.78), (-1.15, 0.62)]
    I = Matrix.Identity(4)
    parts = [(outline(shield, 0.42, 0.66, 0.09), I), (outline(shield, -0.42, -0.20, 0.06), I),
             (outline(rounded(0.45, 1.05, -0.17, 0.17, 0.10, 3), -0.3, 0.5, 0.0), I)]
    # bridge: a low arch along X
    arch = slot_plate(rounded(-0.75, 0.75, -0.5, 0.52, 0.40), rounded(-0.48, 0.48, -0.26, 0.28, 0.20), -0.17, 0.17, 0.05)
    parts.append((arch, Matrix.Translation((0, 0, 0.72)) @ Matrix.Rotation(math.pi / 2, 4, "X")))
    if style == "RING":
        tab = slot_plate(circle(1.55, 0, 1.35, 40), circle(1.55, 0, 1.02, 40), -0.15, 0.15, 0.10)
    else:
        long = 3.9 if style == "LONG" else 3.0
        k = 6
        outer = rounded(0.0, long, -0.62, 0.62, 0.42, k)
        inner = rounded(0.30, 1.05, -0.30, 0.30, 0.24, k)
        tab = slot_plate(outer, inner, -0.12, 0.12, 0.07)
    parts.append((tab, Matrix.Translation((-0.15, 0, 1.16)) @ Matrix.Rotation(math.radians(5), 4, "Y")))
    return merge(parts)


def part_object(kind, style, material):
    name = "Zipper %s %s" % (kind.title(), style.title())
    for ob in bpy.data.objects:
        if ob.get(MARK) == kind + ":" + style and ob.data.materials and ob.data.materials[0] == material:
            return ob
    bm = tooth_mesh(style) if kind == "tooth" else slider_mesh(style)
    me = bpy.data.meshes.new(name)
    for f in bm.faces:
        f.smooth = True
    for e in bm.edges:
        if e.calc_face_angle(0) > 0.7:
            e.smooth = False
    bm.to_mesh(me)
    bm.free()
    me.materials.append(material)
    ob = bpy.data.objects.new(name, me)
    ob[MARK] = kind + ":" + style
    return ob


METALS = {
    "GOLD": ((0.93, 0.62, 0.20, 1), 1.0, 0.24),
    "SILVER": ((0.78, 0.79, 0.82, 1), 1.0, 0.22),
    "BLACK": ((0.03, 0.03, 0.035, 1), 0.9, 0.30),
    "COPPER": ((0.85, 0.40, 0.25, 1), 1.0, 0.26),
}


def recolor(mat, color):
    bsdf = next((n for n in mat.node_tree.nodes if n.type == "BSDF_PRINCIPLED"), None)
    if bsdf:
        bsdf.inputs["Base Color"].default_value = color
    mat.diffuse_color = color


def material(name, color, metallic=0.0, rough=0.6, sheen=0.0, keep=False, one_sided=False):
    """A simple material. keep: leave an existing one alone, the user may have changed it.

    one_sided: the back of the faces is see-through, so cloth on the inside never shows on the outside.
    """
    mat = bpy.data.materials.get(name)
    if mat is not None and keep:
        return mat
    if mat is None:
        mat = bpy.data.materials.new(name)
        if not mat.use_nodes:
            mat.use_nodes = True
    bsdf = next((n for n in mat.node_tree.nodes if n.type == "BSDF_PRINCIPLED"), None)
    if bsdf:
        bsdf.inputs["Base Color"].default_value = color
        bsdf.inputs["Metallic"].default_value = metallic
        bsdf.inputs["Roughness"].default_value = rough
        if "Sheen Weight" in bsdf.inputs:
            bsdf.inputs["Sheen Weight"].default_value = sheen
    if one_sided and bsdf and not any(n.type == "MIX_SHADER" for n in mat.node_tree.nodes):
        nodes, links = mat.node_tree.nodes, mat.node_tree.links
        out = next((n for n in nodes if n.type == "OUTPUT_MATERIAL"), None) or nodes.new("ShaderNodeOutputMaterial")
        mix, clear = nodes.new("ShaderNodeMixShader"), nodes.new("ShaderNodeBsdfTransparent")
        links.new(nodes.new("ShaderNodeNewGeometry").outputs["Backfacing"], mix.inputs[0])
        links.new(bsdf.outputs[0], mix.inputs[1])
        links.new(clear.outputs[0], mix.inputs[2])
        links.new(mix.outputs[0], out.inputs["Surface"])
        mat.use_backface_culling = True
    mat.diffuse_color = color
    mat.metallic, mat.roughness = metallic, rough
    return mat
