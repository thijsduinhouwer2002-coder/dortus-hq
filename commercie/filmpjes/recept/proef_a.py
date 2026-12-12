"""Proef volgens spec A "Pose voor pose" (commercie/concurrentie/2026-12-12-video.md): figuur van 15 cm op een snijmat met
cm-raster, eiken bureau, mok, toetsenbord half in beeld, 50 mm, handcamera, stop-motion op ±10 standen per seconde.
blender -b figuur-150.blend --python proef_a.py -- <uitmap> [eerste] [laatste] [stap] [schaal%]
Omgeving: ASSETS=<poly haven-map>  SAMPLES=96  BEELDEN=0,60 (alleen deze)  RX=1080 RY=1920 (ook 1080x1350 voor een still)
Materiaal en kleur komen uit proef.py (zelfde PLA, zelfde kleurregels); alleen tafereel, camera en tijdlijn verschillen.
Niet voor publicatie (Thijs 12 dec: geen video's tot we zeker weten hoe het goed moet)."""
import os, sys, math
import bpy
from mathutils import Vector, Matrix

HIER = os.path.dirname(os.path.abspath(__file__))
_bron = open(os.path.join(HIER, "proef.py"), encoding="utf-8").read()
exec(_bron[:_bron.index("# ---------- 2. tafereel")])     # figuur_kern + kleuren + PLA

# ---------- tafereel ----------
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

def mat_effen(naam, hexkleur, ruw):
    m = bpy.data.materials.new(naam); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*srgb(hexkleur), 1); b.inputs["Roughness"].default_value = ruw
    return m

# eiken bureau (Poly Haven oak_veneer_01), blad 2 cm onder de mat
bpy.ops.mesh.primitive_plane_add(size=2.0, location=(0, -0.4, -0.002))
blad = bpy.context.active_object; blad.name = "bureau"; blad.data.materials.append(pbr("eiken", "oak_veneer_01", 1.5))

# groene snijmat met cm-raster: lijnen om de 10 mm, dikker om de 50 mm, bovenkant op z = 0
def mat_snijmat():
    m = bpy.data.materials.new("snijmat"); m.use_nodes = True; nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    tc = nt.nodes.new("ShaderNodeTexCoord"); sep = nt.nodes.new("ShaderNodeSeparateXYZ"); nt.links.new(tc.outputs["Object"], sep.inputs[0])
    def lijn(stap, dikte):
        uit = None
        for as_ in ("X", "Y"):
            pp = nt.nodes.new("ShaderNodeMath"); pp.operation = "PINGPONG"; pp.inputs[1].default_value = stap / 2
            nt.links.new(sep.outputs[as_], pp.inputs[0])
            lt = nt.nodes.new("ShaderNodeMath"); lt.operation = "LESS_THAN"; lt.inputs[1].default_value = dikte
            nt.links.new(pp.outputs[0], lt.inputs[0])
            if uit is None: uit = lt
            else:
                mx = nt.nodes.new("ShaderNodeMath"); mx.operation = "MAXIMUM"
                nt.links.new(uit.outputs[0], mx.inputs[0]); nt.links.new(lt.outputs[0], mx.inputs[1]); uit = mx
        return uit
    fijn, grof = lijn(0.01, 0.00025), lijn(0.05, 0.0005)
    mx = nt.nodes.new("ShaderNodeMath"); mx.operation = "MULTIPLY_ADD"; mx.use_clamp = True
    nt.links.new(fijn.outputs[0], mx.inputs[0]); mx.inputs[1].default_value = 0.55; nt.links.new(grof.outputs[0], mx.inputs[2])
    mi = nt.nodes.new("ShaderNodeMix"); mi.data_type = "RGBA"; nt.links.new(mx.outputs[0], mi.inputs["Factor"])
    mi.inputs[6].default_value = (*srgb("#2F6B57"), 1); mi.inputs[7].default_value = (*srgb("#D9E8DD"), 1)
    nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 300; nt.links.new(tc.outputs["Object"], nz.inputs["Vector"])
    rr = nt.nodes.new("ShaderNodeMapRange"); rr.inputs["To Min"].default_value = 0.62; rr.inputs["To Max"].default_value = 0.85
    nt.links.new(nz.outputs["Fac"], rr.inputs["Value"]); nt.links.new(rr.outputs["Result"], b.inputs["Roughness"])
    nt.links.new(mi.outputs[2], b.inputs["Base Color"])
    return m
bpy.ops.mesh.primitive_plane_add(size=1, location=(0.01, -0.03, 0.0), rotation=(0, 0, math.radians(-6)))
snij = bpy.context.active_object; snij.name = "snijmat"; snij.scale = (0.45, 0.30, 1)
bpy.ops.object.transform_apply(scale=True)
sd = snij.modifiers.new("dikte", "SOLIDIFY"); sd.thickness = 0.002; sd.offset = -1
snij.data.materials.append(mat_snijmat())

# toetsenbord, half in beeld achter links: grijze bak met 15 x 5 toetsen (eigen vormen, geen merk)
def toetsenbord(loc, rot_z):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 0.011)); bak = bpy.context.active_object
    bak.scale = (0.36, 0.125, 0.022); bpy.ops.object.transform_apply(scale=True)
    bv = bak.modifiers.new("rand", "BEVEL"); bv.width = 0.004; bv.segments = 3
    bak.data.materials.append(mat_effen("bak", "#3A3D42", 0.5))
    dop = mat_effen("toets", "#E6E4DF", 0.42)
    for rij in range(5):
        for kol in range(15):
            x = -0.162 + kol * 0.0232 + (0.006 if rij % 2 else 0); y = -0.044 + rij * 0.022
            bpy.ops.mesh.primitive_cube_add(size=1, location=(x, y, 0.0255)); t = bpy.context.active_object
            t.scale = (0.0185, 0.0185, 0.008); bpy.ops.object.transform_apply(scale=True)
            b2 = t.modifiers.new("rand", "BEVEL"); b2.width = 0.002; b2.segments = 2
            t.data.materials.append(dop); t.parent = bak
    bak.location = loc; bak.rotation_euler = (0, 0, math.radians(rot_z))
toetsenbord((-0.13, -0.26, 0), 8)

def laad_gltf(naam, loc, rot_z, alleen=None):
    voor = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=os.path.join(ASSETS, naam, f"{naam}_1k.gltf"))
    nieuw = [o for o in bpy.data.objects if o not in voor]
    log(f"rekwisiet {naam}: {[o.name for o in nieuw]}")
    if alleen:
        houd = [o for o in nieuw if alleen in o.name.lower()][:1]
        for o in nieuw:
            if o not in houd and o.type == "MESH": bpy.data.objects.remove(o)
        nieuw = houd
        for o in nieuw:   # midden op de plek zetten
            o.parent = None
            bb = [o.matrix_world @ Vector(c) for c in o.bound_box]
            o.location -= Vector((sum(p.x for p in bb) / 8, sum(p.y for p in bb) / 8, min(p.z for p in bb)))
            o.location += Vector(loc); o.rotation_euler.z += math.radians(rot_z)
        return nieuw
    for w in [o for o in nieuw if o.parent is None]:
        w.location = loc; w.rotation_euler = (0, 0, math.radians(rot_z))
    return nieuw
mok = laad_gltf("tea_set_01", (0.135, -0.10, 0), 30, alleen=os.environ.get("MOK", "cup_small_01"))
laad_gltf("stationery_supplies", (-0.30, 0.02, -0.002), 70)

# HDRI van een echte kamer, laag (0,3): vult en geeft reflecties
w = sc.world or bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; nt = w.node_tree
env = nt.nodes.new("ShaderNodeTexEnvironment"); env.image = bpy.data.images.load(os.path.join(ASSETS, os.environ.get("HDRI", "artist_workshop") + ".hdr"))
mpw = nt.nodes.new("ShaderNodeMapping"); tcw = nt.nodes.new("ShaderNodeTexCoord")
mpw.inputs["Rotation"].default_value[2] = math.radians(float(os.environ.get("HDRI_ROT", "220")))
nt.links.new(tcw.outputs["Generated"], mpw.inputs["Vector"]); nt.links.new(mpw.outputs["Vector"], env.inputs["Vector"])
nt.links.new(env.outputs["Color"], nt.nodes["Background"].inputs["Color"])
nt.nodes["Background"].inputs["Strength"].default_value = float(os.environ.get("HDRI_STERK", "0.3"))

def lamp(naam, loc, size, energie, kleur, doel=(0, 0, 0.08)):
    L = bpy.data.lights.new(naam, "AREA"); L.size = size; L.energy = energie; L.color = kleur
    o = bpy.data.objects.new(naam, L); sc.collection.objects.link(o)
    o.location = loc; o.rotation_euler = (Vector(doel) - Vector(loc)).to_track_quat("-Z", "Y").to_euler(); return o
lamp("raam", (-0.65, 0.35, 0.55), 1.0, float(os.environ.get("RAAM", "45")), (1.0, 0.93, 0.86))   # ±5500 K, links
lamp("bureaulamp", (0.30, -0.35, 0.30), 0.12, 4.0, (1.0, 0.70, 0.42))                          # ±3000 K, rechtsachter

# ---------- camera: 50 mm, f/4, handcamera ----------
camd = bpy.data.cameras.new("cam"); cam = bpy.data.objects.new("cam", camd); sc.collection.objects.link(cam); sc.camera = cam
camd.lens = float(os.environ.get("LENS", "50")); camd.sensor_fit = "VERTICAL"; camd.sensor_height = 36
camd.dof.use_dof = True; camd.dof.aperture_fstop = float(os.environ.get("FSTOP", "4")); camd.dof.aperture_blades = 7
camd.clip_start = 0.005; camd.clip_end = 30
rig = bpy.data.objects.new("statief", None); sc.collection.objects.link(rig)
cam.parent = rig; cam.rotation_mode = "XYZ"
cam.keyframe_insert("rotation_euler", frame=0); cam.keyframe_insert("location", frame=0)
from bpy_extras.anim_utils import action_get_channelbag_for_slot
ad = cam.animation_data
for fc in action_get_channelbag_for_slot(ad.action, ad.action_slot).fcurves:
    n = fc.modifiers.new("NOISE"); rot = fc.data_path == "rotation_euler"
    n.scale = 22 if rot else 34
    n.strength = math.radians(0.3) if rot else 0.002          # spec: 0,3 graad en 2 mm
    n.phase = 5 + fc.array_index * 11 + (0 if rot else 30)
zet_pose({})
FIG_H = max((o.matrix_world @ Vector(c)).z for o in P.values() for c in o.bound_box)
log(f"figuur {FIG_H * 1000:.0f} mm hoog")
DUUR = float(os.environ.get("DUUR", "5"))
def camera_op(f):
    t = f / FPS; k = zacht(t / DUUR)
    az = math.radians(18 - 6 * k)
    d = float(os.environ.get("AFSTAND", "0.68")) - 0.03 * k     # spec: camera schuift 3 cm
    pos = Vector((math.sin(az) * d, math.cos(az) * d, FIG_H * 0.95))
    doel = Vector((0, 0, FIG_H * 0.42))
    rig.location = pos; rig.rotation_euler = (doel - pos).to_track_quat("-Z", "Y").to_euler()
    camd.dof.focus_distance = (Vector((0, 0, FIG_H * 0.85)) - pos).length   # scherp op het gezicht

# ---------- tijdlijn: elke 0,5 s een nieuwe pose, stop-motion op 10 standen per seconde ----------
KNIE = {"left hip": 55, "left knee": 95, "right shoulder": (TW_R_DN, -14, 14), "right elbow": 60,
        "left shoulder": (TW_L_DN, -14, -14), "left elbow": 70, "neck": (0, 6, 8)}
ARM_OP = {"right shoulder": (TW_R_UP, 19, 0), "right elbow": 40, "left shoulder": (TW_L_UP, 19, 0), "left elbow": 40,
          "neck": (0, -6, -6)}
REEKS = [STAP_P, SCHEEF, KNIE, ZWAAI, ARM_OP, SCHEEF, ZWAAI, KNIE, STAP_P, SCHEEF]
STAP_S = 0.5
def pose_op_f(f):
    f3 = f - (f % 3)                     # 10 standen per seconde: elke stand drie beelden, camera loopt op ones
    t = f3 / FPS; i = int(t // STAP_S); u = (t - i * STAP_S) / STAP_S
    a, b = REEKS[i % len(REEKS)], REEKS[(i + 1) % len(REEKS)]
    return a if u < 0.6 else meng(a, b, zacht((u - 0.6) / 0.4))   # 0,3 s stil, 0,2 s naar de volgende

# ---------- render ----------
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
sc.cycles.samples = SAMPLES; sc.cycles.use_denoising = True; sc.cycles.denoiser = "OPTIX"; sc.cycles.max_bounces = 8
r.resolution_x, r.resolution_y, r.resolution_percentage = int(os.environ.get("RX", "1080")), int(os.environ.get("RY", "1920")), PROC
r.image_settings.file_format = "PNG"
sc.view_settings.view_transform = "AgX"; sc.view_settings.look = os.environ.get("LOOK", "AgX - Medium High Contrast")
lijst = [int(x) for x in os.environ["BEELDEN"].split(",")] if os.environ.get("BEELDEN") else range(EERSTE, LAATSTE + 1, STAP)
if os.environ.get("BEWAAR"):
    bpy.ops.wm.save_as_mainfile(filepath=os.environ["BEWAAR"])
camd.shift_x = float(os.environ.get("SHIFT_X", "0"))   # vervangers: figuur rechts, ruimte links voor tekst (camd.shift_x < 0)
VAST = globals()[os.environ["POSE"]] if os.environ.get("POSE") else None   # vervangers: één vaste pose, bv. POSE=KNIE
for f in lijst:
    sc.frame_set(f); zet_pose(VAST if VAST is not None else pose_op_f(f)); camera_op(f)
    r.filepath = os.path.join(UIT, f"p{f:04d}.png"); bpy.ops.render.render(write_still=True); log(f"beeld {f}")
log("KLAAR")
