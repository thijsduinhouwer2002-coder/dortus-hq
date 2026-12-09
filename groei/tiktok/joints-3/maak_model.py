# Joints Part 3: 'Rubber Duck Toy' van Plat251, Poly Haven, CC0 (https://polyhaven.com/a/rubber_duck_toy).
# Haalt het model op, zet de eend rechtop (Z omhoog, snavel naar -Y), maakt hem dicht (voxels, marching cubes), glad (Taubin),
# schaalt naar HOOGTE mm, kantelt 10 graden achterover. Uitvoer eend.stl (niet in de repo). Gebruik: python3 maak_model.py 110
import os, sys, subprocess, trimesh, numpy as np
H = float(sys.argv[1]) if len(sys.argv) > 1 else 110.0
B = 'https://dl.polyhaven.org/file/ph-assets/Models/gltf/1k/rubber_duck_toy/'
os.makedirs('bron', exist_ok=True)
for f in ['rubber_duck_toy_1k.gltf', 'rubber_duck_toy.bin']:
    if not os.path.exists('bron/' + f): subprocess.run(['curl', '-s', '-o', 'bron/' + f, B + f], check=True)
s = trimesh.load('bron/rubber_duck_toy_1k.gltf', force='scene', skip_materials=True)
m = s.to_geometry(); m = trimesh.Trimesh(m.vertices, m.faces); m.merge_vertices()
m = trimesh.Trimesh(np.c_[m.vertices[:, 0], -m.vertices[:, 2], m.vertices[:, 1]], m.faces)  # glTF Y omhoog naar Z omhoog
m.apply_scale(H / m.extents[2]); m.apply_translation(-m.bounds[0])
v = m.voxelized(pitch=H / 170).fill(); r = v.marching_cubes; r.apply_transform(v.transform)
trimesh.smoothing.filter_taubin(r, lamb=0.5, nu=-0.53, iterations=int(os.environ.get('GLAD', 12)))
r.apply_translation(-r.bounds[0]); r.apply_scale(H / r.extents[2])
r = max(r.split(), key=lambda d: len(d.faces))
# 10 graden achterover gekanteld, zodat de snavel boven de hals uitkomt: een snede in de hals laat dan de hele snavel aan de kop
r.apply_transform(trimesh.transformations.rotation_matrix(np.radians(-10), [1, 0, 0])); r.apply_translation(-r.bounds[0])
print('maat mm', r.extents.round(1), 'driehoeken', len(r.faces), 'dicht', r.is_watertight, 'stukken', len(r.split()))
r.export('eend.stl')
