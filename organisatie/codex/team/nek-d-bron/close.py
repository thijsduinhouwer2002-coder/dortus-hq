import os,bpy
from mathutils import Vector
W=os.path.dirname(os.path.abspath(__file__))
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
for n in('head','torso'):
    bpy.ops.wm.stl_import(filepath=os.path.join(W,'newd','Body_'+n+'.stl'))
sc.render.engine='BLENDER_WORKBENCH';sc.display.shading.light='STUDIO';sc.display.shading.show_cavity=True
sc.render.resolution_x=800;sc.render.resolution_y=600
cd=bpy.data.cameras.new('c');c=bpy.data.objects.new('c',cd);sc.collection.objects.link(c);sc.camera=c;cd.type='ORTHO'
t=Vector((-0.5,8,246))
for nm,off,s in(('close_voor',(480,2400,380),22),('close_onder',(0,300,-200),30),('overzicht',(480,2400,380),70)):
    d=(Vector(off)-Vector((0,0,259))).normalized() if nm!='close_onder' else Vector(off).normalized()
    c.location=t+d*400;c.rotation_euler=(t-c.location).to_track_quat('-Z','Y').to_euler();cd.ortho_scale=s;cd.clip_end=2000
    sc.render.filepath=os.path.join(W,nm+'.png');bpy.ops.render.render(write_still=True)
