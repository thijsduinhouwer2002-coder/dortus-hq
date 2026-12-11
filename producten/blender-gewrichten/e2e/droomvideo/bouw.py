"""Bouw: Click Joints Pro 1.2.21 'Figure from rig' op AvatarSample_D (CC0), 200 mm. Bewaart avatar + figuur in een .blend."""
import importlib, os, sys
import bpy
import bmesh
D = os.path.dirname(os.path.abspath(__file__))
ZIP = os.path.join(D, "..", "click_joints_pro-1.2.21.zip")
GLB = os.path.join(D, "avatar_d.glb")
HOOGTE = float(os.environ.get("CJ_HOOGTE", "300"))
def log(t): print(f"[droom] {t}", flush=True)
def actief(ob):
    bpy.context.view_layer.update()
    for o in bpy.context.view_layer.objects: o.select_set(False)
    ob.select_set(True); bpy.context.view_layer.objects.active = ob
def open_randen(ob):
    bm = bmesh.new(); bm.from_mesh(ob.data)
    n = sum(1 for e in bm.edges if len(e.link_faces) < 2); bm.free(); return n
for o in list(bpy.data.objects): bpy.data.objects.remove(o)
us = bpy.context.scene.unit_settings; us.system, us.scale_length, us.length_unit = "METRIC", 0.001, "MILLIMETERS"
if "figuur_uit_rig" not in dir(bpy.ops.click_joints):
    bpy.ops.extensions.package_install_files(filepath=ZIP, repo="user_default", enable_on_install=True)
log(f"Pro geladen: {'figuur_uit_rig' in dir(bpy.ops.click_joints)}")
bpy.ops.import_scene.gltf(filepath=GLB, bone_heuristic="TEMPERANCE")
for o in list(bpy.context.scene.objects):
    if o.name.startswith("Icosphere"): bpy.data.objects.remove(o)
rig = next(o for o in bpy.context.scene.objects if o.type == "ARMATURE")
body = bpy.data.objects["Body"]
f = HOOGTE / body.dimensions.z
rig.scale = rig.scale * f
bpy.context.view_layer.update()
for o in bpy.context.scene.objects: o.select_set(True)
bpy.context.view_layer.objects.active = rig
bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
# bewaar een kopie van de getextureerde avatar (voor de haak), los van de figuur
meshes = [o for o in bpy.context.scene.objects if o.type == "MESH"]
orig = []
for o in meshes:
    c = o.copy(); c.data = o.data.copy(); c.name = "ORIG_" + o.name
    bpy.context.scene.collection.objects.link(c); orig.append(c)
for o in bpy.context.scene.objects: o.select_set(o in meshes)
bpy.context.view_layer.objects.active = body
bpy.ops.object.join()
body = bpy.context.view_layer.objects.active
naam = body.name
log(f"avatar {naam}: hoogte {body.dimensions.z:.1f} mm, open randen {open_randen(body)}, botten {len(rig.data.bones)}")
if open_randen(body):
    actief(body)
    try:
        bpy.ops.click_joints.maak_gesloten()
    except RuntimeError as e:
        log(f"watertight fout {str(e)[:200]}")
    nieuw = bpy.context.view_layer.objects.active
    if nieuw is not body:
        body.hide_set(True); body = nieuw; naam = body.name
if not any(m.type == "ARMATURE" for m in body.modifiers):
    body.modifiers.new("Armature", "ARMATURE").object = rig
inst = bpy.context.scene.click_joints
inst.speling_mm, inst.as_bron, inst.uit_elkaar, inst.kogel_auto = 0.2, "CURSOR", False, True
actief(body)
try:
    r = bpy.ops.click_joints.figuur_uit_rig()
except RuntimeError as e:
    r = f"fout {str(e).strip()[:300]}"
fig = importlib.import_module("bl_ext.user_default.click_joints.betaald.figuur")
alle = fig.figuur_gewrichten(bpy.context.scene.objects, naam)
delen = [o for o in bpy.context.scene.objects if o.get("cj_figuur") == naam and o.visible_get() and o.type == "MESH"]
log(f"OVER {[o.get('cj_rig_overgeslagen') for o in delen][:1]}"); log(f"FIGUUR uitslag={r} gewrichten={len(alle)} delen={len(delen)}")
for x in alle: log(f"  {fig.regel(x)}")
for o in delen:
    log(f"  DEEL {o.name} soort={o.get('cj_soort')} deel={o.get('cj_deel')} bereik={o.get('cj_bereik_graden')} stand={o.get('cj_stand')} "
        f"grens={o.get('cj_grens_graden')} hoek={o.get('cj_hoek')}")
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(D, os.environ.get("CJ_UIT","figuur.blend")))
log("KLAAR")
