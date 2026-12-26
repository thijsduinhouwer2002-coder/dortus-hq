"""Beelden Click Together met AvatarSample_G en D (VRoid, CC0). Draait zonder scherm, haalt niets op.
  blender -b --factory-startup --python-exit-code 1 --python beeld.py -- <WAT> <G.glb> <D.glb> <houding.json> <uitmap> [schaal 0.1-2] [samples] [bewaar.blend]
WAT is een lijst met komma's: held (1280x720), vierkant (1200x1200), heel (1200x630), raken en zweven (handen dichtbij, 800x800). KIJK=1 geeft snel EEVEE. DOEK=r,g,b achtergrond, HOEK camerahoek, LACH 0-1.
zweven schuift het tweede figuur 7,5 cm opzij: een nagemaakte "voor", geen uitkomst van de add-on."""
import bpy, json, math, os, sys
from mathutils import Matrix, Vector
A = sys.argv[sys.argv.index("--") + 1:]; WAT, GG, DD, HOU, UIT = A[:5]; SCHAAL = float(A[5]) if len(A) > 5 else 1.; SMP = int(A[6]) if len(A) > 6 else 256; BEWAAR = A[7] if len(A) > 7 else None
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; J = json.load(open(HOU)); R = []; LACH = float(os.environ.get("LACH", ".9"))
paden = {"G": GG, "D": DD}; volg = [n[0] for n in J["paar"].split("+")]                                  # "G.glb+D.glb": eerste en tweede figuur
for k, w in enumerate(volg):
    oud = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=os.path.abspath(paden[w])); nieuw = [o for o in bpy.data.objects if o not in oud]
    r = next(o for o in nieuw if o.type == "ARMATURE"); r.name = w; R.append(r); r.matrix_world = Matrix([J["plek"][k][i:i + 4] for i in range(0, 16, 4)])
    for naam, m in J["botten"][k].items(): r.pose.bones[naam].matrix_basis = Matrix([m[i:i + 4] for i in range(0, 16, 4)])
    for o in nieuw:
        if o.type == "MESH" and not o.find_armature(): bpy.data.objects.remove(o); continue                 # botvormpjes van de invoer
        if o.type == "MESH" and o.data.shape_keys:
            for q in o.data.shape_keys.key_blocks:
                if q.name.endswith("ALL_Fun"): q.value = LACH                                                # vriendelijk gezicht: alleen voor het beeld
bpy.context.view_layer.update(); V = {w: r for w, r in zip(volg, R)}
P = lambda r, b: r.matrix_world @ r.pose.bones["J_Bip_" + b].head


def stof(naam, kleur, ruw=.6):
    m = bpy.data.materials.new(naam); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value = (*kleur, 1); b.inputs["Roughness"].default_value = ruw; return m


for m in list(bpy.data.materials):                                                                         # VRoid is "unlit": licht laten meedoen, met een beetje eigen licht zodat het anime blijft
    t = m.node_tree
    for e in [n for n in (t.nodes if t else []) if n.type == "EMISSION"]:
        p = t.nodes.new("ShaderNodeBsdfPrincipled"); p.inputs["Roughness"].default_value = .75; p.inputs["Specular IOR Level"].default_value = .2; p.inputs["Emission Strength"].default_value = .16 if "FACE" in m.name or "EYE" in m.name or "SKIN" in m.name else .07
        c = e.inputs["Color"]
        for doel in ("Base Color", "Emission Color"):
            p.inputs[doel].default_value = c.default_value
            if c.is_linked: t.links.new(c.links[0].from_socket, p.inputs[doel])
        for l in list(e.outputs[0].links): t.links.new(p.outputs[0], l.to_socket)
        t.nodes.remove(e)

d = P(R[1], "C_Hips") - P(R[0], "C_Hips"); d.z = 0; d.normalize(); VOOR = d.cross(Vector((0, 0, 1)))        # langs het paar; voor is de kant waar ze heen kijken
if (P(R[0], "L_ToeBase") - P(R[0], "L_Foot")).dot(VOOR) < 0: VOOR = -VOOR
paren = [((P(R[0], x + "_Middle1") - P(R[1], y + "_Middle1")).length, x, y) for x in "LR" for y in "LR"]; _, X, Y = min(paren)
HAND = lambda: (P(R[0], X + "_Middle1") + P(R[1], Y + "_Middle1") + P(R[0], X + "_Hand") + P(R[1], Y + "_Hand")) / 4
MID = (P(R[0], "C_Hips") + P(R[1], "C_Hips")) / 2; MID.z = 0; hand = HAND().copy(); TOP = max(P(r, "C_Head").z for r in R) + .24
print("[beeld]", WAT, volg, "handen", X, Y, "top", round(TOP, 3), flush=True)
def zweef(): R[1].matrix_world = Matrix.Translation(d * .075 + VOOR * .02 + Vector((0, 0, .012))) @ R[1].matrix_world; bpy.context.view_layer.update()


def lamp(naam, plek, doel, maat, watt, kleur):
    l = bpy.data.lights.new(naam, "AREA"); l.shape = "DISK"; l.size = maat; l.energy = watt; l.color = kleur; o = bpy.data.objects.new(naam, l); sc.collection.objects.link(o); o.location = plek; o.rotation_euler = (doel - plek).to_track_quat("-Z", "Y").to_euler(); return o


# naadloze warme achtergrond: vloer die in een muur overloopt, zachte zon van opzij
OP = Matrix.Translation(MID) @ Matrix((( d.x, -VOOR.x, 0, 0), (d.y, -VOOR.y, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)))    # x langs het paar, y naar achteren, z omhoog
prof = [(-6, 0), (1.2, 0)] + [(1.2 + 3 * math.sin(a), 3 - 3 * math.cos(a)) for a in [math.pi / 2 * i / 48 for i in range(1, 49)]] + [(4.2, 9)]
me = bpy.data.meshes.new("doek"); n = len(prof); me.from_pydata([(x, y, z) for x in (-9, 9) for y, z in prof], [], [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)]); o = bpy.data.objects.new("doek", me); sc.collection.objects.link(o); o.matrix_world = OP; me.materials.append(stof("doek", tuple(float(q) for q in os.environ.get("DOEK", ".36,.17,.20").split(",")), .95)); me.shade_smooth()
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; nn = w.node_tree.nodes; bg = nn.get("Background") or nn.new("ShaderNodeBackground"); wo = nn.get("World Output") or nn.new("ShaderNodeOutputWorld"); w.node_tree.links.new(bg.outputs[0], wo.inputs[0]); bg.inputs[0].default_value = (1., .80, .66, 1); bg.inputs[1].default_value = .42
M = OP @ Vector((0, 0, 1.15)); lamp("zon", OP @ Vector((2.3, -2.9, 3.0)), M, 1.2, 125, (1, .86, .70)); lamp("vul", OP @ Vector((-2.8, -2.8, 1.6)), M, 2.4, 26, (1, .80, .74)); lamp("rand", OP @ Vector((-1.9, 1.4, 2.7)), M, .8, 95, (1, .72, .48)); lamp("gloed", OP @ Vector((0, 1.5, 3.4)), OP @ Vector((0, 3.8, 1.3)), 1.4, 130, (1, .70, .42))
cam = bpy.data.cameras.new("cam"); C = bpy.data.objects.new("cam", cam); sc.collection.objects.link(C); sc.camera = C


def kijk(doel, hoek, hoog, ver, lens, fstop, scherp):
    a, e = math.radians(hoek), math.radians(hoog); r = OP.to_3x3() @ Vector((math.sin(a) * math.cos(e), -math.cos(a) * math.cos(e), math.sin(e))); C.location = doel + r * ver; C.rotation_euler = (-r).to_track_quat("-Z", "Y").to_euler(); cam.lens = lens; cam.clip_start = .01; cam.dof.use_dof = True; cam.dof.aperture_fstop = fstop; cam.dof.focus_distance = (scherp - C.location).length


HOEK = float(os.environ.get("HOEK", "4"))
r = sc.render; r.use_persistent_data = False; sc.view_settings.view_transform = "Standard"; r.image_settings.file_format = "JPEG"; r.image_settings.quality = 95; r.resolution_percentage = round(100 * SCHAAL)
if os.environ.get("KIJK"): r.engine = "BLENDER_EEVEE"; sc.eevee.taa_render_samples = 16
else: r.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = SMP; sc.cycles.use_adaptive_sampling = True; sc.cycles.use_denoising = True; sc.cycles.max_bounces = 5; sc.cycles.transparent_max_bounces = 24
for wat in sorted(WAT.split(","), key=lambda x: x == "zweven"):                                             # zweven als laatste, die verschuift een figuur
    if wat == "zweven": zweef()
    if wat == "held": W, H = 1280, 720; kijk(MID + Vector((0, 0, TOP - .50)), HOEK, 2, 4.6, 80, 5.6, hand)
    elif wat == "vierkant": W, H = 1200, 1200; kijk(MID + Vector((0, 0, TOP - .72)), HOEK, 2, 4.6, 105, 5.6, hand)
    elif wat == "heel": W, H = 1200, 630; kijk(MID + Vector((0, 0, TOP / 2)), HOEK, 3, 5.6, 55, 8, hand)
    elif wat in ("raken", "zweven"): W = H = 800; kijk(hand + Vector((0, 0, .03)), float(os.environ.get("HANDHOEK", "10")), 6, .82, 85, 16, hand)
    else: sys.exit("onbekend: " + wat)
    r.resolution_x, r.resolution_y = W, H; r.filepath = os.path.abspath(f"{UIT}/{wat}.jpg"); bpy.ops.render.render(write_still=True); print("[beeld] KLAAR", r.filepath, flush=True)
    if BEWAAR and wat != "zweven": bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(BEWAAR), compress=True)
