"""Controle van de webtool-uitvoer: elke STL waterdicht, elk deel binnen het bed, pengaten op de snijvlakken.
Gebruik: python3 controle.py <map of zip> [bed_mm=256] [marge=2]. Pengaten telt hij onafhankelijk van de webtool:
binnenranden (gaten) in de platte snijvlakken van elk deel. De teller kan een gat missen als trimesh een vlak
anders samenvoegt; gatproef.py controleert elk gat precies."""
import sys, io, zipfile, pathlib, json
import numpy as np, trimesh, networkx as nx

def gaten(m):
    """Per plat vlak de binnenranden die op een pengat lijken: rond of D-vormig, 20+ punten, straal 1,5 tot 3,5 mm."""
    uit = []
    for i, a in enumerate(m.facets_area):
        if a < 20: continue
        g = nx.Graph(); g.add_edges_from([tuple(x) for x in m.facets_boundary[i]])
        lus = []
        for c in nx.connected_components(g):
            p = m.vertices[list(c)]
            lus.append((np.ptp(p, axis=0).max(), len(c), np.linalg.norm(p - p.mean(0), axis=1).max()))
        lus.sort(reverse=True)  # de grootste rand is de buitenrand van het vlak, geen gat
        n = sum(1 for _, k, r in lus[1:] if k >= 20 and 1.5 <= r <= 3.5)
        if n: uit.append(n)
    return uit

def bestanden(pad):
    p = pathlib.Path(pad)
    if p.suffix == ".zip":
        z = zipfile.ZipFile(p)
        return [(n, z.read(n)) for n in sorted(z.namelist()) if n.endswith(".stl")]
    return [(f.name, f.read_bytes()) for f in sorted(p.glob("*.stl"))]

bed = float(sys.argv[2]) if len(sys.argv) > 2 else 256.0
marge = float(sys.argv[3]) if len(sys.argv) > 3 else 2.0
uitslag, totaal_gaten, pennen, fout = [], 0, 0, 0
for naam, data in bestanden(sys.argv[1]):
    m = trimesh.load(io.BytesIO(data), file_type="stl")
    b = m.bounds
    binnen = bool(b[0][0] >= marge - 0.01 and b[0][1] >= marge - 0.01 and b[0][2] >= -0.01
                  and b[1][0] <= bed - marge + 0.01 and b[1][1] <= bed - marge + 0.01 and b[1][2] <= bed - marge + 0.01)
    rij = {"bestand": naam, "waterdicht": bool(m.is_watertight), "volume_ok": bool(m.is_volume),
           "maat_mm": [round(float(x), 1) for x in m.extents], "binnen_bed": binnen}
    if naam.startswith("piece"):
        g = gaten(m); rij["pengaten"] = sum(g); totaal_gaten += sum(g)
        ok = rij["waterdicht"] and binnen and sum(g) > 0
    else:
        pennen += int(naam.split("_x")[1].split(".")[0]); ok = rij["waterdicht"] and binnen
    fout += 0 if ok else 1
    uitslag.append(rij)
for r in uitslag: print(json.dumps(r))
print(f"SAMEN: {len([r for r in uitslag if r['bestand'].startswith('piece')])} delen, {pennen} pennen, "
      f"{totaal_gaten} pengaten (verwacht {2 * pennen}), fouten: {fout}")
sys.exit(1 if fout else 0)
