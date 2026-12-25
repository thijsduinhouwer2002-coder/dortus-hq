"""Beeldset Click Together met AvatarSample_G en D. Draait in Blender 5.3 zonder scherm, haalt niets op. Opbouw van stof en licht komt uit x40-touch-beeld/beeld.py.
  blender -b --factory-startup --python-exit-code 1 --python touchset.py -- <houding> <G.glb> <D.glb> <houdingenmap> <uitmap> <proef|proef2|groot> [keus] [schaal] [samples]
houding: een naam uit plan.HOUDING. proef: elk beeld met drie achtergronden en twee uitsneden, klein. proef2: alleen de sfeerbeelden, met beide belichtingen. groot: een keer, in de keus uit plan.KEUS.
De add-on koos de houding (houdingen/*.json, draai van X40). Van ons: licht, achtergrond, en op sfeerbeelden de glimlach, de draai van de hoofden en de blik. zweven = tweede figuur 7,5 cm opzij, nagemaakt."""
import bpy, json, math, os, struct, sys, time
from mathutils import Matrix, Vector
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import plan
A = sys.argv[sys.argv.index("--") + 1:]; HOU, GG, DD, MAP, UIT, SOORT = A[:6]; KEUS = A[6] if len(A) > 6 else ""; GROOT = SOORT == "groot"
if SOORT not in plan.HOUDINGEN or HOU not in plan.HOUDING: sys.exit("onbekend: " + " ".join(A))
SCHAAL = float(A[7]) if len(A) > 7 else {"groot": 1.5, "proef2": .75, "proef": .4}[SOORT]; SMP = int(A[8]) if len(A) > 8 else {"groot": 192, "proef2": 64, "proef": 24}[SOORT]; plan.keus(KEUS); T0 = time.time()
os.makedirs(UIT, exist_ok=True); bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
J = json.load(open(f"{MAP}/{plan.HOUDING[HOU]}.json")); VOLG = [n[0] for n in J["paar"].split("+")]; R, GEZICHT, GLANS = [], [], []


def standen(pad):
    """Namen van de gezichtsstanden uit het bestand. VRoid zet ze bij de primitive, Blender leest ze alleen bij de mesh en noemt ze target_0, target_1 en verder."""
    with open(pad, "rb") as f: k = f.read(20); j = json.loads(f.read(struct.unpack("<I", k[12:16])[0]))
    return next(p["extras"]["targetNames"] for m in j["meshes"] for p in m["primitives"] if p.get("targets"))


for w in VOLG:
    oud = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=os.path.abspath({"G": GG, "D": DD}[w])); nieuw = [o for o in bpy.data.objects if o not in oud]
    r = next(o for o in nieuw if o.type == "ARMATURE"); r.name = w; R.append(r)
    for o in nieuw:
        if o.type == "MESH" and not o.find_armature(): bpy.data.objects.remove(o)                # botvormpjes van de invoer
        elif o.type == "MESH" and o.data.shape_keys:
            N = standen({"G": GG, "D": DD}[w])
            for q in o.data.shape_keys.key_blocks:
                if q.name.startswith("target_"): q.name = N[int(q.name.split("_")[1].split(".")[0])]
                if "Fcl_" in q.name: GEZICHT.append(q)
            print("[set] gezicht", w, o.name, len(o.data.shape_keys.key_blocks) - 1, "standen", flush=True)
for q in plan.LACH:
    if sum(g.name.endswith("Fcl_" + q) for g in GEZICHT) < 2: sys.exit("FOUT: gezichtsstand " + q + " niet bij allebei gevonden; wel: " + ", ".join(k.name for o in bpy.data.objects if o.type == "MESH" and o.data.shape_keys for k in o.data.shape_keys.key_blocks)[:1500])
mat = lambda m: Matrix([m[i:i + 4] for i in range(0, 16, 4)]); P = lambda r, b: r.matrix_world @ r.pose.bones["J_Bip_" + b].head


def zet(b):
    """Houding neerzetten; geeft het vlak van het paar (x naar rechts in beeld, y naar achteren), het midden van de handen en het gezicht rechts daarin."""
    houding = b["houding"]; rust = houding == "rust"
    for k, r in enumerate(R):
        for pb in r.pose.bones: pb.matrix_basis = Matrix()
        r.matrix_world = Matrix.Translation((.70 if k == 0 else -.70, 0, 0)) if rust else mat(J["plek"][k])
        if not rust:
            for naam, m in J["botten"][k].items(): r.pose.bones[naam].matrix_basis = mat(m)
    for q in GEZICHT: q.value = b.get("lach", {}).get(q.name.split("Fcl_")[-1], 0)
    bpy.context.view_layer.update(); d = P(R[1], "C_Hips") - P(R[0], "C_Hips"); d.z = 0; d.normalize(); V = d.cross(Vector((0, 0, 1)))
    teen = P(R[0], "L_ToeBase") - P(R[0], "L_Foot"); teen.z = 0; teen = teen.normalized().dot(V); naast = abs(teen) > .5
    if teen < -.2: V = -V                                                                             # naast elkaar: camera aan de kant waar ze heen kijken
    if b.get("achter"): V = -V
    if "hoofd" in b:
        for r, n, ander in zip(R, VOLG, (d, -d)):
            for bot, m3 in plan.hoofd(b["hoofd"][n], V if naast else ander, ander if naast else V, lambda a, h: Matrix.Rotation(h, 3, Vector(a))):
                pb = r.pose.bones[bot]; m = r.matrix_world @ pb.matrix; h = Matrix.Translation(m.translation); pb.matrix = r.matrix_world.inverted() @ h @ m3.to_4x4() @ h.inverted() @ m; bpy.context.view_layer.update()
    mid = (P(R[0], "C_Hips") + P(R[1], "C_Hips")) / 2; mid.z = 0; x = Vector((0, 0, 1)).cross(V)
    OP = Matrix.Translation(mid) @ Matrix(((x.x, -V.x, 0, 0), (x.y, -V.y, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)))
    ver, X, Y = min(((P(R[0], a + "_Middle1") - P(R[1], b + "_Middle1")).length, a, b) for a in "LR" for b in "LR")
    hand = OP.inverted() @ ((P(R[0], X + "_Middle1") + P(R[1], Y + "_Middle1") + P(R[0], X + "_Hand") + P(R[1], Y + "_Hand")) / 4)
    if houding in ("handhold", "handshake", "highfive") and ver > .16: sys.exit(f"FOUT: handen {ver:.3f} m uit elkaar, houding klopt niet")
    gez = max((OP.inverted() @ P(r, "C_Head") for r in R), key=lambda q: q.x)
    if b.get("zweef"): R[1].matrix_world = Matrix.Translation(d * .075 + V * .02 + Vector((0, 0, .012))) @ R[1].matrix_world; bpy.context.view_layer.update()
    print("[set]", houding, VOLG, "handen", X, Y, round(ver, 3), "midden", [round(q, 3) for q in hand], flush=True); return OP, hand, gez


for m in list(bpy.data.materials):                                                                 # VRoid is "unlit": licht laten meedoen, met een beetje eigen licht zodat het anime blijft
    t = m.node_tree
    for e in [n for n in (t.nodes if t else []) if n.type == "EMISSION"]:
        p = t.nodes.new("ShaderNodeBsdfPrincipled"); p.inputs["Roughness"].default_value = .75; p.inputs["Specular IOR Level"].default_value = .2; GLANS.append((p, any(q in m.name for q in ("FACE", "EYE", "SKIN")))); c = e.inputs["Color"]
        for doel in ("Base Color", "Emission Color"):
            p.inputs[doel].default_value = c.default_value
            if c.is_linked: t.links.new(c.links[0].from_socket, p.inputs[doel])
        for l in list(e.outputs[0].links): t.links.new(p.outputs[0], l.to_socket)
        t.nodes.remove(e)

DECOR = bpy.data.objects.new("decor", None); sc.collection.objects.link(DECOR)


def lamp(naam, plek, doel, maat, watt, kleur):
    l = bpy.data.lights.new(naam, "AREA"); l.shape = "DISK"; l.size = maat; l.energy = watt; l.color = kleur; o = bpy.data.objects.new(naam, l); sc.collection.objects.link(o); o.parent = DECOR; o.visible_camera = False; richt(o, plek, doel); return o


def richt(o, plek, doel): o.location = plek; o.rotation_euler = (Vector(doel) - Vector(plek)).to_track_quat("-Z", "Y").to_euler()


prof = [(-6, 0), (1.2, 0)] + [(1.2 + 3 * math.sin(a), 3 - 3 * math.cos(a)) for a in [math.pi / 2 * i / 48 for i in range(1, 49)]] + [(4.2, 9)]; n = len(prof)      # vloer die in een muur overloopt
me = bpy.data.meshes.new("doek"); me.from_pydata([(x, y, z) for x in (-9, 9) for y, z in prof], [], [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)]); DOEK = bpy.data.objects.new("doek", me); sc.collection.objects.link(DOEK); DOEK.parent = DECOR; me.shade_smooth()
dm = bpy.data.materials.new("doek"); dm.use_nodes = True; DB = dm.node_tree.nodes["Principled BSDF"]; DB.inputs["Roughness"].default_value = .95; me.materials.append(dm)
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; nn = w.node_tree.nodes; BG = nn.get("Background") or nn.new("ShaderNodeBackground"); wo = nn.get("World Output") or nn.new("ShaderNodeOutputWorld"); w.node_tree.links.new(BG.outputs[0], wo.inputs[0])
M = (0, 0, 1.15); LAMP = [lamp(n, (0, -1, 1), M, maat, 1, (1, 1, 1)) for n, maat in (("zon", 1.2), ("vul", 2.4), ("rand", .8), ("hand", .3), ("gezicht", .35))]; GLOED = lamp("gloed", (0, 1.5, 3.4), (0, 3.8, 1.3), 1.4, 130, (1, 1, 1))
cam = bpy.data.cameras.new("cam"); CAM = bpy.data.objects.new("cam", cam); sc.collection.objects.link(CAM); sc.camera = CAM; cam.sensor_fit = "VERTICAL"; cam.sensor_height = 24; cam.clip_start = .01
r = sc.render; r.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = SMP; sc.cycles.use_adaptive_sampling = True; sc.cycles.use_denoising = True; sc.cycles.max_bounces = 5; sc.cycles.transparent_max_bounces = 24
sc.view_settings.view_transform = "Standard"; r.image_settings.file_format = "JPEG"; r.image_settings.quality = 97 if GROOT else 92; r.resolution_percentage = 100
gedaan = 0
for naam in plan.beelden(HOU, SOORT):
    b = plan.BEELD[naam]; OP, hand, gez = zet(b); DECOR.matrix_world = OP; bpy.context.view_layer.update()
    for taak in plan.taken(naam, SOORT, KEUS):
        a, u, lk = taak; k, l, f = plan.ACHTER[a], plan.LICHT[lk], b[u]; DB.inputs["Base Color"].default_value = (*k["doek"], 1); GLOED.data.color = k["gloed"]; GLOED.data.energy = l["gloed"]; BG.inputs[0].default_value = (*k["vul"], 1); BG.inputs[1].default_value = l["wereld"]
        for o, (plek, watt, kleur), doel in zip(LAMP, plan.lampen(l, hand, gez), (M, M, M, hand, gez + Vector((0, 0, .06)))): richt(o, plek, doel); o.data.energy = watt; o.data.color = kleur
        for p, huid in GLANS: p.inputs["Emission Strength"].default_value = l["huid"] if huid else l["stof"]
        doel, plek = plan.camera(f, tuple(hand), (0, 0, 0)); doel, plek = OP @ Vector(doel), OP @ Vector(plek); CAM.location = plek; CAM.rotation_euler = (doel - plek).to_track_quat("-Z", "Y").to_euler(); cam.lens = f["lens"]
        cam.dof.use_dof = True; cam.dof.aperture_fstop = 16 if f["hm"] < .5 else 5.6; cam.dof.focus_distance = (OP @ hand - plek).length
        r.resolution_x, r.resolution_y = (round(q * SCHAAL) for q in b["px"]); r.filepath = os.path.abspath(f"{UIT}/{plan.bestand(naam, SOORT, taak)}"); t = time.time(); bpy.ops.render.render(write_still=True)
        if not os.path.getsize(r.filepath): sys.exit("FOUT: leeg beeld " + r.filepath)
        gedaan += 1; STOP = gedaan >= int(os.environ.get("MAXBEELD", 999)); print("[set] KLAAR", os.path.basename(r.filepath), r.resolution_x, r.resolution_y, f"{time.time() - t:.0f} s", flush=True)
        if STOP: break                                                                              # MAXBEELD=1: alleen om te toetsen
    if STOP: break
print("[set] ALLES", HOU, gedaan, "beelden", f"{time.time() - T0:.0f} s", flush=True)
