# Blender-scene in dezelfde stijl als producten/makerworld-gewrichten/omslag/maak/scene.py
import bpy, math, json, sys
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
args = json.load(open(sys.argv[sys.argv.index("--") + 1]))
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.unit_settings.scale_length = 0.001
def hexcol(h, a=1.0):
    h = h.lstrip("#"); c = [int(h[i:i+2], 16) / 255 for i in (0, 2, 4)]
    c = [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return (*c, a)
def mat(name, col, rough=0.42):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = hexcol(col); b.inputs["Roughness"].default_value = rough
    return m
MATS = {"fix": mat("fix", args.get("fix", "#F2EFE9")), "mov": mat("mov", args.get("mov", "#FF5A0A")),
        "floor": mat("floor", args.get("floor", "#1A2740"), rough=0.85)}
groups = {}
for o in args["objects"]:
    bpy.ops.wm.stl_import(filepath=o["f"])
    ob = bpy.context.selected_objects[0]
    ob.data.materials.append(MATS[o["mat"]])
    bpy.ops.object.shade_smooth_by_angle(angle=math.radians(35))
    g = o.get("group")
    if g:
        if g not in groups:
            e = bpy.data.objects.new(g, None); sc.collection.objects.link(e)
            gl = args["groups"][g]; e.location = gl["loc"]; e.rotation_euler = (0, 0, math.radians(gl["rotz"]))
            e.scale = (gl.get("scale", 1),) * 3
            groups[g] = e
        ob.parent = groups[g]
    else:
        ob.rotation_euler = (0, 0, math.radians(o.get("rotz", 0))); ob.location = o.get("loc", (0, 0, 0))
bpy.ops.mesh.primitive_plane_add(size=4000, location=(0, 0, 0))
bpy.context.active_object.data.materials.append(MATS["floor"])
cam_d = bpy.data.cameras.new("cam"); cam_d.lens = args.get("lens", 80)
cam = bpy.data.objects.new("cam", cam_d); sc.collection.objects.link(cam); sc.camera = cam
tgt = Vector(args.get("target", [0, 0, 0]))
el, az, dist = math.radians(args.get("el", 55)), math.radians(args.get("az", -90)), args.get("dist", 300)
cam.location = tgt + Vector((dist * math.cos(el) * math.cos(az), dist * math.cos(el) * math.sin(az), dist * math.sin(el)))
cam.rotation_euler = (tgt - cam.location).to_track_quat("-Z", "Y").to_euler()
cam_d.shift_x, cam_d.shift_y = args.get("shift", [0, 0])
def area(loc, energy, size, col="#FFFFFF"):
    l = bpy.data.lights.new("a", "AREA"); l.energy = energy; l.size = size; l.color = hexcol(col)[:3]
    o = bpy.data.objects.new("a", l); sc.collection.objects.link(o); o.location = loc
    o.rotation_euler = (tgt - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
K = args.get("key", 2.0e6); kl = args.get("keyloc", [-150, -120, 140]); ks = args.get("keysize", 90)
area((tgt.x + kl[0], tgt.y + kl[1], kl[2]), K, ks, "#FFF4E8")
area((tgt.x + 140, tgt.y - 30, 90), K * 0.35, 120, "#DDE8FF")
area((tgt.x + 30, tgt.y + 160, 110), K * 0.5, 110, "#FFFFFF")
w = bpy.data.worlds.new("w"); w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = hexcol("#3A4A66")
w.node_tree.nodes["Background"].inputs[1].default_value = args.get("world", 0.4)
sc.world = w
sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = args.get("samples", 32)
sc.cycles.use_denoising = True
sc.render.resolution_x = 1920; sc.render.resolution_y = 1440
sc.render.resolution_percentage = int(args.get("res", 0.4) * 100)
sc.view_settings.view_transform = "AgX"; sc.view_settings.look = args.get("look", "AgX - Punchy")
sc.render.filepath = args["out"]
bpy.ops.render.render(write_still=True)
bpy.context.view_layer.update()
pts = {}
for nm, p in args.get("points", {}).items():
    v = world_to_camera_view(sc, cam, Vector(p)); pts[nm] = [v.x, 1 - v.y]
json.dump(pts, open(args["out"] + ".json", "w"))
