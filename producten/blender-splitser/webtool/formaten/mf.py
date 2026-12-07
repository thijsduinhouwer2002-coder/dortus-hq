import sys, lib3mf, numpy as np, trimesh, itertools
w = lib3mf.get_wrapper(); m = w.CreateModel(); r = m.QueryReader("3mf"); r.ReadFromFile(sys.argv[1])
bed = 256; gap = 30
items = []
it = m.GetBuildItems()
while it.MoveNext():
    bi = it.GetCurrent(); o = bi.GetObjectResource(); mo = m.GetMeshObjectByID(o.GetResourceID())
    t = bi.GetObjectTransform(); f = t.Fields
    V = np.array([[v.Coordinates[0], v.Coordinates[1], v.Coordinates[2]] for v in mo.GetVertices()])
    F = np.array([list(x.Indices) for x in mo.GetTriangleIndices()])
    V = V + np.array([f[3][0], f[3][1], f[3][2]])
    tm = trimesh.Trimesh(V, F, process=True)
    items.append((mo.GetName(), tm))
fout = 0; slots = {}
for n, tm in items:
    lo, hi = tm.bounds; s = int(lo[0] // (bed + gap)); x0 = s * (bed + gap)
    ok = tm.is_watertight and lo[0] >= x0 - 0.01 and hi[0] <= x0 + bed + 0.01 and lo[1] >= -0.01 and hi[1] <= bed + 0.01 and abs(lo[2]) < 0.01
    fout += not ok; slots.setdefault(s, []).append((n, lo, hi))
    print(f"  {n}: plaat {s+1}, waterdicht {tm.is_watertight}, {np.round(tm.extents,1).tolist()} {'OK' if ok else 'FOUT'}")
ov = 0
for s, L in slots.items():
    for (a, la, ha), (b, lb, hb) in itertools.combinations(L, 2):
        if (la[:2] < hb[:2] - 0.01).all() and (lb[:2] < ha[:2] - 0.01).all(): ov += 1; print('  OVERLAP', a, b)
print(f"3MF: lib3mf leest {len(items)} objecten op {len(slots)} platen, fouten {fout}, overlap {ov}")
