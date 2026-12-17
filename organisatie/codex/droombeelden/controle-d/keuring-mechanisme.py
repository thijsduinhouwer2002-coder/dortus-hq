"""Keuring D-SCHARNIER: eerste contact van alleen het mechanisme (driehoeken met een hoekpunt binnen R mm van het
draaipunt), dus de bedoelde aanslag zonder vlees verderop.
blender -b --factory-startup --python-exit-code 1 -P keuring-mechanisme.py -- <map parts>"""
import math, struct, sys
from pathlib import Path
import numpy as np
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree
parts = Path(sys.argv[sys.argv.index('--') + 1])
def lees(n):
    d = (parts / f'Body_{n}.stl').read_bytes(); k = struct.unpack('<I', d[80:84])[0]
    return np.frombuffer(d[84:84+50*k], dtype=np.dtype([('n','<f4',3),('v','<f4',(3,3)),('a','<u2')]))['v'].astype(np.float64)
def bvh(t):
    p = t.reshape(-1, 3); return BVHTree.FromPolygons(p.tolist(), np.arange(len(p)).reshape(-1, 3).tolist(), all_triangles=True)
def draai(t, piv, a, g):
    m = np.array(Matrix.Translation(piv) @ Matrix.Rotation(math.radians(g), 4, a) @ Matrix.Translation(-piv))
    return t @ m[:3, :3].T + m[:3, 3]
G = [('elleboog links','left_upper_arm','left_forearm',(-61.476417541503906,-2.3288172600951977,237.1263),'Z',-1),
     ('elleboog rechts','right_upper_arm','right_forearm',(61.57621764873301,-2.3282276723248585,237.1269),'Z',1),
     ('knie links','left_thigh','left_shin',(-10.6256,-0.7610727139388378,97.18132781982422),'X',-1),
     ('knie rechts','right_thigh','right_shin',(10.7248,-0.7610316498996073,97.18135833740234),'X',-1)]
A = {'X': Vector((1,0,0)), 'Z': Vector((0,0,1))}
for naam, b, o, piv, asn, r in G:
    ta, tb = lees(b), lees(o); p = np.array(piv)
    for R in (8.0, 12.0, 18.0):
        sa = ta[(np.linalg.norm(ta - p, axis=2) <= R).any(axis=1)]
        sb = tb[(np.linalg.norm(tb - p, axis=2) <= R).any(axis=1)]
        boom = bvh(sa); g = 100.0; gevonden = None
        while g <= 150:
            if boom.overlap(bvh(draai(sb, Vector(piv), A[asn], r * g))):
                lo, hi = g - 0.5, g
                while hi - lo > 0.01:
                    m = (lo + hi) / 2
                    if boom.overlap(bvh(draai(sb, Vector(piv), A[asn], r * m))): hi = m
                    else: lo = m
                gevonden = round(lo, 2); break
            g += 0.5
        print(f'MECHANISME {naam} R={R} mm: laatste vrije hoek {gevonden} (driehoeken {len(sa)}/{len(sb)})', flush=True)
