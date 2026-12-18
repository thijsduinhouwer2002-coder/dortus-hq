"""Past vinnen_weg (herstel.py van de tak) toe op bestaande kit-STL's, alleen in geheugen, en meet per deel:
driehoeken, paren, raak, open voor en na; of alle driehoeken zonder paar exact blijven; bounding box voor en na.
blender -b --factory-startup -P kit_vinnen.py -- herstel.py uit.jsonl map1 [map2 ...]"""
import json, runpy, sys, time
from collections import Counter
from pathlib import Path
import bpy
import numpy as np

a = sys.argv[sys.argv.index("--") + 1:]
vinnen = runpy.run_path(a[0])["vinnen_weg"]
UIT = open(a[1], "w", encoding="utf-8")

def lees(p):
    d = p.read_bytes(); n = int.from_bytes(d[80:84], "little")
    return np.ndarray((n, 3, 3), "<f4", d, 96, (50, 12, 4)).copy()

def tel(xyz):
    P = xyz.reshape(-1, 3)
    _, inv = np.unique(P, axis=0, return_inverse=True); f = inv.reshape(-1, 3)
    s = np.sort(f, axis=1)
    _, ii, cnt = np.unique(s, axis=0, return_inverse=True, return_counts=True)
    dup = cnt[ii.reshape(-1)] > 1
    E = np.sort(np.concatenate([f[:, [0, 1]], f[:, [1, 2]], f[:, [2, 0]]]), axis=1)
    _, c = np.unique(E, axis=0, return_counts=True)
    zp = f[~dup]
    E2 = np.sort(np.concatenate([zp[:, [0, 1]], zp[:, [1, 2]], zp[:, [2, 0]]]), axis=1)
    _, c2 = np.unique(E2, axis=0, return_counts=True)
    # driehoeken zonder paar als sleutel (start bij kleinste hoek, winding behouden)
    rot = [min((tuple(t[0]), tuple(t[1]), tuple(t[2])), (tuple(t[1]), tuple(t[2]), tuple(t[0])),
               (tuple(t[2]), tuple(t[0]), tuple(t[1]))) for t in xyz[~dup]]
    return dict(tri=int(len(f)), paren=int(dup.sum() // 2), raak=int((c > 2).sum()), open=int((c == 1).sum()),
                raak_zonder_paar=int((c2 > 2).sum()), bbox=[P.min(0).tolist(), P.max(0).tolist()]), Counter(rot)

def driehoeken(me):
    me.calc_loop_triangles(); n = len(me.loop_triangles)
    co = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get("co", co); co = co.reshape(-1, 3)
    vi = np.empty(n * 3, np.int64); me.loop_triangles.foreach_get("vertices", vi)
    return co[vi.reshape(-1, 3)]

for m in a[2:]:
    for p in sorted(Path(m).glob("*.stl")):
        xyz = lees(p)
        voor, kv = tel(xyz)
        P = xyz.reshape(-1, 3)
        uniek, inv = np.unique(P, axis=0, return_inverse=True)
        me = bpy.data.meshes.new(p.stem)
        me.from_pydata(uniek.tolist(), [], inv.reshape(-1, 3).tolist())
        ob = bpy.data.objects.new(p.stem, me); bpy.context.collection.objects.link(ob)
        t0 = time.time(); r = vinnen(ob); dt = round(time.time() - t0, 2)
        na, kn = tel(driehoeken(me))
        rec = dict(kit=Path(m).parent.name, deel=p.name, weg=r, sec=dt, uit_mm=float(ob.get("cj_vinnen_uit_mm", 0.0)), voor=voor, na=na,
                   zonder_paar_gelijk=(kv == kn), zonder_paar_voor=sum(kv.values()), zonder_paar_na=sum(kn.values()),
                   bbox_gelijk=(voor["bbox"] == na["bbox"]))
        UIT.write(json.dumps(rec) + "\n"); UIT.flush()
        print(f"[kit] {rec['kit']} {p.name} weg={r} uit_mm={rec['uit_mm']:.6f} sec={dt} tri {voor['tri']}->{na['tri']} paren {voor['paren']}->{na['paren']} "
              f"raak {voor['raak']}->{na['raak']} rzp {voor['raak_zonder_paar']}->{na['raak_zonder_paar']} open {voor['open']}->{na['open']} "
              f"zonder_paar_gelijk={rec['zonder_paar_gelijk']} ({rec['zonder_paar_voor']}->{rec['zonder_paar_na']}) bbox_gelijk={rec['bbox_gelijk']}", flush=True)
        bpy.data.objects.remove(ob); bpy.data.meshes.remove(me)
print("[kit] KLAAR")
