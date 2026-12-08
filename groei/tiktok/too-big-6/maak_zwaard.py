# Eigen model (CC0, Dortus): zwaard, 900 mm, staand (punt omhoog), massief en dicht. Gemaakt met code, geen bron van derden, geen merk, geen bekend figuur.
import numpy as np, trimesh
def ruit(z, w, d):   # ruitvormige doorsnede van het lemmet op hoogte z
    return [[w/2, 0, z], [-w/2, 0, z], [0, d/2, z], [0, -d/2, z]]
lemmet = trimesh.convex.convex_hull(np.array(ruit(190, 70, 16) + ruit(800, 58, 13) + [[0, 0, 900]]))
pareer = trimesh.creation.box([210, 30, 28]); pareer.apply_translation([0, 0, 184])           # pareerstang 170 tot 198 (versie 2: snede op 225 valt in het lemmet, niet in de stang, Daan #1209 C1)
greep = trimesh.creation.cylinder(radius=15, height=126, sections=48); greep.apply_translation([0, 0, 113])   # 50 tot 176
ring = trimesh.creation.cylinder(radius=19, height=12, sections=48); ring.apply_translation([0, 0, 52])
knop = trimesh.creation.icosphere(subdivisions=4, radius=30); knop.apply_translation([0, 0, 30])   # 0 tot 60
m = trimesh.boolean.union([lemmet, pareer, greep, ring, knop], engine='manifold')
m.vertices -= m.bounds[0]
print('mm', m.extents.round(1), 'dicht', m.is_watertight, 'faces', len(m.faces), 'midden', ((m.bounds[0]+m.bounds[1])/2).round(1))
m.export('zwaard-900mm.stl')
