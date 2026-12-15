"""Opname informatief-1b: echte Blender 5.3-venster (staand), per beeld een schermafdruk van Blender zelf.
blender --factory-startup leeg.blend --window-geometry 0 0 586 1042 --python opname.py -- <tijdlijn.json> <uitmap> [stap]
Elk beeld: stand van de scène op tijd t (30 bps), venster opnieuw tekenen, bpy.ops.screen.screenshot.
Wat je ziet is Blender zelf: menubalk, kop van de viewport, gereedschapsbalk, raster, Solid-grijs, oranje selectie."""
import bpy, json, math, os, sys
from mathutils import Euler, Vector

argv = sys.argv[sys.argv.index("--") + 1:]
TL = json.load(open(argv[0], encoding="utf8"))
UIT = argv[1]
STAP = int(argv[2]) if len(argv) > 2 else 1
os.makedirs(UIT, exist_ok=True)
FPS = 30
Z = TL["zinnen"]
N = int(math.ceil(TL["duur"] * FPS))

bpy.context.preferences.view.ui_scale = 0.85
bpy.context.preferences.view.show_splash = False

# scène leeg, dan de drie vormen (kogel r=1 = 10 mm, snijbol, kom)
for o in list(bpy.data.objects):
    bpy.data.objects.remove(o)
us = bpy.context.scene.unit_settings   # 1 Blender-eenheid = 10 mm: kogel straal 1 = 10 mm, N-paneel toont 20 mm
us.system = "METRIC"; us.length_unit = "MILLIMETERS"; us.scale_length = 0.01
bpy.ops.mesh.primitive_uv_sphere_add(radius=1.0, segments=32, ring_count=16)
bal = bpy.context.object; bal.name = "Sphere"
bpy.ops.mesh.primitive_uv_sphere_add(radius=1.0, segments=32, ring_count=16)
snij = bpy.context.object; snij.name = "Sphere.001"
bpy.ops.mesh.primitive_cube_add(size=1.0)
kom = bpy.context.object; kom.name = "Cube"
KOM_S = Vector((2.5, 2.5, 1.9)); KOM_L = Vector((0, 0, -1.3 + 0.95))   # z van -1,3 tot 0,6: kogel steekt boven uit
kom.location = KOM_L
mod = kom.modifiers.new("Boolean", "BOOLEAN"); mod.operation = "DIFFERENCE"; mod.object = snij; mod.solver = "EXACT"
for o in (bal, snij, kom):
    o.hide_viewport = True
bpy.context.scene.frame_set(1)


def ease(x):
    x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)


def pop(t0, t):  # verschijnen zoals na Shift A: in 0,12 s
    return 1.0 if t >= t0 + 0.12 else (0.0 if t < t0 else 0.6 + 0.4 * ease((t - t0) / 0.12))


def zin(t):
    for i, z in enumerate(Z):
        if t < z["tot"] or i == len(Z) - 1:
            return i
    return len(Z) - 1


def kies(*obs):
    for o in (bal, snij, kom):
        o.select_set(False)
    for o in obs:
        o.select_set(True)
    bpy.context.view_layer.objects.active = obs[-1] if obs else None


def w(i, k):   # tijd van woord k in zin i (uit de stem)
    return [x for x in TL["woorden"] if x["zin"] == i][k]["t"]


def stand(t, sp, r3):
    i = zin(t)
    zt = lambda k: Z[k]["van"]
    T_BAL, T_KOPIE, T_S = w(0, 2), w(1, 0), w(1, 6)
    T_KUBUS, T_BOOL, T_PICK, T_H = w(4, 3), w(5, 1), w(5, 2), w(6, 0) + 0.1
    T_ALT, T_NUL, T_DRAAI = w(7, 0) + 0.1, w(8, 0), w(8, 4)
    bal.hide_viewport = t < T_BAL
    bal.scale = (pop(T_BAL, t),) * 3
    bal.rotation_euler = (0, 0, 0)
    snij.hide_viewport = not (T_KOPIE <= t < T_H)
    snij.display_type = "WIRE" if t >= w(2, 0) else "SOLID"   # bij "that's 0.3 mm of gap": snijbol als draad, kogel zichtbaar erin
    bal.show_wire = t >= T_DRAAI   # draaien zichtbaar: draadmodel op de kogel
    s = 1.0 + 0.03 * ease((t - T_S - 0.15) / 0.5)
    a2, a4 = w(3, 2), w(3, 4)
    if a2 - 0.25 <= t < zt(4):   # 0,2 tot 0,4: snijbol 1,02 -> 1,04 -> 1,03
        if t < a4:
            s = 1.03 - 0.01 * ease((t - a2 + 0.25) / 0.3) + 0.02 * ease((t - a4 + 0.3) / 0.3)
        else:
            s = 1.04 - 0.01 * ease((t - a4 - 0.5) / 0.3)
    snij.scale = (s,) * 3
    kom.hide_viewport = t < T_KUBUS
    kom.scale = KOM_S * pop(T_KUBUS, t)
    mod.show_viewport = t >= T_BOOL
    sp.shading.show_xray = T_ALT <= t < T_NUL
    sp.shading.xray_alpha = 0.35
    if t >= T_DRAAI:
        a = t - T_DRAAI
        bal.rotation_euler = (math.radians(32) * math.sin(a * 2.6), math.radians(18) * math.sin(a * 1.7), 0)
    # selectie zoals in Blender na elke stap
    if t < T_KOPIE: kies(bal)
    elif t < T_KUBUS: kies(snij)
    elif t < T_PICK: kies(kom)
    elif t < T_H: kies(kom, snij)
    elif t < T_ALT: kies(kom)
    elif t < T_NUL: kies(kom, bal)   # beide omtrekken: de kom (oranje) en de kogel (geel), de speling ertussen
    elif t < T_DRAAI: kies(kom)
    else: kies(bal)
    # beeld: rustig draaiend; N-paneel open zolang het over de maat gaat (Dimensions 20 mm, snijbol 20,6 mm)
    sp.show_region_ui = T_BAL + 0.3 <= t < T_KUBUS
    az = 38 + 5.5 * t
    el = 62
    dist = 5.4 - 0.3 * ease((t - zt(2)) / 1.5)
    if t >= T_KUBUS - 0.2:
        dist = 4.1 + 1.9 * ease((t - T_KUBUS + 0.2) / 0.5)
    if t >= T_ALT:
        dist = 6.0
        el = 62 + 10 * ease((t - T_ALT) / 1.0) - 10 * ease((t - T_NUL) / 0.8)
    if t >= TL["duur"] - 1.0:
        dist += 0.8 * ease((t - TL["duur"] + 1.0) / 0.8)
    rot = Euler((math.radians(el), 0, math.radians(az))).to_quaternion()
    r3.view_rotation = rot
    r3.view_distance = dist
    loc = Vector((0, 0, -0.35 if t >= T_KUBUS else 0.0))
    if sp.show_region_ui:   # kogel links van het paneel houden
        loc = loc + rot @ Vector((0.28, 0, 0))
    r3.view_location = loc


def zoek():
    w = bpy.context.window_manager.windows[0]
    for a in w.screen.areas:
        if a.type == "VIEW_3D":
            return w, a
    return w, None


state = {"n": 0, "fase": 0}


def tik():
    w, a = zoek()
    if state["fase"] == 0:
        with bpy.context.temp_override(window=w, area=a, region=[r for r in a.regions if r.type == "WINDOW"][0]):
            bpy.ops.screen.screen_full_area()
        state["fase"] = 1
        return 0.5
    if state["fase"] == 1:
        sp = a.spaces.active
        sp.show_region_ui = False
        sp.shading.type = "SOLID"
        sp.overlay.show_stats = False
        r3 = sp.region_3d
        r3.view_perspective = "PERSP"
        state.update(fase=2, sp=sp, r3=r3)
        return 0.3
    n = state["n"]
    if n >= N:
        bpy.ops.wm.quit_blender(); return None
    stand(n / FPS, state["sp"], state["r3"])
    with bpy.context.temp_override(window=w):
        bpy.ops.wm.redraw_timer(type="DRAW_WIN_SWAP", iterations=1)
        bpy.ops.screen.screenshot(filepath=os.path.join(UIT, "b%04d.png" % n), check_existing=False)
    state["n"] = n + STAP
    return 0.0


bpy.app.timers.register(tik, first_interval=2.0)
