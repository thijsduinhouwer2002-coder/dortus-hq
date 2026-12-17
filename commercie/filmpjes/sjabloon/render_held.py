"""Heldenbeeld per figuur (17 dec 2026, plan hoofdchat en Codex): stilstaand, warm studiolicht met randlicht.
blender -b --factory-startup --python render_held.py -- <pro.blend> <uitmap> <open_deel> <kogel_deel> [proef]
pro.blend: uit studio/proef_figuur.py (de delen van Pro met cj_figuur). Vormen blijven zoals Pro ze maakte.
open_deel: stukje naam van het deel dat in het hele beeld een eind uit zijn gewricht schuift (bv. left_upper_arm).
kogel_deel: stukje naam van het kinddeel van een kogelgewricht voor de close-up (bv. head): half uit de kom.
Uit: heel.png (1600x2000, figuur 80 tot 90% van de hoogte) en kogel.png (1600x1600, close-up van kogel en kom)."""
import bpy, math, os, sys, json
from mathutils import Matrix, Vector, kdtree

a = sys.argv[sys.argv.index("--") + 1:]
BLEND, UIT, OPEN, KOGEL = a[0], a[1], a[2], a[3]
PROEF = len(a) > 4 and a[4] == "proef"
os.makedirs(UIT, exist_ok=True)
bpy.ops.wm.open_mainfile(filepath=BLEND)
sc = bpy.context.scene
P = {o.name: o for o in sc.objects if o.type == "MESH" and o.get("cj_figuur") and o.visible_get()}
for o in list(sc.objects):
    if o.name not in P:
        bpy.data.objects.remove(o)
for c in list(bpy.data.collections):
    pass
us = sc.unit_settings
us.system, us.scale_length = "METRIC", 1.0
# naar meters: alles 0,001
for o in P.values():
    o.matrix_world = Matrix.Scale(0.001, 4) @ o.matrix_world
bpy.context.view_layer.update()
INFO = {"delen": sorted(P)}


def log(t):
    print(f"[held] {t}", flush=True)


def srgb(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(((x + 0.055) / 1.055) ** 2.4 if x > 0.04045 else x / 12.92 for x in c) + (1.0,)


def mat(naam, k, rough=0.42, metal=0.0, emit=0.0):
    m = bpy.data.materials.new(naam); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = k; b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    if emit:
        b.inputs["Emission Color"].default_value = k; b.inputs["Emission Strength"].default_value = emit
    return m


KLEUR = json.loads(os.environ.get("KLEUREN", "{}"))
STD = [("upper_arm", "E96C9A"), ("forearm", "7FC97F"), ("thigh", "F2C94C"), ("shin", "5AA9E6"), ("head", "F28C3A"),
       ("torso", "8E6CD8"), ("body", "8E6CD8")]
for n, o in P.items():
    k = next((h for s, h in list(KLEUR.items()) + STD if s in n.lower().replace(" ", "_")), "E85D5D")
    o.data.materials.clear(); o.data.materials.append(mat(n, srgb(k)))
    for p in o.data.polygons:
        p.use_smooth = True
    try:
        o.modifiers.new("glad", "WEIGHTED_NORMAL")
    except Exception:  # noqa: BLE001
        pass


def bbox(obs):
    lo = Vector((1e9,) * 3); hi = Vector((-1e9,) * 3)
    for o in obs:
        for c in o.bound_box:
            w = o.matrix_world @ Vector(c)
            lo = Vector(map(min, lo, w)); hi = Vector(map(max, hi, w))
    return lo, hi


LO, HI = bbox(P.values())
mid = Vector(((LO.x + HI.x) / 2, (LO.y + HI.y) / 2, LO.z))
DRAAI = Matrix.Rotation(math.radians(float(os.environ.get("DRAAI", "0"))), 4, "Z")  # 0: de Pro-figuren kijken al naar de camera (-y)
for o in P.values():
    o.matrix_world = DRAAI @ Matrix.Translation(-mid) @ o.matrix_world
bpy.context.view_layer.update()
LO, HI = bbox(P.values())
H = HI.z - LO.z
INFO["hoogte_mm"] = round(H * 1000, 1)


# raakpunt van twee delen (Pro laat 0,2 mm speling): daar zit het gewricht
def punten(o):
    vs = [o.matrix_world @ v.co for v in o.data.vertices]
    return vs[::max(1, len(vs) // 60000)]


def raak(kind):
    vs = punten(P[kind])
    best = None
    for n, o in P.items():
        if n == kind:
            continue
        ws = punten(o)
        kd = kdtree.KDTree(len(ws))
        for i, w in enumerate(ws):
            kd.insert(w, i)
        kd.balance()
        r = [v for v in vs if kd.find(v)[2] < 0.0015]
        if len(r) >= 8 and (best is None or len(r) > len(best[1])):
            best = (n, r)
    if not best:
        return None, None, None
    c = sum(best[1], Vector()) / len(best[1])
    mk = (bbox([P[kind]])[0] + bbox([P[kind]])[1]) / 2
    return best[0], c, (mk - c).normalized()


def zoek(stuk):
    return next((n for n in P if stuk in n.lower().replace(" ", "_")), None)


# ---------- studio: donkere warme achterwand (holkeel), mat vloer, warm hoofdlicht, randlicht, zachte vulling ----------
bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 0, 0))
vl = bpy.context.object; vl.scale = (30 * H, 30 * H, 1)
vl.data.materials.append(mat("vloer", srgb("15110F"), 0.6))
bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 2.2 * H, 6 * H), rotation=(math.pi / 2, 0, 0))
wa = bpy.context.object; wa.scale = (30 * H, 12 * H, 1)
mw = bpy.data.materials.new("wand"); mw.use_nodes = True
nt = mw.node_tree; b = nt.nodes["Principled BSDF"]; b.inputs["Roughness"].default_value = 0.9
tc = nt.nodes.new("ShaderNodeTexCoord"); gr = nt.nodes.new("ShaderNodeTexGradient"); gr.gradient_type = "SPHERICAL"
mp = nt.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (12, 1, 30)  # gloed achter het figuur (objectruimte van het vlak, -0,5 tot 0,5)
mp.inputs["Location"].default_value = (0, 0, 0)
nt.links.new(tc.outputs["Object"], mp.inputs[0]); nt.links.new(mp.outputs[0], gr.inputs[0])
cr = nt.nodes.new("ShaderNodeValToRGB"); cr.color_ramp.elements[0].color = srgb("0B0807"); cr.color_ramp.elements[1].color = srgb("3A2619")
nt.links.new(gr.outputs[0], cr.inputs[0]); nt.links.new(cr.outputs[0], b.inputs["Base Color"])
wa.data.materials.append(mw)
bpy.ops.mesh.primitive_cylinder_add(vertices=128, radius=0.42 * H, depth=0.035 * H, location=(0, 0, 0.0175 * H))
so = bpy.context.object; so.data.materials.append(mat("sokkel", srgb("1D2430"), 0.35, 0.3)); bpy.ops.object.shade_smooth()
for o in P.values():
    o.matrix_world = Matrix.Translation((0, 0, 0.035 * H)) @ o.matrix_world
bpy.context.view_layer.update()


def licht(naam, loc, doel, size, w, kleur):
    l_ = bpy.data.lights.new(naam, "AREA"); l_.size = size; l_.energy = w; l_.color = kleur
    o = bpy.data.objects.new(naam, l_); sc.collection.objects.link(o); o.location = loc
    o.rotation_euler = (Vector(doel) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    return o


Z = H * 0.55
licht("sleutel", (-1.3 * H, -1.5 * H, 1.6 * H), (0, 0, Z), 1.0 * H, 300 * H * H, (1.0, 0.80, 0.58))
licht("rand_l", (-1.0 * H, 1.3 * H, 1.3 * H), (0, 0, Z), 0.5 * H, 900 * H * H, (1.0, 0.72, 0.45))
licht("rand_r", (1.1 * H, 1.2 * H, 1.1 * H), (0, 0, Z), 0.5 * H, 700 * H * H, (1.0, 0.85, 0.65))
licht("vul", (1.6 * H, -1.4 * H, 0.6 * H), (0, 0, Z), 1.6 * H, 90 * H * H, (0.75, 0.85, 1.0))
w = bpy.data.worlds.new("w"); sc.world = w; w.color = (0.01, 0.008, 0.006)

# EEVEE met raytracing: Cycles op de CPU duurde 10 min per beeld op 380k vlakken
sc.render.engine = "BLENDER_EEVEE_NEXT" if "BLENDER_EEVEE_NEXT" in [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties["engine"].enum_items] else "BLENDER_EEVEE"
sc.eevee.taa_render_samples = 32 if PROEF else 96
for k_, v_ in (("use_raytracing", True), ("use_shadows", True), ("use_gtao", True)):
    try:
        setattr(sc.eevee, k_, v_)
    except Exception:  # noqa: BLE001
        pass
sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Medium High Contrast"
sc.render.image_settings.file_format = "PNG"
bpy.ops.object.camera_add(); cam = bpy.context.object; sc.camera = cam


def richt(doel, afstand, az, el, lens):
    cam.data.lens = lens
    d = Vector((math.sin(math.radians(az)) * math.cos(math.radians(el)), -math.cos(math.radians(az)) * math.cos(math.radians(el)),
                math.sin(math.radians(el))))
    cam.location = doel + d * afstand
    cam.rotation_euler = (doel - cam.location).to_track_quat("-Z", "Y").to_euler()


def schuif(n, v):
    P[n].matrix_world = Matrix.Translation(v) @ P[n].matrix_world


AZ = float(os.environ.get("AZ", "-22"))
# ---------- 1: hele figuur, één gewricht duidelijk open ----------
n_open = zoek(OPEN)
ouder, c_open, r_open = raak(n_open) if n_open else (None, None, None)
INFO["open"] = {"deel": n_open, "aan": ouder, "punt_mm": [round(x * 1000, 1) for x in c_open] if c_open else None}
M_OPEN = P[n_open].matrix_world.copy() if n_open else None
if n_open and c_open:
    schuif(n_open, r_open * float(os.environ.get("OPEN_UIT", "0.035")) * H)  # zo ver dat kogel of tong zichtbaar wordt; de rest van het figuur blijft dicht
bpy.context.view_layer.update()
lo, hi = bbox(P.values())
sc.render.resolution_x, sc.render.resolution_y = 1600, 2000
hh = hi.z - 0.0
vfov = 2 * math.atan(18 / 85)  # sensor 36 mm, lens 85
cam.data.sensor_fit = "VERTICAL"; cam.data.sensor_height = 36
afst = hh / 0.86 / (2 * math.tan(vfov / 2))
richt(Vector((0, 0, hh * 0.5)), afst, AZ, 6, 85)
cam.data.shift_y = 0.0
sc.render.filepath = os.path.join(UIT, "heel.png")
bpy.ops.render.render(write_still=True)
log("heel klaar")
if M_OPEN:
    P[n_open].matrix_world = M_OPEN

# ---------- 2: close-up van een echte kogel half uit de kom ----------
n_k = zoek(KOGEL)
ouder_k, c_k, r_k = raak(n_k) if n_k else (None, None, None)
INFO["kogel"] = {"deel": n_k, "aan": ouder_k, "punt_mm": [round(x * 1000, 1) for x in c_k] if c_k else None}
if c_k:
    lo_k, hi_k = bbox([P[n_k]])
    maat = max(min((hi_k - lo_k).x, (hi_k - lo_k).y, (hi_k - lo_k).z), 0.03 * H)
    schuif(n_k, r_k * float(os.environ.get("KOGEL_UIT", "0.022")) * H)  # half uit de kom
    bpy.context.view_layer.update()
    sc.render.resolution_x, sc.render.resolution_y = 1600, 1600
    cam.data.sensor_fit = "AUTO"
    AFK = float(os.environ.get("AFSTAND_KOGEL", "0.75"))
    az_k = float(os.environ.get("AZ_KOGEL", "-60"))
    richt(c_k + r_k * 0.01 * H, AFK * H, az_k, float(os.environ.get("EL_KOGEL", "8")), 85)
    if os.environ.get("SNEDE", "1") == "1":  # doorsnede: de helft van de kom naar de camera weg, zodat je de kogel erin ziet
        import bmesh
        naar_cam = (cam.location - c_k); naar_cam.z = 0; naar_cam.normalize()
        o = P[n_k]; mi = o.matrix_world.inverted()
        bm = bmesh.new(); bm.from_mesh(o.data)
        vlak_co = mi @ (c_k + r_k * 0.0); vlak_no = (mi.to_3x3() @ naar_cam).normalized()
        bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=vlak_co, plane_no=vlak_no, clear_outer=True)
        bm.to_mesh(o.data); bm.free()
        INFO["kogel"]["snede"] = "de helft van het deel met de kom naar de camera weggesneden, alleen voor dit beeld"
    cam.data.dof.use_dof = True; cam.data.dof.focus_distance = AFK * H; cam.data.dof.aperture_fstop = 11
    sc.render.filepath = os.path.join(UIT, "kogel.png")
    bpy.ops.render.render(write_still=True)
    log("kogel klaar")
json.dump(INFO, open(os.path.join(UIT, "info.json"), "w"), indent=1)
log("KLAAR " + json.dumps(INFO))
