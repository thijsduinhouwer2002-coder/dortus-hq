"""Blender 5.3. Run in the directory containing D/E/F/G, knight.blend and robot.blend."""
import bpy,math,os,glob,struct,json
import numpy as np
from mathutils import Vector,Matrix
from math import radians
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
def rot(c,deg,axis):
 t=Matrix.Translation(c);return t@Matrix.Rotation(radians(deg),4,axis)@t.inverted()
# axis points of these four kits only, mm. +Y forward.
poses={
'D':[(29.43,.58,233.66),(62,-2.69,237),(14.11,-4.47,138.4),(10.8,.11,96.51)],
'E':[(24,0,233),(61,-3,233),(13,-4,146),(10,0,96)],
'F':[(24.04,.58,236.63),(59.57,-4.42,238.67),(13.45,-3.99,147.14),(10.14,-.33,101.65)],
'G':[(24.03,.69,236.9),(58.27,-4.18,238.68),(13.67,-4.26,154.51),(9.82,-.35,101.65)]}
def pose(k,n):
 Z=Matrix.Identity(4)
 if n in ('torso','head'):return Z
 a=1 if n.startswith('right') else -1
 c,d,h,b=[(a*x,y,z) for x,y,z in poses[k]]
 if n.endswith(('thigh','shin')):
  hip,knee={'D':(34,75) if a<0 else (0,0),'E':(0,0),'F':(29,93) if a>0 else (0,0),'G':(34,61) if a>0 else (0,68)}[k]
  return rot(h,hip,'X')@(rot(b,-knee,'X') if n.endswith('shin') else Z)
 sh,tw,el={'D':(9,72,93),'E':(0,0,44) if a>0 else (18,52,68),'F':(-7,62,86) if a>0 else (17,61,85),'G':(18,-25,95)}[k]
 return rot(c,sh*a,'Y')@rot(c,tw*a,'X')@(rot(d,el*a,'Z') if n.endswith('forearm') else Z)
def paint(k,n):
 values={'D':'ffe0bc ff5641 ff7349 ffd6ad 496397 fe8551','G':'f8b854 9855ec 6739ba ffd4a3 8264c2 ffba4c','F':'8cf8e3 25d5b9 228a95 ffe0b3 458590 ffb751','E':'f0e2c2 e84d86 f19ab6 ffe0bd 823060 ff84a3'}
 return values[k].split()[next(i for i,s in enumerate(['head','torso','upper_arm','forearm','thigh','shin']) if n.endswith(s))]
def mesh(o,k,n):
 me=o.data;me.calc_loop_triangles()
 v=np.empty((len(me.vertices),3),np.float32);me.vertices.foreach_get('co',v.ravel())
 f=np.empty((len(me.loop_triangles),3),np.int32);me.loop_triangles.foreach_get('vertices',f.ravel())
 idx=np.empty(len(f),np.int32);me.loop_triangles.foreach_get('material_index',idx)
 if k in poses:
  m=np.array(pose(k,n));v=v@m[:3,:3].T+m[:3,3]; v[:,:2]*=-1
  colors=np.full(len(f),int(paint(k,n),16),np.int32)
 else:
  pal={'toy_wit':'f4f2dc','toy_blauw':'2261ed','toy_oranje':'ff6714','toy_metaal':'879abc','toy_led':'68fff6','toy_donker':'273352','toy_vizier':'151e2f','Armor':'3d519e','Skin':'ffad31','Boots':'28385c'}
  colors=np.array([int(pal.get(m.name if m else '', '244358' if k=='robot' else 'ff8030'),16) for m in me.materials],np.int32)[idx]
  if k=='knight':
   v[:,:2]*=-1
   x,y,z=v[f].mean(axis=1).T
   if 'head' in n:
    z=(z-z.min())/np.ptp(z)
    colors[:]=0xff9825;colors[abs(x)<4]=0xfff0cc
    colors[(y<0)&(abs(z-.55)<.15)]=0x112136;colors[(y<-7)&(abs(z-.55)<.07)&(abs(abs(x)-9)<2.6)]=0x5bffff
    colors[z<.21]=0x25367a
   elif n=='body':colors[(abs(z+abs(x)*.6-129)<5)|(abs(z-88)<4)]=0xffac20
 # vertex clustering for the animation proxy only
 q=np.rint(v/(.66 if k in poses else .52)).astype(np.int64)
 _,inv=np.unique(q@np.array([1,4096,4096**2]),return_inverse=True)
 v=np.column_stack([np.bincount(inv,weights=t)/np.bincount(inv) for t in v.T])
 f=inv[f];keep=(f[:,0]!=f[:,1])&(f[:,0]!=f[:,2])&(f[:,1]!=f[:,2])
 return v,f[keep],colors[keep]
for k in ['robot','F','knight','D','G','E']:
 items=[]
 if k in poses:
  for path in sorted(glob.glob(k+'/*.stl')):
   bpy.ops.wm.stl_import(filepath=os.path.abspath(path))
   items.append((os.path.basename(path)[5:-4],bpy.context.object))
 else:
  with bpy.data.libraries.load(os.path.abspath(k+'.blend')) as (a,b):b.objects=[n for n in a.objects if n.startswith('hero_')]
  items=[(o.name.split('Figuur ')[1].replace(' ','_'),o) for o in b.objects]
 data=[(n,*mesh(o,k,n)) for n,o in items]
 lo=min(v[:,2].min() for n,v,f,c in data);hi=max(v[:,2].max() for n,v,f,c in data)
 with open(k+'.bin','wb') as stream:
  for n,v,f,c in data:
   v[:,2]-=lo;v*=300/(hi-lo)
   a=(-1 if n.startswith('right') else 1)*(-1 if k=='knight' else 1)
   delta={'head':(0,0,49),'torso':(0,0,8),'body':(0,0,8),'upper_arm':(a*29,0,16),'forearm':(a*64,-14,21),'thigh':(a*12,0,-12),'shin':(a*29,-5,-39)}
   d=delta[n.split('_',1)[-1]]
   stream.write(struct.pack('<ii3f',len(v),len(f),*d));v.astype('<f4').tofile(stream);np.column_stack([f,c]).astype('<i4').tofile(stream)
 print(k,len(items),sum(len(f) for n,v,f,c in data),flush=True)
 for _,o in items:bpy.data.objects.remove(o,do_unlink=True)
