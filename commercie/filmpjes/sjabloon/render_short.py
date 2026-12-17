"""Shorts-sjabloon Click Joints Pro (17 dec 2026): één vaste studio en vaste camera voor elk figuur.
blender -b --factory-startup --python render_short.py -- <stlmap> <beeldmap> <tijden.json> [proef]
stlmap: de delen zoals Pro ze exporteert (STL in mm). tijden.json: {"hook": [a,b], "stap": [a,b], "los": [a,b], "eind": [a,b]}.
Studio: de werkplaats van Codex (werkbank, snijmat, draaischijf, planken met filament), pastelkleur per deel.
Camera: altijd het hele figuur in beeld (kader op de uit-elkaar-stand), nooit een close-up; het figuur draait op een
draaischijf en staat nooit stil. Beeldvlakken: boven 0-420 px tekst, figuur 430-1540 px, onder 1560-1800 px ondertitel.
Tijdlijn: hook = delen schieten in elkaar terwijl de schijf draait; stap = Pro zet de gewrichten (witte knoppen op
de echte plekken waar twee delen elkaar raken); los = de delen schuiven uit elkaar langs hun gewricht; eind = uit
elkaar, de schijf draait door."""
import bpy, math, os, sys, json
from mathutils import Matrix, Vector, kdtree

a = sys.argv[sys.argv.index("--") + 1:]
STL, UIT, TIJD = a[0], a[1], json.load(open(a[2]))
PROEF = len(a) > 3 and a[3] == "proef"
FPS = 30
T_END = TIJD["eind"][1]
os.makedirs(UIT, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
INFO = {}


def log(t):
    print(f"[short] {t}", flush=True)


def ease(x):
    x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)


def srgb(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(((x + 0.055) / 1.055) ** 2.4 if x > 0.04045 else x / 12.92 for x in c) + (1.0,)


def mat(naam, kleur, rough=0.55, emit=0.0):
    m = bpy.data.materials.new(naam); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = kleur
    b.inputs["Roughness"].default_value = rough
    if emit:
        b.inputs["Emission Color"].default_value = kleur
        b.inputs["Emission Strength"].default_value = emit
    m.diffuse_color = kleur
    return m


# ---------- delen ----------
KLEUR = [("upper_arm", "E96C9A"), ("forearm", "7FC97F"), ("thigh", "F2C94C"), ("shin", "5AA9E6"), ("hand", "7FC97F"),
         ("foot", "5AA9E6"), ("head", "F28C3A"), ("torso", "8E6CD8"), ("body", "8E6CD8")]
KLEUR = list(json.loads(os.environ.get("KLEUREN", "{}")).items()) + KLEUR  # eigen kleuren per figuur (figuur.json)
METAAL = float(os.environ.get("METAAL", "0"))
P = {}
for f in sorted(os.listdir(STL)):
    if f.lower().endswith(".stl"):
        bpy.ops.wm.stl_import(filepath=os.path.join(STL, f), global_scale=0.001)
        o = bpy.context.selected_objects[0]
        o.name = f[:-4]
        k = next((h for s, h in KLEUR if s in f.lower()), "E85D5D")
        o.data.materials.append(mat(o.name, srgb(k), 0.38 if METAAL else 0.55))
        o.active_material.node_tree.nodes["Principled BSDF"].inputs["Metallic"].default_value = METAAL
        bpy.ops.object.select_all(action="DESELECT"); o.select_set(True); bpy.context.view_layer.objects.active = o
        try:
            bpy.ops.object.shade_smooth_by_angle(angle=math.radians(35))
        except Exception as e:  # noqa: BLE001
            log(f"glad {e}")
        P[o.name] = o
bpy.context.view_layer.update()


def bbox(obs):
    lo = Vector((1e9,) * 3); hi = Vector((-1e9,) * 3)
    for o in obs:
        for c in o.bound_box:
            w = o.matrix_world @ Vector(c)
            lo = Vector(map(min, lo, w)); hi = Vector(map(max, hi, w))
    return lo, hi


LO, HI = bbox(P.values())
H = HI.z - LO.z
INFO.update(delen=len(P), hoogte_mm=round(H * 1000, 1), breed_mm=round((HI.x - LO.x) * 1000, 1))
log(f"{len(P)} delen, hoog {H * 1000:.1f} mm")
# figuur op de sokkel: voeten op z=SOK, midden op de as
S = H / 0.21  # schaal van de werkplaats
SOK = 0.0006 * S
mid = Vector(((LO.x + HI.x) / 2, (LO.y + HI.y) / 2, LO.z))
for o in P.values():
    o.matrix_world = Matrix.Translation(Vector((0, 0, SOK)) - mid) @ o.matrix_world
bpy.context.view_layer.update()

# ---------- gewrichten: waar twee delen elkaar raken (Pro laat 0,2 mm speling) ----------
PUNT = {}
for n, o in P.items():
    vs = [o.matrix_world @ v.co for v in o.data.vertices]
    stap = max(1, len(vs) // 40000)
    vs = vs[::stap]
    kd = kdtree.KDTree(len(vs))
    for i, v in enumerate(vs):
        kd.insert(v, i)
    kd.balance()
    PUNT[n] = (vs, kd)
GR = 0.0015
BUREN = {}
for n in P:
    for m in P:
        if n >= m:
            continue
        vs, _ = PUNT[n]; _, kd = PUNT[m]
        raak = [v for v in vs if kd.find(v)[2] < GR]
        if len(raak) >= 8:
            c = sum(raak, Vector()) / len(raak)
            BUREN[(n, m)] = c
log(f"gewrichten {[(k, tuple(round(x * 1000) for x in v)) for k, v in BUREN.items()]}")
INFO["gewrichten"] = len(BUREN)
vol = {n: (lambda l, h: (h - l).x * (h - l).y * (h - l).z)(*bbox([o])) for n, o in P.items()}
ROOT = max(vol, key=vol.get)
OUDER, JPUNT, rij = {ROOT: None}, {}, [ROOT]
while rij:
    n = rij.pop(0)
    for (x, y), c in BUREN.items():
        for p_, k_ in ((x, y), (y, x)):
            if p_ == n and k_ not in OUDER:
                OUDER[k_] = n; JPUNT[k_] = c; rij.append(k_)
for n in P:
    OUDER.setdefault(n, ROOT)
MID = {n: (lambda l, h: (l + h) / 2)(*bbox([o])) for n, o in P.items()}
E = 0.10 * H
RICHT = {}
for n in P:
    if OUDER[n] is None:
        RICHT[n] = Vector()
        continue
    j = JPUNT.get(n, MID[OUDER[n]])
    d = MID[n] - j
    r_ = d.normalized() * E if d.length > 1e-6 else Vector((0, 0, E))
    RICHT[n] = Vector((r_.x * 0.7, r_.y * 0.7, r_.z * 1.5))


def offset(n):
    v = Vector()
    while n is not None and OUDER[n] is not None:
        v += RICHT[n]; n = OUDER[n]
    return v


OFF = {n: offset(n) for n in P}
M0 = {n: o.matrix_world.copy() for n, o in P.items()}

# ---------- studio ----------
ELO, EHI = bbox(P.values())
for n, o in P.items():
    o.matrix_world = Matrix.Translation(OFF[n] * 1.18) @ M0[n]
bpy.context.view_layer.update()
ELO2, EHI2 = bbox(P.values())
for n, o in P.items():
    o.matrix_world = M0[n]
HOEK = [math.radians(a_) for a_ in range(0, 360, 5)]  # de schijf draait rond
HOEKEN = []
for n, o in P.items():
    for c in o.bound_box:
        HOEKEN.append(Matrix.Translation(OFF[n] * 1.18) @ M0[n] @ Vector(c))
RX = max(abs(v.x * math.cos(h) - v.y * math.sin(h)) for v in HOEKEN for h in HOEK)
RXY = max(max(abs(ELO2.x), abs(EHI2.x), abs(ELO2.y), abs(EHI2.y)), 0.2 * H)
LIFT = max(0.0, SOK - ELO2.z)  # uit elkaar: het hele figuur omhoog, zodat geen deel in de schijf zakt
ZLO, ZHI = 0.0, max(EHI2.z + LIFT, EHI.z)
INFO["uit_hoog_mm"] = round((ZHI - ZLO) * 1000, 1)

# Werkplaats van Codex (organisatie/codex/winkelbeelden/animatiestudio/studio.py, besluit hoofdchat 17 dec):
# eiken werkbank, groene snijmat met raster, draaischijf (navy, mint rand), donkere wand met planken en filamentrollen.
# Daar gemaakt voor figuren van 0,21 m; hier geschaald met S zodat elk figuur even groot op de schijf staat.
def mat_h(h, metal=0., em=0.):
    m = mat(h, srgb(h), 0.48, em)
    m.node_tree.nodes["Principled BSDF"].inputs["Metallic"].default_value = metal
    return m


def finish(o, m, r):
    o.data.materials.append(m)
    if r:
        mod = o.modifiers.new("Corner", "BEVEL"); mod.width = r * S; mod.segments = 3
    return o


def box(x, y, z, l, w, h, m, r=0):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(x * S, y * S, z * S)); o = bpy.context.object
    o.dimensions = (l * S, w * S, h * S)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    return finish(o, m, r)


def disk(x, y, z, r, h, m, b=.001):
    bpy.ops.mesh.primitive_cylinder_add(vertices=128, radius=r * S, depth=h * S, location=(x * S, y * S, z * S))
    bpy.ops.object.shade_smooth()
    return finish(bpy.context.object, m, b)


navy = mat_h("111924"); coal = mat_h("222c3a", .4); edge = mat_h("354253", .5); strip = mat_h("ffbb73", em=4)
mint = mat_h("49edcf", em=1.6); oak = mat_h("77402b"); green = mat_h("134240"); lines = mat_h("46706a")
box(0, 0, -.038, 2.4, 1.4, .034, oak, .004)
box(0, -.02, -.020, .484, .39, .002, green, .001)
for i in range(-12, 13):
    w_ = .00052 if i % 5 == 0 else .00022
    box(.019 * i, -.02, -.01897, w_, .369, .00004, lines)
    if abs(i) < 10:
        box(0, .019 * i - .02, -.01896, .458, w_, .00004, lines)
for z, r, h, m in [(-.015, .119, .007, navy), (-.0108, .118, .0017, mint), (-.005, .12, .01, coal), (.0002, .112, .0004, edge)]:
    disk(0, 0, z, r, h, m, min(.001, h / 4))
box(0, .44, .5, 2.4, .03, 1.4, navy)
for x in [-.297, -.091, .091, .297]:
    box(x, .372, .25, .014, .14, .63, coal, .002)
for z in [.015, .158, .31, .464]:
    box(0, .355, z, .75, .154, .014, coal, .003); box(0, .276, z, .75, .006, .008, oak, .001)
    box(0, .308, z - .008, .75, .005, .002, strip)
for x, z, colors in [(-.19, .022, ["d67a49", "d7b25e", "548084"]), (.185, .022, ["4c777e", "ac7952", "ddae68"]),
                     (-.19, .317, ["bf834c", "509493"]), (.19, .317, ["b0856c", "7098a0"]),
                     (-.19, .17, ["7098a0", "d7b25e"]), (.19, .17, ["d67a49"])]:
    for i, h in enumerate(colors):
        zz = z + .017 + i * .034; disk(x, .36, zz, .057, .028, mat_h(h))
        for dd in [-.015, .015]:
            disk(x, .36, zz + dd, .065, .003, navy)


def licht(loc, t, s_, p, c):
    l_ = bpy.data.lights.new("Softbox", "AREA"); l_.size = s_ * S; l_.energy = p * S * S * LICHT; l_.color = c
    o = bpy.data.objects.new("Light", l_); sc.collection.objects.link(o); o.location = Vector(loc) * S
    o.rotation_euler = (Vector(t) * S - o.location).to_track_quat("-Z", "Y").to_euler()


LICHT = float(os.environ.get("LICHT", "1.0"))
licht((-.38, -.4, .51), (0, 0, .1), .43, 10, (1, .82, .63))
licht((.4, -.14, .36), (0, 0, .17), .35, 6, (.57, .82, 1))
licht((0, -.6, .2), (0, 0, .1), .5, 3, (1, 1, 1))
for z in [.14, .29, .45]:
    licht((0, .24, z), (0, .39, z - .08), .39, 1.9, (1, .66, .37))
w = bpy.data.worlds.new("w"); sc.world = w; w.color = (.06, .08, .105)

KNOP = []
mk = mat("knop", srgb("7DFFE6"), 0.3, 3.0)
for k, c in sorted(JPUNT.items(), key=lambda kv: -kv[1].z):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=12, radius=0.04 * H, location=c)
    s_ = bpy.context.active_object; s_.data.materials.append(mk); bpy.ops.object.shade_smooth()
    KNOP.append((s_, s_.matrix_world.copy()))

# camera: kader op de uit-elkaar-stand, iets van boven, figuurmidden net onder het midden van het beeld
bpy.ops.object.camera_add()
cam = bpy.context.active_object; sc.camera = cam
cam.data.lens = 70; cam.data.sensor_fit = "VERTICAL"; cam.data.sensor_height = 36
vfov = 2 * math.atan(18 / 70); hfov = 2 * math.atan(18 * 9 / 16 / 70)
hh = ZHI - ZLO
d = max(hh / 0.62 / (2 * math.tan(vfov / 2)), 2 * RX / 0.94 / (2 * math.tan(hfov / 2))) + 0.3 * RXY
EL = math.radians(9)
DOEL = Vector((0, 0, ZLO + hh / 2))
cam.location = DOEL + Vector((0, -d * math.cos(EL), d * math.sin(EL)))
cam.rotation_euler = (DOEL - cam.location).to_track_quat("-Z", "Y").to_euler()
cam.data.shift_y = 0.035
cam.data.clip_start = 0.01 * H; cam.data.clip_end = 200 * H
INFO["camera_afstand_mm"] = round(d * 1000)

sc.render.engine = "BLENDER_EEVEE_NEXT" if "BLENDER_EEVEE_NEXT" in [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties["engine"].enum_items] else "BLENDER_EEVEE"
sc.eevee.taa_render_samples = 24
try:
    sc.eevee.use_shadows = True
except Exception:  # noqa: BLE001
    pass
sc.render.resolution_x, sc.render.resolution_y = 1080, 1920
sc.render.fps = FPS
sc.view_settings.view_transform = "AgX"
sc.view_settings.look = "AgX - Medium High Contrast"
sc.render.image_settings.file_format = "PNG"


# ---------- tijdlijn ----------
def uit3(x):
    x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3  # snel weg, zacht afremmen (tempo van Codex en Cleave)


def draai(t):
    # zwaai in de hook bovenop een vaste draai van 12 graden per seconde: nooit stil
    return math.radians(-75 + 12.0 * t + 35 * uit3(t / 1.2))


def uitstand(t):
    h0, h1 = TIJD["hook"]
    s0, s1 = TIJD["stap"]
    l0, l1 = TIJD["los"]
    if t < s0:
        return uit3((t - 0.08) / 0.57)  # beeld 1: heel figuur; open binnen 0,65 s
    if t < l0:
        return 1 - ease((t - s0) / 0.45)  # terug in elkaar voor de stap van Pro
    e0 = TIJD["eind"][0]
    return uit3((t - l0) / 0.6) + 0.18 * ease((t - e0) / 2.5)  # in het eind nog iets verder open


def grijs(t):
    return t < 2 / FPS  # beeld 1 en 2 grijs, dan kleur (zoals Cleave)


def knop(t, i):
    s0, s1 = TIJD["stap"]
    l0, l1 = TIJD["los"]
    ti = s0 + 0.5 + i * min(0.22, (s1 - s0 - 1.0) / max(1, len(KNOP)))
    if t < ti:
        return 0.0
    if t < ti + 0.25:
        return 1.5 * ease((t - ti) / 0.25)
    if t < l0:
        return 1.5 - 0.5 * ease((t - ti - 0.25) / 0.2)
    return max(0.0, 1.0 - (t - l0) / 0.35)


def zet(f):
    t = (f - 1) / FPS
    R = Matrix.Rotation(draai(t), 4, "Z")
    u = uitstand(t)
    for n, o in P.items():
        o.matrix_world = R @ Matrix.Translation(OFF[n] * u + Vector((0, 0, LIFT * u / 1.18))) @ M0[n]
        b_ = o.active_material.node_tree.nodes["Principled BSDF"].inputs["Base Color"]
        b_.default_value = (0.55, 0.55, 0.57, 1) if grijs(t) else KLEUR0[n]
    for i, (s_, m0) in enumerate(KNOP):
        k = knop(t, i)
        s_.hide_render = k <= 0.01
        loc = m0.to_translation()
        s_.matrix_world = R @ Matrix.Translation(loc + Vector((0, 0, LIFT * u / 1.18))) @ Matrix.Scale(max(k, 0.001), 4)


KLEUR0 = {n: tuple(o.active_material.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value) for n, o in P.items()}
N = int(round(T_END * FPS))
sc.frame_start, sc.frame_end = 1, N
INFO["beelden"] = N
json.dump(INFO, open(os.path.join(UIT, "info.json"), "w"), indent=1)
lijst = [1, 3, 20, int(TIJD["stap"][1] * FPS) - 5, N] if PROEF else range(1, N + 1)
for f in lijst:
    sc.frame_set(f)
    zet(f)
    sc.render.filepath = os.path.join(UIT, f"b{f:04d}.png")
    bpy.ops.render.render(write_still=True)
    if f % 60 == 0:
        log(f"beeld {f}/{N}")
log("KLAAR")
