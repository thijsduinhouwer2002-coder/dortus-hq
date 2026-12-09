# trimesh-check voor de lamp-STL's uit test-lamp.mjs: dicht, winding goed, binnenmaat en vloer kloppen.
import sys, glob, trimesh, numpy as np
ok = True
want = {"lamp60": 60, "lamp40-frame0": 40, "lamp-hoog": 150, "lamp-klein": 30}
for f in sorted(glob.glob(sys.argv[1] + "/lamp*.stl")):
    name = f.split("/")[-1][:-4]
    m = trimesh.load(f)
    d = want[name]
    # binnenmaat: horizontale doorsnede halverwege; kleinste afstand tot de as = binnenstraal
    z = m.bounds[1][2] / 2
    sec = m.section(plane_origin=[0, 0, z], plane_normal=[0, 0, 1])
    r = np.linalg.norm(sec.vertices[:, :2], axis=1)
    rin, rout = r.min(), r.max()
    # vloer: een straal recht omhoog vanuit het midden raakt de bodem bij z=0 en de vloer bij z=2
    hits, _, _ = m.ray.intersects_location([[0, 0, -1]], [[0, 0, 1]])
    zs = sorted(set(np.round(hits[:, 2], 3)))
    good = m.is_watertight and m.is_winding_consistent and m.volume > 0 and abs(2 * rin - d) < 0.05 and zs == [0.0, 2.0]
    print(f"{name}: dicht {m.is_watertight}, winding {m.is_winding_consistent}, volume {m.volume/1000:.2f} cm3, binnen {2*rin:.2f} mm (verwacht {d}), buiten {2*rout:.2f} mm, vloer z={zs}, maat {np.round(m.extents,2)}", "goed" if good else "FOUT")
    ok &= bool(good)
print("ALLES GOED" if ok else "FOUT")
