"""Twee renders van precies deze bestanden (#1033). python3 render_zwaard.py <samples>
1) beelden/zwaard-delen-1600x1200.jpg: de 5 stukken uit de .blend, liggend uit elkaar in bouwvolgorde, met de pennen.
2) beelden/zwaard-bed-1600x1200.jpg: de STL-bestanden zoals ze geëxporteerd zijn (rechtop op het snijvlak), van boven
   schuin, pengaten en gravure zichtbaar. Cycles, geen bewerking achteraf, geen foto van een print.
"""
import bpy  # noqa: I001
import math
import os
import sys

from mathutils import Matrix, Vector

HIER = os.path.dirname(os.path.abspath(__file__))
SAMPLES = int(sys.argv[1]) if len(sys.argv) > 1 else 64
KLEUREN = ["E8743B", "3B8EE8", "57B85A", "E8C33B", "9B5DE5", "D0D0D0", "D0D0D0"]


def srgb(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return [((x + 0.055) / 1.055) ** 2.4 if x > 0.04045 else x / 12.92 for x in c] + [1]


def plastic(naam, h):
    m = bpy.data.materials.new(naam)
    b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    b.inputs["Base Color"].default_value = srgb(h)
    b.inputs["Roughness"].default_value = 0.45
    return m


def studio(midden, grootte):
    s = bpy.context.scene
    bpy.ops.mesh.primitive_plane_add(size=grootte * 8, location=(midden.x, midden.y, 0))
    vloer = bpy.context.object
    vloer.data.materials.append(plastic("vloer", "23212B"))
    for loc, e, sz in (((-1, -1.2, 1.6), 3.0, 1.2), ((1.3, -0.4, 1.2), 1.4, 0.8), ((0, 1.5, 1.4), 1.6, 1.0)):
        bpy.ops.object.light_add(type="AREA", location=midden + Vector(loc) * grootte)
        li = bpy.context.object
        li.data.energy = e * grootte ** 2 * 6
        li.data.size = sz * grootte
        li.rotation_euler = (midden - li.location).to_track_quat("-Z", "Y").to_euler()
    s.world = bpy.data.worlds.new("w")
    s.world.use_nodes = True
    s.world.node_tree.nodes["Background"].inputs[0].default_value = srgb("2B2833")
    s.world.node_tree.nodes["Background"].inputs[1].default_value = 0.4


def camera(objs, richting, lens=60, marge=1.12):
    s = bpy.context.scene
    pts = [o.matrix_world @ Vector(c) for o in objs for c in o.bound_box]
    lo = Vector([min(p[i] for p in pts) for i in range(3)])
    hi = Vector([max(p[i] for p in pts) for i in range(3)])
    midden = (lo + hi) / 2
    bpy.ops.object.camera_add()
    cam = bpy.context.object
    cam.data.lens = lens
    cam.data.clip_start, cam.data.clip_end = 1.0, 100000.0
    s.camera = cam
    d = richting.normalized()
    afst = (hi - lo).length * 1.2
    for _ in range(40):  # schuif tot alles in beeld past
        cam.location = midden + d * afst
        cam.rotation_euler = (-d).to_track_quat("-Z", "Y").to_euler()
        bpy.context.view_layer.update()
        from bpy_extras.object_utils import world_to_camera_view
        uv = [world_to_camera_view(s, cam, p) for p in pts]
        w = max(max(q.x for q in uv) - 0.5, 0.5 - min(q.x for q in uv), max(q.y for q in uv) - 0.5, 0.5 - min(q.y for q in uv))
        afst *= (w * 2 * marge) ** 0.7
    return midden, (hi - lo).length


def render(uit):
    s = bpy.context.scene
    s.render.engine = "CYCLES"
    s.cycles.device = "CPU"
    s.cycles.samples = SAMPLES
    s.cycles.use_denoising = True
    s.render.resolution_x, s.render.resolution_y = 1600, 1200
    s.render.image_settings.file_format = "JPEG"
    s.render.image_settings.quality = 92
    s.view_settings.view_transform = "AgX"
    s.render.filepath = uit
    bpy.ops.render.render(write_still=True)
    print("[render]", uit, flush=True)


os.makedirs(os.path.join(HIER, "beelden"), exist_ok=True)

# ---- 1: stukken uit de .blend, liggend uit elkaar
bpy.ops.wm.open_mainfile(filepath=os.path.join(HIER, "click_cuts_sword_example.blend"))
s = bpy.context.scene
for c in s.collection.children:
    if c.name == "Whole sword":
        s.collection.children.unlink(c)
stukken = sorted((o for o in s.objects if o.get("sj_stuk")), key=lambda o: o["sj_stuk"])
for o in list(s.objects):
    if o not in stukken:
        bpy.data.objects.remove(o)
R = Matrix.Rotation(math.pi / 2, 4, "Y")
x = 0.0
for i, o in enumerate(stukken):
    o.matrix_world = R @ o.matrix_world
    bpy.context.view_layer.update()
    pts = [o.matrix_world @ Vector(c) for c in o.bound_box]
    lo = Vector([min(p[k] for p in pts) for k in range(3)])
    o.matrix_world = Matrix.Translation(Vector((x - lo.x, 0, -lo.z))) @ o.matrix_world
    bpy.context.view_layer.update()
    pts = [o.matrix_world @ Vector(c) for c in o.bound_box]
    x = max(p.x for p in pts) + 45
    o.data.materials.clear()
    o.data.materials.append(plastic(f"s{i}", KLEUREN[i]))
    for p in o.data.polygons:
        p.use_smooth = False
midden, grootte = camera(stukken, Vector((0.15, -1.0, 0.75)), lens=50)
studio(midden, grootte * 0.6)
render(os.path.join(HIER, "beelden", "zwaard-delen-1600x1200.jpg"))

# ---- 2: STL-bestanden zoals geëxporteerd, op een rij
bpy.ops.wm.read_factory_settings(use_empty=True)
s = bpy.context.scene
s.unit_settings.scale_length = 0.001
namen = sorted(n for n in os.listdir(os.path.join(HIER, "stl")) if n.endswith(".stl"))
namen = [n for n in namen if n.startswith("piece")] + [n for n in namen if not n.startswith("piece")]
objs, x = [], 0.0
for i, n in enumerate(namen):
    bpy.ops.wm.stl_import(filepath=os.path.join(HIER, "stl", n))
    o = bpy.context.object
    bpy.context.view_layer.update()
    pts = [o.matrix_world @ Vector(c) for c in o.bound_box]
    lo = Vector([min(p[k] for p in pts) for k in range(3)])
    hi = Vector([max(p[k] for p in pts) for k in range(3)])
    o.location += Vector((x - lo.x, -(lo.y + hi.y) / 2, 0))
    x += (hi.x - lo.x) + 25
    o.data.materials.append(plastic(f"b{i}", KLEUREN[i]))
    objs.append(o)
midden, grootte = camera(objs, Vector((0.0, -1.0, 1.1)), lens=50)
studio(midden, grootte * 0.6)
render(os.path.join(HIER, "beelden", "zwaard-bed-1600x1200.jpg"))
