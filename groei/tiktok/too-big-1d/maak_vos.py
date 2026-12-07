# Laag-poly vos (model CC0, PixelMannen 2014, via KhronosGroup/glTF-Sample-Assets Models/Fox), stilstaande vorm zonder rig,
# gedraaid naar Z omhoog en geschaald naar 400 mm van neus tot staart. Voor "Too big for your printer? Part 1".
import sys, trimesh, numpy as np
src = sys.argv[1] if len(sys.argv) > 1 else 'Fox.glb'
s = trimesh.load(src, force='mesh'); s.merge_vertices(merge_tex=True, merge_norm=True)
s.visual = trimesh.visual.ColorVisuals(s)
v = s.vertices.copy(); s.vertices = np.c_[v[:, 0], -v[:, 2], v[:, 1]]  # glTF Y-omhoog naar Z-omhoog
s.vertices -= s.bounds[0]; s.apply_scale(400.0 / s.extents.max())
assert s.is_watertight and s.is_winding_consistent
if s.volume < 0: s.invert()
s.export('vos-400mm.stl')
print('driehoeken', len(s.faces), 'maat mm', s.extents.round(1), 'dicht', s.is_watertight)
