"""Renders voor de tipvideo's (11 dec 2026). Eenvoudige vormen in Blender, geen AI.
    blender -b --factory-startup --python renders.py -- <uitmap> [scene ...]
Scenes: wiebel (kogelknie die opzij zwaait), staand (staande staaf met laaglijnen die breekt),
liggend (zelfde staaf liggend, lagen in de lengte), delen (pop uit vormen die in delen op het bed gaat).
Kleuren als in de staande opnames van Click Joints (beige, groen, donkere achtergrond)."""
import math
import os
import sys

import bpy
from mathutils import Vector

args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
UIT = args[0] if args else "."
KEUZE = args[1:] or ["wiebel", "staand", "liggend", "delen"]
FPS = 30
BEIGE = (0.55, 0.45, 0.34, 1)
GROEN = (0.07, 0.45, 0.30, 1)
ROOD = (0.75, 0.12, 0.10, 1)
BED = (0.025, 0.028, 0.035, 1)


def leeg():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.engine = "BLENDER_EEVEE"
    sc.render.resolution_x, sc.render.resolution_y = 1080, 1920
    sc.render.fps = FPS
    sc.render.image_settings.file_format = "PNG"
    w = bpy.data.worlds.new("w")
    sc.world = w
    w.use_nodes = True
    bg = w.node_tree.nodes["Background"]
    bg.inputs[0].default_value = (0.024, 0.027, 0.035, 1)
    bg.inputs[1].default_value = 1.0
    sc.view_settings.view_transform = "AgX"
    return sc


def mat(naam, kleur, lagen=None, ruw=0.55):
    m = bpy.data.materials.new(naam)
    m.use_nodes = True
    nt = m.node_tree
    bsdf = nt.nodes["Principled BSDF"]
    bsdf.inputs["Base Color"].default_value = kleur
    bsdf.inputs["Roughness"].default_value = ruw
    if lagen:
        # laaglijnen: smalle donkere streep elke `lagen` eenheden in wereld-Z
        tc = nt.nodes.new("ShaderNodeNewGeometry")
        sep = nt.nodes.new("ShaderNodeSeparateXYZ")
        nt.links.new(tc.outputs["Position"], sep.inputs[0])
        mod = nt.nodes.new("ShaderNodeMath")
        mod.operation = "PINGPONG"
        mod.inputs[1].default_value = lagen / 2
        nt.links.new(sep.outputs[2], mod.inputs[0])
        ramp = nt.nodes.new("ShaderNodeValToRGB")
        ramp.color_ramp.elements[0].position = 0.0
        ramp.color_ramp.elements[0].color = (kleur[0] * 0.3, kleur[1] * 0.3, kleur[2] * 0.3, 1)
        ramp.color_ramp.elements[1].position = lagen * 0.18
        ramp.color_ramp.elements[1].color = kleur
        nt.links.new(mod.outputs[0], ramp.inputs[0])
        nt.links.new(ramp.outputs[0], bsdf.inputs["Base Color"])
    return m


def licht():
    bpy.ops.object.light_add(type="AREA", location=(30, -40, 60))
    l = bpy.context.object
    l.data.energy = 60000
    l.data.size = 40
    l.rotation_euler = (math.radians(40), 0, math.radians(35))
    bpy.ops.object.light_add(type="AREA", location=(-50, 20, 30))
    l2 = bpy.context.object
    l2.data.energy = 15000
    l2.data.size = 40
    l2.rotation_euler = (math.radians(60), 0, math.radians(-120))
    bpy.ops.object.light_add(type="AREA", location=(0, -90, 25))
    l3 = bpy.context.object
    l3.data.energy = 30000
    l3.data.size = 60
    l3.rotation_euler = (math.radians(75), 0, 0)


def camera(plek, doel, lens=60):
    bpy.ops.object.camera_add(location=plek)
    c = bpy.context.object
    c.data.lens = lens
    richting = Vector(doel) - Vector(plek)
    c.rotation_euler = richting.to_track_quat("-Z", "Y").to_euler()
    bpy.context.scene.camera = c
    return c


def cil(naam, r, h, plek, m, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=r, depth=h, location=plek, rotation=rot)
    o = bpy.context.object
    o.name = naam
    o.data.materials.append(m)
    bpy.ops.object.shade_auto_smooth(angle=math.radians(40))  # geen donkere rand bij de dekvlakken
    return o


def bol(naam, r, plek, m):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64, ring_count=32, radius=r, location=plek)
    o = bpy.context.object
    o.name = naam
    o.data.materials.append(m)
    bpy.ops.object.shade_smooth()
    return o


def leeg_as(naam, plek):
    bpy.ops.object.empty_add(location=plek)
    e = bpy.context.object
    e.name = naam
    return e


def render(sc, naam, frames):
    sc.frame_start, sc.frame_end = 1, frames
    if os.environ.get("PROEF"):
        sc.frame_start = sc.frame_end = int(frames * 0.6)
    map_ = os.path.join(UIT, naam)
    os.makedirs(map_, exist_ok=True)
    sc.render.filepath = os.path.join(map_, "b")
    bpy.ops.render.render(animation=True)
    print("KLAAR", naam, frames)


def zacht(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


def wiebel():
    """Een been met een kogel als knie: het onderbeen zwaait opzij, dan voor, dan weer opzij."""
    sc = leeg()
    licht()
    b, g = mat("beige", BEIGE), mat("groen", GROEN)
    cil("boven", 4.2, 30, (0, 0, 17), b)
    bol("kogel", 3.4, (0, 0, 0), g)
    knie = leeg_as("knie", (0, 0, 0))
    onder = cil("onder", 3.6, 30, (0, 0, -17), b)
    voet = cil("voet", 3.8, 7, (0, -4, -33), b, rot=(math.radians(90), 0, 0))
    for o in (onder, voet):
        o.parent = knie
    camera((0, -125, 2), (0, 0, -4), lens=45)
    n = 4 * FPS
    for f in range(1, n + 1):
        t = (f - 1) / FPS
        opzij = math.sin(t * 2 * math.pi * 0.9) * math.radians(28) * min(1, t / 0.4 + 0.6)
        voor = math.sin(t * 2 * math.pi * 0.55 + 1.0) * math.radians(18)
        knie.rotation_euler = (voor, opzij, 0)
        knie.keyframe_insert("rotation_euler", frame=f)
    render(sc, "wiebel", n)


def staaf(sc, staand, breek):
    licht()
    b = mat("lagen", BEIGE, lagen=1.0)
    r, h = 3.0, 36.0
    bpy.ops.mesh.primitive_plane_add(size=3000, location=(0, 0, 0))
    bpy.context.object.data.materials.append(mat("bed", BED, ruw=0.9))
    if staand:
        onder = cil("onder", r, h * 0.55, (0, 0, h * 0.55 / 2), b)
        draai = leeg_as("draai", (r, 0, h * 0.55))
        boven = cil("boven", r, h * 0.45, (0, 0, h * 0.55 + h * 0.45 / 2), b)
        boven.parent = draai
        boven.location = (-r, 0, h * 0.45 / 2)
        cam = camera((0, -72, 30), (0, 0, 21), lens=50)
        n = int(11 * FPS)
        for f in range(1, n + 1):
            t = (f - 1) / FPS
            cam.data.lens = 50 + 14 * zacht(t / 6.0)
            cam.data.keyframe_insert("lens", frame=f)
            hoek = 0.0
            if breek:
                # vanaf 6 s een beetje buigen, op 7,2 s breuk op de laaglijn en kantelen
                if t < 7.2:
                    hoek = math.radians(2.5) * zacht((t - 6.0) / 1.2)
                else:
                    hoek = math.radians(2.5) + math.radians(70) * zacht((t - 7.2) / 1.4)
            draai.rotation_euler = (0, hoek, 0)
            draai.keyframe_insert("rotation_euler", frame=f)
        render(sc, "staand", n)
    else:
        o = cil("lig", r, h, (0, 0, r), b, rot=(0, math.radians(90), 0))
        camera((0, -50, 26), (0, 0, 3), lens=55)
        n = int(3 * FPS)
        for f in range(1, n + 1):
            o.rotation_euler = (0, math.radians(90), math.radians(-12 + 24 * (f - 1) / n))
            o.keyframe_insert("rotation_euler", frame=f)
        render(sc, "liggend", n)


def delen():
    """Een pop uit eenvoudige vormen: staat, valt uit elkaar op de gewrichten, de delen gaan plat op het bed."""
    sc = leeg()
    licht()
    b, g = mat("beige", BEIGE), mat("groen", GROEN)
    bpy.ops.mesh.primitive_plane_add(size=3000, location=(0, 0, 0))
    bpy.context.object.data.materials.append(mat("bed", BED, ruw=0.9))
    # (naam, vorm, maat, plek staand, rot staand, plek liggend, rot liggend)
    stukken = [
        ("hoofd", "bol", (5.5,), (0, 0, 64), (0, 0, 0), (0, 22, 5.5), (0, 0, 0)),
        ("romp", "cil", (8, 22), (0, 0, 46), (0, 0, 0), (0, 0, 8), (math.radians(90), 0, 0)),
        ("arm_l", "cil", (2.6, 24), (-12, 0, 44), (0, math.radians(8), 0), (-22, 0, 2.6), (math.radians(90), 0, 0)),
        ("arm_r", "cil", (2.6, 24), (12, 0, 44), (0, math.radians(-8), 0), (22, 0, 2.6), (math.radians(90), 0, 0)),
        ("been_l", "cil", (3.4, 30), (-4.5, 0, 18), (0, 0, 0), (-36, 0, 3.4), (math.radians(90), 0, 0)),
        ("been_r", "cil", (3.4, 30), (4.5, 0, 18), (0, 0, 0), (36, 0, 3.4), (math.radians(90), 0, 0)),
    ]
    objs = []
    for naam, vorm, maat, p0, r0, p1, r1 in stukken:
        o = bol(naam, maat[0], p0, b) if vorm == "bol" else cil(naam, maat[0], maat[1], p0, b, rot=r0)
        objs.append((o, Vector(p0), Vector(r0), Vector(p1), Vector(r1)))
    # groene ringen op de naden (waar de gewrichten zitten)
    bij = {o.name: o for o, *_ in objs}
    for p, ouder in [((0, 0, 58.5), "hoofd"), ((-12.6, 0, 54), "arm_l"), ((12.6, 0, 54), "arm_r"),
                     ((-4.5, 0, 33.5), "been_l"), ((4.5, 0, 33.5), "been_r")]:
        bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=24, radius=2.4, location=p)
        t = bpy.context.object
        t.data.materials.append(g)
        bpy.ops.object.shade_smooth()
        bpy.context.view_layer.update()
        t.parent = bij[ouder]
        t.matrix_parent_inverse = bij[ouder].matrix_world.inverted()
    camera((0, -120, 125), (0, 0, 24), lens=38)
    n = int(5 * FPS)
    for f in range(1, n + 1):
        t = (f - 1) / FPS
        k = zacht((t - 1.0) / 2.6)
        for o, p0, r0, p1, r1 in objs:
            o.location = p0.lerp(p1, k) + Vector((0, 0, math.sin(k * math.pi) * 10))
            o.rotation_euler = tuple(r0.lerp(r1, k))
            o.keyframe_insert("location", frame=f)
            o.keyframe_insert("rotation_euler", frame=f)
    render(sc, "delen", n)


def delen_dicht():
    """De pop al in delen op het bed, van schuin boven, delen vullen het staande beeld (opening tip 4)."""
    sc = leeg()
    licht()
    b, g = mat("beige", BEIGE), mat("groen", GROEN)
    bpy.ops.mesh.primitive_plane_add(size=3000, location=(0, 0, 0))
    bpy.context.object.data.materials.append(mat("bed", BED, ruw=0.9))
    lig = (math.radians(90), 0, 0)  # cilinder in de lengte van Y
    # (naam, straal, lengte, x, y) liggend op het bed; groene kogel aan het gewrichtseinde (+Y of -Y)
    delen_ = [("been_l", 3.4, 30, -15, -14, 1), ("been_r", 3.4, 30, 15, -14, 1),
              ("arm_l", 2.6, 24, -24, 22, -1), ("arm_r", 2.6, 24, 24, 22, -1),
              ("romp", 8.0, 22, 0, 12, 0)]
    for naam, r, h, x, y, kant in delen_:
        cil(naam, r, h, (x, y, r), b, rot=lig)
        if kant:
            bol(naam + "_kogel", r * 0.75, (x, y + kant * (h / 2 + r * 0.45), r), g)
    bol("hoofd", 5.5, (0, 36, 5.5), b)
    bol("hoofd_kogel", 2.4, (0, 30, 5.5), g)
    for x, y in [(0, 23.5), (-6.5, 21), (6.5, 21), (-4, 1), (4, 1)]:  # kommen in de romp
        bpy.ops.mesh.primitive_torus_add(major_radius=2.6, minor_radius=0.9, location=(x, y, 8.2))
        bpy.context.object.data.materials.append(g)
    cam = camera((0, -62, 88), (0, 8, 0), lens=36)
    n = int(3 * FPS)
    for f in range(1, n + 1):
        cam.data.lens = 36 + 5 * (f - 1) / n
        cam.data.keyframe_insert("lens", frame=f)
    render(sc, "delen_dicht", n)


for s in KEUZE:
    if s == "wiebel":
        wiebel()
    elif s == "staand":
        sc = leeg()
        staaf(sc, True, True)
    elif s == "liggend":
        sc = leeg()
        staaf(sc, False, False)
    elif s == "delen":
        delen()
    elif s == "delen_dicht":
        delen_dicht()
