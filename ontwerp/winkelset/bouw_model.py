"""Haalt een gedownload figuur door de echte Pro (Figure from rig) voor de winkelset. Alleen intern.
blender -b --factory-startup --python bouw_model.py -- <pro.zip> <bronbestand> <uit.blend>
Omgeving: HOOGTE=300  HOUD=naam1,naam2 (alleen deze meshes)  WEG=naam,naam  HERNOEM=Bip001>Bip01  DICHT=1 (altijd Make watertight)"""
import bpy, sys, os, math
ZIP, BRON, UIT = sys.argv[sys.argv.index("--") + 1:][:3]
def log(t): print(f"[model] {t}", flush=True)
bpy.context.preferences.filepaths.use_scripts_auto_execute = False
if "figuur_uit_rig" not in dir(bpy.ops.click_joints):
    bpy.ops.extensions.package_install_files(filepath=ZIP, repo="user_default", enable_on_install=True)
for o in list(bpy.data.objects): bpy.data.objects.remove(o)
if BRON.lower().endswith(".blend"):
    with bpy.data.libraries.load(BRON) as (a, b): b.objects = list(a.objects)
    for o in b.objects:
        if o: bpy.context.scene.collection.objects.link(o)
elif BRON.lower().endswith(".fbx"): bpy.ops.import_scene.fbx(filepath=BRON)
else: bpy.ops.import_scene.gltf(filepath=BRON)
sc = bpy.context.scene; us = sc.unit_settings; us.system, us.scale_length, us.length_unit = "METRIC", 0.001, "MILLIMETERS"
houd = [x for x in os.environ.get("HOUD", "").split(",") if x]; weg = [x.lower() for x in os.environ.get("WEG", "").split(",") if x]
rigs = [o for o in sc.objects if o.type == "ARMATURE"]; log("rigs " + str([(r.name, len(r.data.bones)) for r in rigs]))
log("meshes " + str([(o.name, len(o.data.polygons), o.find_armature().name if o.find_armature() else None) for o in sc.objects if o.type == "MESH"]))
rig = max(rigs, key=lambda r: len(r.data.bones))
ms = [o for o in sc.objects if o.type == "MESH" and (o.name in houd if houd else o.find_armature() == rig) and not any(w in o.name.lower() for w in weg)]
for o in list(sc.objects):
    if o not in ms and o is not rig: bpy.data.objects.remove(o)
if os.environ.get("HERNOEM"):
    van, naar = os.environ["HERNOEM"].split(">")
    for b in rig.data.bones: b.name = b.name.replace(van, naar)
if rig.animation_data: rig.animation_data_clear()
rig.data.pose_position = "REST"; rig.hide_set(False); rig.hide_viewport = False
for o in ms:
    o.hide_set(False); o.hide_viewport = False; o.hide_select = False
    if o.data.shape_keys: o.shape_key_clear()
    for m in list(o.modifiers):
        if m.type != "ARMATURE": o.modifiers.remove(m)
def kies(lijst, act):
    for o in bpy.context.view_layer.objects: o.select_set(False)
    for o in lijst: o.select_set(True)
    bpy.context.view_layer.objects.active = act
bpy.context.view_layer.update()
if len(ms) > 1: kies(ms, max(ms, key=lambda o: len(o.data.polygons))); bpy.ops.object.join(); ms = [bpy.context.view_layer.objects.active]
body = ms[0]; bpy.context.view_layer.update(); body.data = body.data.copy(); rig.data = rig.data.copy()
from mathutils import Matrix, Vector
z = [(body.matrix_world @ v.co).z for v in body.data.vertices]; f = float(os.environ.get("HOOGTE", "300")) / (max(z) - min(z)); log(f"schaal {f:.3f}")
mb, mr = body.matrix_world.copy(), rig.matrix_world.copy(); body.parent = None; rig.parent = None
body.matrix_world = Matrix.Scale(f, 4) @ mb; rig.matrix_world = Matrix.Scale(f, 4) @ mr
bpy.context.view_layer.update(); kies([body, rig], rig); bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
rig.data.pose_position = "POSE"
for pb in rig.pose.bones: pb.matrix_basis = Matrix.Identity(4); [pb.constraints.remove(c) for c in list(pb.constraints)]
body.name = "Figuur"; naam = body.name; bpy.context.view_layer.update()
log(f"maat {tuple(round(d) for d in body.dimensions)} vlakken {len(body.data.polygons)}")
import bmesh
bm = bmesh.new(); bm.from_mesh(body.data); open_r = sum(1 for e in bm.edges if len(e.link_faces) != 2); bm.free(); log(f"foute randen {open_r}")
if open_r or os.environ.get("DICHT"):
    kies([body], body)
    try: bpy.ops.click_joints.maak_gesloten()
    except RuntimeError as e: log("watertight: " + str(e)[:200])
    n = bpy.context.view_layer.objects.active
    if n is not body: body.hide_set(True); body = n
    if not any(m.type == "ARMATURE" for m in body.modifiers): body.modifiers.new("Armature", "ARMATURE").object = rig
i = sc.click_joints; i.speling_mm, i.as_bron, i.uit_elkaar, i.kogel_auto = 0.2, "CURSOR", False, True
kies([body], body)
try: r = bpy.ops.click_joints.figuur_uit_rig()
except RuntimeError as e: r = str(e)[:400]
d = [o for o in sc.objects if o.type == "MESH" and o.get("cj_figuur") and o.visible_get()]
log(f"uitslag {r} delen {len(d)} " + str([(o.name, o.get("cj_soort")) for o in d])); log("overgeslagen " + str([o.get("cj_rig_overgeslagen") for o in d][:1])[:900])
bpy.ops.wm.save_as_mainfile(filepath=UIT); log("KLAAR")
