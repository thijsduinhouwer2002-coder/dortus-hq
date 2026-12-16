"""Controle in Blender. Geef de uitgepakte map parts van AvatarSample_F mee na --."""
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
for side,y,z in [('right',-3.0846,148.6730),('left',-3.0823,148.6730)]:
    obj=load(side+'_thigh')
    offset=Matrix.Translation((0,y,z))
    for angle in range(58):
        transform=offset@Matrix.Rotation(math.radians(angle),4,'X')@offset.inverted()
        moving=tree(obj,transform)
        print('HEUP',side,angle,len(fixed.overlap(moving)),flush=True)
