# Legt het volume en oppervlak van de pagina (volumes.json uit test-weight.mjs) naast trimesh.
# Draai: python3 trimesh-check.py /pad/naar/dortus
import json, sys, os, trimesh
d = sys.argv[1]
here = os.path.dirname(os.path.abspath(__file__))
v = json.load(open(os.path.join(here, "volumes.json")))
m = trimesh.load(os.path.join(d, "tools/split/example-sword.stl"))
print("zwaard trimesh waterdicht:", m.is_watertight, "volume", round(m.volume, 1), "oppervlak", round(m.area, 1))
print("zwaard pagina (Manifold):          volume", round(v["zwaard"][0], 1), "oppervlak", round(v["zwaard"][1], 1))
ok = abs(v["zwaard"][0] / m.volume - 1) < 0.005 and abs(v["zwaard"][1] / m.area - 1) < 0.01
c = trimesh.creation.box((20, 20, 20))
ok = ok and abs(c.volume - v["kubus"][0]) < 1e-6 and abs(c.area - v["kubus"][1]) < 1e-6
print("GOED" if ok else "FOUT")
sys.exit(0 if ok else 1)
