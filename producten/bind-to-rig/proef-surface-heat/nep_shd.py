"""Alleen voor de test: doet alsof het shd.exe is. Elk punt gaat naar het dichtstbijzijnde bot. Zegt niets over Surface Heat."""
import sys

import numpy as np

mesh, bot, uit = sys.argv[1:4]
assert sys.argv[4:] == ["128", "5", "64", "8", "0.2", "3", "n"], sys.argv
rijen = [r.rstrip("\n").split(",") for r in open(mesh, encoding="utf-8")]
P = np.array([[float(x) for x in r[1:]] for r in rijen if r[0] == "v"])
assert all(0 <= int(i) < len(P) for r in rijen if r[0] == "f" for i in r[1:])
B = [r.rstrip("\n").split(",") for r in open(bot, encoding="utf-8") if r.startswith("b,")]
k, s = (np.array([[float(x) for x in b[i:i + 3]] for b in B]) for i in (2, 5))
d = s - k
t = np.clip(((P[:, None] - k) * d).sum(2) / np.maximum((d * d).sum(1), 1e-12), 0, 1)
beste = np.linalg.norm(P[:, None] - (k + t[..., None] * d), axis=2).argmin(1)
with open(uit, "w", encoding="utf-8") as f:
    f.writelines(f"b,{b[1]}\n" for b in B)
    f.writelines(f"w,{i},{j},1.0\n" for i, j in enumerate(beste.tolist()))
