"""Opname informatief-4 (wanddikte): echte Blender 5.3, kogel 10 mm in een kubus van 11,6 mm (Boolean Difference, live).
blender --factory-startup --window-geometry 0 0 586 1042 --python opname.py -- <tijdlijn.json> <uitmap> [stap]
Alt Z: door de kubus kijken, wand 0,8 mm. N-paneel toont de maten (kogel 10 mm, kubus 11,6 mm, daarna kogel 8 mm).
S 0,8: kogel 8 mm, de Boolean snijdt mee, wand (11,6 - 8) / 2 = 1,8 mm."""
import bpy, math, os, sys
from mathutils import Euler, Vector
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "informatief-2"))
import kader
from kader import ease

S = {}
R = math.radians


def bouw():
    kader.leeg(0.01)   # 1 eenheid = 10 mm
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.5, segments=48, ring_count=24)
    bal = bpy.context.object; bal.name = "Ball"
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0, 0, -0.35))
    kom = bpy.context.object; kom.name = "Cube"
    kom.scale = (1.16, 1.16, 0.9)
    bpy.ops.object.transform_apply(scale=True)
    m = kom.modifiers.new("Boolean", "BOOLEAN"); m.operation = "DIFFERENCE"; m.object = bal; m.solver = "EXACT"
    S.update(bal=bal, kom=kom)
    print("GEZIEN kogel mm:", round(bal.dimensions.x * 10, 2), "kubus mm:", round(kom.dimensions.x * 10, 2),
          "wand mm:", round((kom.dimensions.x - bal.dimensions.x) * 5, 2), "na S 0.8:", round((kom.dimensions.x - 0.8 * bal.dimensions.x) * 5, 2))


def stand(t, k):
    bal, kom = S["bal"], S["kom"]
    T_ALT = k.w(0, 0) + 0.25
    T_BAL, T_KUB = k.w(1, 1), k.w(1, 6)     # "ball", "cube"
    T_S = k.van(5)
    T_EIND = k.van(6)
    k.sp.shading.show_xray = T_ALT <= t < T_EIND
    k.sp.shading.xray_alpha = 0.35
    s = 1.0 - 0.2 * ease((t - T_S - 0.15) / 0.6)
    bal.scale = (s, s, s)
    # "Aim for 1.5": kubus groeit naar 13 mm (wand 1,5 mm); "No room?": terug naar 11,6 mm
    T_DOEL, T_RUIMTE = k.van(3), k.van(4)
    g = ease((t - T_DOEL) / 0.5) * (1 - ease((t - T_RUIMTE) / 0.5))
    f = 1.0 + (13.0 / 11.6 - 1.0) * g
    kom.scale = (f, f, 1.0)
    # selectie per stap (keuring M4.1: elke 1 a 2 s iets nieuws): kogel, kubus, dan beide = de wand ertussen
    T_WAND = k.w(1, 8)
    if t >= T_EIND:
        kader.kies([bal, kom], [])
    elif T_KUB <= t < T_WAND or T_DOEL <= t < T_RUIMTE:
        kader.kies([bal, kom], [kom])
    elif T_WAND <= t < T_DOEL:
        kader.kies([bal, kom], [bal, kom])
    else:
        kader.kies([bal, kom], [bal])
    k.sp.show_region_ui = T_BAL <= t < T_EIND
    # zijaanzicht in X-ray: de hele kubus in beeld, de wand is de strook tussen de kogelrand en de kubusrand
    el = 62 + 28 * ease((t - T_ALT) / 0.8)
    az = 25 - 25 * ease((t - T_ALT) / 0.8)
    az += 9 * math.sin((t - k.van(2)) * 1.4) * ease((t - k.van(2)) / 0.5) * (1 - ease((t - k.van(3)) / 0.4))
    az -= 9 * math.sin((t - k.van(4)) * 1.4) * ease((t - k.van(4)) / 0.5) * (1 - ease((t - k.van(5)) / 0.4))   # ook bij "No room?"
    dist = 3.7 - 0.35 * ease((t - T_WAND) / 0.5) * (1 - ease((t - k.van(3)) / 0.5))
    if t >= T_EIND:
        el = 90 - 25 * ease((t - T_EIND) / 0.8); az = 25 * ease((t - T_EIND) / 0.8)
    rot = Euler((R(el), 0, R(az))).to_quaternion()
    k.r3.view_rotation = rot
    k.r3.view_distance = dist
    loc = Vector((0, 0, -0.1))
    if k.sp.show_region_ui:
        loc = loc + rot @ Vector((0.07 * dist, 0, 0))
    k.r3.view_location = loc


kader.draai(bouw, stand)
