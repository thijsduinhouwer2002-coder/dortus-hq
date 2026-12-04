"""Drie beelden van een proef-figuur (#859): voor (avatar), uit elkaar, houding met bereikbogen.
Gebruik: python3 render3.py -- <figuur.blend> <uitmap>. Houding: deel B draait om lidas x buigkant, zoals
scharnier_beweeg.bereik in Pro (ellebogen 90 graden, linkerknie 70 graden)."""
import bpy, sys, math, os
from mathutils import Vector, Matrix
blend, uit = sys.argv[-2], sys.argv[-1]
def open_(): bpy.ops.wm.open_mainfile(filepath=blend)
def delen():
    return [o for o in bpy.context.scene.objects if o.type == "MESH" and o.visible_get() and o.get("cj_figuur")
            and "too_thin" not in o.name]
def camera(objs, naam, kleur="RANDOM"):
    sc = bpy.context.scene
    sc.render.engine = "BLENDER_WORKBENCH"; sc.display.shading.light = "STUDIO"; sc.display.shading.color_type = kleur
    sc.render.resolution_x = sc.render.resolution_y = 1200
    sc.world.color = (0.16, 0.16, 0.17) if sc.world else None
    for o in sc.objects:
        o.hide_render = o not in objs
    pts = [o.matrix_world @ Vector(c) for o in objs for c in o.bound_box]
    lo = Vector([min(p[i] for p in pts) for i in range(3)]); hi = Vector([max(p[i] for p in pts) for i in range(3)])
    mid = (lo + hi) / 2; size = max(hi - lo)
    cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); sc.collection.objects.link(cam); sc.camera = cam
    cam.data.type = "ORTHO"; cam.data.ortho_scale = size * 1.08; cam.data.clip_end = 100000
    # schuin van voren (de avatar kijkt naar +Y), zodat buigen naar voren zichtbaar is
    r = Vector((0.55, 1.0, 0.25)).normalized()
    cam.location = mid + r * size * 4
    cam.rotation_euler = (-r).to_track_quat("-Z", "Y").to_euler()
    sc.render.filepath = os.path.join(uit, naam); bpy.ops.render.render(write_still=True)
    print("BEELD", naam, [o.name for o in objs])
# 1 voor: de avatar zoals hij binnenkomt
open_()
body = bpy.data.objects.get("Body")
body.hide_set(False); body.hide_viewport = False
camera([body], "1-avatar-voor.png", "TEXTURE")
# 2 uit elkaar
open_()
ds = delen(); c = sum((o.matrix_world @ Vector(o.get("cj_centrum", (0, 0, 0))) if False else
                       sum((o.matrix_world @ Vector(v) for v in o.bound_box), Vector()) / 8 for o in ds), Vector()) / len(ds)
for o in ds:
    m = sum((o.matrix_world @ Vector(v) for v in o.bound_box), Vector()) / 8
    o.location += (m - c) * 0.35
camera(ds, "2-figuur-uit-elkaar.png")
# 3 houding met bereikbogen
open_()
ds = delen()
def draai(o, graden, teken=1):
    p, a, b = Vector(o["cj_scharnier_punt"]), Vector(o["cj_as"]), Vector(o["cj_buigkant"])
    ax = a.cross(b).normalized() * teken
    o.matrix_world = Matrix.Translation(p) @ Matrix.Rotation(math.radians(graden), 4, ax) @ Matrix.Translation(-p) @ o.matrix_world
    # boog 0 tot cj_stand graden in het buigvlak, straal 30 mm
    r = 30.0; stand = o.get("cj_stand", 135); n = 40
    pts = [p + (Matrix.Rotation(math.radians(stand * i / n), 3, a.cross(b).normalized()) @ (a * teken)) * r for i in range(n + 1)]
    cu = bpy.data.curves.new("boog", "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = 0.8
    sp = cu.splines.new("POLY"); sp.points.add(n)
    for i, q in enumerate(pts): sp.points[i].co = (*q, 1)
    bo = bpy.data.objects.new("boog", cu); bpy.context.scene.collection.objects.link(bo); bo.color = (1, 0.55, 0.1, 1)
    return bo
bogen = []
for o in ds:
    if o.get("cj_soort") != "SCHARNIER" or o.get("cj_scharnier_punt") is None:
        continue
    if o.get("cj_deel") == "B" and o.dimensions.z < 40:      # onderarm (lidas langs de arm, B is de onderarm)
        bogen.append(draai(o, 90))
    elif o.get("cj_deel") == "A" and o["cj_scharnier_punt"][0] > 0:  # linker scheen (A onder de knie)
        bogen.append(draai(o, -70, 1))
print("BUIGKANT", [(o.name, [round(x, 2) for x in o["cj_buigkant"]]) for o in ds if o.get("cj_soort") == "SCHARNIER"])
sc = bpy.context.scene
for o in ds: o.color = (0.55, 0.7, 0.9, 1)
for b in bogen: b.color = (1, 0.55, 0.1, 1)
camera(ds + bogen, "3-figuur-houding-bogen.png", "OBJECT")
