# Eigen model (CC0, Dortus): vuurtoren, 300 mm hoog, massief en dicht. Gemaakt met code, geen bron van derden, geen merk.
# In de film zetten we hem in de knipper op Size 150%, dan is hij 450 mm.
import numpy as np, trimesh
def r(z):
    if z < 14:  return 62                                  # voet
    if z < 220: return 48 - 16*(z-14)/206                  # toren, taps
    if z < 228: return 46                                  # galerij (rand)
    if z < 262: return 26                                  # lantaarn
    if z < 270: return 30                                  # dakrand
    u = (z-270)/30; return max(28*(1-u), 0.01)             # dak, kegel
zs = np.unique(np.r_[np.linspace(0, 300, 301), [13.99, 219.99, 227.99, 261.99, 269.99]])
prof = np.vstack([[0, 0], np.c_[[r(z) for z in zs], zs]]); prof[-1, 0] = 0
m = trimesh.creation.revolve(prof, sections=128)
bol = trimesh.creation.icosphere(subdivisions=3, radius=6); bol.apply_translation([0, 0, 294]); 
m = trimesh.boolean.union([m, bol], engine='manifold')
m.vertices -= m.bounds[0]
print('mm', m.extents.round(1), 'dicht', m.is_watertight, 'faces', len(m.faces))
m.export('vuurtoren-300mm.stl')
s = m.copy(); s.apply_scale(1.5); s.export('vuurtoren-450mm-op-150.stl')   # alleen voor plaats.py en bewijs.mjs (de knipper schaalt zelf)
