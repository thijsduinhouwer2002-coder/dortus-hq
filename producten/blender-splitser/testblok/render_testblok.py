"""Twee renders van precies de testblok-bestanden in deze map (issue #395), Cycles in Blender 5.3.
Gebruik: python render_testblok.py <map met fit_test_block.stl en fit_test_pins.stl> <uitmap>
(met de pip-module bpy==5.3.0, of: blender -b -P render_testblok.py -- <map> <uitmap>).
1. boven: het blok recht van boven, de vier gegraveerde spelingen leesbaar, de pennen eronder.
2. schuin: het blok schuin van voren, één pen half in het gat van 0.20, drie pennen ernaast.
Geen bewerking achteraf: wat je ziet is het bestand."""
import math
import os
import sys

import bpy
from mathutils import Vector

args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
MAP, UIT = args[0], args[1]
os.makedirs(UIT, exist_ok=True)


def leeg():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene
    s.unit_settings.scale_length = 0.001
    s.render.engine = "CYCLES"
    s.cycles.device = "CPU"
    s.cycles.samples = 96
    s.cycles.use_denoising = True
    s.render.resolution_x, s.render.resolution_y = 1600, 1200
    s.view_settings.view_transform = "AgX"
    w = bpy.data.worlds.new("w")
    w.use_nodes = True
    w.node_tree.nodes["Background"].inputs[0].default_value = (0.93, 0.94, 0.96, 1)
    w.node_tree.nodes["Background"].inputs[1].default_value = 0.6
    s.world = w
    return s


def materiaal(naam, kleur, ruw=0.45):
    m = bpy.data.materials.new(naam)
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*kleur, 1)
    b.inputs["Roughness"].default_value = ruw
    return m


def laad(naam, mat):
    bpy.ops.wm.stl_import(filepath=os.path.join(MAP, naam))
    ob = bpy.context.selected_objects[0]
    ob.data.materials.append(mat)
    bpy.ops.object.shade_auto_smooth(angle=math.radians(35))
    return ob


def vloer():
    bpy.ops.mesh.primitive_plane_add(size=2000, location=(0, 0, -0.01))
    bpy.context.object.data.materials.append(materiaal("vloer", (0.86, 0.87, 0.9), 0.8))


def licht():
    bpy.ops.object.light_add(type="AREA", location=(-60, -90, 160))
    l = bpy.context.object
    l.data.energy, l.data.size = 9e5, 140
    l.rotation_euler = (math.radians(35), 0, math.radians(-30))
    bpy.ops.object.light_add(type="AREA", location=(120, 60, 90))
    l = bpy.context.object
    l.data.energy, l.data.size = 2.5e5, 120
    l.rotation_euler = (math.radians(-50), math.radians(40), 0)


def camera(plek, doel, lens):
    bpy.ops.object.camera_add(location=plek)
    c = bpy.context.object
    c.data.lens = lens
    c.data.clip_start, c.data.clip_end = 1, 5000
    c.rotation_euler = (Vector(doel) - Vector(plek)).to_track_quat("-Z", "Y").to_euler()
    bpy.context.scene.camera = c


def pennen_los(pen_ob):
    """Splits het pennenbestand in de vier losse pennen."""
    bpy.ops.object.select_all(action="DESELECT")
    pen_ob.select_set(True)
    bpy.context.view_layer.objects.active = pen_ob
    bpy.ops.mesh.separate(type="LOOSE")
    lijst = [o for o in bpy.context.selected_objects]
    for o in lijst:
        bpy.context.view_layer.objects.active = o
        bpy.ops.object.origin_set(type="ORIGIN_GEOMETRY", center="BOUNDS")
    return sorted(lijst, key=lambda o: (o.location.y, o.location.x))


def BLOK():
    return materiaal("blok", (0.16, 0.36, 0.78))


def PEN():
    return materiaal("pen", (0.98, 0.52, 0.12))


# 1. boven
s = leeg()
blok = laad("fit_test_block.stl", BLOK())
pen = laad("fit_test_pins.stl", PEN())
bx = [v.co for v in blok.data.vertices]
mnx, mxx = min(v.x for v in bx), max(v.x for v in bx)
mny, mxy = min(v.y for v in bx), max(v.y for v in bx)
cel = (mxx - mnx) / 4
for k, o in enumerate(pennen_los(pen)):  # pennen liggend onder het blok, één onder elk gat
    o.rotation_euler = (0, math.radians(90), 0)
    o.location = (mnx + (k + 0.5) * cel, mny - 14, 2.5)
vloer()
licht()
mid = ((mnx + mxx) / 2, (mny - 14 + mxy) / 2 - 2, 0)
camera((mid[0], mid[1], 230), mid, 85)
s.render.filepath = os.path.join(UIT, "testblok-boven-1600x1200.png")
bpy.ops.render.render(write_still=True)

# 2. schuin
s = leeg()
blok = laad("fit_test_block.stl", BLOK())
pen = laad("fit_test_pins.stl", PEN())
lijst = pennen_los(pen)
hoog = max(v.co.z for v in blok.data.vertices)
# gaten liggen op een rij op afstand (diepte - 1,5 - 4) / 2 van de achterkant (passing.maten), om de cel in x
gat_y = mxy - ((mxy - mny) - 1.5 - 4.0) / 2
lijst[0].location = (mnx + 1.5 * cel, gat_y, hoog)  # tweede gat van links (0.20): halve pen van 12 mm in het gat
for k, o in enumerate(lijst[1:]):
    o.rotation_euler = (math.radians(90), 0, math.radians(15 * k))
    o.location = (mnx + 10 + k * 20, mny - 16 - 3 * k, 2.5)
vloer()
licht()
doel = ((mnx + mxx) / 2, mny + 2, 3)
camera((doel[0] - 45, doel[1] - 120, 95), doel, 60)
s.render.filepath = os.path.join(UIT, "testblok-schuin-1600x1200.png")
bpy.ops.render.render(write_still=True)
print("klaar", UIT)
