"""One panel per shot. Run in the directory containing workshop.blend and the mesh caches."""
import bpy,struct,os,math
from mathutils import Vector,Matrix
import numpy as np
bpy.ops.wm.open_mainfile(filepath=os.path.abspath('workshop.blend'),load_ui=False)
s=bpy.context.scene
bpy.context.preferences.filepaths.save_version=0
s.render.fps=20
s.frame_start=1
s.frame_end=384
s.render.filepath='//shots/frame'
s.camera.data.clip_start=.01
materials={}
def material(h):
 if h not in materials:
  m=bpy.data.materials.new('Resin %06X'%h)
  m.use_nodes=True
  m.diffuse_color=tuple((((int(h)>>i)&255)/255)**2.2 for i in [16,8,0])+(1,)
  m.node_tree.nodes.get('Principled BSDF').inputs['Base Color'].default_value=m.diffuse_color
  materials[h]=m
 return materials[h]
def smooth(t):
 t=max(0,min(1,t))
 return t*t*(3-2*t)
for i,name in enumerate(['F','robot','D','E','knight','G']):
 start=i*64+1
 lane=i%3
 group=bpy.data.collections.new('Take %02d | %s'%(i+1,name))
 s.collection.children.link(group)
 s.timeline_markers.new(group.name,frame=start)
 with open(name+'.bin','rb') as f:
  while hdr:=f.read(20):
   n,k,*d=struct.unpack('<ii3f',hdr)
   v=np.fromfile(f,'<f4',n*3).reshape(-1,3)
   faces=np.fromfile(f,'<i4',k*4).reshape(-1,4)
   if name=='knight' and d[2]==49:
    x,y,z=v[faces[:,:3]].mean(axis=1).T
    dx=abs(x);h=z/300
    faces[:,3]=np.where(dx<5,0xfff0cc,0xff9d20)
    mask=(y<0)&(abs(h-.88)<.043)
    faces[mask,3]=0x101b30
    faces[mask&(abs(dx-10)<2.9)&(abs(h-.88)<.022),3]=0x63ffff
    faces[h<.786,3]=0x203661
   me=bpy.data.meshes.new(name)
   me.vertices.add(n);me.vertices.foreach_set('co',(v*.001).ravel())
   me.loops.add(3*k);me.loops.foreach_set('vertex_index',faces[:,:3].flatten())
   me.polygons.add(k);me.polygons.foreach_set('loop_start',np.arange(0,3*k,3,dtype=np.int32))
   cols,ix=np.unique(faces[:,3],return_inverse=True)
   for c in cols:me.materials.append(material(c))
   me.polygons.foreach_set('material_index',ix.astype(np.int32))
   me.update();me.shade_smooth()
   o=bpy.data.objects.new(name,me);group.objects.link(o)
   for fr,hide in [(0,True),(start,False),(start+64,True)]:
    o.hide_viewport=o.hide_render=hide
    for p in ['hide_viewport','hide_render']:o.keyframe_insert(p,frame=fr)
   for j in range(64):
    u=j/64;w=u-.034*lane
    t=smooth((w-.08)/.30)*(1-smooth((w-.55)/.28))
    a=(-.48+1.02*smooth(u))*(-1 if lane==1 else 1)
    q=1-.15*t
    center=Vector((0,0,.15))
    o.scale=(q,)*3;o.rotation_euler.z=a
    o.location=center+Matrix.Rotation(a,3,'Z')@((Vector(d)*t*.001-center)*q)
    for p in ['location','rotation_euler','scale']:o.keyframe_insert(p,frame=start+j)
for txt in list(bpy.data.texts):bpy.data.texts.remove(txt)
s.frame_set(82)
for area in bpy.context.screen.areas:
 if area.type=='VIEW_3D':
  space=area.spaces.active;space.region_3d.view_perspective='CAMERA';space.overlay.show_overlays=False;space.shading.color_type='MATERIAL'
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(os.getenv('STUDIO_FILE','Dortus-Studio.blend')),compress=True)
