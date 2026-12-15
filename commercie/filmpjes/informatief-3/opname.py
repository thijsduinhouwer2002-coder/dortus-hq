"""Opname informatief-3 (kogel of scharnier): echte Blender 5.3, een simpel been (dij, knie, scheen, voet).
blender --factory-startup --window-geometry 0 0 586 1042 --python opname.py -- <tijdlijn.json> <uitmap> [stap]
Kogel in de knie: R R, scheen zwaait opzij. Scharnier: R X, buigt in één vlak. N-paneel toont Rotation X (145, 120 tot 150, 135).
Limit Rotation-constraint X 0 tot 135: scheen stopt bij 135 en niet onder 0. Slot: kogel in de heup."""
import bpy, math, os, sys
from mathutils import Euler, Vector
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "informatief-2"))
import kader
from kader import ease

S = {}
R = math.radians


def maak(naam, delen):
    """delen: lijst van (soort, maat, plek, draai) samengevoegd in één object."""
    obs = []
    for soort, maat, plek, draai in delen:
        if soort == "cyl":
            bpy.ops.mesh.primitive_cylinder_add(vertices=24, radius=maat[0], depth=maat[1], location=plek, rotation=draai)
        elif soort == "bol":
            bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=12, radius=maat, location=plek)
        else:
            bpy.ops.mesh.primitive_cube_add(size=1, location=plek); bpy.context.object.scale = maat
            bpy.ops.object.transform_apply(scale=True)
        obs.append(bpy.context.object)
    for o in obs:
        o.select_set(True)
    bpy.context.view_layer.objects.active = obs[0]
    if len(obs) > 1:
        bpy.ops.object.join()
    o = bpy.context.object; o.name = naam
    return o


def bouw():
    kader.leeg(0.01)   # 1 eenheid = 10 mm
    S["dij"] = maak("Thigh", [("cyl", (0.36, 3.0), (0, 0, 4.5), (0, 0, 0)), ("bol", 0.5, (0, 0, 6.1), None)])
    S["kogel"] = maak("Knee ball", [("bol", 0.44, (0, 0, 3.0), None)])
    S["pen"] = maak("Knee hinge", [("cyl", (0.4, 1.0), (0, 0, 3.0), (0, R(90), 0))])
    sch = maak("Shin", [("cyl", (0.3, 2.6), (0, 0, 1.55), (0, 0, 0)), ("box", (0.75, 1.5, 0.35), (0, -0.4, 0.1), None)])
    # oorsprong van de scheen in de knie
    bpy.context.scene.cursor.location = (0, 0, 3.0)
    bpy.ops.object.origin_set(type="ORIGIN_CURSOR")
    bpy.context.scene.cursor.location = (0, 0, 0)
    S["sch"] = sch
    c = sch.constraints.new("LIMIT_ROTATION")
    c.use_limit_x = True; c.min_x = 0.0; c.max_x = R(135); c.owner_space = "LOCAL"
    S["lim"] = c
    # draaipunt van de dij in de heup, daarna pas ouder maken
    bpy.ops.object.select_all(action="DESELECT")
    bpy.context.view_layer.objects.active = S["dij"]; S["dij"].select_set(True)
    bpy.context.scene.cursor.location = (0, 0, 6.1)
    bpy.ops.object.origin_set(type="ORIGIN_CURSOR")
    bpy.context.scene.cursor.location = (0, 0, 0)
    bpy.context.view_layer.update()
    for o in (S["kogel"], S["pen"], sch):
        o.parent = S["dij"]; o.matrix_parent_inverse = S["dij"].matrix_world.inverted()
    print("GEZIEN scheen op", tuple(round(v, 2) for v in sch.matrix_world.translation))


def boog(t, t0, duur, a, b):
    return a + (b - a) * ease((t - t0) / duur)


def stand(t, k):
    sch, dij = S["sch"], S["dij"]
    T_RR = k.w(1, 0)
    T_HINGE = k.w(2, 4)         # "hinge."
    T_RX = k.w(2, 5)
    T_145, T_KNIE = k.w(3, 3), k.w(3, 6)
    T_LIM = k.van(4)
    T_STOP = k.van(5)
    T_EIND = k.van(6)
    kogel = t < T_HINGE or t >= T_EIND
    S["kogel"].hide_viewport = t >= T_HINGE
    S["pen"].hide_viewport = t < T_HINGE
    S["lim"].mute = not (T_LIM <= t)
    x = y = z = 0.0
    if T_RR <= t < T_HINGE:      # kogel: alle kanten op, ook opzij
        a = (t - T_RR) * 3.2
        s = ease((t - T_RR) / 0.4) * (1 - ease((t - T_HINGE + 0.4) / 0.4))
        x = R(35) * (0.5 - 0.5 * math.cos(a)) * s
        y = R(38) * math.sin(a) * s
    elif T_RX <= t < T_145 - 0.2:   # scharnier: alleen om X
        x = R(70) * math.sin(math.pi * min(1.0, (t - T_RX) / max(0.5, T_145 - 0.2 - T_RX)))
    elif T_145 - 0.2 <= t < T_KNIE:
        x = R(boog(t, T_145 - 0.2, 0.6, 0, 145))
    elif T_KNIE <= t < T_LIM:       # knie: 120 tot 150 heen en weer
        a = (t - T_KNIE) / max(0.6, T_LIM - T_KNIE)
        x = R(145 + (120 - 145) * ease(a * 2) + (150 - 120) * ease(a * 2 - 1))
    elif T_LIM <= t < T_STOP:          # "from 0": recht; "to 135": tot de stop
        T0, T135 = k.w(4, 8), k.w(4, 10)
        if t < T0:
            x = R(boog(t, T_LIM, 0.5, 150, 70))
        elif t < T135:
            x = R(boog(t, T0, 0.35, 70, 0))
        else:
            x = R(boog(t, T135, 0.5, 0, 135))
    elif T_STOP <= t < T_EIND:      # verder duwen: blijft 135; terug en voorbij 0: blijft 0
        d = T_EIND - T_STOP
        a = (t - T_STOP) / d
        if a < 0.45:
            x = R(135 + 35 * ease(a / 0.2))
        else:
            x = R(170 - 200 * ease((a - 0.45) / 0.3))
    elif t >= T_EIND:               # heup: kogel, been zwaait rond
        x = R(40)
    sch.rotation_euler = (x, y, z)
    if t >= T_EIND:
        a = (t - T_EIND) * 3.0
        s = ease((t - T_EIND) / 0.5)
        dij.rotation_euler = (R(-25) * s * (0.5 - 0.5 * math.cos(a)), R(22) * math.sin(a) * s, 0)
    else:
        dij.rotation_euler = (0, 0, 0)
    actief = dij if t >= T_EIND else sch
    kader.kies(list(bpy.data.objects), [actief])
    # N-paneel: Rotation X in graden zolang het over de getallen gaat (niet bij het voorbij-duwen)
    k.sp.show_region_ui = T_145 - 0.2 <= t < T_STOP
    az = 62 - 1.5 * t
    el = 80
    dist = 10.0
    rot = Euler((R(el), 0, R(az))).to_quaternion()
    k.r3.view_rotation = rot
    k.r3.view_distance = dist
    loc = Vector((0, 0, 3.4))
    if k.sp.show_region_ui:
        loc = loc + rot @ Vector((1.1, 0, 0))
    k.r3.view_location = loc


kader.draai(bouw, stand)
