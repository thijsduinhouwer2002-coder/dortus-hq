"""Kogel- en komstraal per deel van de Fit test strip (RANSAC-bolpassing op de punten). python -I fit_meet.py STL"""
import sys
import numpy as np
import trimesh

m = trimesh.load(sys.argv[1])
rng = np.random.default_rng(1)


def bol(p):
    A = np.c_[2 * p, np.ones(len(p))]
    b = (p ** 2).sum(1)
    x, *_ = np.linalg.lstsq(A, b, rcond=None)
    c = x[:3]
    return c, float(np.sqrt(x[3] + c @ c))


def bollen(v, n=2, tol=0.005):
    """Tot n bollen met de meeste punten (straal 3 tot 12 mm), elk opnieuw gepast op de inliers."""
    uit, rest = [], v.copy()
    for _ in range(n):
        best = (0, None)
        for _ in range(4000):
            s = rest[rng.choice(len(rest), 4, replace=False)]
            try:
                c, r = bol(s)
            except np.linalg.LinAlgError:
                continue
            if not (3 < r < 12) or not np.isfinite(r):
                continue
            inl = np.abs(np.linalg.norm(rest - c, axis=1) - r) < tol
            if inl.sum() > best[0]:
                best = (inl.sum(), inl)
        if best[1] is None or best[0] < 50:
            break
        c, r = bol(rest[best[1]])
        uit.append((r, c, int(best[0])))
        rest = rest[~best[1]]
    return uit


delen = sorted(m.split(only_watertight=False), key=lambda x: (round(x.bounds[0][1]), x.bounds[0][0]))
for i, d in enumerate(delen):
    v = np.unique(np.round(d.vertices, 6), axis=0)
    bs = bollen(v)
    print(i, "rij", "y0" if d.bounds[0][1] < 10 else "y32", "x", round(float(d.bounds[0][0])),
          [(round(r, 3), int(k)) for r, c, k in bs])

print("--- mond van de kom (rij y32) tegen kogeldiameter 12 mm")
for d in delen[5:]:
    v = np.unique(np.round(d.vertices, 6), axis=0)
    r, c, _ = bollen(v, n=1)[0]
    inl = v[np.abs(np.linalg.norm(v - c, axis=1) - r) < 0.005]
    # as van de kom: de mond ligt aan de kant waar de bol ophoudt; meet loodrecht op z (B ligt plat, mond omhoog of omlaag)
    dz = inl[:, 2] - c[2]
    for kant, z in (("boven", dz.max()), ("onder", dz.min())):
        mond = 2 * np.sqrt(max(r * r - z * z, 0))
        print(f"x {round(float(d.bounds[0][0]))}: kom r {r:.3f}, bol stopt {kant} op {z:+.3f} mm van het midden, mond {mond:.2f} mm = {mond/12:.3f} x kogel")
