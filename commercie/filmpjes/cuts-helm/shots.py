"""3D-shots voor de helmfilm van Click Cuts. Gebruik: python3 shots.py <shot> <werkmap> <uitmap> [begin eind stap] [breedte]
Werkmap: split_A1MINI.blend en split_A1.blend uit splits.py (echte Split to fit). Shots: haak, bed, blokje, buiten, vier, eind."""
import bpy, json, math, os, shutil, sys
from mathutils import Vector
SHOT, W, UIT = sys.argv[1:4]
B, E, ST = (int(v) for v in (sys.argv[4:7] if len(sys.argv) > 6 else (0, 0, 1)))
BR = int(sys.argv[7]) if len(sys.argv) > 7 else (1920 if SHOT in ("haak", "bed", "buiten") else 1600)
FPS = 24
DUUR = {"haak": 6.5, "bed": 0.05, "blokje": 12.0, "buiten": 0.05, "vier": 4.0, "eind": 4.5}[SHOT]
N = round(DUUR * FPS)
bpy.ops.wm.open_mainfile(filepath=f"{W}/split_{'A1' if SHOT == 'vier' else 'A1MINI'}.blend")
s = bpy.context.scene
stuk = {o["sj_stuk"]: o for o in s.objects if o.get("sj_stuk")}
helm = s.objects["Helmet"]
for o in list(s.objects):
    if o not in stuk.values() and o is not helm:
        bpy.data.objects.remove(o)
KLEUR = ["E4572E", "2E86AB", "F3A712", "2A9D8F", "C8553D", "7FB069", "8E6BBF", "4EA8DE", "F28482", "E9C46A", "5E8C61", "B56576"]
def lin(h):
    return [((int(h[i:i+2], 16) / 255 + .055) / 1.055) ** 2.4 for i in (0, 2, 4)] + [1]
def mat(naam, kl, metaal=0., ruw=.45, meng=False):
    m = bpy.data.materials.new(naam); m.use_nodes = True; n = m.node_tree.nodes; b = n["Principled BSDF"]
    b.inputs["Base Color"].default_value = kl; b.inputs["Metallic"].default_value = metaal; b.inputs["Roughness"].default_value = ruw
    return m, b
BRONS = lin("C98B45")
mbrons = mat("brons", BRONS, 1., .3)[0]
helm.data.materials.clear(); helm.data.materials.append(mbrons); helm.hide_set(False); helm.hide_render = False
bs = {}
for k, o in stuk.items():
    m, b = mat(f"stuk{k}", lin(KLEUR[k - 1]), 0., .42); bs[k] = b
    o.data.materials.clear(); o.data.materials.append(m)
    o.delta_location = o.location = (0, 0, 0); o.hide_set(False); o.hide_render = False
def ease(t):
    t = max(0., min(1., t)); return t * t * t * (t * (6 * t - 15) + 10)
C = Vector((0, 17, 183))
mid = {}
for k, o in stuk.items():
    c = [v.co for v in o.data.vertices]; mid[k] = Vector([(max(p[i] for p in c) + min(p[i] for p in c)) / 2 for i in range(3)])
# licht, vloer, camera
s.world = bpy.data.worlds.new("w"); s.world.use_nodes = True
s.world.node_tree.nodes["Background"].inputs[0].default_value = lin("22304A"); s.world.node_tree.nodes["Background"].inputs[1].default_value = .55
_n, _l = s.world.node_tree.nodes, s.world.node_tree.links   # camera ziet bijna zwart: geen horizonlijn
_d = _n.new("ShaderNodeBackground"); _d.inputs[0].default_value = lin("080D18"); _d.inputs[1].default_value = .35
_m, _p = _n.new("ShaderNodeMixShader"), _n.new("ShaderNodeLightPath")
_l.new(_p.outputs["Is Camera Ray"], _m.inputs[0]); _l.new(_n["Background"].outputs[0], _m.inputs[1]); _l.new(_d.outputs[0], _m.inputs[2])
_l.new(_m.outputs[0], _n["World Output"].inputs[0])
def lamp(p, kr, gr, kl="FFFFFF"):
    l = bpy.data.lights.new("l", "AREA"); l.energy = kr; l.size = gr; l.color = lin(kl)[:3]
    o = bpy.data.objects.new("l", l); s.collection.objects.link(o); o.location = p; o.rotation_euler = (C - Vector(p)).to_track_quat("-Z", "Y").to_euler()
lamp((-700, -900, 900), 2.6e7, 500, "FFF1DD"); lamp((900, -500, 500), 1.1e7, 700, "BFD7FF"); lamp((300, 900, 800), 2.2e7, 400, "FFD9A8")
bpy.ops.mesh.primitive_plane_add(size=20000, location=(0, 0, -.5)); vloer = bpy.context.object
vm, vb = mat("vloer", lin("18233A"), 0., .5); vloer.data.materials.append(vm)
cam = bpy.data.objects.new("c", bpy.data.cameras.new("c")); s.collection.objects.link(cam); s.camera = cam
cam.data.lens = 60; cam.data.clip_end = 1e5
def kijk(doel, hoek, hoogte, afst):
    q = Vector((math.sin(hoek) * math.cos(hoogte), -math.cos(hoek) * math.cos(hoogte), math.sin(hoogte)))
    cam.location = doel + q * afst; cam.rotation_euler = (-q).to_track_quat("-Z", "Y").to_euler()
def toon(heel):
    helm.hide_render = not heel
    for o in stuk.values(): o.hide_render = heel
def uit(f, zet=lambda k: 1.):
    laag = min((mid[k].z - C.z) for k in stuk)
    for k, o in stuk.items():
        d = (mid[k] - C) * f * zet(k); d.z += -laag * f * .9 + 0; o.location = d
def kleur(a):
    for k, b in bs.items():
        kl = lin(KLEUR[k - 1]); b.inputs["Base Color"].default_value = [BRONS[i] * (1 - a) + kl[i] * a for i in range(4)]
        b.inputs["Metallic"].default_value = 1 - a; b.inputs["Roughness"].default_value = .3 + .12 * a
if SHOT == "blokje":
    gat = [g for g in json.loads(stuk[1]["sj_gaten"]) if g["buur"] == 3]
    mp, _ = mat("pen", lin("1F5BFF"), 0., .35); pen = []
    for g in gat:
        bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=1.5, depth=12, rotation=(math.pi / 2, 0, 0)); o = bpy.context.object
        bpy.ops.object.shade_smooth_by_angle(); o.data.materials.append(mp); pen.append((o, Vector(g["p"])))
    for k, o in stuk.items(): o.hide_render = k not in (1, 3)
    vloer.hide_render = True
    lamp((250, -60, 330), 1.1e6, 200); lamp((120, 200, 60), 5e5, 150)
    kleur(1); helm.hide_render = True
def stel(f):
    t = f / FPS
    if SHOT == "buiten":   # dezelfde naad 1-3 van buiten: alle delen dicht
        toon(False); kleur(1); uit(0); kijk(Vector((-100, 20, 135)), -1.45, .12, 620); return
    if SHOT == "haak":
        a = ease((t - 1.9) / 1.7); toon(a <= 0); kleur(ease((t - 1.9) / .8)); uit(.42 * a)
        kijk(C + Vector((0, 0, 50 * a - 8)), -.75 + .55 * ease((t - 1.5) / 4.6), .16 + .05 * a, 1290 + 560 * a)
    elif SHOT == "bed":
        toon(True); kijk(C + Vector((0, 0, -8)), -.8, .22, 1400)
    elif SHOT == "vier":
        a = ease((t - 1.4) / 1.4); toon(a <= 0); kleur(ease((t - 1.4) / .7)); uit(.34 * a)
        kijk(C + Vector((0, 0, 40 * a - 8)), -.62 + .22 * ease((t - 1) / 2.6), .19, 1400 + 330 * a)
    elif SHOT == "eind":
        a = 1 - ease((t - .3) / 3.0); heel = a <= 0.0005; toon(heel); kleur(1 - ease((t - 2.5) / .8)); uit(.42 * a)
        kijk(C + Vector((0, 0, 50 * a - 8)), -.35 - .4 * ease(t / 4.2), .14 + .05 * a, 1270 + 580 * a)
    else:
        # deel 1 en 3 los langs y; pen schuift in deel 1, daarna sluit het
        p = ease((t - 6.5) / 1.8); d = 1 - ease((t - 9.5) / 2.4)
        op = 34 * d; stuk[1].location = (0, -op / 2, 0); stuk[3].location = (0, op / 2, 0)
        for o, g in pen: o.location = g + Vector((0, -op / 2 + 26 * (1 - p) - 0 * d, 0))
        z = ease((t - .8) / 2.2) - .55 * ease((t - 12) / 2.4)
        m = Vector((-101, 15, 97)); doel = Vector((-60, 15, 40)).lerp(m, z)
        kijk(doel, math.radians(100 - 26 * z - 6 * ease((t - 12) / 2.4)), .3 + .12 * z, 620 - 430 * z)
r = s.render; r.engine = "CYCLES"; r.resolution_x, r.resolution_y = BR, round(BR * 9 / 16); r.resolution_percentage = 100
s.cycles.samples = 8; s.cycles.adaptive_min_samples = 4; s.cycles.denoising_prefilter = "ACCURATE"; s.cycles.denoising_quality = "BALANCED"; s.cycles.use_adaptive_sampling = True; s.cycles.adaptive_threshold = .05; s.cycles.use_denoising = True
s.cycles.max_bounces = 3; r.use_persistent_data = True; s.view_settings.view_transform = "AgX"; s.view_settings.look = "AgX - Medium High Contrast"
r.image_settings.file_format = "JPEG"; r.image_settings.quality = 95
os.makedirs(UIT, exist_ok=True)
if SHOT in ("bed", "vier"):   # bouwvolume van de printer als lijnen over het beeld: hoekpunten per beeld in 0..1
    from bpy_extras.object_utils import world_to_camera_view as wv
    h = 90 if SHOT == "bed" else 128; lijst = []
    for f in range(N):
        stel(f); bpy.context.view_layer.update()
        lijst.append([[round(v, 5) for v in wv(s, cam, Vector((x * h, 17 + y * h, z * 2 * h)))[:2]] for x in (-1, 1) for y in (-1, 1) for z in (0, 1)])
    json.dump(lijst, open(f"{UIT}/{SHOT}_doos.json", "w"))
vorig = None   # staat alles stil, dan hetzelfde beeld kopieren in plaats van opnieuw renderen
for f in range(B, E or N, ST):
    p = f"{UIT}/{SHOT}_{f:04d}.jpg"
    stel(f); bpy.context.view_layer.update()
    staat = [round(v, 3) for o in s.objects for rij in o.matrix_world for v in rij] + [o.hide_render for o in s.objects] \
        + [round(v, 3) for b in bs.values() for v in b.inputs["Base Color"].default_value]
    if vorig and vorig[0] == staat:
        shutil.copy(vorig[1], p)
    elif not os.path.exists(p):
        r.filepath = p; bpy.ops.render.render(write_still=True)
    vorig = (staat, p)
