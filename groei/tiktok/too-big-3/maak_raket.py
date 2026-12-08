# Eigen model (CC0, Dortus): speelgoedraket, 450 mm hoog, massief en dicht. Gemaakt met code, geen bron van derden, geen merk.
import numpy as np, trimesh
H = 450.0
# profiel (straal, hoogte) van onder naar boven: straalpijp, romp, punt
zs = np.linspace(0, H, 300)
def r(z):
    if z < 30:  return 38 + 8*(30 - z)/30                     # straalpijp, iets uitlopend
    if z < 300: return 55                                      # romp
    u = (z - 300)/(H - 300); return max(55*np.sqrt(max(1 - u**1.15, 0)), 0.01)  # ronde punt
prof = np.vstack([[0, 0], np.c_[[r(z) for z in zs], zs]]); prof[-1, 0] = 0
romp = trimesh.creation.revolve(prof, sections=160)
delen = [romp]
for k in range(4):   # vier vinnen, schuin aflopend
    v = np.array([[40, 0], [130, 0], [130, 50], [40, 150]])
    vin = trimesh.creation.extrude_polygon(__import__('shapely').geometry.Polygon(v), 10)
    vin.apply_translation([0, 0, -5]); vin.apply_transform(trimesh.transformations.rotation_matrix(np.pi/2, [1, 0, 0]))
    vin.apply_transform(trimesh.transformations.rotation_matrix(k*np.pi/2, [0, 0, 1])); delen.append(vin)
ring = trimesh.creation.cylinder(radius=57, height=8); ring.apply_translation([0, 0, 260]); delen.append(ring)   # rand rond de romp
m = trimesh.boolean.union(delen, engine='manifold')
m.vertices -= m.bounds[0]
print('mm', m.extents.round(1), 'dicht', m.is_watertight, 'faces', len(m.faces))
m.export('raket-450mm.stl')
