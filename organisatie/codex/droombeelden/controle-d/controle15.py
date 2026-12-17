import os,bpy,math,sys,glob
from mathutils import Vector,Matrix
from math import sin,cos,pi
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
sc.render.engine='CYCLES';sc.cycles.samples=int(os.getenv('SAMPLES','3'));sc.cycles.use_denoising=False;sc.cycles.max_bounces=2;sc.cycles.use_adaptive_sampling=False
sc.world=bpy.data.worlds.new('W');sc.world.color=(.34,.39,.5)
sc.render.resolution_x=int(os.getenv('WIDTH','1080'));sc.render.resolution_y=sc.render.resolution_x*4//10;sc.render.resolution_percentage=100
sc.render.film_transparent=True;sc.render.use_persistent_data=True
sc.view_settings.exposure=-1.05;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast'
def aim(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
def lamp(p,w,r,col):
 bpy.ops.object.light_add(type='AREA',location=p);o=bpy.context.object;o.data.energy=w;o.data.color=col;o.data.shape='DISK';o.data.size=r;aim(o,(0,0,165))
lamp((340,580,640),10400000,450,(1,.91,.78));lamp((-450,210,310),3000000,400,(.67,.82,1));lamp((0,-340,480),11500000,520,(.72,.87,1))
bpy.ops.object.camera_add(location=(0,2400,510));sc.camera=bpy.context.object;sc.camera.data.clip_end=9000;sc.camera.data.type='ORTHO';sc.camera.data.ortho_scale=1125;aim(sc.camera,(0,0,182))
def mat(rgb,rough=.44,metal=0):
 m=bpy.data.materials.new('satin');m.use_nodes=True;s=m.node_tree.nodes.get('Principled BSDF');s.inputs['Base Color'].default_value=(*rgb,1);s.inputs['Roughness'].default_value=rough;s.inputs['Metallic'].default_value=metal;return m
sc.render.resolution_x=840;sc.render.resolution_y=640
sc.render.film_transparent=False
sc.camera.data.ortho_scale=114
sc.camera.location=(480,2400,380)
aim(sc.camera,(0,0,259))
sc.render.image_settings.file_format='JPEG'
sc.render.image_settings.quality=96
for name in ('head','torso','left_upper_arm','right_upper_arm'):
 bpy.ops.wm.stl_import(filepath=os.path.abspath('newd/Body_'+name+'.stl'))
 o=bpy.context.object
 o.data.materials.append(mat((.89,.77,.61) if name=='head' else (.08,.49,.47)))
sc.render.filepath=os.path.abspath('controle15.jpg')
bpy.ops.render.render(write_still=True)
from mathutils.bvhtree import BVHTree
bpy.context.view_layer.update()
trees={o.name:BVHTree.FromObject(o,bpy.context.evaluated_depsgraph_get()) for o in sc.objects if o.type=='MESH'}
M=sc.camera.matrix_world
for x in [410,416,417,418,422,445,451,452,453,458]:
 p=M@Vector(((x+.5-420)*114/840,(320-418.5)*114/840,0))
 v=M.to_3x3()@Vector((0,0,-1))
 print(x,[(k,round(d,3),tuple(round(a,2) for a in pt)) for k,t in trees.items() if (pt:=t.ray_cast(p,v)[0]) and (d:=(pt-p).length)])
