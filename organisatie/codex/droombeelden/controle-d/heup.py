"""Controle in Blender. Geef de uitgepakte map parts van AvatarSample_D mee na --."""
from pathlib import Path
import math
import sys
import bpy
import bmesh
from mathutils import Matrix
from mathutils.bvhtree import BVHTree

parts=Path(sys.argv[sys.argv.index('--')+1])
def load(name):
    bpy.ops.wm.stl_import(filepath=str((parts/('Body_'+name+'.stl')).resolve()))
    return bpy.context.object
def tree(obj,matrix):
    mesh=bmesh.new()
    mesh.from_mesh(obj.data)
    mesh.transform(matrix)
    bvh=BVHTree.FromBMesh(mesh)
    mesh.free()
    return bvh

torso=load('torso')
fixed=tree(torso,Matrix.Identity(4))
for side,y,z in [('right',-3.392,140.1216),('left',-3.3502,143.4340)]:
    obj=load(side+'_thigh')
    offset=Matrix.Translation((0,y,z))
    for angle in range(61):
        transform=offset@Matrix.Rotation(math.radians(angle),4,'X')@offset.inverted()
        moving=tree(obj,transform)
        pairs=fixed.overlap(moving)
        print('HEUP',side,angle,len(pairs),flush=True)
    lo,hi=59.,60.
    for _ in range(10):
        a=(lo+hi)/2
        transform=offset@Matrix.Rotation(math.radians(a),4,'X')@offset.inverted()
        pairs=fixed.overlap(tree(obj,transform))
        if pairs: hi=a
        else: lo=a
    for a in (hi,60.):
        transform=offset@Matrix.Rotation(math.radians(a),4,'X')@offset.inverted()
        pairs=fixed.overlap(tree(obj,transform))
        r=[math.hypot(v.y-y,v.z-z) for i,j in pairs for k in torso.data.polygons[i].vertices for v in [torso.data.vertices[k].co]]
        print('GRENS',side,lo,a,len(pairs),min(r),max(r))
