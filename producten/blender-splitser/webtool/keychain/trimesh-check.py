# trimesh: alle uitkomsten van test-keychain.mjs en pagina.mjs dicht? Maat en volume erbij.
import glob, trimesh
bad = 0
for f in sorted(glob.glob("uit_*.stl") + glob.glob("pagina_*.stl")):
    m = trimesh.load(f, force="mesh")
    ok = m.is_watertight and m.is_winding_consistent and m.volume > 0
    bad += not ok
    print("GOED" if ok else "FOUT", f, "dicht" if m.is_watertight else "OPEN", "maat", [round(float(x), 2) for x in m.extents], "volume", round(float(m.volume), 1))
print("ALLES DICHT" if not bad else f"{bad} FOUT")
