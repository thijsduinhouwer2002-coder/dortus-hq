import sys, zipfile, struct, numpy as np, json
uit = {}
for L in "DEG":
    z = zipfile.ZipFile(f"C:/Users/thijs/dortus-lokaal/hoekmeting-2026-12-17/{L}/AvatarSample_{L}_free_poseable_figure_30cm.zip")
    for n in z.namelist():
        if not n.lower().endswith(".stl") or not any(k in n.lower() for k in ("head", "torso")): continue
        raw = z.read(n); c = struct.unpack("<I", raw[80:84])[0]
        tri = np.frombuffer(raw[84:84 + c * 50], dtype=np.dtype([("n", "<f4", 3), ("v", "<f4", (3, 3)), ("a", "<u2")]))["v"].reshape(-1, 3)
        _, inv = np.unique(tri, axis=0, return_inverse=True); f = inv.reshape(-1, 3)
        e = np.sort(np.concatenate([f[:, [0, 1]], f[:, [1, 2]], f[:, [2, 0]]]), axis=1)
        ue, k = np.unique(e, axis=0, return_counts=True)
        V = inv.max() + 1; E = len(ue); F = len(f)
        uit[f"{L} {n.split('/')[-1]}"] = {"datum_zip": "%04d-%02d-%02d" % z.getinfo(n).date_time[:3], "driehoeken": int(c), "open_randen": int((k == 1).sum()), "raakranden": int((k > 2).sum()), "euler_V-E+F": int(V - E + F)}
print(json.dumps(uit, indent=1))
