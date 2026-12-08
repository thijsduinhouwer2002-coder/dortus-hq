# Kijkt de uitkomsten van test-mirror.mjs na met trimesh: waterdicht, driehoeken goed om (volume positief), maten.
# Draai na test-mirror.mjs: python3 trimesh-check.py /pad/naar/dortus
import json, sys, os, trimesh
d = sys.argv[1]
here = os.path.dirname(os.path.abspath(__file__))
v = json.load(open(os.path.join(here, "volumes.json")))
half = trimesh.load(os.path.join(d, "tools/mirror/example-half-shield.stl"))
print("half schild: waterdicht", half.is_watertight, "volume", round(half.volume, 1))
ok = half.is_watertight and abs(half.volume - v["half"]) < 1
want = {"uit_spiegel_X.stl": (1, 1), "uit_spiegel_Y.stl": (1, 1), "uit_spiegel_Z.stl": (1, 1), "uit_links-rechts_X.stl": (2, 2), "uit_heel_X.stl": (2, 1)}
for f, (mul, parts) in want.items():
    m = trimesh.load(os.path.join(here, f))
    n = len(m.split(only_watertight=False))
    good = m.is_watertight and m.is_winding_consistent and m.volume > 0 and abs(m.volume - mul * half.volume) < 2 and n == parts
    ok = ok and good
    print("GOED" if good else "FOUT", f, "waterdicht", m.is_watertight, "volume", round(m.volume, 1), "delen", n, "maat", [round(x, 2) for x in m.extents])
# zelfde als trimesh zijn eigen spiegel?
ref = half.copy(); ref.apply_transform(trimesh.transformations.reflection_matrix([20, 0, 0], [1, 0, 0]))
mine = trimesh.load(os.path.join(here, "uit_spiegel_X.stl"))
same = abs(ref.volume - mine.volume) < 1 and (abs(ref.bounds - mine.bounds) < 1e-3).all()
print("GOED" if same else "FOUT", "spiegel X gelijk aan trimesh-spiegel (volume en grenzen)")
ok = ok and same
print("ALLES GOED" if ok else "FOUT")
sys.exit(0 if ok else 1)
