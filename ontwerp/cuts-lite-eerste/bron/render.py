"""Eerste beeld Click Cuts Lite (issue #570), stap 2: de render.

blender -b <gesneden.blend uit snij.py> --python render.py -- <uit.png> <uit.json> [samples] [schaal%]

De twee delen die Lite maakte gaan open als een boek: beide snijvlakken naar de camera, met de 4 gaten erin. In de
gaten van het rechterdeel zitten de 4 pennen van Lite (5 mm, 12 mm lang), half in het gat, zoals je ze erin steekt;
het linkerdeel laat de lege gaten zien. Alleen voor het beeld: de delen staan uit elkaar en zijn gedraaid. De plek van
elk gat en elke pen komt uit de add-on (ccl_gaten). Kleuren per deel zijn van ons (Lite kleurt niet).
Model: Horse Statue 01, Poly Haven (https://polyhaven.com/a/horse_statue_01), CC0 (https://polyhaven.com/license).
Geen AI-beeld. Een render, geen foto van een print.
Omgeving: LT_HOEK (graden open per deel, standaard 28), LT_UIT (mm tussen de vlakmiddens, standaard 150).
"""
import json
import math
import os
import sys

import bpy
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Matrix, Vector

a = sys.argv[sys.argv.index("--") + 1:]
UIT, META = a[0], a[1]
SAMPLES = int(a[2]) if len(a) > 2 else 64
SCHAAL = int(a[3]) if len(a) > 3 else 100
HOEK = math.radians(float(os.environ.get("LT_HOEK", "28")))
AFST = float(os.environ.get("LT_UIT", "150"))
BX, BY = 1920, 1080
XB = tuple(float(v) for v in os.environ.get("LT_XB", "0.04,0.62").split(","))
YB = tuple(float(v) for v in os.environ.get("LT_YB", "0.07,0.74").split(","))


def log(*t):
    print("[lt]", *t, flush=True)


def srgb(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple((x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4) for x in c) + (1.0,)


def zet(b, naam, w):
    if naam in b.inputs:
        b.inputs[naam].default_value = w


def plastic(naam, kleur, rough=0.4, coat=0.2):
    m = bpy.data.materials.new(naam)
    b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    b.inputs["Base Color"].default_value = kleur
    b.inputs["Roughness"].default_value = rough
    zet(b, "Coat Weight", coat)
    zet(b, "Coat Roughness", 0.2)
    zet(b, "Subsurface Weight", 0.05)
    zet(b, "Specular IOR Level", 0.5)
    return m


def goud():
    m = bpy.data.materials.new("goud")
    b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    b.inputs["Base Color"].default_value = srgb("FFD25C")
    b.inputs["Metallic"].default_value = 0.9
    b.inputs["Roughness"].default_value = 0.25
    return m


s = bpy.context.scene
delen = sorted((o for o in s.objects if o.get("ccl_deel")), key=lambda o: o["ccl_deel"])
for o in list(s.objects):
    if o not in delen:
        bpy.data.objects.remove(o)
assert len(delen) == 2, len(delen)
gaten = [json.loads(d["ccl_gaten"]) for d in delen]
cut_y = gaten[0][0]["p"][1]
kleuren = [srgb(os.environ.get("LT_K1", "F0735E")), srgb(os.environ.get("LT_K2", "5B7BEA"))]

# het midden van elk snijvlak (x, z): het gemiddelde van de punten van het deel op het vlak
plaats = {}
for i, d in enumerate(delen):
    pts = [v.co for v in d.data.vertices if abs(v.co.y - cut_y) < 0.05]
    mx = (min(p.x for p in pts) + max(p.x for p in pts)) / 2
    plaats[i] = Vector((mx, cut_y, 0.0))
    d.data.materials.clear()
    d.data.materials.append(plastic(f"deel{i + 1}", kleuren[i]))
    for p in d.data.polygons:
        p.use_smooth = abs(p.normal.y) < 0.999  # snijvlak plat, de rest glad
    d.data.update()

# deel 1 (y < snede, vlak wijst naar +Y) draait 180 graden, zodat zijn vlak ook naar de camera (-Y) wijst; daarna
# gaan beide een beetje naar elkaar toe open, als een boek.
mats = {}
for i, d in enumerate(delen):
    m0 = Matrix.Translation(-plaats[i])
    draai = Matrix.Rotation(math.pi, 4, "Z") if i == 0 else Matrix.Identity(4)
    open_ = Matrix.Rotation(HOEK if i == 0 else -HOEK, 4, "Z")
    x = -AFST / 2 if i == 0 else AFST / 2
    mats[i] = Matrix.Translation(Vector((x, 0, 0))) @ open_ @ draai @ m0
    d.matrix_world = mats[i]

# pennen in de gaten van deel 2, half erin (gat = halve pen + 0,3 mm diep)
gm = goud()
pen_l = 12.0
n = 0
for g in gaten[1]:
    bpy.ops.mesh.primitive_cylinder_add(vertices=40, radius=g["pen_d"] / 2, depth=pen_l)
    pen = bpy.context.active_object
    bv = pen.modifiers.new("afschuin", "BEVEL")
    bv.width, bv.segments = 0.5, 3
    pen.data.materials.append(gm)
    for p in pen.data.polygons:
        p.use_smooth = abs(p.normal.z) < 0.99
    pen.matrix_world = mats[1] @ Matrix.Translation(Vector(g["p"]) + Vector((0, -0.3, 0))) @ Matrix.Rotation(math.pi / 2, 4, "X")
    pen["lt_pen"] = 1
    n += 1
log("pennen", n)

# studio: vloer met gebogen achterwand in pruim, zachte lampen
h = max(d.dimensions.z for d in delen)
r, diep, hoog, breed = 1.4 * h, 6 * h, 8 * h, 30 * h
prof = [(-diep + diep * i / 10, 0.0) for i in range(11)]
for i in range(1, 17):
    t = math.pi / 2 * i / 16
    prof.append((r * math.sin(t), r * (1 - math.cos(t))))
prof += [(r, r + (hoog - r) * i / 6) for i in range(1, 7)]
verts, faces = [], []
for x in (-breed / 2, breed / 2):
    for (y, z) in prof:
        verts.append((x, y + 0.9 * h, z))
k = len(prof)
for i in range(k - 1):
    faces.append((i, i + 1, k + i + 1, k + i))
me = bpy.data.meshes.new("wand")
me.from_pydata(verts, [], faces)
for p in me.polygons:
    p.use_smooth = True
w = bpy.data.objects.new("wand", me)
s.collection.objects.link(w)
sub = w.modifiers.new("glad", "SUBSURF")
sub.levels = sub.render_levels = 2
w.data.materials.append(plastic("wand", srgb("2A1B36"), rough=0.9, coat=0.0))
if s.world is None:
    s.world = bpy.data.worlds.new("w")
s.world.use_nodes = True
bg = next((nd for nd in s.world.node_tree.nodes if nd.type == "BACKGROUND"), None)
if bg:
    bg.inputs[0].default_value = srgb("1D1426")
    bg.inputs[1].default_value = 0.08


def lamp(naam, plek, maat, kracht, kleur, doel):
    ld = bpy.data.lights.new(naam, "AREA")
    ld.shape, ld.size, ld.energy = "DISK", maat, kracht
    ld.color = srgb(kleur)[:3]
    ob = bpy.data.objects.new(naam, ld)
    s.collection.objects.link(ob)
    ob.location = Vector(plek)
    ob.rotation_euler = (doel - ob.location).to_track_quat("-Z", "Y").to_euler()


kk = (h / 436.0) ** 2 * float(os.environ.get("LT_LICHT", "1.0"))
doel = Vector((0, 0, h * 0.45))
lamp("sleutel", (0.6 * h, -2.2 * h, 1.7 * h), 1.4 * h, 9.0e6 * kk, "FFF0DC", doel)
lamp("vul", (-2.0 * h, -1.8 * h, 0.9 * h), 1.8 * h, 3.0e6 * kk, "C9BDFF", doel)
lamp("rand", (-1.2 * h, 1.3 * h, 1.8 * h), 0.8 * h, 6.0e6 * kk, "FFD25C", doel)
lamp("rand2", (1.6 * h, 1.1 * h, 1.4 * h), 0.8 * h, 5.0e6 * kk, "A58CFF", doel)
ld = bpy.data.lights.new("gloed", "POINT")
ld.energy, ld.shadow_soft_size = 7.0e6 * kk, 0.4 * h
ld.color = srgb("7A4FB0")[:3]
g = bpy.data.objects.new("gloed", ld)
s.collection.objects.link(g)
g.location = (0.3 * h, 1.3 * h, 0.5 * h)

# camera: van voren, iets hoger, het paar in het vak XB x YB
cd = bpy.data.cameras.new("cam")
cd.lens = float(os.environ.get("LT_LENS", "60"))
cd.clip_end = 1e6
cam = bpy.data.objects.new("cam", cd)
s.collection.objects.link(cam)
s.camera = cam
s.render.resolution_x, s.render.resolution_y, s.render.resolution_percentage = BX, BY, SCHAAL
bpy.context.view_layer.update()
pts = []
for o in delen:
    pts += [o.matrix_world @ v.co for j, v in enumerate(o.data.vertices) if j % 25 == 0]
lo = Vector([min(p[i] for p in pts) for i in range(3)])
hi = Vector([max(p[i] for p in pts) for i in range(3)])
mid = (lo + hi) / 2
richting = Vector((float(os.environ.get("LT_DRAAI", "0.0")), -1.0, float(os.environ.get("LT_KANTEL", "0.22"))))
afst = (hi - lo).length * 2.0
for _ in range(120):
    cam.location = mid + richting.normalized() * afst
    cam.rotation_euler = (mid - cam.location).to_track_quat("-Z", "Y").to_euler()
    bpy.context.view_layer.update()
    uv = [world_to_camera_view(s, cam, p) for p in pts]
    x0, x1 = min(q.x for q in uv), max(q.x for q in uv)
    y0, y1 = min(q.y for q in uv), max(q.y for q in uv)
    cd.shift_x += ((x0 + x1) / 2 - (XB[0] + XB[1]) / 2) * 0.5
    cd.shift_y += ((y0 + y1) / 2 - (YB[0] + YB[1]) / 2) * 0.5 * BY / BX
    sc = max((x1 - x0) / (XB[1] - XB[0]), (y1 - y0) / (YB[1] - YB[0]))
    afst *= 1 + (sc - 1) * 0.5
log("vak", round(x0, 3), round(x1, 3), round(y0, 3), round(y1, 3))

# waar de gaten en pennen in beeld staan (voor de tekstlaag)
pix = []
for i in range(2):
    for gg in gaten[i]:
        q = world_to_camera_view(s, cam, mats[i] @ Vector(gg["p"]))
        pix.append({"deel": i + 1, "x": round(q.x * BX), "y": round((1 - q.y) * BY)})

s.render.engine = "CYCLES"
s.cycles.device = "CPU"
s.cycles.samples = SAMPLES
s.cycles.use_denoising = True
s.cycles.max_bounces = 6
s.view_settings.view_transform = "AgX"
try:
    s.view_settings.look = "AgX - Punchy"
except Exception:  # noqa: BLE001
    pass
s.render.filepath = UIT
s.render.image_settings.file_format = "PNG"
bpy.ops.render.render(write_still=True)

# uitvergroting: dezelfde scène, camera dicht bij één gat met pen van deel 2 en het lege gat ernaast niet (LT_INZET)
inzet = None
if os.environ.get("LT_INZET"):
    gi = int(os.environ["LT_INZET"])
    gg = gaten[1][gi]
    doelp = mats[1] @ (Vector(gg["p"]) + Vector((0, -3.0, 0)))
    normaal = (mats[1].to_3x3() @ Vector((0, -1, 0))).normalized()
    zij = Vector((float(os.environ.get("LT_INZET_ZIJ", "0.55")), 0, float(os.environ.get("LT_INZET_OP", "0.35"))))
    cam.location = doelp + (normaal + zij).normalized() * float(os.environ.get("LT_INZET_AFST", "60"))
    cam.rotation_euler = (doelp - cam.location).to_track_quat("-Z", "Y").to_euler()
    cd.shift_x = cd.shift_y = 0.0
    cd.lens = 50
    s.render.resolution_x = s.render.resolution_y = 800
    inzet = UIT.replace(".png", "-inzet.png")
    s.render.filepath = inzet
    bpy.ops.render.render(write_still=True)
json.dump({"vak": [x0, x1, y0, y1], "gaten_px": pix, "pennen": n, "inzet": inzet,
           "delen_mm": [[round(v, 1) for v in d.dimensions] for d in delen]}, open(META, "w"), indent=1)
log("klaar", UIT)
