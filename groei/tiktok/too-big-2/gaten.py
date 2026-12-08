# Zoekt de pengaten in het echte deel 5 (snijvlak naar deel 7, +x) en zet pen 1 uit de zip los (pin1.stl).
# Een gat is 6,3 mm diep (README zip): de bodemrand van elk gat ligt op 6,3 mm achter het snijvlak. Uit: rauw/gaten.json, vaascoordinaten (midden 0,0).
import trimesh, numpy as np, json
M = np.array(json.load(open('rauw/plek.json'))['piece_05']); C = np.array([107.45, 107.45, 200.0])
d = trimesh.load('rauw/delen/piece_05.stl'); d.apply_transform(M); V = d.vertices - C
xm = V[:, 0].max(); W = V[np.abs(xm - V[:, 0] - 6.3) < 0.05][:, 1:]
gat = []
for p in W:
    for g in gat:
        if np.linalg.norm(g[0] / g[1] - p) < 5: g[0] += p; g[1] += 1; break
    else: gat.append([p.copy(), 1])
uit, rs = [], []
for g in gat:
    c = g[0] / g[1]; rr = np.linalg.norm(W - c, axis=1); rr = rr[rr < 5]
    if g[1] > 8: uit.append([float(xm), *c.round(2).tolist()]); rs.append(round(float(np.median(rr)), 2))
print('gaten', len(uit), uit, 'straal mm', rs); json.dump(uit, open('rauw/gaten.json', 'w'))
p = trimesh.load('rauw/delen/pins_5mm_x44.stl').split(only_watertight=False)[0]; p.apply_translation(-p.bounds.mean(0))
print('pen mm', p.extents.round(2)); p.export('rauw/delen/pin1.stl')
