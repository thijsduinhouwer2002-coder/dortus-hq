"""Dortus | turntable studio, Blender 5.3. All dimensions in metres."""
import bpy,math,os,sys,struct
from mathutils import Vector,Matrix
from math import sin,cos,pi,radians
import numpy as np
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
def mat(h,metal=0.,em=0.):
 m=bpy.data.materials.new(h);m.use_nodes=True
 c=tuple((int(h[i:i+2],16)/255)**2.2 for i in (0,2,4))+(1,)
 m.diffuse_color=c;b=m.node_tree.nodes['Principled BSDF']
 b.inputs['Base Color'].default_value=c;b.inputs['Roughness'].default_value=.48;b.inputs['Metallic'].default_value=metal
 if em:b.inputs['Emission Color'].default_value=c;b.inputs['Emission Strength'].default_value=em
 return m
def finish(o,m,r):
 o.data.materials.append(m)
 if r:
  mod=o.modifiers.new('Corner','BEVEL');mod.width=r;mod.segments=3
 return o
def box(x,y,z,l,w,h,m,r=0):
 bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z));o=bpy.context.object;o.dimensions=(l,w,h)
 bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
 return finish(o,m,r)
def disk(x,y,z,r,h,m,b=.001):
 bpy.ops.mesh.primitive_cylinder_add(vertices=128,radius=r,depth=h,location=(x,y,z));return finish(bpy.context.object,m,b)
navy=mat('111924');coal=mat('222c3a',.4);edge=mat('354253',.5);strip=mat('ffbb73',em=4);mint=mat('49edcf',em=1.6);oak=mat('77402b');green=mat('134240');lines=mat('46706a');brass=mat('cb8344',.6)
# Desk and cutting mat
box(0,0,-.038,1,.95,.034,oak,.004)
box(0,-.02,-.020,.484,.39,.002,green,.001)
for i in range(-12,13):
 w=.00052 if i%5==0 else .00022
 box(.019*i,-.02,-.01897,w,.369,.00004,lines)
 if abs(i)<10:box(0,.019*i-.02,-.01896,.458,w,.00004,lines)
for z,r,h,m in [(-.015,.119,.007,navy),(-.0108,.118,.0017,mint),(-.005,.12,.01,coal),(.0002,.112,.0004,edge)]:disk(0,0,z,r,h,m,min(.001,h/4))
box(0,.44,.28,1,.03,.78,navy)
for x in [-.297,-.091,.091,.297]:box(x,.372,.25,.014,.14,.63,coal,.002)
for z in [.015,.158,.31,.464]:
 box(0,.355,z,.75,.154,.014,coal,.003);box(0,.276,z,.75,.006,.008,oak,.001)
 box(0,.308,z-.008,.75,.005,.002,strip)
# Two CC0 sculptures on the back shelves, visible only as props.
def display(name,names,x,z,h,ang,col):
 with bpy.data.libraries.load(os.path.abspath(name+'.blend')) as (a,b):b.objects=[k for k in a.objects if k in names]
 objs=[]
 for o in b.objects:
  if o.type!='MESH':continue
  sc.collection.objects.link(o);o.hide_render=False;o.hide_viewport=False
  o.modifiers.clear();o.constraints.clear();o.animation_data_clear();objs.append(o)
 bpy.context.view_layer.update()
 coords=[o.matrix_world@Vector(v) for o in objs for v in o.bound_box]
 l=Vector([min(v[j] for v in coords) for j in range(3)]);u=Vector([max(v[j] for v in coords) for j in range(3)])
 c=(l+u)*.5;c.z=l.z
 tr=Matrix.Translation((x,.34,z+.009))@Matrix.Rotation(radians(ang),4,'Z')@Matrix.Scale(h/(u.z-l.z),4)@Matrix.Translation(-c)
 for o in objs:
  q=tr@o.matrix_world;o.parent=None;o.matrix_world=q;o.data.materials.clear();o.data.materials.append(col)
 disk(x,.34,z+.004,.049,.008,brass)
display('pilot',['CatPilot'],-.182,.165,.112,32,mat('b7cfcb'))
display('armor',['Man','BreastPlate','Helmet','Shoulder-Plate','Belt','Gauntlets','Shoes','cuisse'],.179,.165,.118,-25,mat('ccc0ab'))
for x,z,colors in [(-.19,.022,['d67a49','d7b25e','548084']),(.185,.022,['4c777e','ac7952','ddae68']),(-.19,.317,['bf834c','509493']),(.19,.317,['b0856c','7098a0'])]:
 for i,h in enumerate(colors):
  zz=z+.017+i*.034;disk(x,.36,zz,.057,.028,mat(h))
  for d in [-.015,.015]:disk(x,.36,zz+d,.065,.003,navy)
def light(loc,t,s,p,c):
 l=bpy.data.lights.new('Softbox','AREA');l.size=s;l.energy=p;l.color=c
 o=bpy.data.objects.new('Light',l);sc.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
light((-.38,-.4,.51),(0,0,.1),.43,10,(1,.82,.63))
light((.4,-.14,.36),(0,0,.17),.35,6,(.57,.82,1))
for z in [.14,.29,.45]:light((0,.24,z),(0,.39,z-.08),.39,1.9,(1,.66,.37))
sc.world=bpy.data.worlds.new('Studio');sc.world.color=(.06,.08,.105)
cd=bpy.data.cameras.new('Studio');cam=bpy.data.objects.new('Studio',cd);sc.collection.objects.link(cam);sc.camera=cam
cam.location=(0,-1.16,.33);cam.rotation_euler=(Vector((0,0,.15))-cam.location).to_track_quat('-Z','Y').to_euler();cd.lens=98
sc.render.engine='CYCLES';sc.cycles.samples=10;sc.cycles.max_bounces=2;sc.cycles.use_denoising=True
sc.render.resolution_x=sc.render.resolution_y=720;sc.render.resolution_percentage=100
sc.view_settings.look='AgX - Punchy';sc.render.filepath=os.path.abspath('set.png')
bpy.ops.render.render(write_still=True)
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('workshop.blend'),compress=True)
