"""Kopie van ../../cuts-helm/bron/render.py voor de droombeelden (14 dec 2026): in de close-up blijven de studio en
het buurstuk in beeld (anders zwarte achtergrond en geen samenhang), camera verder weg.

Origineel: Winkelbeeld Click Cuts 1.1.21 "echte helm, dunne wand", stap 2: de beelden.

blender -b <uitmap>/helm.blend --python render.py -- <uitmap>

Maakt in <uitmap>:
- a_exploded.png (1920x1080, Cycles): alle stukken van Split to fit in Exploded view (de verschuiving die de
  add-on zelf zet), schuin van voren. In elk gatenpaar steekt een pen: half in het gat van het onderste stuk, de
  andere helft naar het buurstuk, zoals je hem erin steekt. Plek, as en dikte van elke pen komen uit sj_gaten van
  de add-on; de lengte uit de instelling Pin length. Het penplaatje van de add-on zelf staat niet in beeld.
- b_closeup.png (1920x1080, Cycles): één snijvlak aan de binnenkant van de helm met een blokje (boss) waar een pen
  in steekt; gekozen uit sj_gaten met "naaf" (het blokje) en teken +1. Camera van binnen, zoals toetsen_naven.beeld.
- draai/draai_0001.png ... (HELM_FRAMES, standaard 24): langzame draai rond de exploded helm (EEVEE, sneller).
- render.json: wat er in beeld staat (stukken, pennen, welk gat de close-up toont, vak van de helm in beeld a).
Kleuren per stuk komen van de add-on (objectkleur, kleuren.py), alleen het materiaal is van ons (plastic).
Een render, geen foto van een print. Model: Sci-Fi Helmet, CC0.

Omgeving: HELM_SAMPLES (48), HELM_SCHAAL (procent, 100), HELM_FRAMES (24), HELM_DRAAI_ENGINE (EEVEE of CYCLES),
HELM_DRAAI_SCHAAL (procent, 100), HELM_RICHTING ("0.8,-1.6,0.55": camera vanaf voor (-Y) rechts boven),
HELM_GPU (1: probeer OptiX/CUDA/HIP, anders CPU), HELM_ALLEEN ("a", "b", "draai" of leeg voor alles).
"""
import json
import math
import os
import sys

import bpy
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Matrix, Vector

UIT = os.path.abspath(sys.argv[sys.argv.index("--") + 1:][0])
os.makedirs(UIT, exist_ok=True)
SAMPLES = int(os.environ.get("HELM_SAMPLES", "48"))
SCHAAL = int(os.environ.get("HELM_SCHAAL", "100"))
FRAMES = int(os.environ.get("HELM_FRAMES", "24"))
DRAAI_ENGINE = os.environ.get("HELM_DRAAI_ENGINE", "EEVEE").upper()
DRAAI_SCHAAL = int(os.environ.get("HELM_DRAAI_SCHAAL", "100"))
RICHTING = Vector(tuple(float(v) for v in os.environ.get("HELM_RICHTING", "0.8,-1.6,0.55").split(",")))
ALLEEN = os.environ.get("HELM_ALLEEN", "")
BX, BY = 1920, 1080
XB, YB = (0.05, 0.78), (0.07, 0.74)  # vak van de helm in beeld a (y van onder); boven blijft ruimte voor de titel


def log(*t):
    print("[helm-render]", *t, flush=True)


def srgb(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple((x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4) for x in c) + (1.0,)


def zet(b, naam, w):
    if naam in b.inputs:
        b.inputs[naam].default_value = w


def plastic(naam, kleur, rough=0.42, coat=0.15):
    m = bpy.data.materials.new(naam)
    m.use_nodes = True
    b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    b.inputs["Base Color"].default_value = kleur
    b.inputs["Roughness"].default_value = rough
    zet(b, "Coat Weight", coat)
    zet(b, "Coat Roughness", 0.25)
    zet(b, "Specular IOR Level", 0.5)
    return m


def goud():
    m = bpy.data.materials.new("pen goud")
    m.use_nodes = True
    b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    b.inputs["Base Color"].default_value = srgb("FFD25C")
    b.inputs["Metallic"].default_value = 0.85
    b.inputs["Roughness"].default_value = 0.28
    return m


s = bpy.context.scene
k = 1.0 / (s.unit_settings.scale_length * 1000.0)  # Blender-eenheden per mm (1 in de mm-scene van helm.py)
stukken = sorted((o for o in s.objects if o.get("sj_stuk")), key=lambda o: o["sj_stuk"])
assert stukken, "geen stukken in dit .blend: eerst helm.py"
if not s.split_joints.uit_elkaar:
    s.split_joints.uit_elkaar = True  # Exploded view van de add-on zelf
for o in s.objects:
    o.hide_render = True
bpy.context.view_layer.update()

# ---- materiaal: kleur per stuk van de add-on, glad behalve het snijvlak
for o in stukken:
    kleur = tuple(o.color[:3]) + (1.0,)
    o.data.materials.clear()
    o.data.materials.append(plastic(f"helm {o['sj_stuk']:02d}", kleur))
    for p in o.data.polygons:
        p.use_smooth = True
    if hasattr(o.data, "set_sharp_from_angle"):
        o.data.set_sharp_from_angle(angle=math.radians(35))
    o.hide_render = False

# ---- pennen in de gaten (één per paar: het gat met teken +1, het stuk onder of voor het vlak)
gm = goud()
pen_l = float(s.split_joints.pen_lengte_mm)
pennen = []
for o in stukken:
    for g in json.loads(o.get("sj_gaten", "[]")):
        if g.get("teken") != 1:
            continue
        r = g["pen_d"] / 2.0
        bpy.ops.mesh.primitive_cylinder_add(vertices=40, radius=r * k, depth=pen_l * k)
        pen = bpy.context.active_object
        pen.name = f"pen {o['sj_stuk']}-{g.get('buur')}"
        bv = pen.modifiers.new("afschuin", "BEVEL")
        bv.width, bv.segments = min(0.4, r * 0.3) * k, 2
        pen.data.materials.append(gm)
        for p in pen.data.polygons:
            p.use_smooth = abs(p.normal.z) < 0.99
        as_ = g["as"]
        draai = {0: Matrix.Rotation(math.pi / 2, 4, "Y"), 1: Matrix.Rotation(math.pi / 2, 4, "X"),
                 2: Matrix.Identity(4)}[as_]
        pen.matrix_world = o.matrix_world @ Matrix.Translation(Vector(g["p"]) * k) @ draai
        pen["helm_pen"] = 1
        pen["helm_naaf"] = 1 if g.get("naaf") else 0
        pennen.append((pen, o, g))
log("stukken", len(stukken), "pennen in beeld", len(pennen), "waarvan in blokjes", sum(1 for p in pennen if p[2].get("naaf")))
bpy.context.view_layer.update()

# ---- studio: vloer met gebogen achterwand, zachte lampen (zoals ontwerp/cuts-lite-eerste/bron/render.py)
pts = []
for o in stukken:
    pts += [o.matrix_world @ v.co for j, v in enumerate(o.data.vertices) if j % 20 == 0]
lo = Vector([min(p[i] for p in pts) for i in range(3)])
hi = Vector([max(p[i] for p in pts) for i in range(3)])
mid = (lo + hi) / 2
h = hi.z - lo.z
rr, diep, hoog, breed = 1.4 * h, 6 * h, 8 * h, 30 * h
prof = [(-diep + diep * i / 10, 0.0) for i in range(11)]
for i in range(1, 17):
    t = math.pi / 2 * i / 16
    prof.append((rr * math.sin(t), rr * (1 - math.cos(t))))
prof += [(rr, rr + (hoog - rr) * i / 6) for i in range(1, 7)]
verts, faces = [], []
for x in (-breed / 2, breed / 2):
    for (y, z) in prof:
        verts.append((mid.x + x, mid.y + y + 0.9 * h, lo.z - 0.5 * k + z))
kp = len(prof)
for i in range(kp - 1):
    faces.append((i, i + 1, kp + i + 1, kp + i))
me = bpy.data.meshes.new("wand")
me.from_pydata(verts, [], faces)
for p in me.polygons:
    p.use_smooth = True
wand = bpy.data.objects.new("wand", me)
s.collection.objects.link(wand)
sub = wand.modifiers.new("glad", "SUBSURF")
sub.levels = sub.render_levels = 2
wand.data.materials.append(plastic("wand", srgb("2A1B36"), rough=0.9, coat=0.0))
s.world = s.world or bpy.data.worlds.new("w")
s.world.use_nodes = True
bg = next((nd for nd in s.world.node_tree.nodes if nd.type == "BACKGROUND"), None)
if bg:
    bg.inputs[0].default_value = srgb("1D1426")
    bg.inputs[1].default_value = 0.08


def lamp(naam, plek, maat, kracht, kleur, doel, soort="AREA"):
    ld = bpy.data.lights.new(naam, soort)
    if soort == "AREA":
        ld.shape, ld.size = "DISK", maat
    else:
        ld.shadow_soft_size = maat
    ld.energy = kracht
    ld.color = srgb(kleur)[:3]
    ob = bpy.data.objects.new(naam, ld)
    s.collection.objects.link(ob)
    ob.location = Vector(plek)
    ob.rotation_euler = (doel - ob.location).to_track_quat("-Z", "Y").to_euler()
    return ob


kk = (h / 436.0) ** 2 * float(os.environ.get("HELM_LICHT", "1.0"))
doel = mid
lamp("sleutel", mid + Vector((0.8 * h, -2.2 * h, 1.6 * h)), 1.4 * h, 9.0e6 * kk, "FFF0DC", doel)
lamp("vul", mid + Vector((-2.0 * h, -1.8 * h, 0.8 * h)), 1.8 * h, 3.0e6 * kk, "C9BDFF", doel)
lamp("rand", mid + Vector((-1.2 * h, 1.3 * h, 1.6 * h)), 0.8 * h, 6.0e6 * kk, "FFD25C", doel)
lamp("rand2", mid + Vector((1.6 * h, 1.1 * h, 1.2 * h)), 0.8 * h, 5.0e6 * kk, "A58CFF", doel)

cd = bpy.data.cameras.new("cam")
cd.clip_start, cd.clip_end = 1.0 * k, 1e6
cam = bpy.data.objects.new("cam", cd)
s.collection.objects.link(cam)
s.camera = cam
s.render.resolution_x, s.render.resolution_y, s.render.resolution_percentage = BX, BY, SCHAAL
s.render.image_settings.file_format = "PNG"
s.view_settings.view_transform = "AgX"
try:
    s.view_settings.look = "AgX - Punchy"
except Exception:  # noqa: BLE001
    pass


def cycles():
    s.render.engine = "CYCLES"
    s.cycles.samples = SAMPLES
    s.cycles.use_denoising = True
    s.cycles.max_bounces = 6
    s.cycles.device = "CPU"
    if os.environ.get("HELM_GPU", "1") == "1":
        try:
            pr = bpy.context.preferences.addons["cycles"].preferences
            for soort in ("OPTIX", "CUDA", "HIP", "ONEAPI", "METAL"):
                try:
                    pr.compute_device_type = soort
                except TypeError:
                    continue
                pr.get_devices()
                gpus = [d for d in pr.devices if d.type != "CPU"]
                if gpus:
                    for d in pr.devices:
                        d.use = d.type != "CPU"
                    s.cycles.device = "GPU"
                    log("Cycles op", soort, [d.name for d in gpus])
                    break
        except Exception as e:  # noqa: BLE001
            log("geen GPU:", e)


def eevee():
    for naam in ("BLENDER_EEVEE_NEXT", "BLENDER_EEVEE"):
        try:
            s.render.engine = naam
            break
        except TypeError:
            continue
    try:
        s.eevee.taa_render_samples = 32
    except Exception:  # noqa: BLE001
        pass


def kader(richting, lens=55):
    cd.lens = lens
    cd.shift_x = cd.shift_y = 0.0
    afst = (hi - lo).length * 2.0
    x0 = x1 = y0 = y1 = 0.0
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
    return afst, [x0, x1, y0, y1]


def render(pad):
    s.render.filepath = pad
    bpy.ops.render.render(write_still=True)
    ok = os.path.exists(pad) and os.path.getsize(pad) > 10000
    log("BEELD OK" if ok else "BEELD FOUT", pad)
    return ok


meta = {"stukken": len(stukken), "pennen_in_beeld": len(pennen),
        "pennen_in_blokjes_in_beeld": sum(1 for p in pennen if p[2].get("naaf")), "pen_lengte_mm": pen_l}

# ---- (a) exploded view schuin van voren
afst, vak = kader(RICHTING)
meta["vak_a"] = vak
cam_a = (cam.location.copy(), cam.rotation_euler.copy(), cd.lens, cd.shift_x, cd.shift_y)
if ALLEEN in ("", "a"):
    cycles()
    render(os.path.join(UIT, "a_exploded.png"))

# ---- (b) close-up van een blokje met pen, van binnen
keus = [(pen, o, g) for pen, o, g in pennen if g.get("naaf")]
if keus and ALLEEN in ("", "b"):
    # het blokje het dichtst bij de camera van beeld a: dat ligt meestal aan de voorkant, goed belicht
    pen, ob, g = min(keus, key=lambda x: (x[0].matrix_world.translation - cam_a[0]).length)
    buur = next((o for o in stukken if o["sj_stuk"] == g.get("buur")), None)
    for o in s.objects:
        if o.type == "MESH" and o is not wand:
            o.hide_render = o not in (ob, pen, buur)
    n = Vector((0.0, 0.0, 0.0))
    n[g["as"]] = 1.0
    n = (ob.matrix_world.to_3x3() @ n).normalized()
    p = ob.matrix_world @ (Vector(g["p"]) * k)
    # het midden van de helm in mesh-coordinaten (de stukken liggen in hun mesh nog op de plek van de snede),
    # verschoven met dit stuk mee: daar is "binnen"
    mz = [v.co.z for o in stukken for j, v in enumerate(o.data.vertices) if j % 50 == 0]
    midden = ob.matrix_world @ Vector((0.0, 0.0, (min(mz) + max(mz)) * 0.45))
    naar_binnen = midden - p
    naar_binnen -= n * naar_binnen.dot(n)
    if naar_binnen.length < 1e-6:
        naar_binnen = Vector((0.0, 0.0, -1.0))
    naar_binnen.normalize()
    r_naaf = (g.get("naaf") or [6.0])[0]
    afst_b = float(os.environ.get("HELM_CLOSE_AFST", str(max(55.0, r_naaf * 12.0))))
    richting_b = (n * 1.0 + naar_binnen * 0.85 + Vector((0, 0, -0.2))).normalized()
    cd.lens, cd.shift_x, cd.shift_y = 50, 0.0, 0.0
    cam.location = p + richting_b * afst_b * k
    cam.rotation_euler = (p - cam.location).to_track_quat("-Z", "Y").to_euler()
    hulp = lamp("close", cam.location + Vector((0, 0, 20 * k)), 25 * k, float(os.environ.get("HELM_CLOSE_LICHT", "2.0e4")) * (k ** 2), "FFF0DC", p, soort="POINT")
    meta["closeup"] = {"stuk": ob["sj_stuk"], "buur": g.get("buur"), "as": g["as"], "pen_d": g["pen_d"],
                       "naaf": g.get("naaf"), "afstand_mm": afst_b}
    cycles()
    render(os.path.join(UIT, "b_closeup.png"))
    bpy.data.objects.remove(hulp)
    for o in s.objects:
        if o.type == "MESH":
            o.hide_render = not (o.get("sj_stuk") or o.get("helm_pen") or o is wand)
elif not keus:
    log("LET OP: geen pen in een blokje, dus geen close-up")

# ---- draai: 24 beelden rond de exploded helm, zelfde hoogte en afstand als beeld a
if ALLEEN in ("", "draai") and FRAMES > 0:
    map_ = os.path.join(UIT, "draai")
    os.makedirs(map_, exist_ok=True)
    cam.location, cam.rotation_euler, cd.lens, cd.shift_x, cd.shift_y = cam_a[0], cam_a[1], cam_a[2], 0.0, 0.0
    rel = cam_a[0] - mid
    hor, z = math.hypot(rel.x, rel.y), rel.z
    hoek0 = math.atan2(rel.y, rel.x)
    if DRAAI_ENGINE == "CYCLES":
        cycles()
        s.cycles.samples = min(SAMPLES, 24)
    else:
        eevee()
    s.render.resolution_percentage = DRAAI_SCHAAL
    graden = float(os.environ.get("HELM_DRAAI_GRADEN", "360"))
    for i in range(FRAMES):
        a = hoek0 + math.radians(graden) * i / FRAMES
        cam.location = mid + Vector((hor * math.cos(a), hor * math.sin(a), z))
        cam.rotation_euler = (mid - cam.location).to_track_quat("-Z", "Y").to_euler()
        render(os.path.join(map_, f"draai_{i + 1:04d}.png"))
    meta["draai"] = {"frames": FRAMES, "engine": s.render.engine, "graden": graden}

with open(os.path.join(UIT, "render.json"), "w", encoding="utf-8") as f:
    json.dump(meta, f, indent=1)
log("RENDER KLAAR", UIT)
