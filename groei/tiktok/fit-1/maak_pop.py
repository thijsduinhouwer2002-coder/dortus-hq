# Eigen ledenpop van Dortus (CC0, uit ../joints-1b/maak_figuur.mjs) geschaald naar 240 mm hoog (versie 2, na Daan #1218). Uitvoer pop-240mm.stl (niet in de repo).
import trimesh
m = trimesh.load('../joints-1b/figuur.stl')
m.apply_scale(240.0 / m.extents[2])
m.apply_translation(-m.bounds[0])
m.export('pop-240mm.stl')
print('maat', m.extents.round(1), 'dicht', m.is_watertight, 'driehoeken', len(m.faces))
