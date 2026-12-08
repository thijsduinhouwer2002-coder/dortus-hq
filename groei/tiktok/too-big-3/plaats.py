# Zoekt per deel uit de zip terug waar het in het hele model zat. De knipper verschuift delen en draait soms een deel
# (flatTurn in knip.js: 6 kanten x 0/90 graden). Per deel: probeer de draaiingen, zoek de verschuiving met steekproefpunten.
# Uitkomst rauw/plek.json: per deel een 4x4-matrix die het deel terugzet op zijn plek (rij-gewijs).
import trimesh, numpy as np, json, glob
from scipy.spatial import cKDTree
from trimesh.transformations import euler_matrix
O = trimesh.load('raket-450mm.stl'); OV = np.unique(O.vertices.round(4), axis=0); T = cKDTree(OV); uit = {}
rng = np.random.default_rng(1)
ROT = [(0,0,0),(180,0,0),(90,0,0),(-90,0,0),(0,90,0),(0,-90,0)]
def zoek(P, tries):
    S = P[rng.choice(len(P), min(40, len(P)), replace=False)]; best = (0, None)
    for p in P[rng.choice(len(P), min(tries, len(P)), replace=False)]:
        for i in range(0, len(OV), 4000):
            tt = OV[i:i+4000] - p
            d, _ = T.query((S[None] + tt[:, None]).reshape(-1, 3), distance_upper_bound=1e-2)
            n = (d < 1e-2).reshape(len(tt), -1).sum(1); j = int(n.argmax())
            if n[j] > best[0]: best = (int(n[j]), tt[j])
        if best[0] >= 28: break
    return best
for f in sorted(glob.glob('rauw/delen/piece_*.stl')):
    k = f.split('/')[-1][:-4]; V = np.unique(trimesh.load(f).vertices.round(4), axis=0); top = (0, None)
    for r in (ROT[:1] if len(V) < 1000 else ROT):
        for z in ((0,) if len(V) < 1000 else (0, 90)):
            # manifold: eerst x, dan y, dan z. Deel = Rz*Rxyz*origineel + t, dus origineel = R^T (deel) - R^T t
            R = euler_matrix(0, 0, np.radians(z), 'sxyz') @ euler_matrix(*np.radians(r), 'sxyz')
            P = V @ R[:3, :3]                     # = R^T v voor elk punt
            b = zoek(P, 12 if r == (0,0,0) and z == 0 else 6)
            if b[0] > top[0]:
                M = np.eye(4); M[:3, :3] = R[:3, :3].T; M[:3, 3] = b[1]; top = (b[0], M, r, z)
            if top[0] >= 28: break
        if top[0] >= 28: break
    uit[k] = top[1].round(5).tolist(); print(k, top[0], '/40 draai', top[2], top[3], top[1][:3, 3].round(1))
json.dump(uit, open('rauw/plek.json', 'w'))
