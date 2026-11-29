"""r2 (Daan #482): plus RK_TWEE=1 voor ook een Elbow in de andere arm (RK_HE2 = as), zodat beide armen buigen.
Render voor het eerste beeld van de Short Pro 'STL zonder rig' (Beeldmaker, 29 nov 2026, issue #477).

De Knight-STL van regisseur-34 (Quaternius, Ultimate Monsters, CC0 1.0, https://quaternius.com/packs/ultimatemonsters.html;
STL gemaakt met producten/blender-gewrichten/e2e/gids_stl_bron.py, 250 mm hoog) krijgt met de echte knoppen Knee en
Elbow van Click Joints Pro (bpy.ops.click_joints.plaats_preset) een scharnier in knie en elleboog. Daarna buigt de
pose van de add-on (betaald/scharnier_beweeg.pose, alleen de weergave, binnen het gemeten bereik) knie en elleboog.
Cycles, doorzichtige achtergrond. Geen AI-beeld, geen foto van een print.

    blender -b --factory-startup --python render_knight.py -- <pro zip> <figure.stl> <gewrichten.json> <uit.png> <uit.json> [samples]
Omgeving: RK_KNIE en RK_ELLEBOOG = buiggraden van de pose (standaard 55 en 70), RK_BX, RK_BY = maat (900x1300).
"""
import importlib
import json
import math
import os
import sys

import bpy
from mathutils import Matrix, Vector

a = sys.argv[sys.argv.index("--") + 1:]
ZIP, STL, GEW, UIT, UITJ = a[:5]
SAMPLES = int(a[5]) if len(a) > 5 else 64
KNIE_G = float(os.environ.get("RK_KNIE", "55"))
EL_G = float(os.environ.get("RK_ELLEBOOG", "70"))
BX, BY = int(os.environ.get("RK_BX", "900")), int(os.environ.get("RK_BY", "1300"))
uit = {"blender": bpy.app.version_string}


def srgb(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple((x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4) for x in c)


bpy.ops.extensions.package_install_files(filepath=ZIP, repo="user_default", enable_on_install=True)
beweeg = importlib.import_module("bl_ext.user_default.click_joints.betaald.scharnier_beweeg")
fig = importlib.import_module("bl_ext.user_default.click_joints.betaald.figuur")

s = bpy.context.scene
for o in list(s.objects):
    bpy.data.objects.remove(o)
s.unit_settings.system, s.unit_settings.scale_length, s.unit_settings.length_unit = "METRIC", 0.001, "MILLIMETERS"
bpy.ops.wm.stl_import(filepath=STL)
ob = bpy.context.active_object
ob.name = "knight"
uit["figuur_mm"] = [round(v, 1) for v in ob.dimensions]
gew = json.load(open(GEW))
inst = s.click_joints
inst.speling_mm, inst.as_bron, inst.uit_elkaar, inst.kogel_auto = 0.2, "CURSOR", False, True


def cursor(plek, lid, h):
    lid, h = Vector(lid).normalized(), Vector(h).normalized()
    y = lid.cross(h).normalized()
    h = y.cross(lid).normalized()
    m = Matrix.Identity(4)
    for i, v in enumerate((h, y, lid)):
        m.col[i][:3] = v
    m.col[3][:3] = plek
    c = s.cursor
    c.rotation_mode = "QUATERNION"
    c.matrix = m


def actief(o):
    for x in s.objects:
        x.select_set(False)
    o.select_set(True)
    bpy.context.view_layer.objects.active = o


def delen():
    """Zichtbare delen (de add-on verbergt het origineel na het snijden)."""
    return [o for o in s.objects if o.type == "MESH" and o.visible_get()]


# knie: rechterbeen van de Knight (zoals de Short), elleboog: de andere arm
kn = gew["LowerLeg.L"]
actief(ob)
cursor((23.6, -6.0, 45.8), kn["richting"], (float(os.environ.get("RK_HK", "1")), 0, 0))   # zelfde punt als de Short (pro_stl.py KNIE)
r = bpy.ops.click_joints.plaats_preset(deel="KNEE")
uit["knee"] = str(r)
ns = [o.name for o in delen()]
uit["na_knee"] = ns
# het deel met de arm: het deel dat het dichtst bij de elleboog ligt
el = gew["LowerArm.R"]
elv = Vector((-57.6, 0.0, 164.4))
arm = min(delen(), key=lambda o: min((o.matrix_world @ v.co - elv).length for v in list(o.data.vertices)[::7]))
actief(arm)
he = float(os.environ.get("RK_HE", "1"))
cursor((-57.6, 0.0, 164.4), el["richting"], (0, he, 0) if os.environ.get("RK_EL_OP") else (0, 0, he))   # RK_EL_OP: elleboog buigt omhoog   # zelfde punt als de Short (pro_stl.py ELLEBOOG)
r = bpy.ops.click_joints.plaats_preset(deel="ELBOW")
uit["elbow"] = str(r)
if os.environ.get("RK_TWEE"):
    el2 = gew["LowerArm.L"]
    elv2 = Vector([float(c) for c in os.environ.get("RK_EL2", "61.0,0.0,164.4").split(",")])   # punt van de andere elleboog
    arm2 = min(delen(), key=lambda o: min((o.matrix_world @ v.co - elv2).length for v in list(o.data.vertices)[::7]))
    actief(arm2)
    he2 = float(os.environ.get("RK_HE2", "1"))
    cursor(tuple(elv2), el2["richting"], (0, he2, 0) if os.environ.get("RK_EL_OP") else (0, 0, he2))
    r = bpy.ops.click_joints.plaats_preset(deel="ELBOW")
    uit["elbow2"] = str(r)
uit["delen"] = {o.name: [round(v) for v in o.dimensions] for o in delen()}
recs = {}
for o in delen():
    for rec in fig.lees(o):
        recs[rec["naam"]] = rec.get("graden")
uit["gewrichten"] = recs
print("RK", json.dumps(uit), flush=True)

if os.environ.get("RK_UIT"):
    inst.uit_elkaar = True   # echte schakelaar Exploded view van het paneel (alleen de weergave)
uit["exploded"] = bool(inst.uit_elkaar)

# pose: per scharnier deel A en B zoeken en binnen het bereik buigen
paren = {}
for o in delen():
    if o.get("cj_soort") == "SCHARNIER" and o.get("cj_deel") == "B":
        paren[o.name] = o
pose = {}
for o in delen():
    if o.get("cj_soort") != "SCHARNIER" or o.get("cj_deel") != "B":
        continue
    p = Vector(o.get("cj_scharnier_punt", (0, 0, 0)))
    knie = p.z < 100
    g = KNIE_G if knie else EL_G
    g = min(g, float(o.get("cj_bereik_graden", g)) - 3)
    pa = min((x for x in delen() if x is not o and x.get("cj_deel") != "B"),
             key=lambda x: min((x.matrix_world @ v.co - p).length for v in list(x.data.vertices)[::5]))
    bpy.context.view_layer.update()
    voor = sum((o.matrix_world @ v.co for v in o.data.vertices), Vector()) / len(o.data.vertices)
    beweeg.pose(pa, o, g * float(os.environ.get("RK_TEKEN_KNIE" if knie else ("RK_TEKEN_EL2" if p.x > 0 else "RK_TEKEN_EL"), "1")))
    bpy.context.view_layer.update()
    na = sum((o.matrix_world @ v.co for v in o.data.vertices), Vector()) / len(o.data.vertices)
    print("RK VERSCHUIF", o.name, [round(c, 1) for c in (na - voor)], flush=True)
    pose[o.name] = [round(g, 1), [round(c, 1) for c in p]]
uit["pose"] = pose

for o in s.objects:
    if o.type == "MESH" and not o.visible_get():
        o.hide_render = True
uit["zichtbaar"] = [o.name for o in delen()]

# kleur: oranje zoals de Short, satijn
mat = bpy.data.materials.new("oranje")
mat.use_nodes = True
bs = mat.node_tree.nodes["Principled BSDF"]
bs.inputs["Base Color"].default_value = srgb(os.environ.get("RK_KLEUR", "E8743B")) + (1,)
bs.inputs["Roughness"].default_value = 0.42
mat_b = mat.copy()
mat_b.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = srgb(os.environ.get("RK_KLEUR_B", "E8743B")) + (1,)
for o in delen():
    o.data.materials.clear()
    o.data.materials.append(mat_b if o.get("cj_deel") == "B" else mat)
    o.color = (1, 1, 1, 1)

# camera en licht
bpy.context.view_layer.update()
lo = Vector((min(min((o.matrix_world @ v.co)[i] for v in o.data.vertices) for o in delen()) for i in range(3)))
hi = Vector((max(max((o.matrix_world @ v.co)[i] for v in o.data.vertices) for o in delen()) for i in range(3)))
mid = (lo + hi) / 2
FOCUS = os.environ.get("RK_FOCUS", "")
if FOCUS:
    mid = Vector(next(p for n, (g, p) in pose.items() if (p[2] < 100) == (FOCUS == "knie")))
cam_d = bpy.data.cameras.new("cam")
cam_d.lens = float(os.environ.get("RK_LENS", "70"))
cam = bpy.data.objects.new("cam", cam_d)
s.collection.objects.link(cam)
draai = math.radians(float(os.environ.get("RK_DRAAI", "-28")))
kantel = math.radians(float(os.environ.get("RK_KANTEL", "8")))
afst = float(os.environ.get("RK_AFST", "1150"))
cam.location = mid + Vector((math.sin(draai) * math.cos(kantel), -math.cos(draai) * math.cos(kantel), math.sin(kantel))) * afst
cam.rotation_euler = (mid - cam.location).to_track_quat("-Z", "Y").to_euler()
s.camera = cam
cam_d.clip_end = 10000
s.render.resolution_x, s.render.resolution_y = BX, BY
s.render.film_transparent = True
s.render.engine = "CYCLES"
s.cycles.samples = SAMPLES
s.cycles.use_denoising = True
s.view_settings.view_transform = "AgX"
s.view_settings.look = "AgX - Medium High Contrast"


def licht(naam, soort, energie, plek, kleur=(1, 1, 1), maat=300):
    d = bpy.data.lights.new(naam, soort)
    d.energy = energie
    d.color = kleur
    if soort == "AREA":
        d.size = maat
    o = bpy.data.objects.new(naam, d)
    o.location = mid + Matrix.Rotation(draai + math.radians(28), 3, "Z") @ Vector(plek)   # licht draait mee met de camera
    o.rotation_euler = (mid - o.location).to_track_quat("-Z", "Y").to_euler()
    s.collection.objects.link(o)


licht("sleutel", "AREA", 9.0e6, (-500, -700, 500), (1, 0.95, 0.88), 400)
licht("rand", "AREA", 8.0e6, (600, 500, 300), (0.75, 0.6, 1.0), 300)
licht("vul", "AREA", 2.5e6, (600, -600, -100), (1, 1, 1), 500)
w = bpy.data.worlds.new("w")
s.world = w
w.use_nodes = True
w.node_tree.nodes["Background"].inputs["Color"].default_value = (0.02, 0.015, 0.03, 1)

# schermpunten van de scharnieren voor de labels
from bpy_extras.object_utils import world_to_camera_view
bpy.context.view_layer.update()
punten = {}
for naam, (g, p) in pose.items():
    v = world_to_camera_view(s, cam, Vector(p))
    punten[naam] = [round(v.x * BX), round((1 - v.y) * BY), g]
uit["schermpunten"] = punten
s.render.filepath = UIT
bpy.ops.render.render(write_still=True)
json.dump(uit, open(UITJ, "w"), indent=1)
print("RK KLAAR", json.dumps(uit), flush=True)
