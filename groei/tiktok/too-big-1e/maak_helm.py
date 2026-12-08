import trimesh, numpy as np, sys
from scipy import ndimage
H = float(sys.argv[1]) if len(sys.argv) > 1 else 320
s = trimesh.load(sys.argv[2] if len(sys.argv) > 2 else 'SciFiHelmet.gltf', force='mesh'); s.merge_vertices(merge_tex=True, merge_norm=True)
v = s.vertices.copy(); s.vertices = np.c_[v[:, 0], -v[:, 2], v[:, 1]]
s.vertices -= s.bounds[0]; s.apply_scale(H / s.extents.max())
P = 1.0
vg = s.voxelized(pitch=P).fill()
mat = np.pad(vg.matrix, 4); mat = ndimage.binary_dilation(mat, iterations=3)
vg2 = trimesh.voxel.VoxelGrid(mat, transform=vg.transform @ trimesh.transformations.translation_matrix([-4, -4, -4]))
print('vol cm3', vg2.volume/1000)
m = vg2.marching_cubes; m.apply_transform(vg2.transform)
m = max(m.split(only_watertight=True), key=lambda p: len(p.faces))
trimesh.smoothing.filter_taubin(m, lamb=0.5, nu=-0.53, iterations=12)
m = m.simplify_quadric_decimation(face_count=150000)
import pymeshfix
mf = pymeshfix.MeshFix(m.vertices, m.faces); mf.repair()
m = trimesh.Trimesh(mf.points, mf.faces)
if m.volume < 0: m.invert()
m.vertices -= m.bounds[0]
print('faces', len(m.faces), 'mm', m.extents.round(1), 'dicht', m.is_watertight, m.is_winding_consistent, 'vol cm3', round(m.volume/1000), 'delen', len(m.split(only_watertight=False)))
m.export(f'helm-{int(H)}mm.stl')
