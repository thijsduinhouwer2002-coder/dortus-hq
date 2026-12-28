import bpy
from mathutils import Vector
src=open('/tmp/w/scr/snij.py').read().replace("import click_joints; click_joints.register()","").split("print({p.ident")[0]
src=src.replace("bpy.data.objects.remove(bpy.data.objects['Icosphere'])","[bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.name.startswith('Icosphere')]")
import sys; sys.argv=['x','O']; src=src.replace("import_scene.gltf(filepath=","import_scene.gltf(bone_heuristic='FORTUNE',filepath="); assert 'FORTUNE' in src; exec(src)
for o in bpy.data.objects: print(o.name,o.type,[round(x,1) for x in o.dimensions])
a.show_in_front=True; a.data.display_type='OCTAHEDRAL'; a.hide_set(True)
# hide the hair and spring bones: only the body skeleton stays visible
for bb in a.data.bones:
    if not any(x in bb.name for x in('Hips','Spine','Chest','Neck','Head','Shoulder','UpperArm','LowerArm','Hand','UpperLeg','LowerLeg','Foot','ToeBase')) or 'Hair' in bb.name or '_end' in bb.name.lower():
        a.pose.bones[bb.name].hide=True
for m in bpy.data.materials: 
    print(m.name, m.surface_render_method)
bpy.context.view_layer.objects.active=a; a.hide_set(False); bpy.ops.object.mode_set(mode='EDIT'); E=a.data.edit_bones
for z in 'LR':
    for p,q in (('UpperArm','LowerArm'),('LowerArm','Hand'),('UpperLeg','LowerLeg'),('LowerLeg','Foot'),('Foot','ToeBase')): E[f'J_Bip_{z}_{p}'].tail=E[f'J_Bip_{z}_{q}'].head
for p,q in (('Hips','Spine'),('Spine','Chest'),('Chest','UpperChest'),('UpperChest','Neck'),('Neck','Head')): E[f'J_Bip_C_{p}'].tail=E[f'J_Bip_C_{q}'].head
bpy.ops.object.mode_set(mode='OBJECT'); a.hide_set(True)
bpy.ops.wm.save_as_mainfile(filepath='/tmp/w/figs/O_voor.blend')
