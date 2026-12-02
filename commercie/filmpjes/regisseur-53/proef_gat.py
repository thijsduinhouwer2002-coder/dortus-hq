"""Fout gevonden door de Regisseur (2 dec 2026): Make watertight van Click Joints 0.1.4 maakt van een figuur met een klein gat
een klont. Tekenpop-STL (regisseur-50/prep50.py, 220 mm, gesloten), scène in mm, vlakken binnen straal GAT_R om het punt
op het oppervlak bij GAT_C weggehaald (linkerdij), dan Check mesh en Make watertight (voxel 0.5 mm, standaard).
    GAT_R=1.5 blender -b --python proef_gat.py -- <add-on.zip> <pop.stl>
Uitkomst (GEZIEN 2 dec 22:30): GAT_R 0.8 (16 vlakken weg): kopie 187.238 vlakken, 125,5 x 34,6 x 219,9 mm, goed.
GAT_R 1.5 (58 vlakken weg) en 2.5 (184 weg): kopie 1.208 vlakken, 108,0 x 27,5 x 215,5 mm, toch de melding
"Watertight copy pop_gesloten made (1208 faces)" en cj_gesloten True; daarna geeft Place joint in de knie rood (too thin)."""
import os
import sys

import bmesh
import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree

a = sys.argv[sys.argv.index("--") + 1:]
R = float(os.environ.get("GAT_R", "1.5"))
C = Vector(tuple(float(x) for x in os.environ.get("GAT_C", "40,-1,88").split(",")))
bpy.ops.extensions.package_install_files(filepath=os.path.abspath(a[0]), repo="user_default", enable_on_install=True)
sc = bpy.context.scene
for o in list(sc.objects):
    bpy.data.objects.remove(o)
us = sc.unit_settings
us.system, us.scale_length, us.length_unit = "METRIC", 0.001, "MILLIMETERS"
bpy.ops.wm.stl_import(filepath=os.path.abspath(a[1]))
ob = bpy.context.view_layer.objects.active
ob.select_set(True)
bm = bmesh.new()
bm.from_mesh(ob.data)
p = BVHTree.FromBMesh(bm).find_nearest(C)[0]
weg = [f for f in bm.faces if (f.calc_center_median() - p).length < R]
bmesh.ops.delete(bm, geom=weg, context="FACES")
bm.to_mesh(ob.data)
bm.free()
print("WEG", len(weg), "vlakken rond", [round(v, 1) for v in p])
bpy.ops.click_joints.controleer()
print("GESLOTEN", ob.get("cj_gesloten"))
bpy.ops.click_joints.maak_gesloten()
k = bpy.context.view_layer.objects.active
print("KOPIE", k.name, len(k.data.polygons), "vlakken", [round(d, 1) for d in k.dimensions], "mm, voor", [round(d, 1) for d in ob.dimensions])
