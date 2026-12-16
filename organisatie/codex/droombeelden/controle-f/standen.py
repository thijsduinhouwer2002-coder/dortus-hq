import os,bpy,math,sys,glob
from mathutils import Vector,Matrix
from math import sin,cos,pi
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
parts={}
for f in sorted(glob.glob('F/*.stl')):
 bpy.ops.wm.stl_import(filepath=os.path.abspath(f))
 o=bpy.context.object
 parts[f[7:-4]]=o
 o.data.shade_smooth();o.data.set_sharp_from_angle(angle=math.radians(35))
def R(c,angle,axis):
 t=Matrix.Translation(c)
 return t@Matrix.Rotation(math.radians(angle),4,axis)@t.inverted()
def pose(e1,e2,s1,s2,h,k):
 for name,c,e,s,p,sign in [('right',(26.3078,.5711,236.746),e1,s1,(58.6647,-3.3223,239.46),1),('left',(-26.1542,.5722,236.7278),e2,s2,(-58.5105,-3.3221,239.46),-1)]:
  m=R(c,s*sign,'Y')@R(c,(e*.72 if sign==1 else -e*.72),'X')
  parts[name+'_upper_arm'].matrix_world=m
  parts[name+'_forearm'].matrix_world=m@R(p,e*sign,'Z')
 m=R((13.77,-3.0846,148.673),h,'X')
 parts['right_thigh'].matrix_world=m
 parts['right_shin'].matrix_world=m@R((10.05,-1.0056,102.1345),-k,'X')
 bpy.context.view_layer.update()
def angles(t):
 def ease(x):
  x=max(0,min(1,x));return (1-cos(pi*x))/2
 a,b,c=ease(t*1.35),ease((t-.18)*1.24),ease((t-.08)*1.2)
 return (8+78*a,10+75*c,17-24*a,8+9*c,29*b,93*c)
assert len(parts)==9
import bmesh
from mathutils.bvhtree import BVHTree
def tree(o):
 bm=bmesh.new();bm.from_mesh(o.data);bm.transform(o.matrix_world);b=BVHTree.FromBMesh(bm);bm.free();return b
body=tree(parts['torso'])
from itertools import combinations
for j in range(33):
 pose(*angles(j/32))
 bv={p:tree(o) if p!='torso' else body for p,o in parts.items()}
 hits=[(p,q,len(overlap)) for p,q in combinations(parts,2) if (overlap:=bv[p].overlap(bv[q]))]
 print('TEST',j,hits,flush=True)
