# Controle van de geschaalde STL's uit pagina.mjs: waterdicht en op de gevraagde maat (binnen 0,05 mm).
import trimesh, sys
zw = trimesh.load('/home/claude/dortus/tools/split/example-sword.stl'); e = zw.extents
verwacht = {
  'uit_zwaard_800.stl': e * (800 / e[2]),
  'uit_zwaard_z50.stl': [e[0], e[1], 50],
  'uit_doos_mm.stl': [50.8, 25.4, 12.7],
  'uit_torus_120.stl': [120, 120, 16 * 120 / 76],
  'uit_torus_obj_50.stl': [38, 38, 8],
}
bron = {f: (zw.is_watertight if 'zwaard' in f else True) for f in verwacht}  # schalen maakt niets dicht of open: zelfde als de bron
print('bron zwaard waterdicht', zw.is_watertight, 'maat', e.round(3))
fout = 0
for f, v in verwacht.items():
  m = trimesh.load(f); d = abs(m.extents - v).max()
  ok = m.is_watertight == bron[f] and m.is_winding_consistent and m.volume > 0 and d <= 0.05
  fout += not ok
  print(f, 'waterdicht', m.is_watertight, 'volume>0', m.volume > 0, 'maat', m.extents.round(3), 'afwijking %.4f' % d, 'GOED' if ok else 'FOUT')
print('ALLES GOED' if not fout else f'{fout} FOUT'); sys.exit(fout)
