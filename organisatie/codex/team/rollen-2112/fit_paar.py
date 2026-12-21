"""Kogel, kom, speling en mond per paar losse STL's (A kogel, B kom). python -I fit_paar.py MAP"""
import glob, os, sys
import numpy as np
import trimesh
rng = np.random.default_rng(1)

def bol(p):
    A = np.c_[2 * p, np.ones(len(p))]; b = (p ** 2).sum(1)
    x, *_ = np.linalg.lstsq(A, b, rcond=None); c = x[:3]
    return c, float(np.sqrt(x[3] + c @ c))

def beste_bol(v, tol=0.005):
    best = (0, None)
    for _ in range(4000):
        s = v[rng.choice(len(v), 4, replace=False)]
        c, r = bol(s)
        if not (2 < r < 12) or not np.isfinite(r):
            continue
        inl = np.abs(np.linalg.norm(v - c, axis=1) - r) < tol
        if inl.sum() > best[0]:
            best = (inl.sum(), inl)
    c, r = bol(v[best[1]])
    return c, r, v[best[1]]

for a in sorted(glob.glob(os.path.join(sys.argv[1], "fit_ball*_A.stl"))):
    b = a[:-5] + "B.stl"
    ma, mb = trimesh.load(a), trimesh.load(b)
    ca, ra, _ = beste_bol(np.unique(np.round(ma.vertices, 6), axis=0))
    cb, rb, ib = beste_bol(np.unique(np.round(mb.vertices, 6), axis=0))
    u = (ib - cb) / rb
    asr = -u.mean(0); asr /= np.linalg.norm(asr)  # richting van de mond
    h = float(((ib - cb) @ asr).max())
    mond = 2 * np.sqrt(max(rb * rb - h * h, 0))
    print(f"{os.path.basename(a)[:-6]}: delen waterdicht {ma.is_watertight and mb.is_watertight}, maat A {np.round(ma.extents,1)} B {np.round(mb.extents,1)},"
          f" kogel r {ra:.3f}, kom r {rb:.3f}, speling {rb-ra:.3f} mm, mond {mond:.2f} mm = {mond/(2*ra):.3f} x kogel")
