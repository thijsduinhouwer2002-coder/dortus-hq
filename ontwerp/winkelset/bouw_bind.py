"""Click Bind, voor en na, voor bind-voor en bind-na uit reeks.json: AvatarSample_G (CC0), twee gelijke kopieën zonder gewichten, zelfde houding.
Voor: Blenders eigen Ctrl+P, With Automatic Weights. Na: de echte knop Bind to rig (object.click_bind) uit de zip. De dunne staafjes zijn de armbotten,
zodat je ziet waar de rig staat; ze zitten in beide beelden. Maakt twee blends die atelier.py in dezelfde kamer rendert.
mkdir -p <map>/bl_bind; BLENDER_USER_RESOURCES=<map>/bl_bind blender -b --factory-startup --python-exit-code 1 --python bouw_bind.py -- <click_bind.zip> <avatar.glb> <uitmap>
Schrijft <uitmap>/bind-voor.blend, bind-na.blend en bind-meting.json. De eigen gewichten van de avatar zijn de maatstaf. Is het verschil niet letterlijk
te zien, of volgt Click Bind de rig niet goed, dan stopt het zonder blends (FORCEER=1 slaat toch op, alleen om te kijken).
Omgeving: HEUR=TEMPERANCE (zoals de bestaande winkelbeelden) of BLENDER (standaardimport) · OP=25 BUIG=60 (zwaaiarm) · NEER=50 (andere arm)"""
import bpy, sys, os, json, math, struct, tomllib
import numpy as np
from mathutils import Matrix, Vector
ARG = sys.argv[sys.argv.index("--") + 1:]; ZIP, GLB, UIT = ARG[:3]; VERSIE = os.environ.get("CB_VERSIE", "0.2.3")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import kleur_vroid as KV
G = lambda n, s: float(os.environ.get(n, s))
def log(t): print(f"[bind] {t}", flush=True)
def stop(t): log("FOUT " + t); sys.stdout.flush(); os._exit(1)
if not os.environ.get("BLENDER_USER_RESOURCES"): stop("zet BLENDER_USER_RESOURCES op een eigen map (bl_bind)")
MAN = os.path.join(bpy.utils.user_resource("EXTENSIONS"), "user_default", "click_bind", "blender_manifest.toml")
if "click_bind" not in dir(bpy.ops.object): bpy.ops.extensions.package_install_files(filepath=ZIP, repo="user_default", enable_on_install=True)
with open(MAN, "rb") as f: man = tomllib.load(f)
if man["version"] != VERSIE or "click_bind" not in dir(bpy.ops.object): stop(f"niet Click Bind {VERSIE}: {man['version']}")
sc = bpy.context.scene
for o in list(bpy.data.objects): bpy.data.objects.remove(o)
bpy.ops.import_scene.gltf(filepath=GLB, bone_heuristic=os.environ.get("HEUR", "TEMPERANCE"))
rig = max((o for o in sc.objects if o.type == "ARMATURE"), key=lambda a: len(a.data.bones)); rig.animation_data_clear(); rig.data.pose_position = "POSE"
eigen = [o for o in sc.objects if o.type == "MESH" and any(m.type == "ARMATURE" and m.object == rig for m in o.modifiers)]
for o in [o for o in sc.objects if o.type == "MESH" and o not in eigen]: bpy.data.objects.remove(o)
for pb in rig.pose.bones: pb.matrix_basis = Matrix()
for o in eigen:
    if o.data.shape_keys: o.shape_key_clear()
bpy.context.view_layer.update(); botten = {b.name for b in rig.data.bones if b.use_deform}

# ---------- twee kopieën zonder gewichten ----------
def kopie():
    a = rig.copy(); a.data = rig.data.copy(); sc.collection.objects.link(a); ms = []
    for o in eigen:
        n = o.copy(); n.data = o.data.copy(); sc.collection.objects.link(n); mw = o.matrix_world.copy(); n.parent = None; n.matrix_world = mw
        for m in [m for m in n.modifiers if m.type == "ARMATURE"]: n.modifiers.remove(m)
        n.vertex_groups.clear(); ms.append(n)
    return a, ms
def kies(actief, ook):
    for o in bpy.context.view_layer.objects:
        if o is not None: o.select_set(False)
    for o in (actief, *ook): o.select_set(True)
    bpy.context.view_layer.objects.active = actief
def leeg(ms):
    n = 0
    for o in ms: idx = {g.index for g in o.vertex_groups if g.name in botten}; n += sum(1 for v in o.data.vertices if sum(g.weight for g in v.groups if g.group in idx) <= 1e-6)
    return n
voor, na = kopie(), kopie(); bpy.context.view_layer.update(); PUNTEN = sum(len(o.data.vertices) for o in eigen)
kies(voor[0], voor[1]); log("hieronder staat wat Blender zelf bij Automatic Weights meldt:")
try: ctrlp = str(bpy.ops.object.parent_set(type="ARMATURE_AUTO"))
except RuntimeError as e: ctrlp = str(e).strip()
kies(na[0], na[1]); knop = bpy.ops.object.click_bind(); melding = str(bpy.context.window_manager.get("click_bind_last"))
if "FINISHED" not in knop: stop(f"Click Bind: {knop} {melding}")
log(f"Automatic Weights: {ctrlp}, {leeg(voor[1])} van {PUNTEN} punten zonder gewicht, per mesh " + ", ".join(f"{o.name} {leeg([o])}/{len(o.data.vertices)}" for o in voor[1])); log(f"Click Bind {man['version']}: {melding}, {leeg(na[1])} zonder gewicht")

# ---------- houding: rechterarm zwaait, linkerarm omlaag. Op alle drie de rigs dezelfde bewegingen ----------
def keten(a, z):
    """[bovenarm, onderarm, hand] op naam (VRoid: J_Bip_L_UpperArm)."""
    uit = []
    for deel in ("UpperArm", "LowerArm", "Hand"):
        b = [b for b in a.data.bones if b.name.endswith(f"_{z}_{deel}") and not b.name.startswith("J_Sec_")]   # J_Sec = mouw- en rokbotten (D heeft die)
        if len(b) != 1: stop(f"bot {z} {deel}: {[x.name for x in b]}")
        uit.append(b[0].name)
    return uit
def draai(a, naam, volgende, graden):
    """Draait in het vooraanzicht (om wereld-Y) om de kop van het bot; plus is omhoog."""
    bpy.context.view_layer.update(); mw = a.matrix_world; pb = a.pose.bones[naam]; k = mw @ pb.head; uit = (mw @ a.pose.bones[volgende].head) - k
    kant = 1 if uit.x > 0 else -1; R = Matrix.Translation(k) @ Matrix.Rotation(math.radians(-kant * graden), 4, "Y") @ Matrix.Translation(-k)
    pb.matrix = mw.inverted() @ R @ mw @ pb.matrix; bpy.context.view_layer.update()
def poseer(a):
    r, l = keten(a, "R"), keten(a, "L")
    draai(a, r[0], r[1], G("OP", 25)); draai(a, r[1], r[2], G("BUIG", 60)); draai(a, l[0], l[1], -G("NEER", 50)); draai(a, l[1], l[2], -G("NEER", 50) * 0.2)
def plek(ms):
    dg = bpy.context.evaluated_depsgraph_get(); uit = []
    for o in ms:
        e = o.evaluated_get(dg); me = e.to_mesh(); c = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get("co", c); m = np.array(o.matrix_world); uit.append(c.reshape(-1, 3) @ m[:3, :3].T + m[:3, 3]); e.to_mesh_clear()
    return np.concatenate(uit)
RUST = plek(eigen); H = float(np.ptp(RUST[:, 2])); MIDDEN = [float((RUST[:, i].min() + RUST[:, i].max()) / 2) for i in (0, 1)]; Z0 = float(RUST[:, 2].min())
for a in (rig, voor[0], na[0]): poseer(a)
hand = [a.matrix_world @ a.pose.bones[keten(a, "R")[2]].head for a in (rig, voor[0], na[0])]
if max((h - hand[0]).length for h in hand) > 1e-3 * H: stop("de drie rigs staan niet gelijk")
E, V, N = plek(eigen), plek(voor[1]), plek(na[1]); weg = np.linalg.norm(E - RUST, axis=1) / H; hoort = weg > 0.05   # punten die bij de avatar zelf duidelijk meebewegen
af = lambda P: np.linalg.norm(P - E, axis=1) / H
meting = dict(model=os.path.basename(GLB), blender=bpy.app.version_string, click_bind=man["version"], bot_import=os.environ.get("HEUR", "TEMPERANCE"), punten=PUNTEN, automatic_weights=dict(operator=ctrlp, leeg=leeg(voor[1])),
    knop=dict(melding=melding, leeg=leeg(na[1])), bewegen_mee=int(hoort.sum()), voor_blijft_achter=round(float((np.linalg.norm(V - RUST, axis=1)[hoort] / H < 0.01).mean()), 3),
    **{f"{n}_afwijking": dict(gemiddeld=round(float(af(P)[hoort].mean()), 4), p95=round(float(np.percentile(af(P), 95)), 4), grootst=round(float(af(P).max()), 4)) for n, P in (("voor", V), ("na", N))})
zichtbaar, volgt = meting["voor_afwijking"]["gemiddeld"] > 0.08, meting["na_afwijking"]["p95"] < 0.05 and meting["na_afwijking"]["grootst"] < 0.15 and meting["knop"]["leeg"] == 0
meting.update(verschil_zichtbaar=bool(zichtbaar), click_bind_volgt=bool(volgt)); os.makedirs(UIT, exist_ok=True)
with open(os.path.join(UIT, "bind-meting.json"), "w", encoding="utf-8") as f: json.dump(meting, f, indent=1, ensure_ascii=False)
log("meting " + json.dumps(meting, ensure_ascii=False))
if not (zichtbaar and volgt) and os.environ.get("FORCEER") != "1": stop(f"niet bruikbaar: verschil zichtbaar {zichtbaar}, Click Bind volgt de rig {volgt}")

# ---------- naar de kamer van atelier.py: stoffen, staafjes en één stil object per beeld ----------
with open(GLB, "rb") as f: f.seek(12); n = struct.unpack("<I", f.read(4))[0]; f.read(4); ALFA = {m["name"]: m.get("alphaMode", "OPAQUE") for m in json.loads(f.read(n))["materials"]}
STOF = {}
def stof(m):
    if m.name in STOF: return STOF[m.name]
    _p, tint, im = KV._beeld(m); s = bpy.data.materials.new("vroid_" + m.name); s.use_nodes = True; nt = s.node_tree; b = nt.nodes["Principled BSDF"]; b.inputs["Roughness"].default_value = 0.6; b.inputs["Specular IOR Level"].default_value = 0.25
    if im is None: b.inputs["Base Color"].default_value = (*tint, 1)
    else:
        t = nt.nodes.new("ShaderNodeTexImage"); t.image = im; k = nt.nodes.new("ShaderNodeMix"); k.data_type, k.blend_type = "RGBA", "MULTIPLY"; k.inputs[0].default_value = 1; k.inputs[7].default_value = (*tint, 1)
        nt.links.new(t.outputs["Color"], k.inputs[6]); nt.links.new(k.outputs[2], b.inputs["Base Color"]); soort = ALFA.get(m.name, "OPAQUE")
        if soort == "BLEND": nt.links.new(t.outputs["Alpha"], b.inputs["Alpha"])
        elif soort == "MASK": g = nt.nodes.new("ShaderNodeMath"); g.operation = "GREATER_THAN"; g.inputs[1].default_value = 0.5; nt.links.new(t.outputs["Alpha"], g.inputs[0]); nt.links.new(g.outputs[0], b.inputs["Alpha"])
    STOF[m.name] = s; return s
def staafjes(a):
    r = 0.008 * H; vs, fs, seg = [], [], 16; mw = a.matrix_world
    for z in ("R", "L"):
        ks = keten(a, z); pb = a.pose.bones; pts = [mw @ pb[k].head for k in ks]; pts.append(pts[2] + (pts[2] - pts[1]) * 0.35)   # laatste stukje: de hand
        for p, q in zip(pts, pts[1:]):
            d = (q - p).normalized(); u = d.orthogonal().normalized(); w = d.cross(u); b = len(vs)
            for c, s_ in ((p, 1.0), (q, 0.8)): vs += [c + (u * math.cos(2 * math.pi * i / seg) + w * math.sin(2 * math.pi * i / seg)) * r * s_ for i in range(seg)]
            fs += [(b + i, b + (i + 1) % seg, b + seg + (i + 1) % seg, b + seg + i) for i in range(seg)] + [tuple(range(b + seg - 1, b - 1, -1)), tuple(range(b + seg, b + 2 * seg))]
    me = bpy.data.meshes.new("staafjes"); me.from_pydata(vs, [], fs); m = bpy.data.materials.get("vroid_rig")
    if m is None:
        m = bpy.data.materials.new("vroid_rig"); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]; k = (*(float(x) for x in KV.lin((1.0, 0.69, 0.125))), 1)
        b.inputs["Base Color"].default_value = k; b.inputs["Emission Color"].default_value = k; b.inputs["Emission Strength"].default_value = 0.6; b.inputs["Roughness"].default_value = 0.4
    me.materials.append(m); o = bpy.data.objects.new("staafjes", me); sc.collection.objects.link(o); return o
def stil(naam, a, ms):
    dg = bpy.context.evaluated_depsgraph_get(); uit = []
    for o in ms:
        me = bpy.data.meshes.new_from_object(o.evaluated_get(dg), preserve_all_data_layers=True, depsgraph=dg); me.transform(o.matrix_world)
        for i, m in enumerate(o.data.materials): me.materials[i] = stof(m)
        me.uv_layers[0].name = "uv"; n = bpy.data.objects.new(naam, me); sc.collection.objects.link(n); uit.append(n)
    s = staafjes(a); s.data.uv_layers.new(name="uv"); uit.append(s); kies(uit[0], uit[1:]); bpy.ops.object.join(); o = bpy.context.view_layer.objects.active; o.vertex_groups.clear(); return o
beelden = {n: stil(n, a, ms) for n, (a, ms) in (("bind-voor", voor), ("bind-na", na))}
for o in list(bpy.data.objects):
    if o not in beelden.values(): bpy.data.objects.remove(o, do_unlink=True)
sc["atelier_kader"] = [*MIDDEN, Z0, H]   # atelier: zelfde maat en plek in beide beelden, hoe hoog de arm ook gaat
for n, o in beelden.items():
    ander = next(x for x in beelden.values() if x is not o); sc.collection.objects.unlink(ander); o.name = o.data.name = "G torso"; o["cj_figuur"] = "G"   # atelier leest dit als één deel, zonder gewrichten
    bpy.context.view_layer.update(); bpy.ops.wm.save_as_mainfile(filepath=os.path.join(UIT, n + ".blend"), compress=True, copy=True); del o["cj_figuur"]; o.name = n; sc.collection.objects.link(ander)
log("KLAAR")
