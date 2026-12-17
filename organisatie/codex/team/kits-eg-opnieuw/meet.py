# Open randen, raakranden en V-E+F per STL-deel, oude kit (zip) en nieuwe kit (map); methode stlmeet.py van kraag-meting.
import sys, os, glob, zipfile, struct, json, numpy as np
def m(raw):
    c = struct.unpack("<I", raw[80:84])[0]
    tri = np.frombuffer(raw[84:84 + c * 50], dtype=np.dtype([("n", "<f4", 3), ("v", "<f4", (3, 3)), ("a", "<u2")]))["v"].reshape(-1, 3)
    _, inv = np.unique(tri, axis=0, return_inverse=True); inv = inv.ravel(); f = inv.reshape(-1, 3)
    e = np.sort(np.concatenate([f[:, [0, 1]], f[:, [1, 2]], f[:, [2, 0]]]), axis=1)
    ue, k = np.unique(e, axis=0, return_counts=True)
    return {"driehoeken": int(c), "open_randen": int((k == 1).sum()), "raakranden": int((k > 2).sum()), "euler": int(inv.max() + 1 - len(ue) + len(f))}
W = "C:/Users/thijs/dortus-lokaal/kits-eg-2026-12-17"; uit = {}
for L in sys.argv[1:]:
    z = zipfile.ZipFile(f"C:/Users/thijs/dortus-lokaal/hoekmeting-2026-12-17/{L}/AvatarSample_{L}_free_poseable_figure_30cm.zip")
    uit[f"{L} oud"] = {n.split("/")[-1][:-4]: m(z.read(n)) for n in sorted(z.namelist()) if n.startswith("parts/") and n.endswith(".stl")}
    uit[f"{L} nieuw"] = {os.path.basename(p)[:-4]: m(open(p, "rb").read()) for p in sorted(glob.glob(f"{W}/w-{L}/parts/*.stl"))}
for k, v in uit.items():
    print(k, "delen", len(v), "open", sum(x["open_randen"] for x in v.values()))
    for n, x in v.items(): print("   ", n, x)
json.dump(uit, open(f"{W}/meting-{''.join(sys.argv[1:])}.json", "w"), indent=1)
