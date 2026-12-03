# Bouwt de grip-varianten van drie Dummy 13 v1.0 frame-delen door alleen de binnenvlakken te verschuiven.
import sys, numpy as np, trimesh
SRC = "/tmp/d13dl/"; OUT = sys.argv[1]
STOCK = 0.10   # gemeten overlap van het origineel (radiaal)
GRIPS = [0.15, 0.20, 0.25]
EPS = 2e-3

def knee(delta):
    m = trimesh.load(SRC + "frame-knee-and-elbow-4x.stl")
    V = m.vertices.copy(); moved = 0
    for cx in (0.0, 6.0):
        dx, dy = V[:, 0] - cx, V[:, 1]
        r = np.hypot(dx, dy)
        z = V[:, 2]
        entry = (np.abs(r - 2.4) < EPS) & ((z < 0.4 + EPS) | (z > 2.4 - EPS))
        s = (2.4 - delta) / 2.4
        V[entry, 0] = cx + dx[entry] * s
        V[entry, 1] = dy[entry] * s
        tipl = (np.abs(r - 1.541) < EPS) & (np.abs(z - 1.259) < EPS)
        tiph = (np.abs(r - 1.541) < EPS) & (np.abs(z - 1.541) < EPS)
        V[tipl, 2] -= delta
        V[tiph, 2] += delta
        moved += entry.sum() + tipl.sum() + tiph.sum()
    m.vertices = V
    return m, moved

def socket(fn, center, R=2.9, delta=0.0):
    m = trimesh.load(SRC + fn)
    V = m.vertices.copy(); c = np.array(center)
    d = np.linalg.norm(V - c, axis=1)
    sel = np.abs(d - R) < EPS
    V[sel] = c + (V[sel] - c) * ((R - delta) / R)
    m.vertices = V
    return m, sel.sum()

import math, manifold3d as m3
DOTS = {
    "knee and elbow": ([(3.2*math.cos(math.radians(a)), 3.2*math.sin(math.radians(a))) for a in (230, 244, 258)], 2.8),
    "hip and shoulder": ([(-0.8, -3.7), (0, -3.7), (0.8, -3.7)], 5.0),
    "ankle": ([(-0.8, -3.6), (0, -3.6), (0.8, -3.6)], 5.0),
}
def dots(tm, name, g):
    pts, ztop = DOTS[name]
    n = GRIPS.index(g) + 1
    use = {1: [pts[1]], 2: [pts[0], pts[2]], 3: pts}[n]
    M = m3.Manifold(m3.Mesh(vert_properties=np.asarray(tm.vertices, np.float32), tri_verts=np.asarray(tm.faces, np.uint32)))
    for x, y in use:
        M = M - m3.Manifold.cylinder(1.0, 0.3, 0.3, 48).translate((x, y, ztop - 0.3))
    mm = M.to_mesh()
    return trimesh.Trimesh(np.asarray(mm.vert_properties)[:, :3], np.asarray(mm.tri_verts), process=True)

parts = {
    "knee and elbow": (lambda dl: knee(dl), "4x"),
    "hip and shoulder": (lambda dl: socket("frame-hip-and-shoulder-4x.stl", (0, 0, 2.5), delta=dl), "4x"),
    "ankle": (lambda dl: socket("frame-ankle-2x.stl", (0, 0, 2.5), delta=dl), "2x"),
}
for name, (fn, qty) in parts.items():
    for g in GRIPS:
        m, n = fn(round(g - STOCK, 4))
        m = dots(m, name, g)
        f = f"{OUT}/frame, {name}, grip {g:.2f}, {qty}.stl"
        m.export(f)
        print(f, "verts moved", n, "watertight", m.is_watertight, "vol", round(m.volume, 2))
