# Part 5: zet de 3 echte delen uit de zip terug op hun plek in de koning van 700 mm (as op x=y=110 mm).
# Alle drie zijn hele schijven (as in het midden), lagen van 233,3 mm: deel 1 onder, 2 midden, 3 boven (README en maten, GEZIEN).
# Per deel proberen we recht en omgedraaid en houden we wat het best in het hele model past (steekproef tegen het oppervlak).
import trimesh, numpy as np, json, glob
A, L = 110.0, 700/3; uit = {}
H = trimesh.load('koning-700mm.stl'); P = trimesh.proximity.ProximityQuery(H)
for f in sorted(glob.glob('rauw/delen/piece_*.stl')):
    k = f.split('/')[-1][:-4]; n = int(k[-2:]); m = trimesh.load(f); best = None
    for flip in (False, True):
        M = np.eye(4); lo, hi = m.bounds
        if flip: M = trimesh.transformations.rotation_matrix(np.pi, [1, 0, 0], point=(lo+hi)/2)
        W = trimesh.transform_points(m.vertices, M); lo, hi = W.min(0), W.max(0)
        T = np.eye(4); T[:3, 3] = [A-(lo[0]+hi[0])/2, A-(lo[1]+hi[1])/2, (n-1)*L - lo[2]]; M = T @ M
        c = m.copy(); c.apply_transform(M); s = c.sample(300, seed=1)
        score = int((P.signed_distance(s) > -1).sum())
        if best is None or score > best[0]: best = (score, flip, M)
    uit[k] = best[2].round(5).tolist(); print(k, 'omgedraaid' if best[1] else 'recht', 'punten binnen 1 mm van de buitenkant of binnenin:', best[0], '/300')
json.dump(uit, open('rauw/plek.json', 'w'))
