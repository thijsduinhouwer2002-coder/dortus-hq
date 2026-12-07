"""Eenvoudige furry-testfiguur: digitigrade benen (dij, scheen, middenvoet, teen), staart, VRChat-botnamen.
blender -b --factory-startup --python maak_figuur.py -- uit.glb"""
import sys
import bpy
from mathutils import Vector

uit = sys.argv[sys.argv.index("--") + 1]
for o in list(bpy.data.objects):
    bpy.data.objects.remove(o)

# punten (meter, voorkant is -Y), straal per punt
P = {
    "hips": ((0, 0, 0.95), 0.15), "spine": ((0, 0, 1.12), 0.14), "chest": ((0, 0, 1.30), 0.15),
    "neck": ((0, 0, 1.45), 0.06), "head": ((0, -0.02, 1.58), 0.11), "snout": ((0, -0.17, 1.56), 0.05),
    "ear_l": ((0.06, 0.02, 1.76), 0.025), "ear_r": ((-0.06, 0.02, 1.76), 0.025),
    "tail0": ((0, 0.13, 0.92), 0.075), "tail1": ((0, 0.36, 0.80), 0.07), "tail2": ((0, 0.62, 0.74), 0.055),
    "tail3": ((0, 0.88, 0.80), 0.035),
}
for s, k in ((1, "l"), (-1, "r")):
    P.update({
        f"sh_{k}": ((s * 0.17, 0, 1.38), 0.055), f"el_{k}": ((s * 0.44, 0, 1.36), 0.042),
        f"wr_{k}": ((s * 0.68, 0, 1.34), 0.035), f"ha_{k}": ((s * 0.80, 0, 1.34), 0.04),
        f"hip_{k}": ((s * 0.11, 0, 0.92), 0.085), f"kn_{k}": ((s * 0.12, -0.16, 0.62), 0.065),
        f"hk_{k}": ((s * 0.12, 0.12, 0.30), 0.045), f"bl_{k}": ((s * 0.12, -0.02, 0.06), 0.045),
        f"to_{k}": ((s * 0.12, -0.15, 0.04), 0.04),
    })
E = [("hips", "spine"), ("spine", "chest"), ("chest", "neck"), ("neck", "head"), ("head", "snout"),
     ("head", "ear_l"), ("head", "ear_r"), ("hips", "tail0"), ("tail0", "tail1"), ("tail1", "tail2"),
     ("tail2", "tail3")]
for k in "lr":
    E += [("chest", f"sh_{k}"), (f"sh_{k}", f"el_{k}"), (f"el_{k}", f"wr_{k}"), (f"wr_{k}", f"ha_{k}"),
          ("hips", f"hip_{k}"), (f"hip_{k}", f"kn_{k}"), (f"kn_{k}", f"hk_{k}"), (f"hk_{k}", f"bl_{k}"),
          (f"bl_{k}", f"to_{k}")]
namen = list(P)
me = bpy.data.meshes.new("Body")
me.from_pydata([P[n][0] for n in namen], [(namen.index(a), namen.index(b)) for a, b in E], [])
ob = bpy.data.objects.new("Body", me)
bpy.context.collection.objects.link(ob)
sk = ob.modifiers.new("Skin", "SKIN")
for i, n in enumerate(namen):
    r = P[n][1]
    me.skin_vertices[0].data[i].radius = (r, r)
me.skin_vertices[0].data[0].use_root = True
ob.modifiers.new("Sub", "SUBSURF").levels = 2
bpy.context.view_layer.objects.active = ob
ob.select_set(True)
bpy.ops.object.modifier_apply(modifier="Skin")
bpy.ops.object.modifier_apply(modifier="Sub")
rm = ob.modifiers.new("Remesh", "REMESH")
rm.mode, rm.voxel_size = "VOXEL", 0.008
bpy.ops.object.modifier_apply(modifier="Remesh")
bpy.ops.object.shade_smooth()

# rig met VRChat-namen (zoals een FBX na CATS)
arm = bpy.data.armatures.new("Armature")
rig = bpy.data.objects.new("Armature", arm)
bpy.context.collection.objects.link(rig)
bpy.context.view_layer.objects.active = rig
bpy.ops.object.mode_set(mode="EDIT")


def bot(naam, a, b, ouder=None):
    e = arm.edit_bones.new(naam)
    e.head, e.tail = Vector(P[a][0]), Vector(P[b][0])
    if ouder:
        e.parent = arm.edit_bones[ouder]
        e.use_connect = (e.parent.tail - e.head).length < 1e-4
    return e


bot("Hips", "hips", "spine")
bot("Spine", "spine", "chest", "Hips")
bot("Chest", "chest", "neck", "Spine")
bot("Neck", "neck", "head", "Chest")
e = bot("Head", "head", "head", "Neck")
e.tail = Vector(P["head"][0]) + Vector((0, 0, 0.15))
bot("Tail", "tail0", "tail1", "Hips")
bot("Tail.001", "tail1", "tail2", "Tail")
bot("Tail.002", "tail2", "tail3", "Tail.001")
for k, kant in (("l", "Left"), ("r", "Right")):
    bot(f"{kant} shoulder", "chest", f"sh_{k}", "Chest")
    bot(f"{kant} arm", f"sh_{k}", f"el_{k}", f"{kant} shoulder")
    bot(f"{kant} elbow", f"el_{k}", f"wr_{k}", f"{kant} arm")
    bot(f"{kant} wrist", f"wr_{k}", f"ha_{k}", f"{kant} elbow")
    e = bot(f"{kant} leg", f"hip_{k}", f"kn_{k}", "Hips")
    bot(f"{kant} knee", f"kn_{k}", f"hk_{k}", f"{kant} leg")
    bot(f"{kant} ankle", f"hk_{k}", f"bl_{k}", f"{kant} knee")
    bot(f"{kant} toe", f"bl_{k}", f"to_{k}", f"{kant} ankle")
bpy.ops.object.mode_set(mode="OBJECT")
for o in bpy.context.view_layer.objects:
    o.select_set(False)
ob.select_set(True)
rig.select_set(True)
bpy.context.view_layer.objects.active = rig
bpy.ops.object.parent_set(type="ARMATURE_AUTO")
print("vlakken", len(ob.data.polygons), "hoogte", ob.dimensions.z)
bpy.ops.export_scene.gltf(filepath=uit, export_format="GLB")
print("KLAAR", uit)
