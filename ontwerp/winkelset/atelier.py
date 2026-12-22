"""De avondwerkplaats: een vast decor voor alle winkelbeelden van Click Joints Pro (stijlgids: rollen-2112/winkelset-stijlgids.md).
blender -b <figuur.blend> --factory-startup --python atelier.py -- <uitmap> 0 0 1 <schaal%>
Omgeving: SHOTS=open,pose  SAMPLES=64  RX RY  PALET=A|B|C. Voorkant van de figuur is +Y. Goud = gewricht, en niets anders."""
import os, sys, math, random
import bpy
from mathutils import Vector, Matrix, Euler
HIER = os.path.dirname(os.path.abspath(__file__)); RECEPT = os.path.join(HIER, "..", "..", "commercie", "filmpjes", "recept")
_k = open(os.path.join(RECEPT, "figuur_kern.py"), encoding="utf-8").read()
__file__ = os.path.join(RECEPT, "figuur_kern.py")
# de gewrichtsvlakken onthouden voordat figuur_kern de materialen vervangt
GOUDVLAK = {o.name.replace("Body ", ""): [p.material_index != 0 for p in o.data.polygons]
            for o in bpy.context.scene.objects if o.type == "MESH" and o.get("cj_figuur") and o.visible_get()}
exec(_k)
for o in list(DECALS) + list(ORIG): o.hide_render = True
for o in [o for o in sc.objects if o.type in ("LIGHT", "CAMERA")]: bpy.data.objects.remove(o)
sc.unit_settings.scale_length = 1.0; sc.unit_settings.length_unit = "METERS"
def lin3(h):
    h = h.lstrip("#"); return tuple(((int(h[i:i+2], 16) / 255 + 0.055) / 1.055) ** 2.4 if int(h[i:i+2], 16) > 10 else int(h[i:i+2], 16) / 255 / 12.92 for i in (0, 2, 4))
def mat(naam, h, ruw=0.48, metaal=0.0, gloed=0.0, sss=0.0):
    m = bpy.data.materials.new(naam); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]; c = (*lin3(h), 1)
    b.inputs["Base Color"].default_value = c; b.inputs["Roughness"].default_value = ruw; b.inputs["Metallic"].default_value = metaal
    if gloed: b.inputs["Emission Color"].default_value = c; b.inputs["Emission Strength"].default_value = gloed
    if sss: b.inputs["Subsurface Weight"].default_value = sss; b.inputs["Subsurface Radius"].default_value = (0.004, 0.003, 0.002)
    return m
GOUD = mat("goud", "#FFB020", 0.28, 0.35, 0.15)
PALETTEN = {
 "A": dict(head="#F4E6D2", torso="#2BBFB0", arm="#3F7BFF", fore="#FF7A9C", thigh="#7A5CF0", shin="#56C271"),
 "B": dict(head="#F4E6D2", torso="#E8506A", arm="#56C271", fore="#3F7BFF", thigh="#2BBFB0", shin="#7A5CF0"),
 "C": dict(head="#F4E6D2", torso="#7A5CF0", arm="#FF7A9C", fore="#2BBFB0", thigh="#3F7BFF", shin="#E8506A")}
def soort(d): return "arm" if "upper arm" in d else "fore" if "forearm" in d else "thigh" if "thigh" in d else "shin" if "shin" in d else d
def kleur(palet):
    pl = PALETTEN[palet] if palet in PALETTEN else {k: "#AEB4BD" for k in PALETTEN["A"]}
    ms = {k: mat(f"{palet}_{k}", h, 0.42, 0, 0, 0.10) for k, h in pl.items()}
    for d, o in P.items():
        o.data.materials.clear(); o.data.materials.append(ms[soort(d)]); o.data.materials.append(GOUD if palet in PALETTEN else ms[soort(d)])
        o.data.polygons.foreach_set("material_index", [1 if g else 0 for g in GOUDVLAK[d]]); o.data.update()
kleur(os.environ.get("PALET", "A"))
# uit elkaar: elk deel schuift langs de as van zijn eigen gewricht, bovenop zijn ouder, zonder te draaien
def zet_open(pose, uit):
    W = {}
    for d in VOLG:
        ouder, gew = BOOM[d]; L = lokaal(gew, pose) if gew else Matrix.Identity(4); W0 = W[ouder] if ouder else Matrix.Identity(4)
        if gew and uit:
            v = midden(d) - J[gew]["p"]; v = v.normalized() if v.length else Vector((0, 0, 1))
            stap = {"head": 30, "upper arm": 26, "forearm": 30, "thigh": 24, "shin": 34}[next(k for k in ("head", "upper arm", "forearm", "thigh", "shin") if k in d)]
            L = Matrix.Translation(L.to_3x3() @ v * stap * uit) @ L
        W[d] = W0 @ L
    for d in VOLG: P[d].matrix_world = WORTEL @ W[d] @ RUST[d]
    bpy.context.view_layer.update()
    laag = min((o.matrix_world @ Vector(c)).z for o in P.values() for c in o.bound_box)
    return laag

# ---------- decor ----------
WAND, STAAL, TAFEL, HOUT = mat("wand", "#111924", 0.7), mat("staal", "#222C3A", 0.5, 0.3), mat("tafel", "#151C26", 0.33), mat("hout", "#77402B", 0.5)
MINT, WARM, GRIJS = mat("mint", "#49EDCF", 0.4, 0, 2.2), mat("strip", "#FFBB73", 0.4, 0, 5.0), mat("beeldje", "#5F6670", 0.6)
def doos(x, y, z, l, w, h, m, r=0.0):
    bpy.ops.mesh.primitive_cube_add(size=1, location=(x, y, z)); o = bpy.context.object; o.scale = (l, w, h)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True); o.data.materials.append(m)
    if r: b = o.modifiers.new("r", "BEVEL"); b.width = r; b.segments = 3
    return o
def schijf(x, y, z, r, h, m, b=0.001):
    bpy.ops.mesh.primitive_cylinder_add(vertices=160, radius=r, depth=h, location=(x, y, z)); o = bpy.context.object; o.data.materials.append(m)
    v = o.modifiers.new("r", "BEVEL"); v.width = b; v.segments = 3; bpy.ops.object.shade_smooth_by_angle(angle=math.radians(40)); return o
doos(0, 0.2, -0.042, 3.2, 1.9, 0.04, TAFEL)
doos(0, -0.62, 0.45, 3.2, 0.03, 1.4, WAND)
for x in (-1.05, -0.63, -0.21, 0.21, 0.63, 1.05): doos(x, -0.54, 0.40, 0.014, 0.15, 1.0, STAAL, 0.002)
PLANKEN = (0.055, 0.235, 0.415, 0.595)
for z in PLANKEN:
    doos(0, -0.53, z, 2.3, 0.16, 0.013, STAAL, 0.002); doos(0, -0.448, z, 2.3, 0.006, 0.013, HOUT, 0.001); doos(0, -0.50, z - 0.009, 2.2, 0.006, 0.003, WARM)
def sokkel(x, y):
    schijf(x, y, -0.0185, 0.120, 0.007, STAAL); schijf(x, y, -0.0142, 0.1185, 0.0016, MINT, 0.0004); schijf(x, y, -0.007, 0.121, 0.012, STAAL, 0.002)
sokkel(0, 0)
# grijze beeldjes op de planken: dezelfde Pro-delen, licht gemaakt, in verschillende houdingen
zet_open({}, 0.0)
HOUD = [ZWAAI, STAP_P, SCHEEF, {"right shoulder": (TW_R_UP, 19, 0), "right elbow": 60, "left shoulder": (TW_L_UP, 19, 0), "left elbow": 60}]
licht_mesh = {}
for d, o in P.items():
    c = o.copy(); c.data = o.data.copy(); sc.collection.objects.link(c); q = c.modifiers.new("d", "DECIMATE"); q.ratio = min(1.0, 9000 / max(1, len(c.data.polygons)))
    dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(c.evaluated_get(dg)); me.materials.clear(); me.materials.append(GRIJS); licht_mesh[d] = me; bpy.data.objects.remove(c)
random.seed(4); n = 0
for zi, z in enumerate(PLANKEN[:3]):
    for xi, x in enumerate((-0.84, -0.42, 0.0, 0.42, 0.84)):
        zet_open(HOUD[(zi * 2 + xi) % 4], 0.0); s = 0.128 / 0.303
        M = Matrix.Translation((x + random.uniform(-0.05, 0.05), -0.53, z + 0.0065)) @ Matrix.Rotation(random.uniform(-0.6, 0.6), 4, "Z") @ Matrix.Scale(s, 4)
        laag = min((o.matrix_world @ Vector(c)).z for o in P.values() for c in o.bound_box)
        for d, o in P.items():
            k = bpy.data.objects.new(f"plank_{n}_{d}", licht_mesh[d]); sc.collection.objects.link(k); k.matrix_world = M @ Matrix.Translation((0, 0, -laag)) @ o.matrix_world
        n += 1
def lamp(naam, loc, doel, lx, ly, e, k):
    L = bpy.data.lights.new(naam, "AREA"); L.shape = "RECTANGLE"; L.size, L.size_y, L.energy, L.color = lx, ly, e, k
    o = bpy.data.objects.new(naam, L); sc.collection.objects.link(o); o.location = loc; o.rotation_euler = (Vector(doel) - Vector(loc)).to_track_quat("-Z", "Y").to_euler(); return o
F = float(os.environ.get("LICHT", "1"))
lamp("hoofd", (-0.42, 0.52, 0.55), (0, 0, 0.15), 0.40, 0.40, 13 * F, (1, 0.86, 0.70))
lamp("vul", (0.55, 0.45, 0.30), (0, 0, 0.15), 0.40, 0.40, 5 * F, (0.60, 0.80, 1))
lamp("randL", (-0.36, -0.22, 0.44), (0, 0, 0.17), 0.10, 0.45, 11 * F, (0.62, 0.77, 1))
lamp("randR", (0.36, -0.22, 0.44), (0, 0, 0.17), 0.10, 0.45, 11 * F, (0.62, 0.77, 1))
for z in PLANKEN[1:]: lamp(f"plank{z}", (0, -0.36, z - 0.02), (0, -0.62, z - 0.11), 2.0, 0.03, 3.2 * F, (1, 0.66, 0.37))
w = sc.world or bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True
bg = w.node_tree.nodes.get("Background") or w.node_tree.nodes.new("ShaderNodeBackground"); bg.inputs["Color"].default_value = (0.06, 0.08, 0.105, 1); bg.inputs["Strength"].default_value = 0.35
cd = bpy.data.cameras.new("cam"); cam = bpy.data.objects.new("cam", cd); sc.collection.objects.link(cam); sc.camera = cam
cd.sensor_fit, cd.sensor_height, cd.clip_start, cd.clip_end = "VERTICAL", 36, 0.01, 20; cd.dof.use_dof = True; cd.dof.aperture_blades = 7

HELD = {"right shoulder": (TW_R_UP, 19, 0), "right elbow": 80, "left shoulder": (TW_L_DN, -16, 6), "left elbow": 88, "left hip": 42, "left knee": 78, "neck": (0, 10, 8)}
ACTIE = {"right shoulder": (TW_R_UP, 19, 6), "right elbow": 55, "left shoulder": (TW_L_UP, 10, -12), "left elbow": 95, "right hip": 50, "right knee": 92, "neck": (0, -8, 6)}
# naam: houding, uit elkaar, draai, camerahoogte, doelhoogte, afstand, lens, diafragma, shift_x, palet
SHOTS = {"open": (HELD, 1.0, 16, 0.24, 0.185, 1.16, 84, 3.2, -0.30, "A"),
         "pose": (HELD, 0.0, 18, 0.20, 0.165, 1.00, 90, 3.2, -0.34, "A"),
         "grijs": (HELD, 0.0, 18, 0.20, 0.165, 1.00, 90, 3.2, -0.34, "grijs")}
exec(os.environ.get("EXTRA_SHOTS", ""))
r = sc.render; r.engine = "CYCLES"; sc.cycles.device = "GPU"
pref = bpy.context.preferences.addons["cycles"].preferences
for typ in ("OPTIX", "CUDA"):
    try:
        pref.compute_device_type = typ; pref.get_devices()
        if any(d.type == typ for d in pref.devices):
            for d in pref.devices: d.use = d.type == typ
            log(f"GPU {typ}"); break
    except TypeError: continue
sc.cycles.samples = SAMPLES; sc.cycles.use_denoising = True; sc.cycles.denoiser = "OPTIX"; sc.cycles.max_bounces = 6
r.resolution_x, r.resolution_y, r.resolution_percentage = int(os.environ.get("RX", "1920")), int(os.environ.get("RY", "1080")), PROC
r.image_settings.file_format = "PNG"; sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Punchy"; sc.view_settings.exposure = float(os.environ.get("EXPO", "0.4"))
for naam in os.environ.get("SHOTS", "open").split(","):
    pose, uit, draai, zc, zd, d, lens, fs, sx, pal = SHOTS[naam]
    kleur(pal); laag = zet_open(pose, uit)
    R = Matrix.Rotation(math.radians(draai), 4, "Z") @ Matrix.Translation((0, 0, -laag + (0.012 if uit else 0.0)))
    for o in P.values(): o.matrix_world = R @ o.matrix_world
    bpy.context.view_layer.update()
    pts = [o.matrix_world @ Vector(c) for o in P.values() for c in o.bound_box]; log(f"{naam}: hoog {max(p.z for p in pts)*1000:.0f} mm breed {(max(p.x for p in pts)-min(p.x for p in pts))*1000:.0f}")
    cam.location = (0, d, zc); cam.rotation_euler = (Vector((0, 0, zd)) - cam.location).to_track_quat("-Z", "Y").to_euler()
    cd.lens, cd.dof.aperture_fstop, cd.shift_x, cd.dof.focus_distance = lens, fs, sx, d - 0.02
    r.filepath = os.path.join(UIT, naam + ".png"); bpy.ops.render.render(write_still=True); log("beeld " + naam)
log("KLAAR")
