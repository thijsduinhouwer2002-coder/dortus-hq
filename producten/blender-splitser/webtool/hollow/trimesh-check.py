# Kijkt de uitkomsten van test-hollow.mjs na met trimesh: dicht, volume, en de dunste wand (binnenschil tot buitenkant).
import sys, glob, json, trimesh, numpy as np
uit = {}
for f in sorted(glob.glob("uit_*.stl")):
    m = trimesh.load(f)
    parts = m.split(only_watertight=False)
    outer = max(parts, key=lambda p: abs(p.volume))
    info = {"waterdicht": bool(m.is_watertight), "volume_mm3": round(float(m.volume), 1), "delen": len(parts)}
    # wand: punten van de binnenkant (vlakken die naar binnen wijzen, dus niet de buitenschil) tot het dichtstbijzijnde punt van de buitenschil
    inner = [p for p in parts if p is not outer]
    if inner:
        pts = np.vstack([p.vertices for p in inner])
    else:
        # één stuk (met gat): binnenkant = punten die ver van de bounding box liggen is te grof; neem punten met normaal naar het midden
        c = m.bounds.mean(axis=0)
        n = m.vertex_normals; d = m.vertices - c
        pts = m.vertices[(np.einsum("ij,ij->i", n, d) < 0)]
    if len(pts):
        sample = pts[np.random.default_rng(1).choice(len(pts), min(3000, len(pts)), replace=False)]
        _, dist, _ = trimesh.proximity.closest_point(outer if inner else m, sample) if inner else (None, None, None)
        info["binnenpunten"] = int(len(pts))
        if inner:
            # afstand tot de buitenschil alleen (outer bevat ook binnenvlakken niet: aparte schil)
            info["dunste_wand_mm"] = round(float(dist.min()), 3)
            info["mediaan_wand_mm"] = round(float(np.median(dist)), 3)
    uit[f] = info
    print(f, info)
# wand: dichtstbijzijnde afstand van de holte tot de buitenkant van het origineel (wand 2 mm in de test)
for f in sorted(glob.glob("wand_*_holte.stl")):
    nm = f[len("wand_"):-len("_holte.stl")]
    orig = trimesh.load(f"wand_{nm}_orig.stl"); hol = trimesh.load(f)
    v = float(open(f"wand_{nm}_raster.txt").read())
    pts = hol.vertices[np.random.default_rng(1).choice(len(hol.vertices), min(4000, len(hol.vertices)), replace=False)]
    _, d, _ = trimesh.proximity.closest_point(orig, pts)
    ok = d.min() >= 2 - 0.25 * v and np.median(d) <= 2 + 1.5 * v
    uit[f] = {"raster_mm": round(v, 3), "dunste_wand_mm": round(float(d.min()), 3), "mediaan_wand_mm": round(float(np.median(d)), 3), "binnen_rastermaat": bool(ok)}
    print(f, uit[f])
json.dump(uit, open("trimesh.json", "w"), indent=1)
bad = [f for f, i in uit.items() if not i.get("waterdicht", True) or not i.get("binnen_rastermaat", True)]
print("FOUT:", bad) if bad else print("ALLES DICHT, WAND BINNEN RASTERMAAT")
sys.exit(1 if bad else 0)
