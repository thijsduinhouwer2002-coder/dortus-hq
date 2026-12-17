"""Keuring D-SCHARNIER (Claude). Onafhankelijke meting van ellebogen en knieen van Avatar D.

blender -b --factory-startup --python-exit-code 1 -P keuring-meet.py -- <map parts>

Leest de binaire STL zelf (geen import, geen samenvoegen), draait het onderste deel om de as en zoekt per hoek
de snijdende driehoekparen met BVHTree (epsilon 0). Per paar: afstand tot het draaipunt, afstand tot de as en
plek langs de as. Zo is te zien of het eerste contact bij het mechanisme ligt (aanslag) of verder weg in het
lijf (vlees tegen vlees), en hoe diep het op 135 graden gaat (booglengte r maal hoekverschil).
"""
import math
import struct
import sys
from pathlib import Path

import numpy as np
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree

parts = Path(sys.argv[sys.argv.index('--') + 1])


def lees(naam):
    data = (parts / f'Body_{naam}.stl').read_bytes()
    n = struct.unpack('<I', data[80:84])[0]
    rec = np.frombuffer(data[84:84 + 50 * n], dtype=np.dtype([('n', '<f4', 3), ('v', '<f4', (3, 3)), ('a', '<u2')]))
    return rec['v'].astype(np.float64)  # n x 3 x 3


def bvh(tri):
    pts = tri.reshape(-1, 3)
    idx = np.arange(len(pts)).reshape(-1, 3)
    return BVHTree.FromPolygons(pts.tolist(), idx.tolist(), all_triangles=True)


def draai(tri, piv, as_, graden):
    m = (Matrix.Translation(piv) @ Matrix.Rotation(math.radians(graden), 4, as_) @ Matrix.Translation(-piv))
    m = np.array(m)
    return tri @ m[:3, :3].T + m[:3, 3]


GEWRICHTEN = [
    # naam, boven, onder, draaipunt (mm, Codex), as, richting volgens Codex
    ('elleboog links', 'left_upper_arm', 'left_forearm', (-61.476417541503906, -2.3288172600951977, 237.1263), 'Z', -1),
    ('elleboog rechts', 'right_upper_arm', 'right_forearm', (61.57621764873301, -2.3282276723248585, 237.1269), 'Z', 1),
    ('knie links', 'left_thigh', 'left_shin', (-10.6256, -0.7610727139388378, 97.18132781982422), 'X', -1),
    ('knie rechts', 'right_thigh', 'right_shin', (10.7248, -0.7610316498996073, 97.18135833740234), 'X', -1),
]
ASSEN = {'X': Vector((1, 0, 0)), 'Z': Vector((0, 0, 1))}


def paren(boom, tri_b, piv, as_, g):
    t = draai(tri_b, piv, as_, g)
    pr = boom.overlap(bvh(t))
    return pr, t


def eerste(boom, tri_b, piv, as_, richting, maximum, stap=1.0):
    g = 0.0
    while g <= maximum + 1e-9:
        if boom.overlap(bvh(draai(tri_b, piv, as_, richting * g))):
            lo, hi = g - stap, g
            while hi - lo > 0.01:
                mid = (lo + hi) / 2
                if boom.overlap(bvh(draai(tri_b, piv, as_, richting * mid))):
                    hi = mid
                else:
                    lo = mid
            return round(lo, 2)
        g += stap
    return None


def beschrijf(pr, tri_a, t_b, piv, as_):
    """Per paar het midden van de twee driehoeken: (r tot as, plek langs as, afstand tot draaipunt, y, z)."""
    p = np.array(piv)
    a = np.array(as_)
    uit = []
    for ia, ib in pr:
        c = (tri_a[ia].mean(axis=0) + t_b[ib].mean(axis=0)) / 2
        d = c - p
        langs = float(d @ a)
        r = float(np.linalg.norm(d - langs * a))
        uit.append((r, langs, float(np.linalg.norm(d)), c))
    return uit


for naam, boven, onder, piv, asn, richting in GEWRICHTEN:
    tri_a, tri_b = lees(boven), lees(onder)
    boom = bvh(tri_a)
    piv = Vector(piv)
    as_ = ASSEN[asn]
    print(f'=== {naam}: {boven} vs {onder}, as {asn}, richting {richting:+d}, driehoeken {len(tri_a)}/{len(tri_b)}')
    print('rust 0 graden paren:', len(boom.overlap(bvh(tri_b))))
    vo = eerste(boom, tri_b, piv, as_, richting, 150)
    ac = eerste(boom, tri_b, piv, as_, -richting, 40, 0.5)
    print(f'EERSTE_CONTACT voor {vo}  achter {ac}')
    # gevoeligheid: as 0,5 graad gekanteld in de twee dwarsrichtingen
    for kant in ((1, 0, 0), (0, 1, 0), (0, 0, 1)):
        k = Vector(kant)
        if abs(k.dot(as_)) > 0.5:
            continue
        for s in (-1, 1):
            as2 = (Matrix.Rotation(math.radians(0.5 * s), 3, k) @ as_).normalized()
            print(f'KANTEL 0.5 om {kant} {s:+d}: eerste contact voor', eerste(boom, tri_b, piv, as2, richting, 150))
    for g in sorted({math.floor(vo) + 1 if vo else 135, 135, 140}):
        pr, t_b = paren(boom, tri_b, piv, as_, richting * g)
        info = beschrijf(pr, tri_a, t_b, piv, as_)
        print(f'HOEK {g}: {len(pr)} paren')
        if not info:
            continue
        r = np.array([i[0] for i in info]); l = np.array([i[1] for i in info]); d = np.array([i[2] for i in info])
        print(f'  r tot as min/med/max {r.min():.2f}/{np.median(r):.2f}/{r.max():.2f} mm; '
              f'langs as min/max {l.min():.2f}/{l.max():.2f}; afstand draaipunt min/max {d.min():.2f}/{d.max():.2f}')
        cs = np.array([i[3] for i in info])
        print(f'  midden contact {cs.mean(axis=0).round(2).tolist()}  bbox min {cs.min(axis=0).round(2).tolist()} max {cs.max(axis=0).round(2).tolist()}')
        # groepen: binnen 6 mm van de as (mechanisme) of verder (lijf)
        for lab, sel in (('<=6mm van as', r <= 6), ('>6mm van as', r > 6)):
            if sel.any():
                print(f'  {lab}: {int(sel.sum())} paren, r {r[sel].min():.2f}..{r[sel].max():.2f}')
    # voorkant controleren: bij de knie wijst de voet naar voren
    if asn == 'X':
        laag = tri_b.reshape(-1, 3)
        laag = laag[laag[:, 2] < laag[:, 2].min() + 8]
        print(f'VOET y min/max {laag[:, 1].min():.2f}/{laag[:, 1].max():.2f} (de tenen wijzen naar de kant met de grootste uitslag)')
