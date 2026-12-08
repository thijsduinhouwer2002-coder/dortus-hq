# Will it fit Part 3: 'Concrete Cat Statue' van Riley Queen, Poly Haven, CC0 (https://polyhaven.com/a/concrete_cat_statue).
# Haalt het model op, zet het rechtop (Z omhoog), maakt het dicht met voxels plus marching cubes, glad (Taubin), schaalt naar HOOGTE mm.
# Uitvoer kat-<HOOGTE>mm.stl (niet in de repo). Gebruik: python3 maak_model.py 320
import os, sys, subprocess, trimesh, numpy as np
H = float(sys.argv[1]) if len(sys.argv) > 1 else 320.0
B = 'https://dl.polyhaven.org/file/ph-assets/Models/gltf/1k/concrete_cat_statue/'
os.makedirs('bron', exist_ok=True)
for f in ['concrete_cat_statue_1k.gltf', 'concrete_cat_statue.bin']:
    if not os.path.exists('bron/' + f): subprocess.run(['curl', '-s', '-o', 'bron/' + f, B + f], check=True)
s = trimesh.load('bron/concrete_cat_statue_1k.gltf', force='scene', skip_materials=True); m = s.to_geometry(); m = trimesh.Trimesh(m.vertices, m.faces); m.merge_vertices()
m.apply_transform(trimesh.transformations.rotation_matrix(np.pi / 2, [1, 0, 0]))
m.apply_scale(H / m.extents[2]); m.apply_translation(-m.bounds[0])
v = m.voxelized(pitch=H / 300).fill(); r = v.marching_cubes; r.apply_transform(v.transform)
trimesh.smoothing.filter_taubin(r, lamb=0.5, nu=-0.53, iterations=25)
r.apply_translation(-r.bounds[0]); r.apply_scale(H / r.extents[2])
r.apply_translation([-r.bounds[0][0], -r.bounds[0][1], 0])
print('maat mm', r.extents.round(1), 'driehoeken', len(r.faces), 'dicht', r.is_watertight, 'stukken', len(r.split()))
r.export(f'kat-{int(H)}mm.stl')
