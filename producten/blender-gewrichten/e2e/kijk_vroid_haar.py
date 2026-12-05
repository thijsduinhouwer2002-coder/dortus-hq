"""Voor-en-na-beeld #900: links de VRoid-avatar zoals geimporteerd (met haar), rechts de figuur na Figure from rig,
delen in kleur, zelfde camera. Gebruik: blender -b <uit.blend> --python e2e/kijk_vroid_haar.py -- <uit.png> <avatar.vrm>"""
import bpy, sys, math
from mathutils import Vector
uit, vrm = sys.argv[sys.argv.index("--") + 1:][:2]
sc = bpy.context.scene
delen = [o for o in sc.objects if o.type == "MESH" and o.visible_get()]
# Daan #914 moet 1: verborgen tussenstappen (Body, Body_gesloten en kopieën) ook uit de render, anders ligt de grijze
# ongeknipte kopie over de gekleurde delen en toont het beeld niet wat de knop maakt.
for o in sc.objects:
    if o.type == "MESH" and o not in delen:
        o.hide_render = True
kleur = [(0.85,0.55,0.35,1),(0.35,0.6,0.85,1),(0.55,0.8,0.4,1),(0.9,0.8,0.3,1),(0.8,0.4,0.65,1)]
for i, o in enumerate(delen):
    o.color = kleur[i % len(kleur)]
lo = Vector([min((o.matrix_world @ Vector(c))[i] for o in delen for c in o.bound_box) for i in range(3)])
hi = Vector([max((o.matrix_world @ Vector(c))[i] for o in delen for c in o.bound_box) for i in range(3)])
breed = hi.x - lo.x
voor = set(sc.objects)
bpy.ops.import_scene.gltf(filepath=vrm, bone_heuristic="TEMPERANCE")
nieuw = [o for o in sc.objects if o not in voor]
rig = next(o for o in nieuw if o.type == "ARMATURE")
body = next(o for o in nieuw if o.name.startswith("Body"))
rig.scale = rig.scale * ((hi.z - lo.z) / body.dimensions.z)
bpy.context.view_layer.update()
for o in nieuw:
    if o.type == "MESH":
        o.color = (0.8, 0.8, 0.8, 1)
    if o.name.startswith("Icosphere"):
        o.hide_render = True
rig.location.x += breed * 1.1  # vooraanzicht van +Y: dan staat de avatar links
for o in sc.objects:
    if o.type == "ARMATURE" or o.type == "EMPTY":
        o.hide_render = True
sc.render.engine = "BLENDER_WORKBENCH"
sc.display.shading.color_type = "OBJECT"
for o in delen:
    o.color = o.color  # delen in kleur (hierboven)
sc.display.shading.light = "STUDIO"
sc.display.shading.show_cavity = True
sc.render.resolution_x, sc.render.resolution_y = 1400, 1000
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); sc.collection.objects.link(cam); sc.camera = cam
cam.data.type = "ORTHO"; cam.data.clip_end = 10000
mid = Vector(((lo.x + hi.x + breed * 1.1) / 2, (lo.y + hi.y) / 2, (lo.z + hi.z) / 2))
cam.data.ortho_scale = max(breed * 2.3, (hi.z - lo.z)) * 1.08
cam.location = mid + Vector((0, 1, 0)) * 2000
cam.rotation_euler = (math.radians(90), 0, math.radians(180))
sc.render.filepath = uit
bpy.ops.render.render(write_still=True)
