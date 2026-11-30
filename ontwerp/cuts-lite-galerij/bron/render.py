"""Galerij Click Cuts Lite (Beeldmaker, 30 nov 2026, issue #612), stap 2: de renders.

blender -b <blend uit snij.py> --python render.py -- <modus> <uit.png> <uit.json> [samples] [schaal%]

modus bed:  links het hele paard (280 mm) in een bouwvolume van 256 mm, alles boven 256 mm rood; rechts de 2 delen
            die Lite maakte (snede Z 120) samen op hetzelfde bed, elk rechtop zoals je ze print.
modus pen:  het onderste deel met de 3 pennen half in hun gat, het bovenste deel 60 mm erboven (uit elkaar, alleen
            voor het beeld). Tweede render: een doorsnede door één gat en zijn pen (orthografisch), zodat de speling
            van 0,20 mm per kant en de 0,3 mm lucht onder de pen echt te zien zijn.
modus meer: de 3 delen van 2 snedes (Z 120, dan het bovenste deel op X -35) uit elkaar, met de 5 pennen tussen hun
            gaten.
De plek van elk gat komt uit de add-on (ccl_gaten, per stuk bewaard in lt_gaten). Pennen hebben de vorm van Lite
(vormen.pen_bmesh). Kleuren per deel zijn van ons (Lite kleurt niet).
Model: Horse Statue 01, Poly Haven (https://polyhaven.com/a/horse_statue_01), CC0 (https://polyhaven.com/license).
Geen AI-beeld. Een render, geen foto van een print.
"""
import json
import math
import os
import sys

import bmesh
import bpy
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Matrix, Vector

a = sys.argv[sys.argv.index("--") + 1:]
MODUS, UIT, META = a[0], a[1], a[2]
SAMPLES = int(a[3]) if len(a) > 3 else 48
SCHAAL = int(a[4]) if len(a) > 4 else 100
BX, BY = 1920, 1080
XB = tuple(float(v) for v in os.environ.get("LT_XB", "0.05,0.95").split(","))
YB = tuple(float(v) for v in os.environ.get("LT_YB", "0.10,0.70").split(","))
V = 256.0  # bouwvolume in mm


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
    m.use_nodes = True
    b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    b.inputs["Base Color"].default_value = kleur
    b.inputs["Roughness"].default_value = rough
    zet(b, "Coat Weight", coat)
    zet(b, "Coat Roughness", 0.2)
    zet(b, "Subsurface Weight", 0.05)
    zet(b, "Specular IOR Level", 0.5)
    return m


def gloei(naam, kleur, kracht):
    m = bpy.data.materials.new(naam)
    m.use_nodes = True
    nt = m.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)
    e = nt.nodes.new("ShaderNodeEmission")
    e.inputs[0].default_value = kleur
    e.inputs[1].default_value = kracht
    o = nt.nodes.new("ShaderNodeOutputMaterial")
    nt.links.new(e.outputs[0], o.inputs[0])
    return m


def goud():
    m = bpy.data.materials.new("goud")
    m.use_nodes = True
    b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    b.inputs["Base Color"].default_value = srgb("FFD25C")
    b.inputs["Metallic"].default_value = 0.9
    b.inputs["Roughness"].default_value = 0.25
    return m


def te_hoog(naam, onder, boven, grens):
    """Plastic dat boven z = grens (wereld-mm) rood wordt."""
    m = plastic(naam, onder)
    nt = m.node_tree
    b = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    geo = nt.nodes.new("ShaderNodeNewGeometry")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    cmp_ = nt.nodes.new("ShaderNodeMath")
    cmp_.operation = "GREATER_THAN"
    cmp_.inputs[1].default_value = grens
    mix = nt.nodes.new("ShaderNodeMix")
    mix.data_type = "RGBA"
    mix.inputs["A"].default_value = onder
    mix.inputs["B"].default_value = boven
    nt.links.new(geo.outputs["Position"], sep.inputs[0])
    nt.links.new(sep.outputs["Z"], cmp_.inputs[0])
    nt.links.new(cmp_.outputs[0], mix.inputs["Factor"])
    nt.links.new(mix.outputs["Result"], b.inputs["Base Color"])
    return m


try:
    from bl_ext.user_default.click_cuts_lite import vormen
except Exception:  # noqa: BLE001
    import addon_utils
    addon_utils.enable("bl_ext.user_default.click_cuts_lite")
    from bl_ext.user_default.click_cuts_lite import vormen
GM = goud()


def pen(p, as_, d=5.0, lengte=12.0, m=Matrix.Identity(4), naam="pen"):
    """Een pen van Lite (afgeschuinde uiteinden), midden op p langs wereld-as as_ (0, 1, 2)."""
    bm = bmesh.new()
    vormen.pen_bmesh(bm, (0, 0, -lengte / 2), d, lengte, 1.0)
    me = bpy.data.meshes.new(naam)
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new(naam, me)
    bpy.context.scene.collection.objects.link(ob)
    draai = {2: Matrix.Identity(4), 0: Matrix.Rotation(math.pi / 2, 4, "Y"), 1: Matrix.Rotation(-math.pi / 2, 4, "X")}[as_]
    ob.matrix_world = m @ Matrix.Translation(Vector(p)) @ draai
    me.materials.append(GM)
    for f in me.polygons:
        f.use_smooth = abs(f.normal.z) < 0.99
    return ob


def kader(obs, stap=7):
    pts = []
    for o in obs:
        pts += [o.matrix_world @ v.co for j, v in enumerate(o.data.vertices) if j % stap == 0]
    return pts


def centreer(o):
    """Zet het object met de onderkant van zijn kader op z 0 en het midden op x, y 0 (mesh blijft gelijk)."""
    ps = kader([o], 1)
    lo = Vector([min(p[i] for p in ps) for i in range(3)])
    hi = Vector([max(p[i] for p in ps) for i in range(3)])
    return Vector((-(lo.x + hi.x) / 2, -(lo.y + hi.y) / 2, -lo.z)), lo, hi


s = bpy.context.scene
alle = {o.name: o for o in s.objects}
stukken = sorted((o for o in s.objects if o.get("lt_stuk")), key=lambda o: o["lt_stuk"])
heel = alle.get("Horse_watertight") or alle.get("Horse")
for o in list(s.objects):
    if o not in stukken and not (MODUS == "bed" and o is heel):
        bpy.data.objects.remove(o)
for o in stukken:
    o.hide_set(False)
    o.hide_render = False
gaten = {o.name: json.loads(o["lt_gaten"]) for o in stukken}
KL = [srgb(os.environ.get("LT_K1", "F0735E")), srgb(os.environ.get("LT_K2", "5B7BEA")), srgb(os.environ.get("LT_K3", "37C6A6"))]
for i, o in enumerate(stukken):
    o.data.materials.clear()
    o.data.materials.append(plastic(f"deel{i + 1}", KL[i % 3]))
    for f in o.data.polygons:
        f.use_smooth = max(abs(f.normal.x), abs(f.normal.y), abs(f.normal.z)) < 0.999  # snijvlak plat
meta = {"modus": MODUS}
pennen = []
inzet_doel = None

if MODUS == "bed":
    LX = float(os.environ.get("LT_BOX_X", "175"))
    heel.hide_set(False)
    heel.hide_render = False
    off, lo, hi = centreer(heel)
    heel.matrix_world = Matrix.Translation(Vector((-LX, 0, 0)) + off)
    heel.data.materials.clear()
    heel.data.materials.append(te_hoog("heel", srgb("C9C0D8"), srgb("FF4B4B"), V))
    for f in heel.data.polygons:
        f.use_smooth = True
    meta["heel_mm"] = [round(v, 1) for v in (hi - lo)]
    plek = [Vector((LX + float(os.environ.get("LT_X1", "-35")), -float(os.environ.get("LT_Y1", "55")), 0)),
            Vector((LX + float(os.environ.get("LT_X2", "30")), float(os.environ.get("LT_Y2", "68")), 0))]
    meta["delen_mm"] = []
    for i, o in enumerate(stukken):
        off, lo, hi = centreer(o)
        o.matrix_world = Matrix.Translation(plek[i] + off)
        meta["delen_mm"].append([round(v, 1) for v in (hi - lo)])
        ps = kader([o], 1)
        meta.setdefault("op_bed", []).append([round(min(p[k] for p in ps) - (LX if k == 0 else 0), 1) for k in range(3)] +
                                             [round(max(p[k] for p in ps) - (LX if k == 0 else 0), 1) for k in range(3)])
    # twee bouwvolumes: donker bed en dunne lichtgevende ribben
    for nr, (cx, kleur) in enumerate(((-LX, "F4ECFF"), (LX, "FFD25C"))):
        bpy.ops.mesh.primitive_cube_add(size=1, location=(cx, 0, -1.5))
        bed = bpy.context.active_object
        bed.scale = (V + 8, V + 8, 3)
        bed.data.materials.append(plastic("bed", srgb("1B1424"), rough=0.35, coat=0.6))
        bv = bed.modifiers.new("rand", "BEVEL")
        bv.width, bv.segments = 1.2, 3
        rib = gloei(f"rib{nr}", srgb(kleur), float(os.environ.get("LT_RIB", "3.0")))
        h = V / 2
        hoeken = [(x, y) for x in (-h, h) for y in (-h, h)]
        lijnen = []
        for x, y in hoeken:
            lijnen.append(((x, y, 0), (x, y, V)))
        for z in (0, V):
            lijnen += [((-h, -h, z), (h, -h, z)), ((-h, h, z), (h, h, z)), ((-h, -h, z), (-h, h, z)), ((h, -h, z), (h, h, z))]
        for p0, p1 in lijnen:
            p0, p1 = Vector(p0) + Vector((cx, 0, 0)), Vector(p1) + Vector((cx, 0, 0))
            bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.9, depth=(p1 - p0).length, location=(p0 + p1) / 2)
            c = bpy.context.active_object
            c.rotation_euler = (p1 - p0).to_track_quat("Z", "Y").to_euler()
            c.data.materials.append(rib)
    obs_kader = [heel] + stukken
    extra = [Vector((x, y, z)) for x in (-LX - V / 2, LX + V / 2) for y in (-V / 2, V / 2) for z in (0, V)]
    extra.append(Vector((-LX, 0, meta["heel_mm"][2])))

elif MODUS == "pen":
    OP = float(os.environ.get("LT_OP", "60"))
    onder, boven = stukken[0], stukken[1]
    boven.matrix_world = Matrix.Translation(Vector((0, 0, OP)))
    for g in gaten[onder.name]:
        pennen.append(pen(g["p"], g["as"], g["pen_d"]))
    obs_kader = stukken
    extra = []
    gi = int(os.environ.get("LT_GAT", "0"))
    inzet_doel = gaten[onder.name][gi]

else:  # meer
    K = float(os.environ.get("LT_UITEEN", "0.55"))
    pts = kader(stukken, 3)
    mid = Vector([(min(p[i] for p in pts) + max(p[i] for p in pts)) / 2 for i in range(3)])
    offs = {}
    for o in stukken:
        ps = kader([o], 3)
        c = Vector([(min(p[i] for p in ps) + max(p[i] for p in ps)) / 2 for i in range(3)])
        offs[o.name] = (c - mid) * K
        o.matrix_world = Matrix.Translation(offs[o.name])
    gezien = {}
    for o in stukken:
        for g in gaten[o.name]:
            k = tuple(round(v, 1) for v in g["p"])
            gezien.setdefault(k, [g, []])[1].append(offs[o.name])
    for k, (g, lijst) in gezien.items():
        o_ = sum(lijst, Vector()) / len(lijst)
        pennen.append(pen(g["p"], g["as"], g["pen_d"], m=Matrix.Translation(o_)))
    meta["pennen_in_beeld"] = len(pennen)
    obs_kader = stukken
    extra = []

# studio: vloer met gebogen achterwand in pruim, zachte lampen (zelfde als het eerste beeld)
pts = kader(obs_kader) + extra
if os.environ.get("LT_ZVAK"):
    z0, z1 = (float(v) for v in os.environ["LT_ZVAK"].split(","))
    pts = [q for q in pts if z0 <= q.z <= z1]
lo = Vector([min(p[i] for p in pts) for i in range(3)])
hi = Vector([max(p[i] for p in pts) for i in range(3)])
h = hi.z - lo.z
r, diep, hoog, breed = 1.4 * h, 6 * h, 8 * h, 30 * h
prof = [(-diep + diep * i / 10, 0.0) for i in range(11)]
for i in range(1, 17):
    t = math.pi / 2 * i / 16
    prof.append((r * math.sin(t), r * (1 - math.cos(t))))
prof += [(r, r + (hoog - r) * i / 6) for i in range(1, 7)]
verts, faces = [], []
for x in (-breed / 2, breed / 2):
    for (y, z) in prof:
        verts.append((x, y + hi.y + 0.3 * h, z + lo.z - (3.1 if MODUS == "bed" else 0)))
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
    return ob


sz = max(h, (hi.x - lo.x) / 2)
kk = (sz / 436.0) ** 2 * float(os.environ.get("LT_LICHT", "1.0"))
c0 = (lo + hi) / 2
doel = Vector((c0.x, c0.y, lo.z + h * 0.45))
lamp("sleutel", (c0.x + 0.6 * sz, c0.y - 2.2 * sz, lo.z + 1.7 * sz), 1.4 * sz, 9.0e6 * kk, "FFF0DC", doel)
lamp("vul", (c0.x - 2.0 * sz, c0.y - 1.8 * sz, lo.z + 0.9 * sz), 1.8 * sz, 3.0e6 * kk, "C9BDFF", doel)
lamp("rand", (c0.x - 1.2 * sz, c0.y + 1.3 * sz, lo.z + 1.8 * sz), 0.8 * sz, 6.0e6 * kk, "FFD25C", doel)
lamp("rand2", (c0.x + 1.6 * sz, c0.y + 1.1 * sz, lo.z + 1.4 * sz), 0.8 * sz, 5.0e6 * kk, "A58CFF", doel)
ld = bpy.data.lights.new("gloed", "POINT")
ld.energy, ld.shadow_soft_size = 7.0e6 * kk, 0.4 * sz
ld.color = srgb("7A4FB0")[:3]
g = bpy.data.objects.new("gloed", ld)
s.collection.objects.link(g)
g.location = (c0.x + 0.3 * sz, hi.y + 0.6 * sz, lo.z + 0.5 * h)

cd = bpy.data.cameras.new("cam")
cd.lens = float(os.environ.get("LT_LENS", "60"))
cd.clip_end = 1e6
cam = bpy.data.objects.new("cam", cd)
s.collection.objects.link(cam)
s.camera = cam
s.render.resolution_x, s.render.resolution_y, s.render.resolution_percentage = BX, BY, SCHAAL
bpy.context.view_layer.update()
mid = (lo + hi) / 2
richting = Vector((float(os.environ.get("LT_DRAAI", "0.0")), -1.0, float(os.environ.get("LT_KANTEL", "0.22"))))
afst = (hi - lo).length * 2.0
for _ in range(150):
    cam.location = mid + richting.normalized() * afst
    if os.environ.get("LT_CAMZ"):  # ronde 2: camera op hoogte van de bovenrand van het bouwvolume (Daan #619 M1)
        cam.location.z = float(os.environ["LT_CAMZ"])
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
meta["vak"] = [x0, x1, y0, y1]


def px(p):
    q = world_to_camera_view(s, cam, Vector(p))
    return [round(q.x * BX), round((1 - q.y) * BY)]


if MODUS == "bed":
    LX = float(os.environ.get("LT_BOX_X", "175"))
    meta["px"] = {"links_onder": px((-LX, -V / 2, 0)), "rechts_onder": px((LX, -V / 2, 0)),
                  "links_top": px((-LX, -V / 2, V)), "rechts_top": px((LX, -V / 2, V)),
                  "kop": px((-LX, 0, meta["heel_mm"][2]))}
if MODUS == "pen":
    meta["gat_px"] = px(inzet_doel["p"])
if MODUS == "meer":
    meta["delen_px"] = [px(sum(kader([o], 50), Vector()) / len(kader([o], 50))) for o in stukken]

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

# doorsnede door één gat met zijn pen (modus pen): de speling uit de add-on, niet getekend
if MODUS == "pen":
    gg = inzet_doel
    p = Vector(gg["p"])
    onder = stukken[0]
    # ronde 2 (Daan #619 M2): snijvlakken in de kleur van hun deel, gatwanden donker zodat de spleet een lijn wordt
    snij = plastic("snijvlak", KL[0], rough=0.6, coat=0.0)
    wandm = plastic("gatwand", srgb(os.environ.get("LT_GATWAND", "0E0814")), rough=0.9, coat=0.0)
    ax = {"0": 0, "1": 1, "2": 2}.get(str(gg["as"]), 2)

    def gatwand_donker(o):
        """Vlakken van het gat (binnen r_gat + 0,1 mm van de as en niet dieper dan het gat) krijgen de donkere stof."""
        o.data.materials.append(wandm)
        idx = len(o.data.materials) - 1
        mw = o.matrix_world
        n = 0
        for f in o.data.polygons:
            c = mw @ f.center
            d = c - p
            radiaal = math.sqrt(sum(d[k] ** 2 for k in range(3) if k != ax))
            if radiaal < gg["r_gat"] + 0.1 and abs(d[ax]) <= gg["diepte"] + 0.1:
                f.material_index = idx
                n += 1
        return n
    snij_goud = plastic("snijvlak_goud", srgb("FFE7A3"), rough=0.5, coat=0.0)
    for o in s.objects:
        if o.type == "MESH" and o.name != "wand":
            o.hide_render = True
    BRON = 30.0
    SOLV = os.environ.get("LT_SOLVER", "MANIFOLD")
    # alleen een blok rond het gat: snel en genoeg voor de uitvergroting
    bpy.ops.mesh.primitive_cube_add(size=1, location=p)
    blok = bpy.context.active_object
    blok.scale = (BRON, BRON, BRON)
    kop = onder.copy()
    kop.data = onder.data.copy()
    s.collection.objects.link(kop)
    kop.hide_render = False
    meta_wand = [gatwand_donker(kop)]
    m1 = kop.modifiers.new("blok", "BOOLEAN")
    m1.operation, m1.object, m1.solver = "INTERSECT", blok, SOLV
    # helft naar de camera weg: alles met y < p.y
    bpy.ops.mesh.primitive_cube_add(size=1, location=(p.x, p.y - 50, p.z))
    helft = bpy.context.active_object
    helft.scale = (200, 100, 200)
    helft.data.materials.append(snij)
    m2 = kop.modifiers.new("helft", "BOOLEAN")
    m2.operation, m2.object, m2.solver = "DIFFERENCE", helft, SOLV
    try:
        m2.material_mode = "TRANSFER"
    except Exception:  # noqa: BLE001
        pass
    pin = pen(gg["p"], gg["as"], gg["pen_d"])
    pin.hide_render = False
    helft2 = helft.copy()
    helft2.data = helft.data.copy()
    helft2.data.materials.clear()
    helft2.data.materials.append(snij_goud)
    s.collection.objects.link(helft2)
    m3 = pin.modifiers.new("helft", "BOOLEAN")
    m3.operation, m3.object, m3.solver = "DIFFERENCE", helft2, SOLV
    try:
        m3.material_mode = "TRANSFER"
    except Exception:  # noqa: BLE001
        pass
    for o in (blok, helft, helft2):
        o.hide_render = True
    bpy.context.view_layer.update()
    log("doorsnede kop", len(kop.evaluated_get(bpy.context.evaluated_depsgraph_get()).data.vertices),
        "pen", len(pin.evaluated_get(bpy.context.evaluated_depsgraph_get()).data.vertices), kop.hide_render, kop.hide_get())
    # bovenste deel ook doorgesneden, iets erboven, zodat de pen zijn tweede gat ziet
    if os.environ.get("LT_INZET_BOVEN", "1") == "1":
        bo = stukken[1].copy()
        bo.data = stukken[1].data.copy()
        s.collection.objects.link(bo)
        bo.hide_render = False
        bo.matrix_world = Matrix.Translation(Vector((0, 0, float(os.environ.get("LT_INZET_OP", "4")))))
        bpy.context.view_layer.update()
        meta_wand.append(gatwand_donker(bo))
        blok2 = blok.copy()
        s.collection.objects.link(blok2)
        blok2.matrix_world = Matrix.Translation(Vector((0, 0, float(os.environ.get("LT_INZET_OP", "4"))))) @ blok.matrix_world
        blok2.hide_render = True
        b1 = bo.modifiers.new("blok", "BOOLEAN")
        b1.operation, b1.object, b1.solver = "INTERSECT", blok2, SOLV
        h3 = helft.copy()
        h3.data = helft.data.copy()
        h3.data.materials.clear()
        h3.data.materials.append(plastic("snijvlak2", KL[1], rough=0.6, coat=0.0))
        s.collection.objects.link(h3)
        h3.hide_render = True
        b2 = bo.modifiers.new("helft", "BOOLEAN")
        b2.operation, b2.object, b2.solver = "DIFFERENCE", h3, SOLV
        try:
            b2.material_mode = "TRANSFER"
        except Exception:  # noqa: BLE001
            pass
    OS = float(os.environ.get("LT_ORTHO", "16"))
    cd.type = "ORTHO"
    cd.ortho_scale = OS
    cd.shift_x = cd.shift_y = 0.0
    ZM = float(os.environ.get("LT_INZET_ZM", "1.5"))
    cam.location = p + Vector((0, -200, ZM))
    cam.rotation_euler = (Vector((0, 1, 0))).to_track_quat("-Z", "Y").to_euler()
    lamp("inzet_licht", (p.x - 40, p.y - 120, p.z + 60), 60, 4.0e5, "FFF4E6", p)
    N = int(os.environ.get("LT_INZET_PX", "900"))
    s.render.resolution_x = s.render.resolution_y = N
    s.render.resolution_percentage = 100
    inzet = UIT.replace(".png", "-doorsnede.png")
    s.render.filepath = inzet
    bpy.ops.render.render(write_still=True)
    mm_px = N / OS
    meta["doorsnede"] = {"pad": inzet, "px": N, "mm_per_px": 1 / mm_px,
                         "midden_px": [N / 2, N / 2 + ZM * mm_px],
                         "r_pen": gg["pen_d"] / 2, "r_gat": gg["r_gat"], "diepte": gg["diepte"],
                         "zm": ZM, "inzet_op": float(os.environ.get("LT_INZET_OP", "4")), "gatwand_vlakken": meta_wand}

json.dump(meta, open(META, "w"), indent=1)
log("klaar", UIT, json.dumps({k: v for k, v in meta.items() if k != "vak"}))
