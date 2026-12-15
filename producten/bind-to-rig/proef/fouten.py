"""Randgevallen van de operator, in de achtergrond.

Draaien:  blender -b --factory-startup --python-exit-code 1 -P fouten.py
1. mesh zonder punten plus rig: CANCELLED, geen hulpobjecten of hulpmeshes over, mesh onaangeroerd;
2. rig zonder botten plus figuur: CANCELLED, niets over, figuur onaangeroerd;
3. hoed die met Ctrl+P > Bone aan het hoofdbot hing, samen met het lijf binden: daarna parent_type OBJECT
   en geen parent_bone, en de hoed beweegt precies één keer mee (niet dubbel) als het hoofd draait.
"""
import math
import os
import sys

import bpy
from mathutils import Matrix, Vector

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HIER)
sys.path.insert(0, os.path.dirname(HIER))
import proef  # noqa: E402
import click_bind  # noqa: E402

click_bind.register()


def kies(arm, *ms):
    for o in bpy.context.view_layer.objects:
        if o is not None:
            o.select_set(False)
    for o in (arm, *ms):
        o.select_set(True)
    bpy.context.view_layer.objects.active = arm


def binden():
    """Operator aanroepen; in een script wordt een ERROR-melding een RuntimeError."""
    try:
        return bpy.ops.object.click_bind(), ""
    except RuntimeError as e:
        return {"CANCELLED"}, str(e)


def schoon():
    over = [o.name for o in bpy.data.objects if o.name.startswith("cb_")]
    over += [m.name for m in bpy.data.meshes if m.name.startswith("cb_")]
    return over


# 1. lege mesh
proef.leeg_maken()
arm = proef.armature("rig", 0)
leeg = bpy.data.objects.new("leeg", bpy.data.meshes.new("leeg"))
bpy.context.scene.collection.objects.link(leeg)
kies(arm, leeg)
uit, fout = binden()
print("CB_LEEG_MESH", uit, fout.strip(), schoon(), leeg.parent, len(leeg.modifiers))
assert uit == {"CANCELLED"} and not schoon() and leeg.parent is None and not leeg.modifiers

# 2. rig zonder botten
proef.leeg_maken()
fig = proef.rommelig_figuur("figuur", 0)
kaal = bpy.data.objects.new("kaal", bpy.data.armatures.new("kaal"))
bpy.context.scene.collection.objects.link(kaal)
kies(kaal, fig)
uit, fout = binden()
print("CB_GEEN_BOTTEN", uit, fout.strip(), schoon(), len(fig.vertex_groups), len(fig.modifiers))
assert uit == {"CANCELLED"} and not schoon() and not fig.vertex_groups and not fig.modifiers

# 3. hoed aan het hoofdbot
proef.leeg_maken()
fig = proef.rommelig_figuur("figuur", 0)
arm = proef.armature("rig", 0)
vs, fs = proef._cil(0.14, (0, 0, 1.76), (0, 0, 1.86), 16, 2)
me = bpy.data.meshes.new("hoed")
me.from_pydata([tuple(v) for v in vs], [], fs)
hoed = bpy.data.objects.new("hoed", me)
bpy.context.scene.collection.objects.link(hoed)
kies(arm, hoed)
bpy.ops.object.mode_set(mode="POSE")
arm.data.bones.active = arm.data.bones["head"]
bpy.ops.object.mode_set(mode="OBJECT")
kies(arm, hoed)
bpy.context.view_layer.objects.active = arm
arm.data.bones.active = arm.data.bones["head"]
bpy.ops.object.parent_set(type="BONE")
assert hoed.parent_type == "BONE"
kies(arm, fig, hoed)
uit, _ = binden()
print("CB_HOED", uit, hoed.parent_type, repr(hoed.parent_bone))
assert uit == {"FINISHED"} and hoed.parent_type == "OBJECT" and hoed.parent_bone == ""
# hoofd 30 graden draaien: een punt van de hoed moet net zo ver gaan als het hoofdbot hem draagt
pb = arm.pose.bones["head"]
pb.rotation_mode = "XYZ"
pb.rotation_euler = (0, 0, 0)
bpy.context.view_layer.update()
dg = bpy.context.evaluated_depsgraph_get()
rust = [hoed.matrix_world @ v.co for v in hoed.evaluated_get(dg).data.vertices]
pb.rotation_euler = (math.radians(30), 0, 0)
bpy.context.view_layer.update()
dg = bpy.context.evaluated_depsgraph_get()
na = [hoed.matrix_world @ v.co for v in hoed.evaluated_get(dg).data.vertices]
verwacht = [arm.matrix_world @ pb.matrix @ arm.data.bones["head"].matrix_local.inverted() @ arm.matrix_world.inverted() @ p
            for p in rust]
fout = max((a - b).length for a, b in zip(na, verwacht))
print("CB_HOED_AFWIJKING_M", round(fout, 4))
assert fout < 0.02, "hoed beweegt niet precies met het hoofd mee"
print("CB_FOUTEN_OK", bpy.app.version_string)
