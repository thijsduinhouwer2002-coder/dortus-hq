"""Welke armature gebruikt de studio-lader op Knight_0.blend, en staan de gekozen gewrichtsplekken in de mesh?
blender -b --factory-startup --python knight_rig.py -- <Knight_0.blend>"""
import bpy, sys
from mathutils import Vector
sys.path.insert(0, "C:/Users/thijs/Projects/dortus-hq/producten/blender-gewrichten")
from kern import botten as K
pad = sys.argv[sys.argv.index("--") + 1]
with bpy.data.libraries.load(pad, link=False) as (s, d):
    d.objects = list(s.objects)
for o in d.objects:
    if o is not None:
        bpy.context.scene.collection.objects.link(o)
bpy.context.view_layer.update()
arms = [o for o in bpy.context.scene.objects if o.type == "ARMATURE"]
print("VOLGORDE armatures:", [o.name for o in arms], "eerste (studio-lader kiest deze):", arms[0].name)
for a in arms:
    ad = a.animation_data
    print("ARM", a.name, "action:", ad.action.name if ad and ad.action else None,
          "pose afwijkend:", sum(1 for pb in a.pose.bones if pb.matrix_basis != pb.matrix_basis.Identity(4)))
for o in bpy.context.scene.objects:
    if o.type == "MESH":
        mods = [m.object.name for m in o.modifiers if m.type == "ARMATURE" and m.object]
        print("MESH", o.name, "armature-modifier:", mods, "ouder:", o.parent.name if o.parent else None)
# afstand van gekozen bot tot het lichaam ('Man'), in de pose zoals de mesh hem nu toont
dg = bpy.context.evaluated_depsgraph_get()
man = bpy.data.objects.get("Man")
if man:
    ev = man.evaluated_get(dg)
    me = ev.to_mesh()
    from mathutils.bvhtree import BVHTree
    bvh = BVHTree.FromPolygons([man.matrix_world @ v.co for v in me.vertices], [tuple(p.vertices) for p in me.polygons])
    for a in arms:
        for bot, k, naam in K.gewrichten([b.name for b in a.data.bones]):
            pb = a.pose.bones[bot]
            p = a.matrix_world @ pb.head
            q = bvh.find_nearest(p)
            print(f"  {a.name:8s} {naam:15s} {bot:20s} deform={a.data.bones[bot].use_deform} kop={tuple(round(x,3) for x in p)} afstand-huid={q[3]:.3f}")
print("KNIGHT KLAAR")
