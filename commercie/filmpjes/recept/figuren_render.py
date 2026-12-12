"""Vervanger home figuren-2.jpg (nep-rok, hoofdchat 12 dec): links de avatar zoals hij uit VRoid komt, rechts de echte
delen van Pro 1.2.25 uit elkaar (rok met dikte, geen rokband). Doorzichtige achtergrond; opmaak in figuren_opmaak.py.

    blender -b figuur.blend --python figuren_render.py -- <uitmap>   (schrijft <uitmap>/<MODUS>.png)
Omgeving: ASSETS=<poly haven-map>  MODUS=avatar|uit  SAMPLES=128
De kleur van de delen komt uit proef.py (PLA, zelfde tinten als de andere vervangers).
"""
import math
import os
import sys

import bpy
from mathutils import Vector

HIER = os.path.dirname(os.path.abspath(__file__))
_bron = open(os.path.join(HIER, "proef.py"), encoding="utf-8").read()
exec(_bron[:_bron.index("# ---------- 2. tafereel")])  # noqa: S102  figuur_kern + kleuren + PLA
MODUS = os.environ.get("MODUS", "uit")
UITBEELD = os.path.join(sys.argv[sys.argv.index("--") + 1], MODUS + ".png")   # proef.py maakt de map al

for o in [o for o in sc.objects if o.type in ("LIGHT", "CAMERA")]:
    bpy.data.objects.remove(o)
zet_pose({}, uit=1.0 if MODUS == "uit" else 0.0)
toon_delen = MODUS == "uit"
for o in list(P.values()) + list(DECALS):
    o.hide_render = not toon_delen
for o in ORIG:
    o.hide_render = toon_delen
alles = list(P.values()) if toon_delen else list(ORIG)
lo = Vector((min((o.matrix_world @ Vector(c))[k] for o in alles for c in o.bound_box) for k in range(3)))
hi = Vector((max((o.matrix_world @ Vector(c))[k] for o in alles for c in o.bound_box) for k in range(3)))
mid = (lo + hi) / 2
log(f"{MODUS}: {[(round(x * 1000)) for x in (hi - lo)]} mm")

w = sc.world or bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; nt = w.node_tree
env = nt.nodes.new("ShaderNodeTexEnvironment")
env.image = bpy.data.images.load(os.path.join(os.environ["ASSETS"], "artist_workshop.hdr"))
nt.links.new(env.outputs["Color"], nt.nodes["Background"].inputs["Color"])
nt.nodes["Background"].inputs["Strength"].default_value = float(os.environ.get("HDRI_STERK", "0.1"))   # 0,6 maakte het PLA flets (glans van de HDRI)


def lamp(naam, pos, kracht, kleur, grootte=0.4):
    ld = bpy.data.lights.new(naam, "AREA"); ld.energy = kracht; ld.color = kleur; ld.size = grootte
    lo_ = bpy.data.objects.new(naam, ld); sc.collection.objects.link(lo_)
    lo_.location = pos; lo_.rotation_euler = (mid - Vector(pos)).to_track_quat("-Z", "Y").to_euler()


lamp("sleutel", (-0.5, 0.7, mid.z + 0.35), 60, (1.0, 0.95, 0.9))
lamp("vul", (0.6, 0.5, mid.z + 0.1), 22, (0.9, 0.92, 1.0))
lamp("rand", (0.2, -0.7, mid.z + 0.4), 40, (1.0, 0.9, 0.85))
cd = bpy.data.cameras.new("cam"); cam = bpy.data.objects.new("cam", cd); sc.collection.objects.link(cam); sc.camera = cam
cd.lens = 85; cd.sensor_fit = "VERTICAL"; cd.sensor_height = 36
hoog = max(hi.z - lo.z, (hi.x - lo.x) * 1200 / 900)
afst = hoog * 1.12 * cd.lens / 36
cam.location = (mid.x, mid.y + afst, mid.z + 0.02)   # de figuur kijkt naar +Y (zoals in proef_a.py)
cam.rotation_euler = (math.radians(90), 0, math.radians(180))
r = sc.render; r.engine = "CYCLES"; sc.cycles.device = "GPU"; r.film_transparent = True
pref = bpy.context.preferences.addons["cycles"].preferences
for typ in ("OPTIX", "CUDA"):
    try:
        pref.compute_device_type = typ; pref.get_devices()
        if any(dv.type == typ for dv in pref.devices):
            for dv in pref.devices: dv.use = dv.type == typ
            break
    except TypeError:
        continue
sc.cycles.samples = int(os.environ.get("SAMPLES", "128")); sc.cycles.use_denoising = True
r.resolution_x, r.resolution_y, r.resolution_percentage = 900, 1200, 100
r.image_settings.file_format = "PNG"; r.image_settings.color_mode = "RGBA"
sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Medium High Contrast"
sc.view_settings.exposure = float(os.environ.get("EXPO", "-2.0"))   # drie lampen op 30 cm: zonder dit werd het PLA melkig
r.filepath = UITBEELD
bpy.ops.render.render(write_still=True)
log("KLAAR")
