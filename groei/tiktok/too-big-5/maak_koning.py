# Eigen model (CC0, Dortus): schaakkoning, 700 mm hoog, massief en dicht. Gemaakt met code, geen bron van derden, geen merk.
import numpy as np, trimesh
def r(z):
    if z < 30:  return 110                                     # voet
    if z < 60:  return 110 - 22*(z-30)/30                      # afschuining
    if z < 80:  return 92                                      # ring
    if z < 420: return 60 - 22*(z-80)/340                      # romp, taps
    if z < 440: return 70                                      # kraag
    if z < 460: return 42                                      # hals
    if z < 580: return 42 + 30*np.sin(np.pi*(z-460)/240)       # kroon, bol naar buiten
    if z < 600: return 78                                      # kroonrand
    u = (z-600)/30; return max(60*(1-u**2), 0.01)              # koepel
zs = np.unique(np.r_[np.linspace(0, 630, 631), [29.99, 59.99, 79.99, 419.99, 439.99, 459.99, 579.99, 599.99]])
prof = np.vstack([[0, 0], np.c_[[r(z) for z in zs], zs]]); prof[-1, 0] = 0
m = trimesh.creation.revolve(prof, sections=128)
staand = trimesh.creation.box([22, 22, 80]); staand.apply_translation([0, 0, 660])   # kruis: staander 620 tot 700
dwars = trimesh.creation.box([66, 22, 22]); dwars.apply_translation([0, 0, 672])
m = trimesh.boolean.union([m, staand, dwars], engine='manifold')
m.vertices -= m.bounds[0]
print('mm', m.extents.round(1), 'dicht', m.is_watertight, 'faces', len(m.faces))
m.export('koning-700mm.stl')
