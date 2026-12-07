import json, sys, numpy as np, trimesh
from trimesh.proximity import ProximityQuery
d = sys.argv[1] if len(sys.argv) > 1 else "."
meta = json.load(open(f"{d}/meta.json")); c = np.array(meta["centre"]); r = meta["r"]; s = meta["s"]
a = trimesh.load(f"{d}/ball.stl"); b = trimesh.load(f"{d}/socket.stl")
for n, m in (("kogeldeel", a), ("komdeel", b)):
    print(f"{n}: waterdicht={m.is_watertight} winding={m.is_winding_consistent} volume={m.volume:.1f} mm3 driehoeken={len(m.faces)} lichamen={len(m.split(only_watertight=False))}")
v = a.vertices
# centre and radius from the file itself: fit a sphere to the lowest part of the ball part (the ball)
low = v[v[:, 2] < v[:, 2].min() + 0.9 * r]
A = np.c_[2 * low, np.ones(len(low))]; f = (low ** 2).sum(1)
sol = np.linalg.lstsq(A, f, rcond=None)[0]; c = sol[:3]; r = float(np.sqrt(sol[3] + c @ c))
print(f"kogel uit het bestand: midden={np.round(c, 3).tolist()} straal={r:.4f}")
dist = np.linalg.norm(v - c, axis=1)
up = (v - c) @ (np.array(meta.get("axis", [0, 0, 1])))
pts = v[(np.abs(dist - r) < 1e-3) & (up < 0.3 * r)]  # ball surface below the neck
q = ProximityQuery(b); gap = q.signed_distance(pts)
gap = -gap  # trimesh: positive inside; points are outside B, so distance is -signed
print(f"speling ingesteld={s:.2f} gemeten: punten={len(pts)} min={gap.min():.4f} gem={gap.mean():.4f} max={gap.max():.4f} max_afwijking={np.abs(gap - s).max():.4f}")
print("UITSLAG", "GOED" if a.is_watertight and b.is_watertight and np.abs(gap - s).max() <= 0.05 else "FOUT")
