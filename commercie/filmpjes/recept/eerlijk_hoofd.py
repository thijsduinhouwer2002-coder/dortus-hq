"""Eerlijk winkelbeeld (15 dec 2026): de echte grijze uitvoer van Click Joints Pro, hoofd en bovenlijf van dichtbij.

Geen kleur, geen opgeplakte ogen, platte schaduw (elk vlak plat, geen use_smooth, geen Smooth by Angle), geen pose:
precies de delen zoals Figure from rig ze maakt en als STL exporteert. Alleen de render (licht, camera) is van ons.

    blender -b figuur.blend --factory-startup --python eerlijk_hoofd.py -- <uit.png>
Omgeving: RX, RY (standaard 1600 x 1600), SAMPLES (128), KANT (graden om de figuur, standaard 28), ZOOM (1.0)
figuur.blend komt uit bouw_figuur.py (Pro-zip, AvatarSample_D, CJ_HOOGTE 300).
"""
import math
import os
import sys

import bpy
from mathutils import Vector

UIT = sys.argv[sys.argv.index("--") + 1:][0]
sc = bpy.context.scene


def log(t):
    print(f"[eerlijk] {t}", flush=True)


# ---------- alleen de delen van Pro, verder niets ----------
DELEN = [o for o in sc.objects if o.type == "MESH" and o.get("cj_figuur") and o.visible_get()]
log(f"delen {sorted(o.name for o in DELEN)}")
for o in sc.objects:
    if o not in DELEN:
        o.hide_render = True
        o.hide_viewport = True

grijs = bpy.data.materials.new("grijs_plat")
grijs.use_nodes = True
bsdf = grijs.node_tree.nodes["Principled BSDF"]
bsdf.inputs["Base Color"].default_value = (0.42, 0.42, 0.42, 1)
bsdf.inputs["Roughness"].default_value = 0.65
for o in DELEN:
    for m in list(o.modifiers):
        if m.type == "NODES" or "smooth" in m.name.lower():   # Smooth by Angle (geometry nodes) weg
            o.modifiers.remove(m)
    o.data.materials.clear()
    o.data.materials.append(grijs)
    o.data.polygons.foreach_set("use_smooth", [False] * len(o.data.polygons))
    o.data.update()
    if os.environ.get("DIAG") and "head" in o.name.lower():   # alleen om de snede te vinden, nooit voor publicatie
        rood = bpy.data.materials.new("diag"); rood.diffuse_color = (1, 0, 0, 1); rood.use_nodes = True
        rood.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.8, 0.05, 0.05, 1)
        o.data.materials.clear(); o.data.materials.append(rood)
    log(f"  {o.name}: {len(o.data.polygons)} vlakken, plat")

# ---------- kader: hoofd en bovenlijf ----------
bpy.context.view_layer.update()
# UIT=<mm>: hoofd en armen een stukje uit de kom getrokken (zoals de optie "uit elkaar" van Pro), zodat kogel en kom
# te zien zijn. De vorm van de delen verandert niet.
UIT_MM = float(os.environ.get("UIT", "0"))
if UIT_MM:
    romp = next(o for o in DELEN if "torso" in o.name.lower())
    rx = sum((romp.matrix_world @ Vector(c)).x for c in romp.bound_box) / 8
    for o in DELEN:
        n = o.name.lower()
        if "head" in n:
            o.location.z += UIT_MM
        elif "arm" in n:
            ox = sum((o.matrix_world @ Vector(c)).x for c in o.bound_box) / 8
            o.location.x += UIT_MM if ox > rx else -UIT_MM
    bpy.context.view_layer.update()
    log(f"uit elkaar {UIT_MM} mm")


def kader(obs):
    pts = [o.matrix_world @ Vector(c) for o in obs for c in o.bound_box]
    lo = Vector([min(p[k] for p in pts) for k in range(3)])
    hi = Vector([max(p[k] for p in pts) for k in range(3)])
    return lo, hi


hoofd = [o for o in DELEN if "head" in o.name.lower()]
lo_h, hi_h = kader(hoofd)
lo_a, hi_a = kader(DELEN)
log(f"hoofd z {lo_h.z:.1f} tot {hi_h.z:.1f}, figuur {lo_a.z:.1f} tot {hi_a.z:.1f} (eenheden van de .blend)")
# Van de kruin tot ±1,3 hoofdhoogte onder de kin: hoofd, nek, schouders en borst.
hh = hi_h.z - lo_h.z
top = hi_h.z + 0.06 * hh
bodem = lo_h.z - 1.05 * hh
doel = Vector(((lo_h.x + hi_h.x) / 2, (lo_h.y + hi_h.y) / 2, (top + bodem) / 2))

# ---------- licht en camera ----------
w = sc.world or bpy.data.worlds.new("w")
sc.world = w
w.use_nodes = True
w.node_tree.nodes["Background"].inputs["Color"].default_value = (0.5, 0.5, 0.5, 1)
w.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.15


# De .blend staat in mm (1 eenheid = 1 mm, scale_length 0,001): lampen schalen mee met de figuur (±0,30 m hoog).
S = (hi_a.z - lo_a.z) / 0.33
log(f"schaal {S:.1f}")


def lamp(naam, pos, kracht, grootte):
    pos = doel + (Vector(pos) - doel) * S
    ld = bpy.data.lights.new(naam, "AREA")
    ld.energy = kracht * S * S
    ld.size = grootte * S
    lo_ = bpy.data.objects.new(naam, ld)
    sc.collection.objects.link(lo_)
    lo_.location = pos
    lo_.rotation_euler = (doel - Vector(pos)).to_track_quat("-Z", "Y").to_euler()


# de figuur kijkt naar +Y (zoals in figuren_render.py)
lamp("sleutel", (doel.x - 0.35, doel.y + 0.45, doel.z + 0.30), 30, 0.35)
lamp("vul", (doel.x + 0.45, doel.y + 0.35, doel.z + 0.05), 9, 0.5)
lamp("rand", (doel.x + 0.15, doel.y - 0.45, doel.z + 0.30), 22, 0.3)

cd = bpy.data.cameras.new("cam")
cam = bpy.data.objects.new("cam", cd)
sc.collection.objects.link(cam)
sc.camera = cam
cd.lens = 100
cd.sensor_fit = "VERTICAL"
cd.sensor_height = 24
hoog = (top - bodem) / float(os.environ.get("ZOOM", "1.0"))
afst = hoog * cd.lens / cd.sensor_height
kant = math.radians(float(os.environ.get("KANT", "28")))
cam.location = (doel.x + afst * math.sin(kant), doel.y + afst * math.cos(kant), doel.z + afst * float(os.environ.get("HOOG", "0.10")))
cam.rotation_euler = (doel - cam.location).to_track_quat("-Z", "Y").to_euler()
cd.shift_x = float(os.environ.get("SHIFT_X", "0"))   # figuur opzij voor brede beelden met tekst
cd.clip_start = 0.01 * S
cd.clip_end = 100 * S

r = sc.render
r.engine = "CYCLES"
sc.cycles.device = "GPU"
r.film_transparent = True
pref = bpy.context.preferences.addons["cycles"].preferences
for typ in ("OPTIX", "CUDA"):
    try:
        pref.compute_device_type = typ
        pref.get_devices()
        if any(dv.type == typ for dv in pref.devices):
            for dv in pref.devices:
                dv.use = dv.type == typ
            break
    except TypeError:
        continue
sc.cycles.samples = int(os.environ.get("SAMPLES", "128"))
sc.cycles.use_denoising = True
r.resolution_x = int(os.environ.get("RX", "1600"))
r.resolution_y = int(os.environ.get("RY", "1600"))
r.resolution_percentage = 100
r.image_settings.file_format = "PNG"
r.image_settings.color_mode = "RGBA"
sc.view_settings.view_transform = "AgX"
sc.view_settings.look = "AgX - Base Contrast"
sc.view_settings.exposure = float(os.environ.get("EXPO", "0"))
r.filepath = UIT
bpy.ops.render.render(write_still=True)
log("KLAAR")
