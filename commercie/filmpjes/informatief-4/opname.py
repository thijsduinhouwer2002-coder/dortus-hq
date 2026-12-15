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
    T_BAL, T_KUB = k.w(1, 1), k.w(1, 4)     # "ball", "cube"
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
    if T_KUB <= t < k.van(4):
        kader.kies([bal, kom], [kom])
    elif t >= T_EIND:
        kader.kies([bal, kom], [])
    else:
        kader.kies([bal, kom], [bal])
    k.sp.show_region_ui = T_BAL <= t < T_EIND
    az = 8 + 1.0 * t
    el = 62 - 34 * ease((t - k.van(1)) / 0.8)     # na de hook van boven: cirkel in het vierkant, de wand ertussen
    dist = 4.0 - 1.1 * ease((t - k.van(1)) / 0.8)
    loc = Vector((0, 0, -0.1))
    z = ease((t - k.van(2)) / 0.6) * (1 - ease((t - k.van(3)) / 0.5))   # bij "thinnest printable wall": dicht op de wand
    dist -= 1.2 * z; loc = loc + Vector((0.4 * z, -0.1 * z, 0))
    if t >= T_EIND:
        el = 28 + 36 * ease((t - T_EIND) / 0.8); dist = 3.4 + 0.8 * ease((t - T_EIND) / 0.8)
        az = 8 + 1.0 * t + 25 * ease((t - T_EIND) / 1.0)
    rot = Euler((R(el), 0, R(az))).to_quaternion()
    k.r3.view_rotation = rot
    k.r3.view_distance = dist
    if k.sp.show_region_ui:
        loc = loc + rot @ Vector((0.04 * dist, 0, 0))
    k.r3.view_location = loc


kader.draai(bouw, stand)
