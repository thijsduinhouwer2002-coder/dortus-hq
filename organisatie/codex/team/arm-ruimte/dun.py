import math, struct, sys
from pathlib import Path
import numpy as np
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree
sys.path.insert(0, 'C:/Users/thijs/Projects/dortus-hq/organisatie/codex/team/arm-ruimte')
a = sys.argv[sys.argv.index('--') + 1:]
VOOR, NA = Path(a[0]), Path(a[1])
def lees(p):
    d = p.read_bytes(); n = struct.unpack('<I', d[80:84])[0]
    return np.frombuffer(d[84:84 + 50 * n], dtype=np.dtype([('n', '<f4', 3), ('v', '<f4', (3, 3)), ('a', '<u2')]))['v'].astype(np.float64)
def bvh(t):
    p = t.reshape(-1, 3); return BVHTree.FromPolygons(p.tolist(), np.arange(len(p)).reshape(-1, 3).tolist(), all_triangles=True)
Z = Vector((0,0,1))
def draai(t, piv, g):
    m = np.array(Matrix.Translation(piv) @ Matrix.Rotation(math.radians(g), 4, Z) @ Matrix.Translation(-Vector(piv)))
    return t @ m[:3, :3].T + m[:3, 3]
G = [('links', 'left_upper_arm', 'left_forearm', (-61.476417541503906, -2.3288172600951977, 237.1263), -1),
     ('rechts', 'right_upper_arm', 'right_forearm', (61.57621764873301, -2.3282276723248585, 237.1269), 1)]
for kant, b, o, piv, rich in G:
    p = np.array(piv)
    tv, tn, tb = lees(VOOR/f'Body_{b}.stl'), lees(NA/f'Body_{b}.stl'), lees(VOOR/f'Body_{o}.stl')
    bv, bn = bvh(tv), bvh(tn)
    for g in (135.1, 135.5, 136.0):
        t = draai(tb, piv, rich*g); pr = bn.overlap(bvh(t))
        r = np.array([np.linalg.norm(((tn[i].mean(0)+t[j].mean(0))/2-p)[:2]) for i,j in pr])
        print(f'[{kant}] na {g}: {len(pr)} paren, r {r.min() if len(r) else None}..{r.max() if len(r) else None}, <=6 mm: {(r<=6).sum() if len(r) else 0}')
    c = tn.mean(1); afst = np.array([bv.find_nearest(Vector(q))[3] for q in c]); nieuw = np.where(afst > 0.01)[0]
    nn = np.cross(tn[:,1]-tn[:,0], tn[:,2]-tn[:,0]); l = np.linalg.norm(nn, axis=1)
    dun = []
    for i in nieuw:
        if l[i] < 1e-12: continue
        d = Vector(-nn[i]/l[i]); s = Vector(c[i]) + d*1e-4
        h = bn.ray_cast(s, d, 50.0)
        if h[0] is None: continue
        hn = nn[h[2]]/max(np.linalg.norm(nn[h[2]]),1e-12)
        dun.append((h[3], float(hn @ np.array(d)), i, h[2], float(afst[h[2]] > 0.01) if h[2] < len(afst) else -1, l[i]/2))
    dun.sort()
    print(f'[{kant}] dunste 12 (dikte, dot hitnormaal met straal (>0 = echte uitgang), vlak, raak, raak-is-nieuw, opp):')
    for x in dun[:12]:
        i = x[2]; print('   ', round(x[0],3), round(x[1],2), 'r', round(float(np.linalg.norm((c[i]-p)[:2])),2), 'pos', c[i].round(2).tolist(), 'raak nieuw', x[4], 'opp', round(x[5],4))
    w = np.array([x[0] for x in dun if x[1] > 0]); ww = np.array([x[0] for x in dun])
    print(f'[{kant}] alleen echte uitgangen: n {len(w)} min {w.min():.3f}; <1.2 mm: {(w<1.2).sum()}; alle: <1.2 mm: {(ww<1.2).sum()} van {len(ww)}')
