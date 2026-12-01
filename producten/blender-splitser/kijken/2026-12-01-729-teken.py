import re, sys, zipfile
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection
from matplotlib.patches import Rectangle
pad, bx, by, marge, stap, uit = sys.argv[1], *map(float, sys.argv[2:6]), sys.argv[6]
model = zipfile.ZipFile(pad).read("3D/3dmodel.model").decode()
fig, ax = plt.subplots(figsize=(16, 4.2), dpi=120)
xmax = 0
for k in range(20):
    pass
kleuren = plt.cm.tab20.colors
objs = re.findall(r'name="([^"]*)"><mesh>(.*?)</mesh>', model, re.S)
for i, (naam, body) in enumerate(objs):
    v = [tuple(map(float, m)) for m in re.findall(r'<vertex x="([^"]+)" y="([^"]+)" z="([^"]+)"', body)]
    t = [tuple(map(int, m)) for m in re.findall(r'v1="(\d+)" v2="(\d+)" v3="(\d+)"', body)]
    polys = [[(v[a][0], v[a][1]), (v[b][0], v[b][1]), (v[c][0], v[c][1])] for a, b, c in t]
    ax.add_collection(PolyCollection(polys, facecolor=kleuren[i % 20], edgecolor="none"))
    xs = [p[0] for p in v]; ys = [p[1] for p in v]
    ax.text((min(xs)+max(xs))/2, (min(ys)+max(ys))/2, naam.replace("piece_", ""), ha="center", va="center", fontsize=8)
    xmax = max(xmax, max(xs))
n = int((xmax - marge) // stap) + 1
for k in range(n):
    ax.add_patch(Rectangle((k*stap, 0), bx+2*marge, by+2*marge, fill=False, ec="black", lw=1.5))
    ax.add_patch(Rectangle((k*stap+marge, marge), bx, by, fill=False, ec="gray", ls="--", lw=0.8))
    ax.text(k*stap + (bx+2*marge)/2, by+2*marge+6, f"bed {k+1}", ha="center")
ax.set_xlim(-10, n*stap); ax.set_ylim(-10, by+2*marge+20); ax.set_aspect("equal"); ax.axis("off")
plt.tight_layout(); plt.savefig(uit)
