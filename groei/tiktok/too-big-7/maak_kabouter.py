# Part 7 versie 3: tuinkabouter 'Garden Gnome' van Bhargav Kubal, Poly Haven, CC0 (https://polyhaven.com/a/garden_gnome).
# Haalt het model op, zet het rechtop (Z omhoog), schaalt naar 500 mm hoog en maakt het dicht met voxels (pitch 1,5 mm) plus marching cubes, daarna glad (Taubin, 25 rondes).
import os, subprocess, trimesh, numpy as np
B = 'https://dl.polyhaven.org/file/ph-assets/Models/gltf/1k/garden_gnome/'
os.makedirs('bron', exist_ok=True)
for f in ['garden_gnome_1k.gltf', 'garden_gnome.bin']:
    if not os.path.exists('bron/' + f): subprocess.run(['curl', '-s', '-o', 'bron/' + f, B + f], check=True)
s = trimesh.load('bron/garden_gnome_1k.gltf', force='scene'); m = s.to_geometry(); m = trimesh.Trimesh(m.vertices, m.faces); m.merge_vertices()
m.apply_transform(trimesh.transformations.rotation_matrix(np.pi / 2, [1, 0, 0]))
m.apply_scale(500.0 / m.extents[2]); m.apply_translation(-m.bounds[0])
v = m.voxelized(pitch=1.5).fill(); r = v.marching_cubes; r.apply_transform(v.transform)
trimesh.smoothing.filter_taubin(r, lamb=0.5, nu=-0.53, iterations=25)   # voxeltrapjes weg, blijft dicht
r.apply_translation(-r.bounds[0]); r.apply_scale(500.0 / r.extents[2])
r.apply_translation([-r.bounds[0][0], -r.bounds[0][1], 0])
print('maat mm', r.extents.round(1), 'driehoeken', len(r.faces), 'dicht', r.is_watertight, 'stukken', len(r.split()))
r.export('kabouter-500mm.stl')
