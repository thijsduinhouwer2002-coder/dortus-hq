# Part 6: zet de 4 echte delen uit de zip terug op hun plek in het staande zwaard van 900 mm.
# De knipper legt de delen plat neer. Per deel proberen we alle 24 rechte draaiingen, schuiven het naar het midden van zijn laag
# (4 lagen van 225 mm, maten uit de zip, GEZIEN) en houden wat het best in het hele model past (steekproef tegen het oppervlak).
import trimesh, numpy as np, json, glob, itertools
H = trimesh.load('zwaard-900mm.stl'); P = trimesh.proximity.ProximityQuery(H); L = 900/4
lagen = []
for n in range(4):
    s = H.slice_plane([0, 0, n*L], [0, 0, 1]).slice_plane([0, 0, (n+1)*L], [0, 0, -1]); lagen.append(s.bounds)
rots = []
for perm in itertools.permutations(range(3)):
    for sg in itertools.product([1, -1], repeat=3):
        R = np.zeros((3, 3))
        for i, j in enumerate(perm): R[i, j] = sg[i]
        if np.linalg.det(R) > 0: rots.append(R)
uit = {}
for f in sorted(glob.glob('rauw/delen/piece_*.stl')):
    k = f.split('/')[-1][:-4]; m = trimesh.load(f); best = None
    for R in rots:
        W = m.vertices @ R.T; lo, hi = W.min(0), W.max(0)
        for n, (blo, bhi) in enumerate(lagen):
            if np.abs((hi-lo) - (bhi-blo)).max() > 2: continue
            M = np.eye(4); M[:3, :3] = R; M[:3, 3] = (blo+bhi)/2 - (lo+hi)/2
            c = m.copy(); c.apply_transform(M); s = c.sample(300, seed=1)
            score = int((np.abs(P.signed_distance(s)) < 0.5).sum())
            if best is None or score > best[0]: best = (score, n, M)
    uit[k] = best[2].round(5).tolist(); print(k, 'laag', best[1]+1, 'punten op het oppervlak van het hele model (0,5 mm):', best[0], '/300')
json.dump(uit, open('rauw/plek.json', 'w'))
