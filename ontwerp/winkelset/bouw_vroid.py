"""VRoid-figuur voor de winkelbeelden: AvatarSample_G (CC0) door Figure from rig van Pro, 300 mm, met de avatar zelf (ORIG_) erin voor de kleur.
mkdir -p <map>/bl_user; BLENDER_USER_RESOURCES=<map>/bl_user blender -b --factory-startup --python-exit-code 1 --python bouw_vroid.py -- <pro.zip> <avatar.glb> <uit.blend>
Zelfde stappen en instellingen als het beeld in voorbeeldfiguur-G (levering/maak_kit.py via ontwerp/voorbeeldfiguur/bron/bouw.py): botten TEMPERANCE,
hoogte op het lichaam, alles samen, Make watertight, speling 0,2 mm, as op CURSOR, kogel automatisch, niet uit elkaar, geen extra gladmaken.
Het merk vroid_kleur op de scene laat atelier.py de textuurroute kiezen (kleur_vroid.py). Bij twijfel stopt het zonder op te slaan."""
import bpy, sys, os, json, importlib, tomllib
ARG = sys.argv[sys.argv.index("--") + 1:]; ZIP, GLB, UIT = ARG[:3]; HOOGTE = float(os.environ.get("CJ_HOOGTE", "300")); VERSIE = os.environ.get("CJ_VERSIE", "1.2.30")
def log(t): print(f"[vroid] {t}", flush=True)
def stop(t): log("FOUT " + t); sys.stdout.flush(); os._exit(1)
def kies(obs, actief):
    bpy.context.view_layer.update()
    for o in bpy.context.view_layer.objects:
        if o is not None: o.select_set(False)
    for o in obs: o.select_set(True)
    bpy.context.view_layer.objects.active = actief
if "figuur_uit_rig" not in dir(bpy.ops.click_joints): bpy.ops.extensions.package_install_files(filepath=ZIP, repo="user_default", enable_on_install=True)
MAN = os.path.join(bpy.utils.user_resource("EXTENSIONS"), "user_default", "click_joints", "blender_manifest.toml")
with open(MAN, "rb") as f: man = tomllib.load(f)
if man["version"] != VERSIE or "figuur_uit_rig" not in dir(bpy.ops.click_joints): stop(f"geen Pro {VERSIE} in dit profiel maar {man['name']} {man['version']}")
log(f"{man['name']} {man['version']}")
sc = bpy.context.scene
for o in list(bpy.data.objects): bpy.data.objects.remove(o)
us = sc.unit_settings; us.system, us.scale_length, us.length_unit = "METRIC", 0.001, "MILLIMETERS"
bpy.ops.import_scene.gltf(filepath=GLB, bone_heuristic="TEMPERANCE")
for o in list(sc.objects):
    if o.name.startswith("Icosphere"): bpy.data.objects.remove(o)
rig = next(o for o in sc.objects if o.type == "ARMATURE"); meshes = [o for o in sc.objects if o.type == "MESH"]
body = bpy.data.objects.get("Body") or max(meshes, key=lambda o: len(o.data.polygons)); bpy.context.view_layer.update()
rig.scale = rig.scale * (HOOGTE / body.dimensions.z); kies(list(sc.objects), rig); bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
orig = []
for o in meshes:
    c = o.copy(); c.data = o.data.copy(); c.name = "ORIG_" + o.name; sc.collection.objects.link(c); orig.append(c)
kies(meshes, body); bpy.ops.object.join(); body = bpy.context.view_layer.objects.active
for c in orig: c.hide_set(True)   # anders neemt Pro ze mee (gesloten.figuur_delen, zelfde rig)
kies([body], body); bpy.ops.click_joints.maak_gesloten(); dicht = bpy.context.view_layer.objects.active
if dicht is not body: body.hide_set(True); body = dicht
if not any(m.type == "ARMATURE" for m in body.modifiers): body.modifiers.new("Armature", "ARMATURE").object = rig
inst = sc.click_joints; inst.speling_mm, inst.as_bron, inst.uit_elkaar, inst.kogel_auto = 0.2, "CURSOR", False, True
naam = body.name; log(f"{naam}: {body.dimensions.z:.1f} mm, {len(body.data.polygons)} vlakken"); kies([body], body)
r = bpy.ops.click_joints.figuur_uit_rig()
def mod(n): return importlib.import_module("bl_ext.user_default.click_joints." + n)
fig = mod("betaald.figuur"); alle = [fig.regel(x) for x in fig.figuur_gewrichten(sc.objects, naam)]
delen = [o for o in sc.objects if o.type == "MESH" and o.get("cj_figuur") == naam and o.visible_get()]
open_ = [o.name for o in delen if not mod("gesloten").is_gesloten(o)[0]]; samen = mod("betaald.heup_lijm").beide_dijen(bpy.context, rig, delen)
over = next((str(o.get("cj_rig_overgeslagen")) for o in delen if o.get("cj_rig_overgeslagen")), "")
log(f"uitslag {r}, {len(alle)} gewrichten, {len(delen)} delen, overgeslagen: {over or 'niets'}"); [log("  " + x) for x in alle]
eind = [o.name.lower().split(".")[0] for o in delen]
mist = [s for s in ("torso", *(f"{z} {l}" for z in ("left", "right") for l in ("upper arm", "forearm", "thigh", "shin"))) if not any(n.endswith(s) for n in eind)]
if mist or open_ or samen or any(o.get("cj_verlies") for o in delen): stop(f"mist {mist}, open {open_}, dijen samen {bool(samen)}, verlies {[o.name for o in delen if o.get('cj_verlies')]}")
for c in orig: c.hide_set(False)   # atelier leest hier de textuur en verbergt ze daarna zelf
sc["vroid_kleur"] = "textuur"
os.makedirs(os.path.dirname(os.path.abspath(UIT)), exist_ok=True); bpy.ops.wm.save_as_mainfile(filepath=UIT)
log("uitslag " + json.dumps(dict(gewrichten=alle, delen=eind, overgeslagen=over), ensure_ascii=False)); log("KLAAR")
