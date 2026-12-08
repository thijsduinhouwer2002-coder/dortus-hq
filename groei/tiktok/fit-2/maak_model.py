# Will it fit Part 2: tuinkabouter 'Garden Gnome' van Bhargav Kubal, Poly Haven, CC0 (https://polyhaven.com/a/garden_gnome).
# Gebruikt ../too-big-7/maak_kabouter.py (ophalen, rechtop, dicht maken) en schaalt naar 260 mm hoog. Uitvoer kabouter-260mm.stl (niet in de repo).
import os, subprocess, trimesh
if not os.path.exists('../too-big-7/kabouter-500mm.stl'):
    subprocess.run(['python3', 'maak_kabouter.py'], cwd='../too-big-7', check=True)
m = trimesh.load('../too-big-7/kabouter-500mm.stl')
m.apply_scale(260.0 / m.extents[2]); m.apply_translation(-m.bounds[0])
m.export('kabouter-260mm.stl')
print('maat', m.extents.round(1), 'dicht', m.is_watertight, 'driehoeken', len(m.faces))
