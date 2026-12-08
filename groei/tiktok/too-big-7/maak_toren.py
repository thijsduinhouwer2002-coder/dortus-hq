# Eigen model (CC0, Dortus): kasteeltoren voor tafelspel, 500 mm hoog, massief en dicht.
# Voet, ronde schacht, rand met kantelen, kegeldak. Gemaakt met code, geen bron van derden, geen merk, geen bekend figuur.
import numpy as np, trimesh
from trimesh.creation import cylinder, box, cone
U = lambda ms: trimesh.boolean.union(ms, engine='manifold')
D = lambda a, b: trimesh.boolean.difference([a, b], engine='manifold')
def at(m, x=0, y=0, z=0): m.apply_translation([x, y, z]); return m

voet = at(cylinder(radius=85, height=30, sections=96), z=15)              # 0 tot 30
schacht = at(cylinder(radius=70, height=300, sections=96), z=180)         # 30 tot 330
rand = at(cylinder(radius=82, height=24, sections=96), z=342)             # 330 tot 354
kantelen = []
for i in range(12):                                                        # 12 kantelen op de rand
    a = 2 * np.pi * i / 12
    k = box([22, 16, 26]); k.apply_transform(trimesh.transformations.rotation_matrix(a, [0, 0, 1]))
    kantelen.append(at(k, 72 * np.cos(a), 72 * np.sin(a), 367))            # 354 tot 380
dak = at(cone(radius=76, height=150, sections=96), z=350)                 # 350 tot 500, punt
m = U([voet, schacht, rand, dak] + kantelen)
# ramen: ramen 12 mm diep in de schacht, op twee hoogtes
for z, n, off in [(130, 4, 0), (250, 4, np.pi / 4)]:
    for i in range(n):
        a = 2 * np.pi * i / n + off
        r = box([20, 24, 50]); r.apply_transform(trimesh.transformations.rotation_matrix(a + np.pi / 2, [0, 0, 1]))
        m = D(m, at(r, 70 * np.cos(a), 70 * np.sin(a), z))
# deur in de voet
m = D(m, at(box([30, 40, 62]), 82, 0, 31))
m.vertices -= m.bounds[0]
print('mm', m.extents.round(1), 'dicht', m.is_watertight, 'faces', len(m.faces))
m.export('toren-500mm.stl')
