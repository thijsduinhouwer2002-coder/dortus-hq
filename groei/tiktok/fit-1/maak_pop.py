# Eigen ledenpop van Dortus (CC0, uit ../joints-1b/maak_figuur.mjs) geschaald naar 250 mm hoog. Uitvoer pop-250mm.stl (niet in de repo).
import trimesh
m = trimesh.load('../joints-1b/figuur.stl')
m.apply_scale(250.0 / m.extents[2])
m.apply_translation(-m.bounds[0])
m.export('pop-250mm.stl')
print('maat', m.extents.round(1), 'dicht', m.is_watertight, 'driehoeken', len(m.faces))
