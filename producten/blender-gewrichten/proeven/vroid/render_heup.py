"""Keurbeeld #881: AvatarSample_D 300 mm na Figure from rig, beide heupen gebogen (scharnier, dij naar voren).
Gebruik: python3 render_heup.py -- <figuur.blend> <uit.png>. Elke heup draait zijn dij plus het onderbeen eronder om
de as van het heupscharnier (cj_as x cj_buigkant, zoals render3.py en scharnier_beweeg.bereik), tot het gemeten
bereik (cj_bereik_graden) of 45 graden, wat kleiner is. Oranje boog: het gemeten bereik."""
import bpy, sys, math
from mathutils import Vector, Matrix
blend, uit = sys.argv[-2], sys.argv[-1]
bpy.ops.wm.open_mainfile(filepath=blend)
sc = bpy.context.scene
ds = [o for o in sc.objects if o.type == "MESH" and o.visible_get() and o.get("cj_figuur") and "too_thin" not in o.name]
def midden(o):
    return sum((o.matrix_world @ Vector(v) for v in o.bound_box), Vector()) / 8
sch = [o for o in ds if o.get("cj_soort") == "SCHARNIER" and o.get("cj_deel") == "B" and o.get("cj_scharnier_punt")]
# heup: B-deel van een scharnier met lidas omlaag en het hoogste draaipunt per kant
heupen = {}
for o in sch:
    p = Vector(o["cj_scharnier_punt"])
    if Vector(o["cj_as"]).z > -0.7:
        continue
    k = "x+" if p.x > 0 else "x-"  # per kant; de naam van het deel zegt links of rechts
    if k not in heupen or p.z > Vector(heupen[k]["cj_scharnier_punt"]).z:
        heupen[k] = o
print("HEUPEN", {k: (o.name, round(o.get("cj_bereik_graden", 0), 1)) for k, o in heupen.items()})
bogen = []
for k, o in heupen.items():
    p, a, b = Vector(o["cj_scharnier_punt"]), Vector(o["cj_as"]), Vector(o["cj_buigkant"])
    ax = a.cross(b).normalized()
    bereik = float(o.get("cj_bereik_graden", 0))
    g = min(bereik, 45.0)
    # dij plus alles van dat been onder de heup (onderbeen)
    been = [o] + [d for d in ds if d is not o and (midden(d).x > 0) == (p.x > 0) and midden(d).z < p.z - 5
                  and abs(midden(d).x) < 60]
    R = Matrix.Translation(p) @ Matrix.Rotation(math.radians(g), 4, ax) @ Matrix.Translation(-p)
    for d in been:
        d.matrix_world = R @ d.matrix_world
    print("GEBOGEN", k, round(g, 1), "van", round(bereik, 1), [d.name for d in been])
    r, n = 25.0, 30
    pts = [p + (Matrix.Rotation(math.radians(bereik * i / n), 3, ax) @ a) * r for i in range(n + 1)]
    cu = bpy.data.curves.new("boog", "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = 0.7
    sp = cu.splines.new("POLY"); sp.points.add(n)
    for i, q in enumerate(pts): sp.points[i].co = (*q, 1)
    bo = bpy.data.objects.new("boog", cu); sc.collection.objects.link(bo); bo.color = (1, 0.55, 0.1, 1); bogen.append(bo)
for o in ds: o.color = (0.55, 0.7, 0.9, 1)
sc.render.engine = "BLENDER_WORKBENCH"; sc.display.shading.light = "STUDIO"; sc.display.shading.color_type = "OBJECT"
sc.render.resolution_x, sc.render.resolution_y = 1000, 1200
alle = ds + bogen
for o in sc.objects: o.hide_render = o not in alle
pts = [o.matrix_world @ Vector(c) for o in ds for c in o.bound_box]
lo = Vector([min(q[i] for q in pts) for i in range(3)]); hi = Vector([max(q[i] for q in pts) for i in range(3)])
mid, size = (lo + hi) / 2, max(hi - lo)
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); sc.collection.objects.link(cam); sc.camera = cam
cam.data.type = "ORTHO"; cam.data.ortho_scale = size * 1.05; cam.data.clip_end = 100000
r = Vector((1.0, 0.35, 0.12)).normalized()   # van opzij en iets van voren (de avatar kijkt naar +Y)
cam.location = mid + r * size * 4
cam.rotation_euler = (-r).to_track_quat("-Z", "Y").to_euler()
sc.render.filepath = uit; bpy.ops.render.render(write_still=True)
print("BEELD", uit)
