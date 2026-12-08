# Joints Part 2: 'Bronze Shark Statue' van Tina, Poly Haven, CC0 (https://polyhaven.com/a/bronze_shark_statue).
# Haalt het model op, legt de haai langs X (staart naar -X), maakt hem dicht (voxels, marching cubes), glad (Taubin), schaalt naar LENGTE mm.
# Uitvoer haai.stl (niet in de repo). Gebruik: python3 maak_model.py 200
import os, sys, subprocess, trimesh, numpy as np
L = float(sys.argv[1]) if len(sys.argv) > 1 else 200.0
B = 'https://dl.polyhaven.org/file/ph-assets/Models/gltf/1k/bronze_shark_statue/'
os.makedirs('bron', exist_ok=True)
for f in ['bronze_shark_statue_1k.gltf', 'bronze_shark_statue.bin']:
    if not os.path.exists('bron/' + f): subprocess.run(['curl', '-s', '-o', 'bron/' + f, B + f], check=True)
s = trimesh.load('bron/bronze_shark_statue_1k.gltf', force='scene', skip_materials=True)
m = s.to_geometry(); m = trimesh.Trimesh(m.vertices, m.faces); m.merge_vertices()
m = max(m.split(only_watertight=False), key=lambda d: len(d.faces))  # alleen de haai, zonder standaard
m = trimesh.Trimesh(m.vertices[:, [2, 0, 1]], m.faces)  # lengte langs X (staart naar -X), rug omhoog (Z)
m.apply_scale(L / m.extents[0]); m.apply_translation(-m.bounds[0])
v = m.voxelized(pitch=L / 320).fill(); r = v.marching_cubes; r.apply_transform(v.transform)
trimesh.smoothing.filter_taubin(r, lamb=0.5, nu=-0.53, iterations=25)
r.apply_translation(-r.bounds[0]); r.apply_scale(L / r.extents[0])
r = max(r.split(), key=lambda d: len(d.faces))
print('maat mm', r.extents.round(1), 'driehoeken', len(r.faces), 'dicht', r.is_watertight, 'stukken', len(r.split()))
r.export('haai.stl')
