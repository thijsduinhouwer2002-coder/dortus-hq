# Alle uitkomsten van test.mjs (en paginadownloads in ../thread-in-stl-uit/pagina) dicht en één deel?  python3 trimesh-check.py <map>...
import sys, glob, trimesh
bad = 0
for d in sys.argv[1:]:
    for f in sorted(glob.glob(f"{d}/*.stl")):
        m = trimesh.load(f)
        ok = m.is_watertight and m.is_winding_consistent and m.volume > 0 and len(m.split(only_watertight=False)) == 1
        bad += not ok
        print(("GOED" if ok else "FOUT"), f.split("/")[-1], f"dicht={m.is_watertight} delen={len(m.split(only_watertight=False))} vol={m.volume:.1f} maat={[round(x,2) for x in m.extents]}")
print("ALLES GOED" if not bad else f"{bad} FOUT")
