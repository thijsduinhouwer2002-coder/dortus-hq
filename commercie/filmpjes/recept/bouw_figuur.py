"""Recept-proef: Click Joints Pro (zip als argument) 'Figure from rig' op AvatarSample_D (CC0), 200 mm. Bewaart avatar + figuur in een .blend."""
import importlib, os, sys
import bpy
import bmesh
D = os.path.dirname(os.path.abspath(__file__))
ARGV = sys.argv[sys.argv.index("--") + 1:]
ZIP, GLB, UIT = ARGV[0], ARGV[1], ARGV[2]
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
log(f"Pro geladen: {'figuur_uit_rig' in dir(bpy.ops.click_joints)}, zip {os.path.basename(ZIP)}")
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
if os.environ.get("CJ_SUBDIV"):
    # recept: VRoid-kleding is low-poly; zonder dit print (en rendert) de figuur met facetten. Eén niveau Catmull-Clark
    # vóór Figure from rig maakt de vorm zelf glad, dus print en render zijn allebei glad (eerlijk: geen rendertruc).
    for o in meshes:
        if o.name.startswith("ORIG_"): continue
        if o.data.shape_keys: o.shape_key_clear()   # vormsleutels (gezicht) blokkeren het toepassen
        m = o.modifiers.new("glad", "SUBSURF"); m.levels = m.render_levels = int(os.environ["CJ_SUBDIV"])
        bpy.context.view_layer.objects.active = o
        bpy.ops.object.modifier_move_to_index(modifier="glad", index=0)
        bpy.ops.object.modifier_apply(modifier="glad")
    log("subdiv toegepast")
for o in bpy.context.scene.objects: o.select_set(o in meshes)
bpy.context.view_layer.objects.active = body
bpy.ops.object.join()
body = bpy.context.view_layer.objects.active
naam = body.name
log(f"avatar {naam}: hoogte {body.dimensions.z:.1f} mm, open randen {open_randen(body)}, botten {len(rig.data.bones)}")
# ORIG-kopieën hangen aan dezelfde rig: Make watertight en Figure from rig nemen dan alle zichtbare meshes op die rig mee
# (gesloten.figuur_delen, issue 675). Dan smolten ze mee ("from Body + 3 parts") en herkende Pro 1.2.25 de rok niet
# als dun vel: de rok viel weg (GEZIEN 12 dec, 374 loose bits). Daarom verborgen tijdens het bouwen.
for c in orig: c.hide_set(True)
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
for c in orig: c.hide_set(False)
bpy.ops.wm.save_as_mainfile(filepath=UIT)
log("KLAAR")
