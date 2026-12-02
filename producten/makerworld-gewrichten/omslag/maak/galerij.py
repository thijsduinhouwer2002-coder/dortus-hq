# Galerijbeelden in dezelfde stijl als de omslag: zelfde materialen, vloer, licht en kleurlook als scene.py.
# Gebruik: python galerij.py -- '<json>'   (bpy 5.3 uit pip). De json staat per beeld in galerij.json.
import bpy, math, json, sys
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view

args = json.loads(sys.argv[sys.argv.index("--") + 1])
RES = args.get("res", 0.5)
OUT = args["out"]
D = args.get("dir", "/tmp/mwgal/")

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.unit_settings.scale_length = 0.001

def hexcol(h, a=1.0):
    h = h.lstrip("#")
    c = [int(h[i:i+2], 16) / 255 for i in (0, 2, 4)]
    c = [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return (*c, a)

def mat(name, col, rough=0.42):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = hexcol(col)
    b.inputs["Roughness"].default_value = rough
    return m

M = {"fix": mat("fix", args.get("fix", "#F2EFE9")),
     "mov": mat("mov", args.get("mov", "#FF5A0A")),
     "arc": mat("arc", "#FFFFFF", rough=0.6)}
M_FLOOR = mat("floor", args.get("floor", "#1A2740"), rough=0.85)

for o in args["objects"]:
    bpy.ops.wm.stl_import(filepath=(o["stl"] if o["stl"].startswith("/") else D + o["stl"]) + ".stl")
    ob = bpy.context.selected_objects[0]
    ob.data.materials.append(M[o.get("mat", "fix")])
    bpy.ops.object.shade_smooth_by_angle(angle=math.radians(35))
    ob.rotation_euler = (0, 0, math.radians(o.get("rotz", 0)))
    ob.location = o.get("loc", [0, 0, 0])

# sweep arcs with an arrow head: centre, radius, start and end angle (degrees), height, thickness
for a in args.get("arcs", []):
    cx, cy = a["c"]; r = a["r"]; z = a["z"]; w = a.get("w", 1.0)
    a0, a1 = a["a0"], a["a1"]
    cu = bpy.data.curves.new("arc", "CURVE")
    cu.dimensions = "3D"
    sp = cu.splines.new("POLY")
    n = 40
    sp.points.add(n - 1)
    for i in range(n):
        t = math.radians(a0 + (a1 - a0) * i / (n - 1))
        sp.points[i].co = (cx + r * math.cos(t), cy + r * math.sin(t), z, 1)
    cu.bevel_depth = w
    cu.bevel_resolution = 4
    ob = bpy.data.objects.new("arc", cu)
    ob.data.materials.append(M["arc"])
    sc.collection.objects.link(ob)
    t = math.radians(a1)
    sgn = 1 if a1 > a0 else -1
    bpy.ops.mesh.primitive_cone_add(radius1=w * 2.9, depth=w * 6.7, location=(0, 0, 0))
    cone = bpy.context.active_object
    cone.data.materials.append(M["arc"])
    tang = Vector((-math.sin(t), math.cos(t), 0)) * sgn
    cone.rotation_euler = Vector((0, 0, 1)).rotation_difference(tang).to_euler()
    cone.location = Vector((cx + r * math.cos(t), cy + r * math.sin(t), z)) + tang * w * 2.8

# straight arrows: from, to, thickness
for a in args.get("arrows", []):
    p0, p1 = Vector(a["from"]), Vector(a["to"]); w = a.get("w", 1.0)
    d = p1 - p0
    bpy.ops.mesh.primitive_cylinder_add(radius=w, depth=d.length - w * 6, location=p0 + d * 0.5 - d.normalized() * w * 3)
    cyl = bpy.context.active_object
    cyl.rotation_euler = Vector((0, 0, 1)).rotation_difference(d.normalized()).to_euler()
    cyl.data.materials.append(M["arc"])
    bpy.ops.mesh.primitive_cone_add(radius1=w * 2.9, depth=w * 6.7, location=p1 - d.normalized() * w * 3.3)
    cone = bpy.context.active_object
    cone.rotation_euler = Vector((0, 0, 1)).rotation_difference(d.normalized()).to_euler()
    cone.data.materials.append(M["arc"])

bpy.ops.mesh.primitive_plane_add(size=4000, location=(0, 0, 0))
bpy.context.active_object.data.materials.append(M_FLOOR)

cam_d = bpy.data.cameras.new("cam")
cam_d.lens = args.get("lens", 80)
cam = bpy.data.objects.new("cam", cam_d)
sc.collection.objects.link(cam)
sc.camera = cam
tgt = Vector(args.get("target", [0, 0, 0]))
el, az, dist = math.radians(args.get("el", 48)), math.radians(args.get("az", -90)), args.get("dist", 400)
cam.location = tgt + Vector((dist * math.cos(el) * math.cos(az), dist * math.cos(el) * math.sin(az), dist * math.sin(el)))
cam.rotation_euler = (tgt - cam.location).to_track_quat("-Z", "Y").to_euler()
cam_d.shift_x, cam_d.shift_y = args.get("shift", [0, 0])

def area(loc, energy, size, col="#FFFFFF"):
    l = bpy.data.lights.new("a", "AREA")
    l.energy = energy
    l.size = size
    l.color = hexcol(col)[:3]
    o = bpy.data.objects.new("a", l)
    sc.collection.objects.link(o)
    o.location = loc
    o.rotation_euler = (tgt - Vector(loc)).to_track_quat("-Z", "Y").to_euler()

# same three lights as the cover, placed around the target in the same way
K = args.get("key", 9.0e6)
kl = args.get("keyloc", [-260, -220, 160])
area((tgt.x + kl[0], tgt.y + kl[1], kl[2]), K, args.get("keysize", 200), "#FFF4E8")
area((tgt.x + 300, tgt.y - 50, 200), K * 0.35, 300, "#DDE8FF")
area((tgt.x + 50, tgt.y + 350, 250), K * 0.5, 250, "#FFFFFF")

w = bpy.data.worlds.new("w")
w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = hexcol("#3A4A66")
w.node_tree.nodes["Background"].inputs[1].default_value = args.get("world", 0.4)
sc.world = w

sc.render.engine = "CYCLES"
sc.cycles.device = "CPU"
sc.cycles.samples = args.get("samples", 32)
sc.cycles.use_denoising = True
sc.render.resolution_x = 1920
sc.render.resolution_y = 1440
sc.render.resolution_percentage = int(RES * 100)
sc.view_settings.view_transform = "AgX"
sc.view_settings.look = args.get("look", "AgX - Punchy")
sc.render.filepath = OUT
bpy.ops.render.render(write_still=True)

bpy.context.view_layer.update()
pts = {}
for nm, p in args.get("points", {}).items():
    v = world_to_camera_view(sc, cam, Vector(p))
    pts[nm] = [v.x, 1 - v.y]
json.dump(pts, open(OUT + ".json", "w"))
