"""Controle (hoofdchat 12 dec): ontbreekt er kleding in de delen, dan geen deelbeeld.

Make watertight laat dunne losse stukken weg; een rok van losse panelen zonder dikte (VRoid) valt zo weg, ook in de STL's
(GEZIEN 12 dec, AvatarSample_D, Pro 1.2.24: rok 92% van de punten verder dan 1 mm van de STL's). Een beeld zonder die
kleding toont ondergoed of een naakter figuur dan de klant maakte: dat sturen we nooit.
Per materiaal van het oude mesh (met UV's, verborgen naast de delen): punten bemonsteren en meten hoe ver ze van de
delen liggen. Een materiaal ontbreekt als het groot is (MIN_SPAN van de hoogte) en het meeste (MAX_VER) ver weg ligt.
Kleine stukken binnen het hoofd (mond, oogvlies) tellen niet mee.
"""
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree

AFSTAND = 0.004   # deel van de hoogte: 1,2 mm op 300 mm
MAX_VER = 0.5     # meer dan dit deel van de punten ver weg: weg
MIN_SPAN = 0.08   # het materiaal is minstens 8% van de hoogte groot (24 mm op 300 mm; het oogvlies van VRoid is 6%)


def ontbrekend(bron_ob, delen, depsgraph):
    """Lijst van (materiaalnaam, deel ver weg, grootte als deel van de hoogte) voor kleding die in de delen ontbreekt."""
    bvhs = []
    for o in delen:
        me = o.data
        bvhs.append(BVHTree.FromPolygons([o.matrix_world @ v.co for v in me.vertices], [tuple(p.vertices) for p in me.polygons]))
    ev = bron_ob.evaluated_get(depsgraph)
    me = ev.to_mesh()
    mw = bron_ob.matrix_world
    co = [mw @ v.co for v in me.vertices]
    hoogte = max(p.z for p in co) - min(p.z for p in co)
    per = {}
    for p in me.polygons:
        per.setdefault(p.material_index, set()).update(p.vertices)
    uit = []
    for mi, vs in per.items():
        mat = bron_ob.data.materials[mi] if mi < len(bron_ob.data.materials) else None
        naam = mat.name if mat else f"materiaal {mi}"
        pts = [co[i] for i in vs]
        lo = Vector([min(p[k] for p in pts) for k in range(3)])
        hi = Vector([max(p[k] for p in pts) for k in range(3)])
        span = max(hi - lo) / hoogte
        if span < MIN_SPAN:
            continue
        stap = max(1, len(pts) // 300)
        d = np.array([min(b.find_nearest(p)[3] for b in bvhs) for p in pts[::stap]])
        ver = float(np.mean(d > AFSTAND * hoogte))
        if ver > MAX_VER:
            uit.append((naam, round(ver, 2), round(span, 2)))
    ev.to_mesh_clear()
    return uit
