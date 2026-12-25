"""3D-beelden voor de film met AvatarSample_G en D (Cycles). Opbouw van stof en licht komt uit x46-touch-set/touchset.py, dat in de cloud is geslaagd
(lampen op ongeveer de helft van die proef, want daar liep het wit dicht).
  blender -b --factory-startup --python-exit-code 1 --python renders.py -- <beelden-hand|beelden-meer|beelden-fout|draai-1..6> <G.glb> <D.glb> <houdingenmap> <uitmap> [schaal 0.25-1] [samples]
De add-on koos de houding (houdingen/*.json, 0.1.4, draai van X40). Van ons: licht, achtergrond, glimlach en bij held, slot en draai de gedraaide hoofden.
zweven en erdoor: het tweede figuur een paar centimeter verschoven. Nagemaakt dus, en dat staat in de film."""
import bpy, json, math, os, sys, time
from mathutils import Matrix, Vector
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import beelden as P_
A = sys.argv[sys.argv.index("--") + 1:]; CODE, GG, DD, MAP, UIT = A[:5]; SCHAAL = float(A[5]) if len(A) > 5 else 1.; SMP = int(A[6]) if len(A) > 6 else 128; T0 = time.time()
DEEL = int(CODE.split("-")[1]) if CODE.startswith("draai-") else 0
if not (CODE in P_.GROEP or 1 <= DEEL <= P_.DELEN): sys.exit("onbekend: " + CODE)
os.makedirs(UIT, exist_ok=True); bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; FIG, LACHEN = {}, []
for w, pad in (("G", GG), ("D", DD)):
    oud = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=os.path.abspath(pad)); nieuw = [o for o in bpy.data.objects if o not in oud]
    r = next(o for o in nieuw if o.type == "ARMATURE"); r.name = w; FIG[w] = r
    for o in nieuw:
        if o.type == "MESH" and not o.find_armature(): bpy.data.objects.remove(o)                # botvormpjes van de invoer
        elif o.type == "MESH" and o.data.shape_keys: LACHEN += [q for q in o.data.shape_keys.key_blocks if q.name.endswith(("BRW_Fun", "MTH_Fun"))]
if not LACHEN: print("[render] LET OP: geen gezichtsstand Fun gevonden", flush=True)
mat = lambda m: Matrix([m[i:i + 4] for i in range(0, 16, 4)]); P = lambda r, b: r.matrix_world @ r.pose.bones["J_Bip_" + b].head


def zet(b):
    """Houding neerzetten; geeft het vlak van het paar (x naar rechts in beeld, y naar achteren) en het midden van de handen daarin."""
    rust = b["houding"] == "rust"; J = json.load(open(f"{MAP}/{P_.HOUDING['handhold' if rust else b['houding']]}.json")); R = [FIG[n[0]] for n in J["paar"].split("+")]
    for k, r in enumerate(R):
        for pb in r.pose.bones: pb.matrix_basis = Matrix()
        r.matrix_world = Matrix.Translation((.70 if k == 0 else -.70, 0, 0)) if rust else mat(J["plek"][k])
        if not rust:
            for naam, m in J["botten"][k].items(): r.pose.bones[naam].matrix_basis = mat(m)
    for q in LACHEN: q.value = b["lach"]
    bpy.context.view_layer.update(); d = P(R[1], "C_Hips") - P(R[0], "C_Hips"); d.z = 0; d.normalize(); V = d.cross(Vector((0, 0, 1)))
    if (P(R[0], "L_ToeBase") - P(R[0], "L_Foot")).dot(V) < -.03: V = -V                           # naast elkaar: camera aan de kant waar ze heen kijken
    if b.get("achter"): V = -V
    if b["kijkaan"]:
        for r, doel in zip(R, (d, -d)):
            a = math.radians(b["kijkaan"]) * (1 if V.cross(doel).z > 0 else -1)
            for bot, deel in (("C_Neck", .4), ("C_Head", .6)):
                pb = r.pose.bones["J_Bip_" + bot]; m = r.matrix_world @ pb.matrix; h = Matrix.Translation(m.translation); pb.matrix = r.matrix_world.inverted() @ h @ Matrix.Rotation(a * deel, 4, "Z") @ h.inverted() @ m; bpy.context.view_layer.update()
    mid = (P(R[0], "C_Hips") + P(R[1], "C_Hips")) / 2; mid.z = 0; x = Vector((0, 0, 1)).cross(V)
    OP = Matrix.Translation(mid) @ Matrix(((x.x, -V.x, 0, 0), (x.y, -V.y, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)))
    ver, X, Y = min(((P(R[0], a + "_Middle1") - P(R[1], c + "_Middle1")).length, a, c) for a in "LR" for c in "LR")
    hand = OP.inverted() @ ((P(R[0], X + "_Middle1") + P(R[1], Y + "_Middle1") + P(R[0], X + "_Hand") + P(R[1], Y + "_Hand")) / 4)
    if b["houding"] in ("handhold", "handshake", "highfive") and ver > .16: sys.exit(f"FOUT: handen {ver:.3f} m uit elkaar, houding klopt niet")
    if "schuif" in b:
        s = b["schuif"]; R[1].matrix_world = Matrix.Translation(d * s[0] + V * s[1] + Vector((0, 0, s[2]))) @ R[1].matrix_world; bpy.context.view_layer.update()
    print("[render]", b["houding"], "handen", X, Y, round(ver, 3), "midden", [round(q, 3) for q in hand], flush=True); return OP, hand


for m in list(bpy.data.materials):                                                                 # VRoid is "unlit": licht laten meedoen, met een beetje eigen licht zodat het anime blijft
    t = m.node_tree
    for e in [n for n in (t.nodes if t else []) if n.type == "EMISSION"]:
        p = t.nodes.new("ShaderNodeBsdfPrincipled"); p.inputs["Roughness"].default_value = .75; p.inputs["Specular IOR Level"].default_value = .2; p.inputs["Emission Strength"].default_value = .10 if any(q in m.name for q in ("FACE", "EYE", "SKIN")) else .04; c = e.inputs["Color"]
        for doel in ("Base Color", "Emission Color"):
            p.inputs[doel].default_value = c.default_value
            if c.is_linked: t.links.new(c.links[0].from_socket, p.inputs[doel])
        for l in list(e.outputs[0].links): t.links.new(p.outputs[0], l.to_socket)
        t.nodes.remove(e)
DECOR = bpy.data.objects.new("decor", None); sc.collection.objects.link(DECOR)


def richt(o, plek, doel): o.location = plek; o.rotation_euler = (Vector(doel) - Vector(plek)).to_track_quat("-Z", "Y").to_euler()


def lamp(naam, plek, doel, maat, watt, kleur):
    l = bpy.data.lights.new(naam, "AREA"); l.shape = "DISK"; l.size = maat; l.energy = watt; l.color = kleur; o = bpy.data.objects.new(naam, l); sc.collection.objects.link(o); o.parent = DECOR; o.visible_camera = False; richt(o, plek, doel); return o


prof = [(-6, 0), (1.2, 0)] + [(1.2 + 3 * math.sin(a), 3 - 3 * math.cos(a)) for a in [math.pi / 2 * i / 48 for i in range(1, 49)]] + [(4.2, 9)]; n = len(prof)      # vloer die in een muur overloopt
me = bpy.data.meshes.new("doek"); me.from_pydata([(x, y, z) for x in (-9, 9) for y, z in prof], [], [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)]); DOEK = bpy.data.objects.new("doek", me); sc.collection.objects.link(DOEK); DOEK.parent = DECOR; me.shade_smooth()
dm = bpy.data.materials.new("doek"); dm.use_nodes = True; DB = dm.node_tree.nodes["Principled BSDF"]; DB.inputs["Roughness"].default_value = .95; DB.inputs["Base Color"].default_value = (*P_.DOEK["doek"], 1); me.materials.append(dm)
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; nn = w.node_tree.nodes; BG = nn.get("Background") or nn.new("ShaderNodeBackground"); wo = nn.get("World Output") or nn.new("ShaderNodeOutputWorld"); w.node_tree.links.new(BG.outputs[0], wo.inputs[0]); BG.inputs[0].default_value = (*P_.DOEK["vul"], 1); BG.inputs[1].default_value = .24
M = (0, 0, 1.15); lamp("zon", (2.3, -2.9, 3.0), M, 1.2, 74, (1, .88, .74)); lamp("vul", (-2.8, -2.8, 1.6), M, 2.4, 26, (1, .84, .78)); lamp("rand", (-1.9, 1.4, 2.7), M, .8, 42, (1, .74, .50)); lamp("gloed", (0, 1.5, 3.4), (0, 3.8, 1.3), 1.4, 130, P_.DOEK["gloed"]); HL = lamp("hand", (.1, -1, 1), (0, 0, .9), .3, 1.2, (1, .84, .66))
cam = bpy.data.cameras.new("cam"); CAM = bpy.data.objects.new("cam", cam); sc.collection.objects.link(CAM); sc.camera = CAM; cam.sensor_fit = "VERTICAL"; cam.sensor_height = 24; cam.clip_start = .01
r = sc.render; r.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = SMP; sc.cycles.use_adaptive_sampling = True; sc.cycles.use_denoising = True; sc.cycles.max_bounces = 5; sc.cycles.transparent_max_bounces = 24; r.use_persistent_data = bool(DEEL)
sc.view_settings.view_transform = "Standard"; r.image_settings.file_format = "JPEG"; r.image_settings.quality = 95; r.resolution_x, r.resolution_y, r.resolution_percentage = 1920, 1080, round(100 * SCHAAL)


def schiet(k, OP, hand, pad):
    doel, plek = P_.camera(k, tuple(hand)); doel, plek = OP @ Vector(doel), OP @ Vector(plek); CAM.location = plek; CAM.rotation_euler = (doel - plek).to_track_quat("-Z", "Y").to_euler(); cam.lens = k["lens"]
    r.filepath = os.path.abspath(pad); t = time.time(); bpy.ops.render.render(write_still=True)
    if not os.path.getsize(r.filepath): sys.exit("FOUT: leeg beeld " + pad)
    print("[render] KLAAR", os.path.basename(pad), f"{time.time() - t:.0f} s", flush=True)


def licht(OP, hand): DECOR.matrix_world = OP; richt(HL, (hand.x + .12, hand.y - 1., hand.z + .3), hand); bpy.context.view_layer.update()


if DEEL:
    OP, hand = zet(P_.DRAAI); licht(OP, hand); os.makedirs(f"{UIT}/draai", exist_ok=True); per = P_.N_DRAAI // P_.DELEN; taken = range((DEEL - 1) * per, DEEL * per)
    for i in taken: schiet(P_.tussen(i, tuple(hand)), OP, hand, f"{UIT}/draai/{i:06d}.jpg")
else:
    taken = P_.GROEP[CODE]
    for naam in taken: OP, hand = zet(P_.B[naam]); licht(OP, hand); schiet(P_.B[naam]["k"], OP, hand, f"{UIT}/{naam}.jpg")
print("[render] ALLES", CODE, len(taken), "beelden", f"{time.time() - T0:.0f} s", flush=True)
