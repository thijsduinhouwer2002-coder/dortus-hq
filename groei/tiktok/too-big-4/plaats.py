# Part 4: zet de 6 echte delen uit de zip terug op hun plek in de vuurtoren van 450 mm (as op x=y=93 mm).
# De vuurtoren is rond, dus het werkt met de as: bij de 4 onderste delen ligt de as op een hoek van het blok (daar lopen punten over de hele hoogte),
# deel 5 en 6 zijn hele schijven (as in het midden). Lagen van 150 mm: delen 1 tot 4 onder, 5 midden, 6 boven (README en maten, GEZIEN).
# Controle: na terugzetten moet de voet (z 0 tot 20) onderaan liggen; anders is het deel omgekeerd (dan draaien we hem om).
import trimesh, numpy as np, json, glob
A = 93.0; uit = {}
for f in sorted(glob.glob('rauw/delen/piece_*.stl')):
    k = f.split('/')[-1][:-4]; m = trimesh.load(f); V = m.vertices; lo, hi = V.min(0), V.max(0); M = np.eye(4)
    n = int(k[-2:])
    # omgekeerd? de voet (breedst) hoort onder bij laag 1; bij laag 2 en 3 is onder ook breder of gelijk
    zr = lambda zz: np.abs(V[np.abs(V[:,2]-zz) < 3][:, :2] - V[:, :2].mean(0)).max() if (np.abs(V[:,2]-zz) < 3).any() else 0
    flip = n <= 4 and zr(lo[2]+1) < zr(hi[2]-1)
    if flip: M = trimesh.transformations.rotation_matrix(np.pi, [1, 0, 0], point=(lo+hi)/2) @ M
    W = trimesh.transform_points(V, M); lo, hi = W.min(0), W.max(0)
    laag = 0 if n <= 4 else (150 if n == 5 else 300)
    if n <= 4:   # as = hoek met punten over de hele hoogte
        best = None
        for cx in (lo[0], hi[0]):
            for cy in (lo[1], hi[1]):
                s = (np.hypot(W[:,0]-cx, W[:,1]-cy) < 1.5).sum()
                if best is None or s > best[0]: best = (s, cx, cy)
        t = [A - best[1], A - best[2], laag - lo[2]]
    else:
        t = [A - (lo[0]+hi[0])/2, A - (lo[1]+hi[1])/2, laag - lo[2]]
    T = np.eye(4); T[:3, 3] = t; M = T @ M; uit[k] = M.round(5).tolist()
    print(k, 'omgedraaid' if flip else 'recht', np.round(t, 1))
json.dump(uit, open('rauw/plek.json', 'w'))
# controle tegen het hele model: afstand van steekproefpunten tot het oppervlak
H = trimesh.load('vuurtoren-450mm-op-150.stl'); P = trimesh.proximity.ProximityQuery(H)
for f in sorted(glob.glob('rauw/delen/piece_*.stl')):
    k = f.split('/')[-1][:-4]; m = trimesh.load(f); m.apply_transform(np.array(uit[k]))
    s = m.sample(300, seed=1) if hasattr(m, 'sample') else m.vertices[:300]
    print(k, 'punten binnen 1 mm van de buitenkant of binnenin:', int((P.signed_distance(s) > -1).sum()), '/300')
