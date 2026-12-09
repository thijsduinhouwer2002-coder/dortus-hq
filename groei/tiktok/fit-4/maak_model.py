# Will it fit Part 4: Poly Haven-model (CC0), standaard 'Carved Wooden Elephant' van Greg Zaal (https://polyhaven.com/a/carved_wooden_elephant).
# Haalt het model op, zet het rechtop (Z omhoog), maakt het dicht met voxels plus marching cubes, glad (Taubin), schaalt naar HOOGTE mm.
# Uitvoer <NAAM>-<HOOGTE>mm.stl (niet in de repo). Gebruik: python3 maak_model.py 340 carved_wooden_elephant olifant
import os, sys, subprocess, trimesh, numpy as np
H = float(sys.argv[1]) if len(sys.argv) > 1 else 400.0
A = sys.argv[2] if len(sys.argv) > 2 else 'horse_statue_01'; NAAM = sys.argv[3] if len(sys.argv) > 3 else 'paard'
B = f'https://dl.polyhaven.org/file/ph-assets/Models/gltf/1k/{A}/'
os.makedirs('bron', exist_ok=True)
for f in [f'{A}_1k.gltf', f'{A}.bin']:
    if not os.path.exists('bron/' + f): subprocess.run(['curl', '-s', '-o', 'bron/' + f, B + f], check=True)
s = trimesh.load(f'bron/{A}_1k.gltf', force='scene', skip_materials=True); m = s.to_geometry(); m = trimesh.Trimesh(m.vertices, m.faces); m.merge_vertices()
m.apply_transform(trimesh.transformations.rotation_matrix(np.pi / 2, [1, 0, 0]))
m.apply_scale(H / m.extents[2]); m.apply_translation(-m.bounds[0])
v = m.voxelized(pitch=H / 300).fill(); r = v.marching_cubes; r.apply_transform(v.transform)
trimesh.smoothing.filter_taubin(r, lamb=0.5, nu=-0.53, iterations=25)
r.apply_translation(-r.bounds[0]); r.apply_scale(H / r.extents[2])
r.apply_translation([-r.bounds[0][0], -r.bounds[0][1], 0])
print('maat mm', r.extents.round(1), 'driehoeken', len(r.faces), 'dicht', r.is_watertight, 'stukken', len(r.split()))
r.export(f'{NAAM}-{int(H)}mm.stl')
