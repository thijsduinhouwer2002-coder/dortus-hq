"""Proef: Click Joints Pro 1.2.12 op de CC0 VRoid-avatar AvatarSample_D (eigen rig van VRoid). Uitslag: regels [cj-vroid]."""
import importlib, os, sys
import bpy
import bmesh
from mathutils import Vector
ZIP = os.environ.get("CJ_ZIP", "/home/claude/cgt/click_joints_pro-1.2.12.zip")
GLB = os.environ.get("CJ_GLB", "/home/claude/vroidproef/avatar_d.glb")
UIT = "/home/claude/vroidproef/uit"
HOOGTE = float(os.environ.get("CJ_HOOGTE", "200"))
os.makedirs(UIT, exist_ok=True)
def log(t): print(f"[cj-vroid] {t}", flush=True)
def actief(ob):
    bpy.context.view_layer.update()
    for o in bpy.context.view_layer.objects: o.select_set(False)
    ob.select_set(True); bpy.context.view_layer.objects.active = ob
def staat(ob):
    bm = bmesh.new(); bm.from_mesh(ob.data)
    o = sum(1 for e in bm.edges if len(e.link_faces) < 2); bm.free(); return o
for o in list(bpy.data.objects): bpy.data.objects.remove(o)
us = bpy.context.scene.unit_settings; us.system, us.scale_length, us.length_unit = "METRIC", 0.001, "MILLIMETERS"
if "figuur_uit_rig" not in dir(bpy.ops.click_joints):
    bpy.ops.extensions.package_install_files(filepath=ZIP, repo="user_default", enable_on_install=True)
log(f"Pro geladen: {'figuur_uit_rig' in dir(bpy.ops.click_joints)}")
bpy.ops.import_scene.gltf(filepath=GLB, bone_heuristic=os.environ.get("CJ_BOTTEN", "BLENDER"))
ZONDER = [w for w in os.environ.get("CJ_ZONDER", "Icosphere").split(",") if w]
for o in list(bpy.context.scene.objects):
    if any(o.name.startswith(w) for w in ZONDER): bpy.data.objects.remove(o)
DEC = float(os.environ.get("CJ_HAAR_DEC", "0"))
if DEC:
    for o in list(bpy.context.scene.objects):
        if o.type == "MESH" and o.name.startswith("Hair"):
            n0 = len(o.data.polygons)
            for oo in bpy.context.view_layer.objects: oo.select_set(False)
            o.select_set(True); bpy.context.view_layer.objects.active = o
            if o.data.shape_keys: o.shape_key_clear()
            m = o.modifiers.new("dec", "DECIMATE"); m.ratio = DEC
            bpy.ops.object.modifier_move_to_index(modifier="dec", index=0)
            bpy.ops.object.modifier_apply(modifier="dec")
            log(f"haar {o.name}: {n0} -> {len(o.data.polygons)} vlakken")
rig = next(o for o in bpy.context.scene.objects if o.type == "ARMATURE")
body = bpy.data.objects["Body"]
f = HOOGTE / body.dimensions.z
rig.scale = rig.scale * f
DRAAI = float(os.environ.get("CJ_DRAAI", "0"))
if DRAAI:
    import math
    from mathutils import Matrix
    bpy.context.view_layer.update()
    rig.matrix_world = Matrix.Rotation(math.radians(DRAAI), 4, "Z") @ rig.matrix_world
    log(f"avatar {DRAAI} graden gedraaid")
    bpy.context.view_layer.update()
bpy.context.view_layer.update()
for o in bpy.context.scene.objects: o.select_set(True)
bpy.context.view_layer.objects.active = rig
bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
HOEK = float(os.environ.get("CJ_ARMEN", "0"))
if HOEK:
    import math
    from mathutils import Matrix
    bpy.context.view_layer.update()
    actief(rig); bpy.ops.object.mode_set(mode="POSE")
    for kant, teken in (("L", 1), ("R", -1)):
        pb = rig.pose.bones[f"J_Bip_{kant}_UpperArm"]
        h = pb.head.copy()
        pb.matrix = Matrix.Translation(h) @ Matrix.Rotation(math.radians(HOEK) * teken, 4, "Y") @ Matrix.Translation(-h) @ pb.matrix
        bpy.context.view_layer.update()
    bpy.ops.object.mode_set(mode="OBJECT")
    for o in [o for o in bpy.context.scene.objects if o.type == "MESH"]:
        actief(o)
        if o.data.shape_keys:
            o.shape_key_clear()
        for m in list(o.modifiers):
            if m.type == "ARMATURE":
                bpy.ops.object.modifier_apply(modifier=m.name)
        o.modifiers.new("Armature", "ARMATURE").object = rig
    actief(rig); bpy.ops.object.mode_set(mode="POSE"); bpy.ops.pose.armature_apply(); bpy.ops.object.mode_set(mode="OBJECT")
    log(f"armen {HOEK} graden omlaag gezet en als rustpose vastgelegd")
meshes = [o for o in bpy.context.scene.objects if o.type == "MESH"]
for o in bpy.context.scene.objects: o.select_set(o.type == "MESH")
bpy.context.view_layer.objects.active = body
bpy.ops.object.join()
body = bpy.context.view_layer.objects.active
bpy.context.view_layer.update()
log(f"avatar {body.name}: hoogte {body.dimensions.z:.1f} mm, breedte {body.dimensions.x:.1f} mm, open randen {staat(body)}, botten {len(rig.data.bones)}")
naam = body.name
inst = bpy.context.scene.click_joints
if os.environ.get("CJ_DICHT", "1") == "1" and staat(body):
    actief(body)
    try:
        bpy.ops.click_joints.maak_gesloten()
    except RuntimeError as e:
        log(f"MAKE WATERTIGHT fout {str(e)[:200]}")
    nieuw = bpy.context.view_layer.objects.active
    if nieuw is not body:
        log(f"watertight: nieuw object {nieuw.name}, open randen {staat(nieuw)}")
        body.hide_set(True); body = nieuw; naam = body.name
DEC2 = float(os.environ.get("CJ_DICHT_DEC", "0"))
if DEC2:
    actief(body); n0 = len(body.data.polygons)
    arm = [m for m in body.modifiers if m.type == "ARMATURE"]
    m = body.modifiers.new("dec2", "REMESH"); m.mode = "VOXEL"; m.voxel_size = DEC2; m.use_smooth_shade = True
    bpy.ops.object.modifier_move_to_index(modifier="dec2", index=0)
    bpy.ops.object.modifier_apply(modifier="dec2")
    log(f"dichte kopie: {n0} -> {len(body.data.polygons)} vlakken, open randen {staat(body)}")
if not any(m.type == "ARMATURE" for m in body.modifiers):
    body.modifiers.new("Armature", "ARMATURE").object = rig
inst.speling_mm, inst.as_bron, inst.uit_elkaar, inst.kogel_auto = 0.2, "CURSOR", False, True
actief(body)
try:
    r = bpy.ops.click_joints.figuur_uit_rig()
except RuntimeError as e:
    r = f"fout {str(e).strip()[:300]}"
fig = importlib.import_module("bl_ext.user_default.click_joints.betaald.figuur")
ges = importlib.import_module("bl_ext.user_default.click_joints.gesloten")
alle = fig.figuur_gewrichten(bpy.context.scene.objects, naam)
delen = [o for o in bpy.context.scene.objects if o.get("cj_figuur") == naam and o.visible_get() and o.type == "MESH"]
log(f"FIGUUR: uitslag={r} gewrichten={len(alle)}")
for x in alle: log(f"  {fig.regel(x)}")
over = next((o.get("cj_rig_overgeslagen") for o in delen if o.get("cj_rig_overgeslagen")), None)
log(f"OVERGESLAGEN: {over}")
for o in bpy.context.scene.objects:
    if o.get("cj_buigkant") is not None:
        log(f"  buigkant {o.name}: {tuple(round(v,2) for v in o['cj_buigkant'])}")
log(f"DELEN: {len(delen)}, open {[o.name for o in delen if not ges.is_gesloten(o)[0]]}")
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(UIT, os.environ.get("CJ_NAAM","vroid_d_figuur")+".blend"))
log("KLAAR")
