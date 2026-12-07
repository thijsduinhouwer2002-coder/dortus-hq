# Zoekt per deel uit de zip de verschuiving terug naar de plek in het hele model (delen zijn alleen verschoven, niet gedraaid: check met tellen van gelijke punten).
import trimesh, numpy as np, json
from scipy.spatial import cKDTree
O = trimesh.load('vos-400mm.stl'); T = cKDTree(O.vertices); uit = {}
for k in range(1, 5):
    P = trimesh.load(f'rauw/delen/piece_0{k}.stl').vertices; P = np.unique(P.round(4), axis=0)
    best = (0, None)
    for p in P[::max(1, len(P)//25)]:
        for o in O.vertices:
            t = o - p; d, _ = T.query(P + t); n = int((d < 1e-3).sum())
            if n > best[0]: best = (n, t)
    uit[f'piece_0{k}'] = best[1].round(4).tolist(); print(k, best[0], len(P), best[1].round(2))
json.dump(uit, open('rauw/plek.json', 'w'))
