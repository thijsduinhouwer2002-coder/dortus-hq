# Eigen model (CC0, Dortus): kasteel-donjon voor tafelspel, 500 mm hoog, massief en dicht.
# Versie 2 (8 dec middag, blinde test v1 NIET GESLAAGD: "too simplistic, use a more detailed model"):
# rotsvoet, hoofdtoren met steenlagen en voegen, schietgaten, boogramen, kraagstenen, kantelen, kegeldak met vlag,
# twee zijtorentjes met eigen kantelen en dakjes, poort met boog. Gemaakt met code, geen bron van derden, geen merk, geen bekend figuur.
import numpy as np, trimesh
from trimesh.creation import cylinder, box, cone
T = trimesh.transformations
def at(m, x=0, y=0, z=0): m.apply_translation([x, y, z]); return m
def rotz(m, a): m.apply_transform(T.rotation_matrix(a, [0, 0, 1])); return m
U = lambda ms: trimesh.boolean.union(ms, engine='manifold')
D = lambda a, b: trimesh.boolean.difference([a, b], engine='manifold')
rng = np.random.default_rng(7)

delen, gaten = [], []
# rotsvoet: onregelmatige brokken rond een achthoek
delen.append(at(cylinder(radius=92, height=22, sections=8), z=11))
for i in range(14):
    a = 2 * np.pi * i / 14 + rng.uniform(-0.1, 0.1)
    s = rng.uniform(20, 30)
    b = rotz(box([s, s * 0.8, rng.uniform(18, 30)]), rng.uniform(0, np.pi))
    delen.append(at(b, 80 * np.cos(a), 80 * np.sin(a), 12))

# hoofdtoren: schacht 22 tot 360, kraagstenen, borstwering met kantelen, dak met vlag
R = 58
delen.append(at(cylinder(radius=R, height=340, sections=96), z=190))
for i in range(18):                                              # kraagstenen onder de borstwering
    a = 2 * np.pi * i / 18
    delen.append(at(rotz(box([12, 12, 22]), a), (R + 4) * np.cos(a), (R + 4) * np.sin(a), 352))
delen.append(at(cylinder(radius=68, height=28, sections=96), z=376))        # borstwering 362 tot 390
for i in range(14):                                              # kantelen 390 tot 412
    a = 2 * np.pi * i / 14
    delen.append(at(rotz(box([10, 20, 22]), a), 62 * np.cos(a), 62 * np.sin(a), 401))
delen.append(at(cone(radius=56, height=95, sections=96), z=385))            # dak 385 tot 480
delen.append(at(cylinder(radius=3.5, height=24, sections=24), z=488))       # vlaggenstok 476 tot 500
delen.append(at(box([3, 22, 13]), 0, 12, 492))                              # vlag

# twee zijtorentjes, schuin achter, met dakjes en kantelen
for a, hoog in [(np.radians(140), 250), (np.radians(220), 300)]:
    cx, cy, r = 62 * np.cos(a), 62 * np.sin(a), 27
    delen.append(at(cylinder(radius=r, height=hoog - 22, sections=64), cx, cy, 22 + (hoog - 22) / 2))
    delen.append(at(cylinder(radius=r + 6, height=16, sections=64), cx, cy, hoog + 8))
    for j in range(8):
        b = 2 * np.pi * j / 8
        delen.append(at(rotz(box([7, 12, 14]), b), cx + (r + 3) * np.cos(b), cy + (r + 3) * np.sin(b), hoog + 23))
    delen.append(at(cone(radius=r + 1, height=60, sections=64), cx, cy, hoog + 12))
    for z in (hoog * 0.45, hoog * 0.75):                          # schietgaten in de torentjes
        gaten.append(at(rotz(box([14, 5, 26]), a), cx + r * np.cos(a), cy + r * np.sin(a), z))

m = U(delen)

# steenlagen: ondiepe groeven om de schacht, elke 20 mm, met verspringende voegen ertussen
for k, z in enumerate(range(40, 352, 20)):
    ring = D(at(cylinder(radius=R + 2, height=2.4, sections=96), z=z), at(cylinder(radius=R - 1.6, height=4, sections=96), z=z))
    gaten.append(ring)
    for i in range(12):
        a = 2 * np.pi * (i + 0.5 * (k % 2)) / 12
        gaten.append(at(rotz(box([5, 2.4, 20]), a + np.pi / 2), R * np.cos(a), R * np.sin(a), z + 10))
# schietgaten (smal) op drie hoogtes, boogramen bovenin
for z, n, off in [(110, 3, -0.35), (190, 3, 0.35), (270, 3, -0.35)]:
    for i in range(n):
        a = off + (i - 1) * 0.9
        gaten.append(at(rotz(box([18, 6, 34]), a), R * np.cos(a), R * np.sin(a), z))
for i in range(4):
    a = np.radians(-60 + 40 * i)
    gaten.append(at(rotz(box([16, 16, 30]), a + np.pi / 2), R * np.cos(a), R * np.sin(a), 320))
    boog = cylinder(radius=8, height=16, sections=32); boog.apply_transform(T.rotation_matrix(np.pi / 2, [1, 0, 0]))
    gaten.append(at(rotz(boog, a + np.pi / 2), R * np.cos(a), R * np.sin(a), 335))
# poort met boog in de voorkant (richting +x)
gaten.append(at(box([30, 34, 46]), R, 0, 45))
boog = cylinder(radius=17, height=30, sections=48); boog.apply_transform(T.rotation_matrix(np.pi / 2, [0, 1, 0]))
gaten.append(at(boog, R, 0, 68))

m = D(m, U(gaten))
m.apply_transform(T.rotation_matrix(-np.pi / 2, [0, 0, 1]))   # poort naar -y, de kant van de camera in bewijs.mjs
m.vertices -= m.bounds[0]
print('mm', m.extents.round(1), 'dicht', m.is_watertight, 'faces', len(m.faces))
m.export('toren-500mm.stl')
