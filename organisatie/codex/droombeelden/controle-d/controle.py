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

for side,sign,elbow,knee in [
    ('left',-1,(-61.4764,-2.3288,0),(0,-.7611,97.1813)),
    ('right',1,(61.5762,-2.3282,0),(0,-.7610,97.1814)),
]:
    for upper,lower,axis,direction,center in [
        ('upper_arm','forearm','Z',sign,elbow),
        ('thigh','shin','X',-1,knee),
    ]:
        fixed=tree(load(side+'_'+upper),Matrix.Identity(4))
        obj=load(side+'_'+lower)
        offset=Matrix.Translation(center)
        for angle in range(136):
            rotation=Matrix.Rotation(math.radians(direction*angle),4,axis)
            moving=tree(obj,offset@rotation@offset.inverted())
            print('TEST',side,lower,angle,len(fixed.overlap(moving)),flush=True)

        for dx in (-.001,0,.001):
            for dy in (-.001,0,.001):
                shift=(dx,dy,0) if axis=='Z' else (0,dx,dy)
                offset=Matrix.Translation(tuple(a+b for a,b in zip(center,shift)))
                for angle in ([129,130,135] if axis=='Z' else [134,135]):
                    rotation=Matrix.Rotation(math.radians(direction*angle),4,axis)
                    moving=tree(obj,offset@rotation@offset.inverted())
                    pairs=fixed.overlap(moving)
                    print('CHECK',side,lower,angle,dx,dy,len(pairs),flush=True)
