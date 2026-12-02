import bpy, math, json, sys, os
from mathutils import Vector, Matrix
from bpy_extras.object_utils import world_to_camera_view

args = json.loads(sys.argv[sys.argv.index("--") + 1]) if "--" in sys.argv else {}
RES = args.get("res", 0.5)
SAMPLES = args.get("samples", 32)
OUT = args.get("out", "/tmp/rnd/r.png")
D = "/tmp/rnd/"

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.unit_settings.scale_length = 0.001

def hexcol(h, a=1.0):
    h = h.lstrip("#")
    c = [int(h[i:i+2], 16) / 255 for i in (0, 2, 4)]
    c = [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return (*c, a)

def mat(name, col, rough=0.42, coat=0.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = hexcol(col)
    b.inputs["Roughness"].default_value = rough
    try:
        b.inputs["Coat Weight"].default_value = coat
    except Exception:
        pass
    return m

M_FIX = mat("fix", args.get("fix", "#F2EFE9"))
M_MOV = mat("mov", args.get("mov", "#FF6B1A"))
M_ARC = mat("arc", args.get("arc", "#FFFFFF"), rough=0.6)
M_FLOOR = mat("floor", args.get("floor", "#24324A"), rough=0.85)

def load(f, m, loc=(0, 0, 0), rotz=0.0):
    bpy.ops.wm.stl_import(filepath=D + f + ".stl")
    o = bpy.context.selected_objects[0]
    o.data.materials.append(m)
    bpy.ops.object.shade_smooth_by_angle(angle=math.radians(35))
    o.rotation_euler = (0, 0, math.radians(rotz))
    o.location = loc
    return o

groups = {}
def group(parts, loc, rotz, name=None):
    e = bpy.data.objects.new("g", None)
    sc.collection.objects.link(e)
    for p in parts:
        p.parent = e
    e.location = loc
    e.rotation_euler = (0, 0, math.radians(rotz))
    if name: groups[name] = e
    return e

L = args.get("layout", {})
# hero hinge, bent to its stop
hg = L.get("hero", [0, 0, 0])
hero = group([load(args.get("ha","ha"), M_FIX), load(args.get("hb","hb"), M_MOV)], (hg[0], hg[1], 0), hg[2], "hero")
# straight hinge
sg = L.get("straight", [60, 0, 0])
straight = group([load("ha", M_FIX), load("hb0", M_MOV)], (sg[0], sg[1], 0), sg[2], "straight")
# ball joints
for key, f in (("ball1", args.get("bbt","bbt")), ("ball2", args.get("bb","bb"))):
    bg = L.get(key)
    if bg:
        group([load(args.get("bs","bs"), M_FIX), load(f, M_MOV)], (bg[0], bg[1], 0), bg[2], key)
# strip
st = L.get("strip", [0, -60, 0])
strip = group([load("strip_a", M_FIX), load("strip_b", M_MOV)], (st[0], st[1], 0), st[2], "strip")

# sweep arc on the hero hinge (real geometry, lies just above the parts)
arc_r = args.get("arc_r", 34)
a0, a1 = 90 + 6, 90 + 114
if args.get("show_arc", True):
    cu = bpy.data.curves.new("arc", "CURVE")
    cu.dimensions = "3D"
    sp = cu.splines.new("POLY")
    n = 40
    sp.points.add(n - 1)
    for i in range(n):
        a = math.radians(a0 + (a1 - a0) * i / (n - 1))
        sp.points[i].co = (arc_r * math.cos(a), arc_r * math.sin(a), args.get("arc_z",10.5), 1)
    cu.bevel_depth = args.get("arc_w",0.9)
    cu.bevel_resolution = 4
    arc = bpy.data.objects.new("arc", cu)
    arc.data.materials.append(M_ARC)
    sc.collection.objects.link(arc)
    arc.parent = hero
    # arrow head at the end
    a = math.radians(a1)
    bpy.ops.mesh.primitive_cone_add(radius1=args.get("arc_w",0.9)*2.9, depth=args.get("arc_w",0.9)*6.7, location=(0, 0, 0))
    cone = bpy.context.active_object
    cone.data.materials.append(M_ARC)
    tang = Vector((-math.sin(a), math.cos(a), 0))
    cone.rotation_euler = Vector((0, 0, 1)).rotation_difference(tang).to_euler()
    cone.location = Vector((arc_r * math.cos(a), arc_r * math.sin(a), args.get("arc_z",10.5))) + tang * args.get("arc_w",0.9)*2.8
    cone.parent = hero

# floor
bpy.ops.mesh.primitive_plane_add(size=4000, location=(0, 0, 0))
bpy.context.active_object.data.materials.append(M_FLOOR)

# camera
cam_d = bpy.data.cameras.new("cam")
cam_d.lens = args.get("lens", 70)
cam = bpy.data.objects.new("cam", cam_d)
sc.collection.objects.link(cam)
sc.camera = cam
tgt = Vector(args.get("target", [50, 0, 0]))
el, az, dist = [math.radians(args.get("el", 55)), math.radians(args.get("az", -90)), args.get("dist", 420)]
cam.location = tgt + Vector((dist * math.cos(el) * math.cos(az), dist * math.cos(el) * math.sin(az), dist * math.sin(el)))
d = tgt - cam.location
cam.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
sx = args.get("shift", [0, 0])
cam_d.shift_x, cam_d.shift_y = sx

# lights
def area(loc, energy, size, col="#FFFFFF"):
    l = bpy.data.lights.new("a", "AREA")
    l.energy = energy
    l.size = size
    l.color = hexcol(col)[:3]
    o = bpy.data.objects.new("a", l)
    sc.collection.objects.link(o)
    o.location = loc
    o.rotation_euler = (tgt - Vector(loc)).to_track_quat("-Z", "Y").to_euler()

K = args.get("key", 6.0e6)
kl = args.get("keyloc", [-250, -150, 400])
area((tgt.x + kl[0], tgt.y + kl[1], kl[2]), K, args.get("keysize", 300), "#FFF4E8")
area((tgt.x + 300, tgt.y - 50, 200), K * 0.35, 300, "#DDE8FF")
area((tgt.x + 50, tgt.y + 350, 250), K * 0.5, 250, "#FFFFFF")

w = bpy.data.worlds.new("w")
w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = hexcol("#3A4A66")
w.node_tree.nodes["Background"].inputs[1].default_value = args.get("world", 0.6)
sc.world = w

sc.render.engine = "CYCLES"
sc.cycles.device = "CPU"
sc.cycles.samples = SAMPLES
sc.cycles.use_denoising = True
sc.render.resolution_x = 1920
sc.render.resolution_y = 1440
sc.render.resolution_percentage = int(RES * 100)
sc.view_settings.view_transform = "AgX"
sc.view_settings.look = args.get("look", "AgX - Medium High Contrast")
sc.render.filepath = OUT
bpy.ops.render.render(write_still=True)

# project points for labels
bpy.context.view_layer.update()
pts = {}
def proj(name, obj, local):
    p = obj.matrix_world @ Vector(local)
    v = world_to_camera_view(sc, cam, p)
    pts[name] = [v.x, 1 - v.y]
for nm, ang in (("arc_end", a1), ("arc_start", a0), ("arc_mid", (a0+a1)/2)):
    proj(nm, hero, (arc_r * math.cos(math.radians(ang)), arc_r * math.sin(math.radians(ang)), args.get("arc_z",10.5)))
proj("hero_pin", hero, (0, 0, 10))
proj("strip_c", strip, (68, -30, 0))
for k, o in groups.items():
    proj(k, o, (0, 0, 0))
json.dump(pts, open(OUT + ".json", "w"))
