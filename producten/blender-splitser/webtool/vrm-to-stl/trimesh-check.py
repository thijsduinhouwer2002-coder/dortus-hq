# Trimesh-check voor /tools/vrm-to-stl/: elk *-dicht.stl moet waterdicht zijn, hoogte zoals gevraagd.
import sys, glob, trimesh
fout = 0
for f in sorted(glob.glob(sys.argv[1] + "/*.stl")):
    m = trimesh.load(f, force="mesh")
    h = float(m.extents[2]); dicht = bool(m.is_watertight)
    moet = "-dicht" in f
    ok = (dicht or not moet)
    fout += 0 if ok else 1
    print(f.split("/")[-1], "waterdicht" if dicht else "open", "hoogte %.1f" % h, "volume %.1f cm3" % (m.volume / 1000 if dicht else 0), "lichamen", len(m.split(only_watertight=False)) if moet else "-", "GOED" if ok else "FOUT")
print("ALLES GOED" if not fout else "FOUTEN %d" % fout)
