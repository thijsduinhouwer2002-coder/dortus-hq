"""Maakt 4 kapotte proefmodellen voor de knip-webtool (#1093). Gebruik: python3 maak.py <uitmap>.
Alle modellen zijn groter dan een A1-bed (256 mm), zodat er geknipt moet worden."""
import sys, pathlib, numpy as np, trimesh
uit = pathlib.Path(sys.argv[1]); uit.mkdir(parents=True, exist_ok=True)
rng = np.random.default_rng(7)

def soep(m):  # driehoeken los, zoals STL ze opslaat
    return m.vertices[m.faces].reshape(-1, 3).copy()
def schrijf(naam, pts):
    n = len(pts) // 3
    f = np.arange(n * 3).reshape(-1, 3)
    trimesh.Trimesh(pts, f, process=False).export(uit / naam)

# 1. dubbele punten: elke hoek van elke driehoek iets verschoven (tot 0,004 mm), dus niets deelt een punt meer
cil = trimesh.creation.cylinder(radius=40, height=420, sections=48)
cil = cil.subdivide()
p = soep(cil); p += rng.uniform(-0.004, 0.004, p.shape)
schrijf("1_dubbele_punten.stl", p)

# 2. open gat: bol-staaf met een gat van een paar driehoeken in de zijkant en een open punt bovenop
caps = trimesh.creation.capsule(height=380, radius=35, count=[24, 24]).subdivide().subdivide()
c = caps.triangles_center
weg = np.argsort(np.linalg.norm(c - [35, 0, 0], axis=1))[:4]          # gat van 4 driehoeken in de zijkant
top = np.where(c[:, 2] > c[:, 2].max() - 3)[0]                         # punt bovenop open
hou = np.setdiff1d(np.arange(len(caps.faces)), np.concatenate([weg, top]))
schrijf("2_open_gat.stl", soep(trimesh.Trimesh(caps.vertices, caps.faces[hou], process=False)))

# 3. losse driehoeken: dichte doos met 6 zwevende driehoeken en een vin die op een rand hangt (3 vlakken op een rand)
doos = trimesh.creation.box([300, 70, 50])
p = soep(doos)
los = []
for i in range(6):
    o = np.array([rng.uniform(-140, 140), 60 + i * 3, rng.uniform(-20, 20)])
    los += [o, o + [5, 0, 0], o + [0, 0, 5]]
e = doos.vertices[doos.edges_unique[0]]
los += [e[0], e[1], (e[0] + e[1]) / 2 + [-20, -20, 0]]
schrijf("3_losse_driehoeken.stl", np.vstack([p, np.array(los)]))

# 4. twee losse lichamen die door elkaar steken (bijvoorbeeld een romp en een arm, los gemodelleerd)
a = trimesh.creation.box([80, 80, 400])
b = trimesh.creation.cylinder(radius=25, height=250, sections=40)
b.apply_transform(trimesh.transformations.rotation_matrix(np.pi / 2, [0, 1, 0]))
b.apply_translation([110, 0, 100])
schrijf("4_twee_lichamen.stl", np.vstack([soep(a), soep(b)]))
# 5. moet geweigerd worden: een open schaal (halve bol zonder deksel), het gat is zo groot als het model
bol = trimesh.creation.icosphere(subdivisions=4, radius=150)
hou = np.where(bol.triangles_center[:, 2] < 0)[0]
schrijf("5_open_schaal.stl", soep(trimesh.Trimesh(bol.vertices, bol.faces[hou], process=False)))
for f in sorted(uit.glob("*.stl")):
    m = trimesh.load(f)
    print(f.name, len(m.faces), "driehoeken, dicht:", m.is_watertight, "maat:", m.extents.round(0))
