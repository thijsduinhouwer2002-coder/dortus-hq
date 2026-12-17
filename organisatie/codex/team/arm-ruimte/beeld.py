"""Beelden voor en na: elleboog op 135 graden, van boven langs de scharnieras gezien en schuin. Rood = nieuw vlak (uitsparing).
blender -b --factory-startup --python-exit-code 1 -P beeld.py -- <parts voor> <parts na> <uitmap>"""
import math, sys
from pathlib import Path
import bpy, bmesh
import numpy as np
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree
a = sys.argv[sys.argv.index('--') + 1:]
VOOR, NA, UIT = Path(a[0]), Path(a[1]), Path(a[2]); UIT.mkdir(parents=True, exist_ok=True)
G = [('links', 'left_upper_arm', 'left_forearm', (-61.476417541503906, -2.3288172600951977, 237.1263), -1),
     ('rechts', 'right_upper_arm', 'right_forearm', (61.57621764873301, -2.3282276723248585, 237.1269), 1)]
def mat(n, kleur, alpha=1.0):
    m = bpy.data.materials.new(n); m.diffuse_color = (*kleur, alpha); return m
def laad(p, naam):
    bpy.ops.wm.stl_import(filepath=str(p)); o = bpy.context.selected_objects[0]; o.name = naam; return o
for kant, b, o_, piv, rich in G:
    ref = None
    for lab, map_ in (('voor', VOOR), ('na', NA)):
        bpy.ops.wm.read_factory_settings(use_empty=True)
        sc = bpy.context.scene
        sc.render.engine = 'BLENDER_WORKBENCH'; sc.display.shading.light = 'STUDIO'; sc.display.shading.color_type = 'MATERIAL'
        sc.display.shading.show_xray = False
        sc.render.resolution_x = 900; sc.render.resolution_y = 700
        U = laad(map_ / f'Body_{b}.stl', 'U'); F = laad(VOOR / f'Body_{o_}.stl', 'F')
        F.data.transform(Matrix.Translation(piv) @ Matrix.Rotation(math.radians(rich * 135), 4, 'Z') @ Matrix.Translation(-Vector(piv)))
        U.data.materials.append(mat('grijs', (0.75, 0.75, 0.72))); U.data.materials.append(mat('rood', (0.9, 0.1, 0.1)))
        F.data.materials.append(mat('blauw', (0.25, 0.45, 0.85)))
        if lab == 'voor':
            ref = BVHTree.FromObject(U, bpy.context.evaluated_depsgraph_get())
        else:
            for p in U.data.polygons:
                if ref.find_nearest(p.center)[3] > 0.01: p.material_index = 1
        # overlap bij 135: driehoeken van de onderarm die de bovenarm snijden ook rood
        bu = BVHTree.FromObject(U, bpy.context.evaluated_depsgraph_get()); bf = BVHTree.FromObject(F, bpy.context.evaluated_depsgraph_get())
        F.data.materials.append(mat('geel', (1.0, 0.8, 0.0)))
        for i, j in bu.overlap(bf): F.data.polygons[j].material_index = 1
        c = Vector((piv[0] + rich * -1 * 0 + (22 if rich < 0 else -22), 8, piv[2]))
        for naam, loc in (('boven', c + Vector((0, 0, 120))), ('schuin', c + Vector((0, 90, 70)))):
            cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera = cam
            cam.data.type = 'ORTHO'; cam.data.ortho_scale = 45; cam.location = loc
            cam.rotation_euler = (c - loc).to_track_quat('-Z', 'Y').to_euler()
            sc.render.filepath = str(UIT / f'{kant}-{lab}-{naam}.png'); bpy.ops.render.render(write_still=True)
print('KLAAR')
