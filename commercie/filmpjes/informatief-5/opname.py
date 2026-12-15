"""Opname informatief-5 (dunne pen liggend): echte Blender 5.3, een blokje van 8 x 8 x 2 mm met een pen van 3 mm dik en 10 mm hoog.
blender --factory-startup --window-geometry 0 0 586 1042 --python opname.py -- <tijdlijn.json> <uitmap> [stap]
Laagjes: Boolean Intersect met een stapel platen die vast in de wereld staat (overdreven dik, 0,4 mm per laag; geen laaghoogte genoemd).
Staand: de pen is een stapel schijfjes. R Y 90: het deel ligt op zijn kant, de lagen lopen over de lengte van de pen.
Rode ring op de voet van de pen bij "weak joint" (Hubs: zwakke verbinding tussen de pen en de rest)."""
import bpy, math, os, sys
from mathutils import Euler, Vector
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "informatief-2"))
import kader
from kader import ease

S = {}
R = math.radians
GRIJS = (0.8, 0.8, 0.8, 1.0)


def bouw():
    kader.leeg(0.01)   # 1 eenheid = 10 mm
    # platen: 0,3 mm dik, elke 0,4 mm, vast in de wereld
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0, 0, 0.015))
    pl = bpy.context.object; pl.name = "Layers"; pl.scale = (4.0, 4.0, 0.03)
    bpy.ops.object.transform_apply(scale=True)
    ar = pl.modifiers.new("Array", "ARRAY"); ar.count = 40; ar.use_relative_offset = False
    ar.use_constant_offset = True; ar.constant_offset_displace = (0, 0, 0.04)
    pl.hide_viewport = True
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0, 0, 0.1))
    blok = bpy.context.object; blok.name = "Part"; blok.scale = (0.8, 0.8, 0.2)
    bpy.ops.object.transform_apply(scale=True)
    bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=0.15, depth=1.0, location=(0.25, 0, 0.7))   # aan de rand: na het kantelen ligt de pen op het bed
    pen = bpy.context.object; pen.name = "Peg"
    bpy.ops.mesh.primitive_torus_add(major_radius=0.17, minor_radius=0.035, location=(0.25, 0, 0.215))
    ring = bpy.context.object; ring.name = "Weak joint"; ring.color = (0.95, 0.12, 0.08, 1.0)
    for o in (blok, pen):
        o.color = GRIJS
        m = o.modifiers.new("Layers", "BOOLEAN"); m.operation = "INTERSECT"; m.object = pl; m.solver = "EXACT"
    for o in (pen, ring):
        o.parent = blok; o.matrix_parent_inverse = blok.matrix_world.inverted()
    S.update(pl=pl, blok=blok, pen=pen, ring=ring, ar=ar)
    bpy.context.view_layer.update()
    print("GEZIEN pen mm:", [round(v * 10, 2) for v in pen.dimensions], "blok mm:", [round(v * 10, 2) for v in blok.dimensions])


def voor(k):
    k.sp.shading.color_type = "OBJECT"


def stand(t, k):
    blok, pen, ring = S["blok"], S["pen"], S["ring"]
    T_ZWAK = k.w(2, 9)
    T_90 = k.w(3, 2)
    T_EIND = k.w(5, 6) if len([x for x in kader.TL["woorden"] if x["zin"] == 5]) > 6 else k.tot(5) - 0.8
    T_LAAG, T_SCHIJF, T_SNAP = k.w(1, 1), k.w(1, 7), k.w(2, 16)
    zicht = T_ZWAK <= t < k.van(3)
    if t >= T_SNAP:   # knippert op "snap off"
        zicht = zicht and int((t - T_SNAP) / 0.16) % 2 == 0
    ring.hide_viewport = not zicht
    # laagjes: op "layers" laag voor laag opbouwen (zoals een printer), op "discs" uit elkaar
    ar = S["ar"]
    if T_LAAG <= t < T_LAAG + 2.2:
        ar.count = max(1, int(31 * (t - T_LAAG) / 2.2))
    else:
        ar.count = 40
    g = ease((t - T_SCHIJF + 0.3) / 0.4) * (1 - ease((t - k.van(2) - 0.6) / 0.5))
    ar.constant_offset_displace = (0, 0, 0.04 + 0.03 * g)
    a = ease((t - T_90) / 0.45)
    blok.rotation_euler = (0, R(90) * a, 0)
    # na het kantelen op de plaat: blok 8 mm hoog, onderkant op 0, de pen ligt op het bed
    blok.location = (0, 0, 0.1 + 0.3 * a)
    if k.van(2) <= t < k.van(3) or k.van(5) <= t:
        kader.kies([blok, pen, ring], [pen])
    else:
        kader.kies([blok, pen, ring], [blok])
    k.sp.show_region_ui = k.van(2) <= t < k.van(3) or k.van(5) <= t < k.tot(5) - 0.6
    az = 30 + 2.0 * t + 30 * ease((t - k.w(2, 3)) / 1.2)   # bij 'guides warn' rond de pen
    if t >= T_90:   # van opzij: de pen ligt dwars in beeld
        az = 60 + 2.0 * T_90 + (8 - 60 - 2.0 * T_90) * ease((t - T_90) / 0.8)
    el = 74
    dist = 4.0
    loc = Vector((0.15, 0, 0.45))
    if k.van(1) <= t < k.van(3):              # dicht bij de pen: schijfjes
        b = ease((t - k.van(1)) / 0.7)
        dist = 4.0 - 1.4 * b; loc = Vector((0.15 + 0.1 * b, 0, 0.45 + 0.2 * b))
    if t >= k.van(3):                          # deel ligt: pen wijst opzij op hoogte 0,4
        b = ease((t - T_90) / 0.6)
        loc = Vector((0.15 + 0.3 * b, 0, 0.45 - 0.2 * b))
        if k.van(4) <= t < k.van(5):
            c = ease((t - k.van(4)) / 0.6)
            dist = 4.0 - 1.2 * c; loc = Vector((0.45 + 0.25 * c, 0, 0.25 - 0.1 * c))
    rot = Euler((R(el), 0, R(az))).to_quaternion()
    k.r3.view_rotation = rot
    k.r3.view_distance = dist
    if k.sp.show_region_ui:
        loc = loc + rot @ Vector((0.06 * dist, 0, 0))
    k.r3.view_location = loc


kader.draai(bouw, stand, voor)
