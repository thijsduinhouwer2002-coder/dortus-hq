"""Zwaardfilms in Blender 5.3, Eevee, staand 1080 x 1920. De standen komen uit beweging.py, de delen uit delen.mjs. Start dit via film.sh.
  blender -b --factory-startup --python-exit-code 1 --python flick_film.py -- <werkmap> <film> <uitvoermap> proef|vol
proef: 10 beelden op halve maat. vol: alle beelden; wat er al staat slaat hij over, dus afgebroken = zelfde regel nog eens.
Omgeving: SAMPLES=32  EXPO=0 (lichter of donkerder, in stops)  LICHT=1  BEELDEN=0,48 (alleen deze)  VAAG=0 (geen bewegingsvaagheid, sneller)"""
import math, os, sys, time
import bpy
import numpy as np
from mathutils import Matrix, Vector
HIER = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HIER)
sys.dont_write_bytecode = True; import beweging as B
WERK, NR, UIT, WIJS = sys.argv[sys.argv.index("--") + 1:][:4]
if WIJS not in ("proef", "vol"): sys.exit("[film] kies proef of vol")
os.makedirs(UIT, exist_ok=True); F = B.Film(NR, WERK); MM = 0.001
def zeg(t): print(f"[film] {t}", flush=True)
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; r = sc.render
def koppel(naam, data): o = bpy.data.objects.new(naam, data); sc.collection.objects.link(o); return o
def lin(h): return tuple((c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4) for c in (int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)))

# ---------- materialen: glad gekleurd plastic, bewust zonder printlaagjes; het is een 3D-beeld en doet zich niet voor als print
def mat(naam, kleur, ruw=0.42, gloed=0.0):
    m = bpy.data.materials.new(naam); m.use_nodes = True; b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED"); b.inputs["Base Color"].default_value = (*lin(kleur), 1); b.inputs["Roughness"].default_value = ruw
    if gloed: b.inputs["Emission Color"].default_value = (*lin(kleur), 1); b.inputs["Emission Strength"].default_value = gloed
    return m
def naammat(z):
    """Kleur met de letters in een eigen kleur. Het masker komt uit dezelfde lijnen als de letters zelf, dus het ligt precies op de bobbels. Rood kanaal = eerste regel, groen = tweede."""
    regels = z.naam["regels"]; p = np.array([q for g in regels for l in g["lijnen"] for q in l]); extra = 0.35 if z.vaas else 0.12 * z.naam["diep"]; r = max(g["half"] for g in regels) + 2.5; vak = (p[:, 0].min() - r, p[:, 0].max() + r, p[:, 1].min() - r, p[:, 1].max() + r); px = 14; W, H = round((vak[1] - vak[0]) * px), round((vak[3] - vak[2]) * px)
    X, Y = np.meshgrid((np.arange(W) + 0.5) / px + vak[0], (np.arange(H) + 0.5) / px + vak[2]); q = np.zeros((H, W, 4), np.float32); q[..., 3] = 1
    for kanaal, g in enumerate(regels):
        d = np.full(X.shape, 1e9, np.float32)
        for l in g["lijnen"]:
            for (ax, ay), (bx, by) in zip(l, l[1:]): vx, vy = bx - ax, by - ay; t = np.clip(((X - ax) * vx + (Y - ay) * vy) / max(vx * vx + vy * vy, 1e-9), 0, 1); d = np.minimum(d, np.hypot(X - ax - t * vx, Y - ay - t * vy))
        q[..., kanaal] = np.clip((g["half"] + extra - d) * px * 0.7 + 0.5, 0, 1)
    im = bpy.data.images.new("naam_" + z.id, W, H, alpha=False, float_buffer=True); im.colorspace_settings.name = "Non-Color"; im.pixels.foreach_set(q.ravel()); im.update(); im.pack()
    m = mat("naam_" + z.id, z.kleuren["kleur"], 0.30 if z.vaas else 0.42); N, K = m.node_tree.nodes, m.node_tree.links; b = next(x for x in N if x.type == "BSDF_PRINCIPLED")
    uv = N.new("ShaderNodeUVMap"); uv.uv_map = "naam"; tex = N.new("ShaderNodeTexImage"); tex.image = im; tex.extension = "CLIP"; tex.interpolation = "Linear"; xyz = N.new("ShaderNodeSeparateXYZ"); rgb = N.new("ShaderNodeSeparateColor"); som = N.new("ShaderNodeMath"); som.operation = "MAXIMUM"; som.inputs[0].default_value = som.inputs[1].default_value = 0.0
    for a, c in ((uv.outputs[0], tex.inputs["Vector"]), (uv.outputs[0], xyz.inputs[0]), (tex.outputs["Color"], rgb.inputs[0])): K.new(a, c)
    grenzen = []
    for kanaal in range(len(regels)):
        grens = N.new("ShaderNodeMath"); grens.operation = "LESS_THAN"; grens.inputs[1].default_value = 2.0; keer = N.new("ShaderNodeMath"); keer.operation = "MULTIPLY"; grenzen.append(grens.inputs[1])
        for a, c in ((xyz.outputs[0], grens.inputs[0]), (rgb.outputs[kanaal], keer.inputs[0]), (grens.outputs[0], keer.inputs[1]), (keer.outputs[0], som.inputs[kanaal])): K.new(a, c)
    mix = N.new("ShaderNodeMix"); mix.data_type = "RGBA"; kl = [s for s in mix.inputs if s.type == "RGBA"]; fac = next(s for s in mix.inputs if s.type == "VALUE"); uit = next(s for s in mix.outputs if s.type == "RGBA"); kl[0].default_value, kl[1].default_value = (*lin(z.kleuren["kleur"]), 1), (*lin(z.kleuren["letter"]), 1)
    K.new(som.outputs[0], fac); K.new(uit, b.inputs["Base Color"]); return m, grenzen, vak
def tekstvlak(z, p):
    """Punten (..., 3) naar het naamvlak: X langs de tekst, Y omhoog, in mm."""
    x, y, h = p[..., 0], p[..., 1], p[..., 2]
    if z.vaas: return np.arctan2(x, -y) * z.naam["buik"], h
    voor = y < 0 if p.ndim == 2 else np.broadcast_to(y.mean(1, keepdims=True) < 0, y.shape); return h, np.where(voor, -x, x)
def plat(z, p):
    """Waar elk punt zit als zijn letter er nog niet is, en bij welke letter het hoort. Zo groeit een letter echt uit de greep of de vaas."""
    n = z.naam; X, Y = tekstvlak(z, p); dichtst, wie, diep = np.full(len(p), 1e9), np.zeros(len(p), int), np.zeros(len(p)); eerste = 0
    for g in n["regels"]:
        for l in g["lijnen"]:
            l = np.array(l); i = eerste + int(np.searchsorted(g["grenzen"], l[:, 0].mean()))
            for a, b in zip(l, l[1:]): v = b - a; t = np.clip(((X - a[0]) * v[0] + (Y - a[1]) * v[1]) / max(v @ v, 1e-9), 0, 1); d = np.hypot(X - a[0] - t * v[0], Y - a[1] - t * v[1]) - g["half"]; w = d < dichtst; dichtst[w], wie[w] = d[w], i
        eerste += len(g["tekst"])
    q = p.copy()
    if z.vaas:                                              # terug naar de gladde buitenkant van de vaas, die delen.mjs uit de roos zelf las
        f = np.array(n["profiel"]); r = np.hypot(p[:, 0], p[:, 1]); glad = np.interp(p[:, 2], f[:, 0], f[:, 1]); w = (p[:, 1] < 0) & (dichtst < 2.6) & (r > glad) & (p[:, 2] > f[0, 0]) & (p[:, 2] < f[-1, 0]); q[w, :2] *= (glad[w] / r[w])[:, None]; return q, wie
    hoog = np.clip(n["diep"] - dichtst, 0, n["diep"]); hoog[np.abs(p[:, 0]) > n["hoogte"] / 2 + n["half"] + n["diep"]] = 0
    # op de schuine kanten van het handvat groeit een letter schuin naar buiten: hoeveel per strook, gemeten aan het net zelf
    dx, voor = np.abs(p[:, 0]).astype(int), p[:, 1] < 0; factor = np.ones(int(dx.max()) + 1)
    for x in range(len(factor)):
        w = voor & (hoog > 0.05) & (dx == x)
        if w.sum() > 8: factor[x] = np.clip(np.linalg.lstsq(np.stack([np.ones(w.sum()), np.abs(p[w, 0]), -hoog[w]], 1), p[w, 1], rcond=None)[0][2], 0.9, 1.6)
    q[:, 1] += hoog * factor[dx] * np.where(voor, 1.0, -1.0); return q, wie

# ---------- de echte STL's
def lees(z, naam):
    b = open(os.path.join(z.map, naam + ".stl"), "rb").read(); d = np.frombuffer(b, np.dtype([("n", "<3f4"), ("p", "<9f4"), ("a", "<u2")]), offset=84); p = d["p"].reshape(-1, 3).astype(np.float64)
    _, eerste, nr = np.unique(np.round(p / 1e-3).astype(np.int64), axis=0, return_index=True, return_inverse=True); f = nr.reshape(-1, 3); f = f[(f[:, 0] != f[:, 1]) & (f[:, 1] != f[:, 2]) & (f[:, 0] != f[:, 2])]; return p[eerste], f
def net(naam, p, f, m, uv=None):
    me = bpy.data.meshes.new(naam); me.vertices.add(len(p)); me.vertices.foreach_set("co", (p * MM).astype(np.float32).ravel()); me.loops.add(3 * len(f)); me.loops.foreach_set("vertex_index", f.astype(np.int32).ravel())
    me.polygons.add(len(f)); me.polygons.foreach_set("loop_start", np.arange(0, 3 * len(f), 3, dtype=np.int32)); me.update(calc_edges=True); me.materials.append(m)
    if uv is not None: me.uv_layers.new(name="naam").data.foreach_set("uv", uv.astype(np.float32).ravel())
    if me.validate(): zeg(f"LET OP: {naam} had ongeldige vlakken, die zijn hersteld")
    me.shade_smooth(); me.set_sharp_from_angle(angle=math.radians(30)); return koppel(naam, me)
OBJ, GRENS, LETTERNET = [], [], []
def donkerder(h, f): return "#" + "".join(f"{int(int(h[i:i + 2], 16) * f):02x}" for i in (1, 3, 5))
for z in F.z:
    o = {}; grens, vak = None, None
    for d in z.m["delen"]:
        naam = d["naam"]; p, f = lees(z, naam)
        if naam in ("greep", "vaas") and z.naam:
            m, grens, vak = naammat(z); X, Y = tekstvlak(z, p[f]); uv = np.stack([(X - vak[0]) / (vak[1] - vak[0]), (Y - vak[2]) / (vak[3] - vak[2])], 2)
            if z.vaas: uv[np.abs(X).max(1) > 1.6 * z.naam["buik"]] = -1.0              # de achterkant krijgt nooit letters
            a = o[naam] = net(z.id + naam, p, f, m, uv)
            if z.vaas: g = a.modifiers.new("glad", "WEIGHTED_NORMAL"); g.keep_sharp = True
            if F.f["regie"] in ("naam", "roos"): LETTERNET.append((a.data, p.copy(), *plat(z, p)))
        else:
            k = int(naam[5:]) if naam.startswith("koker") else -1; h = z.kleur(naam); h = donkerder(h, 1 - 0.035 * (k % 2)) if k > 0 and not isinstance(z.kleuren["kling"], list) else h; o[naam] = net(z.id + naam, p, f, mat(z.id + naam, h, 0.36))
    k = z.m["knop"]
    if k:                                                    # blad, gum of handvat: platte omtrek uit vormen/ met dikte en zachte rand
        c = bpy.data.curves.new(z.id + "knop", "CURVE"); c.dimensions = "2D"; c.fill_mode = "BOTH"; c.extrude = max(0.0001, (k["dikte"] / 2 - 1.2) * MM); c.bevel_depth = 1.2 * MM; c.bevel_resolution = 3; c.offset = -1.2 * MM; s = c.splines.new("POLY"); s.points.add(len(k["omtrek"]) - 1); s.use_cyclic_u = True
        for q, (x, y) in zip(s.points, k["omtrek"]): q.co = (x * MM, y * MM, 0, 1)
        c.materials.append(mat(z.id + "knop", z.kleuren["knop"], 0.5)); a = koppel(z.id + "knop", c); a["draai"] = 1; a["op"] = k["op"]; o["knop"] = a
    OBJ.append(o); GRENS.append((z, grens, vak))

# ---------- warm decor: crème achterwand die vloeiend uit de tafel omhoog loopt, ingepakte cadeaus en een paar zachte lampjes
DECOR = F.f.get("decor", ""); BLAD = 0.016 if DECOR else 0.0; TZ = B.TAFEL * MM - BLAD; lijn = [(-2.2, 0.0), (0.62, 0.0)] + [(0.62 + 0.40 * math.sin(h), 0.40 - 0.40 * math.cos(h)) for h in np.linspace(0.08, math.pi / 2, 20)] + [(1.02, 4.0)]
wand = bpy.data.meshes.new("wand"); wand.from_pydata([(x, y, TZ + h) for y, h in lijn for x in (-4, 4)], [], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(len(lijn) - 1)]); wand.materials.append(mat("wand", "#f0bfa8" if DECOR == "valentijn" else "#efc89a", 0.85)); wand.shade_smooth(); koppel("wand", wand)
CADEAUS = []
def doos(x, y, z, l, b, h, m, r=0.002, draai=0.0):
    p = [(i * l / 2, j * b / 2, k * h) for i in (-1, 1) for j in (-1, 1) for k in (0, 1)]; me = bpy.data.meshes.new("doos"); me.from_pydata(p, [], [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]); me.materials.append(m)
    o = koppel("doos", me); o.location = (x, y, z); o.rotation_euler = (0, 0, math.radians(draai)); v = o.modifiers.new("rand", "BEVEL"); v.width = r; v.segments = 3; CADEAUS.append(o); return o
def cadeau(x, y, l, b, h, papier, lint, draai, op=0.0):
    z = TZ + op; doos(x, y, z, l, b, h, papier, 0.003, draai); doos(x, y, z, l + 0.002, 0.016, h + 0.001, lint, 0.0004, draai); doos(x, y, z, 0.016, b + 0.002, h + 0.001, lint, 0.0004, draai)
    for kant in (-1, 1):                                     # strik: twee lussen
        c = bpy.data.curves.new("strik", "CURVE"); c.dimensions = "3D"; c.extrude = 0.008; c.bevel_depth = 0.0007; s = c.splines.new("BEZIER"); s.bezier_points.add(2); s.use_cyclic_u = True
        for q, co in zip(s.bezier_points, ((0, 0, 0), (kant * 0.040, 0, 0.030), (kant * 0.046, 0, 0.006))): q.co = co; q.handle_left_type = q.handle_right_type = "AUTO"
        c.materials.append(lint); a = koppel("strik", c); a.location = (x, y, z + h + 0.002); a.rotation_euler = (0, 0, math.radians(draai + 12 * kant)); CADEAUS.append(a)
KRAFT, CREME, ROOD, GROEN, GOUD = mat("kraft", "#c79a68", 0.8), mat("creme", "#fbeedb", 0.7), mat("lintrood", "#b8323a", 0.35), mat("papiergroen", "#d98a94" if DECOR == "valentijn" else "#5e7d5a", 0.7), mat("lintgoud", "#e2b04e", 0.3)
cadeau(-0.235, 0.36, 0.17, 0.15, 0.095, KRAFT, ROOD, 14); cadeau(-0.240, 0.36, 0.105, 0.10, 0.060, CREME, GOUD, -9, 0.096); cadeau(0.245, 0.40, 0.15, 0.15, 0.150, GROEN, CREME, -18); cadeau(0.130, 0.52, 0.12, 0.12, 0.070, CREME, ROOD, 24)
bol = bpy.data.meshes.new("bol")
import bmesh
if BLAD:                                                     # rond houten tafelblad met een zachte rand; de bovenkant ligt precies op TAFEL
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=160, radius1=0.19, radius2=0.19, depth=BLAD); me = bpy.data.meshes.new("tafelblad"); bm.to_mesh(me); bm.free(); me.materials.append(mat("hout", "#a9703f", 0.5)); me.shade_smooth(); me.set_sharp_from_angle(angle=math.radians(40)); a = koppel("tafelblad", me); a.location = (0, 0, B.TAFEL * MM - BLAD / 2); g = a.modifiers.new("rand", "BEVEL"); g.width = 0.004; g.segments = 4
bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=20, v_segments=12, radius=1.0); bm.to_mesh(bol); bm.free(); bol.shade_smooth()
lampje = mat("lampje", "#ffd79a", 0.5, 2.6); bl = bol.copy(); bl.materials.append(lampje); rng = np.random.default_rng(8)
for i in range(16): a = koppel("lampje", bl); x = -0.62 + 1.24 * i / 15; a.location = (x, 0.70 + rng.uniform(-0.05, 0.05), TZ + 0.30 + 0.14 * (x / 0.62) ** 2 + 0.03 * math.sin(i * 1.9)); a.scale = (0.0055,) * 3; a.visible_shadow = False
if BLAD:                                                     # en een rij kleine lampjes die losjes achter het tafeltje ligt
    for i in range(14): a = koppel("lampje", bl); a.location = (-0.33 + 0.66 * i / 13, 0.235 + 0.03 * math.sin(i * 2.3), TZ + 0.012 + 0.010 * abs(math.sin(i * 1.7))); a.scale = (0.0042,) * 3; a.visible_shadow = False

LICHT = float(os.environ.get("LICHT", "1"))
def lamp(naam, plek, doel, lx, ly, watt, kleur):
    L = bpy.data.lights.new(naam, "AREA"); L.shape = "RECTANGLE"; L.size, L.size_y, L.energy, L.color = lx, ly, watt * LICHT, kleur; o = koppel(naam, L); o.location = plek; o.rotation_euler = (Vector(doel) - Vector(plek)).to_track_quat("-Z", "Y").to_euler(); return o
# de hoofdlamp staat hoog en opzij, zodat de letters een schaduwrandje houden
lamp("hoofd", (-0.75, -0.95, 1.15), (0, 0, 0.15), 0.45, 0.45, 26, (1, 0.93, 0.82)); lamp("vul", (1.0, -1.1, 0.35), (0, 0, 0.15), 0.9, 0.9, 9, (1, 0.90, 0.80)); lamp("rand", (0.55, 0.55, 0.95), (0, 0, 0.2), 0.25, 0.7, 16, (1, 0.82, 0.60)); lamp("wandlicht", (0, 0.05, 1.7), (0, 1.0, 0.35), 1.6, 0.4, 20, (1, 0.86, 0.68))
w = bpy.data.worlds.new("warm"); sc.world = w; w.use_nodes = True; bg = next((n for n in w.node_tree.nodes if n.type == "BACKGROUND"), None)
if bg is None: bg = w.node_tree.nodes.new("ShaderNodeBackground"); w.node_tree.links.new(bg.outputs[0], w.node_tree.nodes.new("ShaderNodeOutputWorld").inputs[0])
bg.inputs["Color"].default_value = (1.0, 0.86, 0.70, 1); bg.inputs["Strength"].default_value = 0.42 * LICHT

# ---------- stofje: zachte bolletjes die naar de rand toe doorzichtig worden
sm = bpy.data.materials.new("stof"); sm.use_nodes = True; N, K = sm.node_tree.nodes, sm.node_tree.links; N.clear(); u = N.new("ShaderNodeOutputMaterial"); mx = N.new("ShaderNodeMixShader"); tr = N.new("ShaderNodeBsdfTransparent"); em = N.new("ShaderNodeEmission"); em.inputs[0].default_value = (1, 0.93, 0.82, 1); em.inputs[1].default_value = 0.95
lw = N.new("ShaderNodeLayerWeight"); inv = N.new("ShaderNodeMath"); inv.operation = "SUBTRACT"; inv.inputs[0].default_value = 1.0; mac = N.new("ShaderNodeMath"); mac.operation = "POWER"; mac.inputs[1].default_value = 1.6; oi = N.new("ShaderNodeObjectInfo"); kr = N.new("ShaderNodeMath"); kr.operation = "MULTIPLY"
for a, b in ((lw.outputs["Facing"], inv.inputs[1]), (inv.outputs[0], mac.inputs[0]), (mac.outputs[0], kr.inputs[0]), (oi.outputs["Alpha"], kr.inputs[1]), (kr.outputs[0], mx.inputs[0]), (tr.outputs[0], mx.inputs[1]), (em.outputs[0], mx.inputs[2]), (mx.outputs[0], u.inputs[0])): K.new(a, b)
sm.surface_render_method = "BLENDED"; bs = bol.copy(); bs.materials.append(sm); STOF = [koppel(f"stof{i}", bs) for i in range(40)]
for a in STOF: a.visible_shadow = False; a.hide_render = True

# ---------- camera en Eevee
cd = bpy.data.cameras.new("cam"); cam = koppel("cam", cd); sc.camera = cam; cd.sensor_fit = "HORIZONTAL"; cd.sensor_width = B.SENSOR; cd.lens = B.LENS; cd.clip_start, cd.clip_end = 0.02, 30; cd.dof.use_dof = True; cd.dof.aperture_blades = 0
r.engine = "BLENDER_EEVEE"; S = int(os.environ.get("SAMPLES", "24" if WIJS == "proef" else "32")); r.resolution_x, r.resolution_y, r.resolution_percentage, r.fps = B.BR, B.HO, 50 if WIJS == "proef" else 100, B.FPS; r.image_settings.file_format = "PNG"; r.image_settings.color_mode = "RGB"; r.image_settings.compression = 30
for k, v in (("taa_render_samples", S), ("use_shadows", True), ("shadow_ray_count", 1), ("shadow_step_count", 6), ("use_raytracing", False), ("motion_blur_steps", 6), ("bokeh_max_size", 60.0)):
    if hasattr(sc.eevee, k): setattr(sc.eevee, k, v)
for v in ("Khronos PBR Neutral", "AgX", "Standard"):
    try: sc.view_settings.view_transform = v; break
    except TypeError: continue
sc.view_settings.exposure = float(os.environ.get("EXPO", "0")); r.motion_blur_shutter = 0.5; VAAG = os.environ.get("VAAG", "1") != "0"
zeg(f"film {NR} ({F.f['naam']}): {F.N} beelden, {len(F.z)} model(len), kleurweergave {sc.view_settings.view_transform}")

DRAAI = np.array([[1, 0, 0, 0], [0, 0, -1, 0], [0, 1, 0, 0], [0, 0, 0, 1.0]])                     # platte omtrek (x, y) rechtop zetten naar (x, z)
def matrix(M, o):
    if o.get("draai"): M = M @ B.T(0, 0, o["op"]) @ DRAAI
    M = M.copy(); M[:3, 3] *= MM; return Matrix(M.tolist())
def zet(st, sleutel=None):
    """Alles op zijn plek. sleutel = beeldnummer als er een stand voor bewegingsvaagheid moet worden vastgelegd."""
    te = [(o, matrix(p[d], o)) for i, p in st["zwaarden"] for d, o in OBJ[i].items()]; c = st["cam"]; d = B.afstand(c); te.append((cam, Matrix.Translation((c[0] * MM, -d * MM, c[1] * MM)) @ Matrix.Rotation(math.pi / 2, 4, "X")))
    for o, M in te:
        plek, q, gr = M.decompose(); o.rotation_mode = "QUATERNION"
        if o.rotation_quaternion.dot(q) < 0: q.negate()
        o.location, o.rotation_quaternion, o.scale = plek, q, gr
        if sleutel is not None:
            for wat in ("location", "rotation_quaternion", "scale"): o.keyframe_insert(wat, frame=sleutel)
    return [o for o, _ in te]
def aankleden(st):
    aan = {i for i, _ in st["zwaarden"]}
    for i, o in enumerate(OBJ):
        for a in o.values(): a.hide_render = i not in aan
    for a in CADEAUS: a.hide_render = bool(st.get("kaal"))
    c = st["cam"]; dicht, wijd = st.get("fstop", (11, 1.9)); cd.dof.focus_distance = (B.afstand(c) - st.get("voor", 13)) * MM; x = B.klem(math.log(c[2] / 200) / math.log(3.1)); cd.dof.aperture_fstop = dicht * (wijd / dicht) ** x
    for a, q in zip(STOF, st["stof"] + [None] * len(STOF)):
        a.hide_render = q is None
        if q: a.location = (q[0] * MM, q[1] * MM, q[2] * MM); a.scale = (q[3] * MM,) * 3; a.color = (1, 1, 1, q[4])
    if st["letters"] is not None:
        z, grenzen, vak = GRENS[0]; me, p, q, wie = LETTERNET[0]; a = np.array(st["letters"])
        if LAATST.get("a") != a.tolist(): LAATST["a"] = a.tolist(); me.vertices.foreach_set("co", ((q + (p - q) * a[wie][:, None]) * MM).astype(np.float32).ravel()); me.update(); me.set_sharp_from_angle(angle=math.radians(30))
        eerste = 0
        for g, grens in zip(z.naam["regels"], grenzen): k = len(g["tekst"]); op = [i for i in range(k) if a[eerste + i] > 0.35]; grens.default_value = float((g["grenzen"][op[-1]] - vak[0]) / (vak[1] - vak[0])) if op else -1.0; eerste += k
LAATST = {}
def beeld(n, pad_):
    st = F.staat(n); aankleden(st); vaag = VAAG and F.snel(n) > 16; r.use_motion_blur = vaag; dingen = []
    if vaag:
        for f in (n - 1, n, n + 1): dingen = zet(F.staat(f, n), f)
    sc.frame_set(n)
    if not vaag: zet(st)
    bpy.context.view_layer.update(); r.filepath = pad_
    bpy.ops.render.render(write_still=bool(pad_))
    if vaag:
        for o in dingen: o.animation_data_clear()
        for a in [a for a in bpy.data.actions if a.users == 0]: bpy.data.actions.remove(a)
bpy.context.preferences.edit.keyframe_new_interpolation_type = "LINEAR"
rij = B.proefbeelden(F) if WIJS == "proef" else list(range(F.N))
if os.environ.get("BEELDEN"): rij = [int(x) for x in os.environ["BEELDEN"].split(",")]
sc.frame_start, sc.frame_end = -1, F.N + 1; te_doen = [n for n in rij if WIJS == "proef" or not (os.path.exists(os.path.join(UIT, f"beeld_{n:04d}.png")) and os.path.getsize(os.path.join(UIT, f"beeld_{n:04d}.png")) > 20000)]
if te_doen: beeld(te_doen[0], "")                             # de eerste Eevee-render was in deze repo wel eens zwart: weggooien
t0, EIND = time.time(), float(os.environ.get("EIND") or 0)
for i, n in enumerate(te_doen):
    if EIND and time.time() > EIND: zeg(f"de tijd is op, nog {len(te_doen) - i} beelden; zelfde regel gaat verder"); sys.exit(9)
    doel = os.path.join(UIT, f"beeld_{n:04d}.png"); deel = os.path.join(UIT, f"beeld_{n:04d}.deel.png"); beeld(n, deel); os.replace(deel, doel); s = (time.time() - t0) / (i + 1)
    if i in (0, 4) or (i + 1) % 30 == 0: zeg(f"beeld {n}: {s:.1f} s per beeld, nog {(len(te_doen) - i - 1) * s / 60:.0f} min")
zeg(f"KLAAR {len(te_doen)} nieuw, {len(rij)} in totaal, {(time.time() - t0) / max(1, len(te_doen)):.1f} s per beeld: {UIT}")
