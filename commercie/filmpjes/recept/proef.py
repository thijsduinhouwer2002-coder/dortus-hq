"""Recept-proef: 5 s productbeeld van een geprinte figuur (Click Joints Pro, Figure from rig) op een echt bureau.
blender -b figuur.blend --python proef.py -- <uitmap> [eerste] [laatste] [stap] [schaal%]
Omgeving:  ASSETS=<map met Poly Haven-bestanden>  SAMPLES=96  BEELDEN=0,60,120 (alleen deze frames)
Recept: PLA-materiaal met printlagen (bump), vaste filamentkleuren, HDRI van een echte kamer (Poly Haven, CC0),
houten bureau (Poly Haven, CC0), meetlint voor de schaal, 100 mm macrolens op f/5,6, handcamera met
noise-modifiers, figuur op twos (stop-motion), camera op ones. Cycles, OptiX-denoise, AgX."""
import os, sys, math
import bpy
from mathutils import Vector, Matrix

HIER = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HIER, "figuur_kern.py"), encoding="utf-8").read())   # P, DECALS, zet_pose, poses, srgb, log ...
ASSETS = os.environ["ASSETS"]

# ---------- 0. kleuren: per stofsoort van de avatar de tinten samenvoegen die alleen geschilderde schaduw zijn ----------
# Anime-texturen hebben schaduw in de verf. Op een geprinte figuur is een vest één filament: tinten die dicht bij elkaar
# liggen (in waargenomen ruimte) worden één kleur; echt andere kleuren (wit hemd, marine vest) blijven apart.
DREMPEL = float(os.environ.get("DREMPEL", "0.22"))
def g(c): return np.power(np.clip(c, 0, 1), 1 / 2.2)
per = {}
for naam, (kl, nm) in ALLE.items():
    for i, k in enumerate(kl):
        n = nm.get(i, "")
        if k is None or k is ROK or not n: continue
        sleutel = "SKIN" if "SKIN" in n else n
        per.setdefault(sleutel, []).append(tuple(np.round(k, 5)))
VERVANG = {}
for n, lijst in per.items():
    from collections import Counter
    tel = Counter(lijst); groepen = [[np.array(c), w, [c]] for c, w in tel.items()]
    drempel = DREMPEL * (1.6 if n == "SKIN" else 1.0)
    if "Mouth" in n: drempel = 9.0          # mond: één kleur (geen tanden), zoals een geverfde mond
    while len(groepen) > 1:
        best = None
        for i in range(len(groepen)):
            for j in range(i + 1, len(groepen)):
                d = np.linalg.norm(g(groepen[i][0]) - g(groepen[j][0]))
                if best is None or d < best[0]: best = (d, i, j)
        if best[0] > drempel: break
        _, i, j = best; a_, b_ = groepen[i], groepen[j]
        w = a_[1] + b_[1]; groepen[i] = [(a_[0] * a_[1] + b_[0] * b_[1]) / w, w, a_[2] + b_[2]]; groepen.pop(j)
    for c_, w, leden in groepen:
        for l in leden: VERVANG[(n, l)] = c_
    log(f"stof {n}: {len(tel)} tinten -> {len(groepen)}")
# mond (keurder 12 dec, moet 1): het gemiddelde van tanden, tong en lip was grijs en lag als een vlek over kin en mond.
# Een gesloten mond in filament is huidkleur: mondvlakken krijgen de meest gebruikte huidtint.
if os.environ.get("MOND", "huid") == "huid" and "SKIN" in per:
    huid = Counter(VERVANG[("SKIN", l)].tobytes() for l in per["SKIN"]).most_common(1)[0][0]
    huid = np.frombuffer(huid, dtype=next(iter(VERVANG.values())).dtype)
    for (n, l) in list(VERVANG):
        if "Mouth" in n: VERVANG[(n, l)] = huid
for naam, o in P.items():
    kl, nm = ALLE[naam]; me = o.data; a = me.color_attributes["kleur"]
    d = np.zeros(len(a.data) * 4, dtype=np.float32); a.data.foreach_get("color", d); d = d.reshape(-1, 4)
    for poly, k in zip(me.polygons, kl):
        n = nm.get(poly.index, "")
        if k is None or k is ROK or not n: continue
        sleutel = "SKIN" if "SKIN" in n else n
        c_ = VERVANG.get((sleutel, tuple(np.round(k, 5))))
        if c_ is not None:
            for li in poly.loop_indices: d[li, :3] = c_
    a.data.foreach_set("color", d.ravel()); me.update()
    # meerderheidsfilter over buurvlakken: losse vlekken (vest op de mouw) verdwijnen, grote vlakken blijven
    ls = np.zeros(len(me.polygons), dtype=np.int32); lt = np.zeros(len(me.polygons), dtype=np.int32)
    me.polygons.foreach_get("loop_start", ls); me.polygons.foreach_get("loop_total", lt)
    lp = np.repeat(np.arange(len(me.polygons)), lt)
    le = np.zeros(len(me.loops), dtype=np.int32); me.loops.foreach_get("edge_index", le)
    o_ = np.argsort(le, kind="stable"); les, lps = le[o_], lp[o_]
    zelfde = les[1:] == les[:-1]; f1, f2 = lps[:-1][zelfde], lps[1:][zelfde]
    kleur_f = d[ls, :4]                                # één kleur per vlak (hoek 0)
    uniek, lab = np.unique(np.round(kleur_f, 4), axis=0, return_inverse=True); lab = lab.ravel()
    gewricht = uniek[:, 3] < 0.5                       # snijvlak van een gewricht: zelfde filament als het deel
    if "upper arm" in naam:   # mouw: het marine van het vest hoort niet op de arm (bemonsterfout naast het vest)
        lum = uniek[:, :3] @ np.array([0.2126, 0.7152, 0.0722])
        licht = int(np.argmax(np.where(gewricht, -1, uniek[:, :3].min(1))))
        lab[(lum[lab] < 0.15) & ~gewricht[lab]] = licht
    hoofd = np.bincount(lab[~gewricht[lab]], minlength=len(uniek)).argmax() if (~gewricht[lab]).any() else 0
    lab[gewricht[lab]] = hoofd
    for _ in range(int(os.environ.get("FILTER", "4"))):
        tel = np.zeros((len(me.polygons), len(uniek)), dtype=np.int32)
        np.add.at(tel, (f1, lab[f2]), 1); np.add.at(tel, (f2, lab[f1]), 1); np.add.at(tel, (np.arange(len(lab)), lab), 1)
        lab = tel.argmax(1)
    d[:, :4] = uniek[lab][lp]; d[:, 3] = 1.0
    a.data.foreach_set("color", d.ravel()); me.update()
    log(f"tinten op {naam}: {len(np.unique(lab))}")

# ---------- 1. materiaal: mat PLA met printlagen ----------
def pla():
    m = bpy.data.materials.new("PLA"); m.use_nodes = True; nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    ca = nt.nodes.new("ShaderNodeVertexColor"); ca.layer_name = "kleur"
    mix = nt.nodes.new("ShaderNodeMix"); mix.data_type = "RGBA"          # snijvlakken van gewrichten: zelfde filament, lichtgrijs
    nt.links.new(ca.outputs["Alpha"], mix.inputs["Factor"])
    mix.inputs[6].default_value = (*srgb("#D8D2C8"), 1); nt.links.new(ca.outputs["Color"], mix.inputs[7])
    # filament is nooit precies de schermkleur: iets minder verzadigd en iets donkerder
    hsv = nt.nodes.new("ShaderNodeHueSaturation"); hsv.inputs["Saturation"].default_value = 0.92
    hsv.inputs["Value"].default_value = 0.95
    nt.links.new(mix.outputs[2], hsv.inputs["Color"]); nt.links.new(hsv.outputs[0], b.inputs["Base Color"])
    # printlagen: 0,16 mm in objectruimte (mesh in mm), dus de lagen bewegen mee met het deel
    tc = nt.nodes.new("ShaderNodeTexCoord"); sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(tc.outputs["Object"], sep.inputs[0])
    nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 0.08; nz.inputs["Detail"].default_value = 2
    nt.links.new(tc.outputs["Object"], nz.inputs["Vector"])
    wob = nt.nodes.new("ShaderNodeMath"); wob.operation = "MULTIPLY_ADD"; wob.inputs[1].default_value = 0.05
    nt.links.new(nz.outputs["Fac"], wob.inputs[0]); nt.links.new(sep.outputs["Z"], wob.inputs[2])     # laag golft heel licht
    laag = nt.nodes.new("ShaderNodeMath"); laag.operation = "DIVIDE"; laag.inputs[1].default_value = float(os.environ.get("LAAG", "0.16"))
    nt.links.new(wob.outputs[0], laag.inputs[0])
    fr = nt.nodes.new("ShaderNodeMath"); fr.operation = "PINGPONG"; fr.inputs[1].default_value = 0.5
    nt.links.new(laag.outputs[0], fr.inputs[0])
    bump = nt.nodes.new("ShaderNodeBump"); bump.inputs["Strength"].default_value = float(os.environ.get("LAAGBUMP", "0.25"))
    bump.inputs["Distance"].default_value = 0.00004
    nt.links.new(fr.outputs[0], bump.inputs["Height"]); nt.links.new(bump.outputs["Normal"], b.inputs["Normal"])
    # ruwheid: mat PLA 0,42 met kleine variatie (vingerafdruk-achtig), geen lak
    rn = nt.nodes.new("ShaderNodeTexNoise"); rn.inputs["Scale"].default_value = 0.6
    nt.links.new(tc.outputs["Object"], rn.inputs["Vector"])
    rr = nt.nodes.new("ShaderNodeMapRange"); rr.inputs["To Min"].default_value = 0.36; rr.inputs["To Max"].default_value = 0.5
    nt.links.new(rn.outputs["Fac"], rr.inputs["Value"]); nt.links.new(rr.outputs["Result"], b.inputs["Roughness"])
    b.inputs["Specular IOR Level"].default_value = 0.45
    b.inputs["Subsurface Weight"].default_value = float(os.environ.get("SSS", "0.12"))
    b.inputs["Subsurface Radius"].default_value = (1.0, 0.6, 0.35)
    b.inputs["Subsurface Scale"].default_value = 0.0006        # wereld in meters: 0,6 mm doorschijn
    return m
M = pla()
for o in P.values():
    o.data.materials.clear(); o.data.materials.append(M)
    o.data.polygons.foreach_set("material_index", [0] * len(o.data.polygons)); o.data.update()
for o in DECALS:   # geverfde ogen: matte acrylverf
    for ms in o.material_slots:
        bs = ms.material.node_tree.nodes["Principled BSDF"]; bs.inputs["Roughness"].default_value = 0.55
for o in ORIG:
    o.hide_render = True; o.hide_viewport = True
# (Weld plus Smooth by Angle geprobeerd tegen de facetten op het vest: geen verschil, want de facetten zitten in de vorm
# zelf. Weggehaald: een echte print heeft ze ook.)

# ---------- 2. tafereel: houten bureau (Poly Haven wood_table_001), HDRI (Poly Haven), rekwisieten ----------
for o in [o for o in sc.objects if o.type in ("LIGHT", "CAMERA")]:
    bpy.data.objects.remove(o)
sc.unit_settings.scale_length = 1.0; sc.unit_settings.length_unit = "METERS"

def pbr(naam, stam, schaal):
    m = bpy.data.materials.new(naam); m.use_nodes = True; nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    tc = nt.nodes.new("ShaderNodeTexCoord"); mp = nt.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (schaal, schaal, 1)
    nt.links.new(tc.outputs["UV"], mp.inputs["Vector"])
    def tex(suf, kleur=True):
        t = nt.nodes.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(os.path.join(ASSETS, f"{stam}_{suf}.jpg"))
        if not kleur: t.image.colorspace_settings.name = "Non-Color"
        nt.links.new(mp.outputs["Vector"], t.inputs["Vector"]); return t
    nt.links.new(tex("diff").outputs["Color"], b.inputs["Base Color"])
    nt.links.new(tex("rough", False).outputs["Color"], b.inputs["Roughness"])
    nm = nt.nodes.new("ShaderNodeNormalMap"); nt.links.new(tex("nor_gl", False).outputs["Color"], nm.inputs["Color"])
    nt.links.new(nm.outputs["Normal"], b.inputs["Normal"])
    return m
bpy.ops.mesh.primitive_plane_add(size=2.4, location=(0, -0.5, 0))
blad = bpy.context.active_object; blad.name = "bureau"; blad.data.materials.append(pbr("hout", "wood_table_001", 1.4))

def laad_gltf(naam, loc, rot_z, schaal=1.0):
    voor = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=os.path.join(ASSETS, naam, f"{naam}_1k.gltf"))
    nieuw = [o for o in bpy.data.objects if o not in voor]
    wortels = [o for o in nieuw if o.parent is None]
    for w in wortels:
        w.location = loc; w.rotation_euler = (0, 0, math.radians(rot_z)); w.scale = (schaal,) * 3
    log(f"rekwisiet {naam}: {len(nieuw)} objecten")
    return nieuw
laad_gltf("measuring_tape_01", (-0.11, 0.09, 0), 200)       # meetlint naast de voeten: schaal zonder woorden
laad_gltf("potted_plant_04", (0.30, -0.75, 0), 20)          # plant, ver achter, onscherp
# (bureaulamp weggelaten: oranje vlek trok de blik weg van de figuur)

w = sc.world or bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; nt = w.node_tree
env = nt.nodes.new("ShaderNodeTexEnvironment"); env.image = bpy.data.images.load(os.path.join(ASSETS, os.environ.get("HDRI", "artist_workshop") + ".hdr"))
mpw = nt.nodes.new("ShaderNodeMapping"); tcw = nt.nodes.new("ShaderNodeTexCoord")
mpw.inputs["Rotation"].default_value[2] = math.radians(float(os.environ.get("HDRI_ROT", "220")))
nt.links.new(tcw.outputs["Generated"], mpw.inputs["Vector"]); nt.links.new(mpw.outputs["Vector"], env.inputs["Vector"])
nt.links.new(env.outputs["Color"], nt.nodes["Background"].inputs["Color"])
nt.nodes["Background"].inputs["Strength"].default_value = float(os.environ.get("HDRI_STERK", "0.9"))

# raamlicht: één groot zacht vlak van links voor (sleutel), de HDRI vult de rest
L = bpy.data.lights.new("raam", "AREA"); L.shape = "RECTANGLE"; L.size = 0.9; L.size_y = 1.2
L.energy = float(os.environ.get("RAAM", "60")); L.color = (1.0, 0.95, 0.88)
lo = bpy.data.objects.new("raam", L); sc.collection.objects.link(lo)
lo.location = (-0.75, 0.55, 0.65); lo.rotation_euler = (Vector((0, 0, 0.16)) - lo.location).to_track_quat("-Z", "Y").to_euler()
R2 = bpy.data.lights.new("rand", "AREA"); R2.size = 0.3; R2.energy = 8; R2.color = (1.0, 0.85, 0.7)
ro = bpy.data.objects.new("rand", R2); sc.collection.objects.link(ro)
ro.location = (0.35, -0.45, 0.5); ro.rotation_euler = (Vector((0, 0, 0.2)) - ro.location).to_track_quat("-Z", "Y").to_euler()

# ---------- 3. camera: 100 mm macro, f/5,6, handcamera ----------
camd = bpy.data.cameras.new("cam"); cam = bpy.data.objects.new("cam", camd); sc.collection.objects.link(cam); sc.camera = cam
camd.lens = float(os.environ.get("LENS", "100")); camd.sensor_fit = "VERTICAL"; camd.sensor_height = 36
camd.dof.use_dof = True; camd.dof.aperture_fstop = float(os.environ.get("FSTOP", "5.6")); camd.dof.aperture_blades = 7
camd.clip_start = 0.01; camd.clip_end = 30
rig = bpy.data.objects.new("statief", None); sc.collection.objects.link(rig)   # baan van de camera (door python gezet)
cam.parent = rig; cam.rotation_mode = "XYZ"                                    # camera zelf: alleen de trillende hand
cam.keyframe_insert("rotation_euler", frame=0); cam.keyframe_insert("location", frame=0)
from bpy_extras.anim_utils import action_get_channelbag_for_slot
ad = cam.animation_data
for fc in action_get_channelbag_for_slot(ad.action, ad.action_slot).fcurves:
    n = fc.modifiers.new("NOISE")
    rot = fc.data_path == "rotation_euler"
    n.scale = 26 if rot else 40                          # traag: ademhaling en hand, geen trilling
    n.strength = math.radians(float(os.environ.get("SCHUD", "0.3"))) if rot else 0.0015   # 0,3 graad en 1,5 mm
    n.phase = 3 + fc.array_index * 7 + (0 if rot else 20)
DOEL = Vector((0, 0, 0.235))   # gezicht
def camera_op(f):
    t = f / FPS
    k = zacht(t / 5.0)
    az = math.radians(24 - 10 * k)          # langzaam meedraaien
    d = 1.2 - 0.09 * k                      # en iets dichterbij (push-in); voeten, bureau en ruimte voor tekst blijven
    hoog = 0.12
    pos = Vector((math.sin(az) * d, math.cos(az) * d, hoog))
    doel = Vector((0, 0, 0.19 + 0.01 * k))
    rig.location = pos
    rig.rotation_euler = (doel - pos).to_track_quat("-Z", "Y").to_euler()
    camd.dof.focus_distance = (DOEL - pos).length

# ---------- 4. tijdlijn: pose A, wissel op twos, pose B ----------
A = SCHEEF; B = ZWAAI
def pose_op_f(f):
    f2 = f - (f % 2)                         # figuur op twos: 15 standen per seconde, stop-motion
    t = f2 / FPS
    if t < 2.3: return A
    if t < 2.9: return meng(A, B, zacht((t - 2.3) / 0.6))
    return B

# ---------- 5. render ----------
r = sc.render; r.engine = "CYCLES"; sc.cycles.device = "GPU"
pref = bpy.context.preferences.addons["cycles"].preferences
for typ in ("OPTIX", "CUDA"):
    try:
        pref.compute_device_type = typ; pref.get_devices()
        if any(d.type == typ for d in pref.devices):
            for d in pref.devices: d.use = d.type == typ
            log(f"GPU {typ}"); break
    except TypeError:
        continue
sc.cycles.samples = SAMPLES; sc.cycles.use_denoising = True; sc.cycles.denoiser = "OPTIX"
sc.cycles.max_bounces = 8
r.resolution_x, r.resolution_y, r.resolution_percentage = 1080, 1920, PROC
r.image_settings.file_format = "PNG"
sc.view_settings.view_transform = "AgX"; sc.view_settings.look = os.environ.get("LOOK", "AgX - Medium High Contrast")
r.film_transparent = False
sc.frame_start, sc.frame_end = 0, 149
lijst = [int(x) for x in os.environ["BEELDEN"].split(",")] if os.environ.get("BEELDEN") else range(EERSTE, LAATSTE + 1, STAP)
if os.environ.get("BEWAAR"):
    bpy.ops.wm.save_as_mainfile(filepath=os.environ["BEWAAR"])
for f in lijst:
    sc.frame_set(f)
    zet_pose(pose_op_f(f))
    camera_op(f)
    r.filepath = os.path.join(UIT, f"p{f:04d}.png")
    bpy.ops.render.render(write_still=True)
    log(f"beeld {f}")
log("KLAAR")
