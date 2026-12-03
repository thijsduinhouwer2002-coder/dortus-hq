import glob, numpy as np, trimesh, manifold3d as m3
SRC="/tmp/d13dl/"; OUT="/tmp/d13out/"
def man(tm):
    return m3.Manifold(m3.Mesh(vert_properties=np.asarray(tm.vertices,np.float32), tri_verts=np.asarray(tm.faces,np.uint32)))
def check(tm, label):
    M = man(tm)
    st = M.status()
    u = M + M  # union met zichzelf lost zelfdoorsnijding op
    bodies = len(tm.split(only_watertight=False))
    dn = tm.face_normals[:,2]; zc = tm.triangles_center[:,2]
    over = (dn < -np.cos(np.radians(45)) - 1e-3) & (zc > 0.05)
    print(f"{label:48s} wt={tm.is_watertight} wind={tm.is_winding_consistent} delen={bodies} manifold={st.name} vol={M.volume():.2f} unie={u.volume():.2f} overhang<45={tm.area_faces[over].sum():.2f}mm2")
    return M

# spool (revolve) en kogel analytisch, met radiale inzet t
def spool(t, cx=0.0, zc=1.4):
    # profiel van de spoel van de ledematen: r=2.5 tot |dz|=1.0, dan V van 45 graden tot r=1.5 in het midden
    pts=[]
    for dz in np.linspace(-2.0, 2.0, 81):
        r = 2.5 if abs(dz) >= 1.0 else 1.5 + abs(dz)
        pts.append((r - t, zc + dz))
    poly = [(0.0, zc-2.0)] + pts + [(0.0, zc+2.0)]
    return m3.Manifold.revolve(m3.CrossSection([poly]), 256).translate((cx,0,0))
def ball(t, c):
    return m3.Manifold.sphere(3.0 - t, 256).translate(c)

def overlap(M, solid_fn):
    lo, hi = 0.0, 0.5
    if M.__xor__ if False else None: pass
    if (M ^ solid_fn(0.0)).volume() < 1e-6: return 0.0
    for _ in range(30):
        mid=(lo+hi)/2
        if (M ^ solid_fn(mid)).volume() > 1e-7: lo=mid
        else: hi=mid
    return hi

print("== stock")
K0 = check(trimesh.load(SRC+"frame-knee-and-elbow-4x.stl"), "stock knee and elbow")
H0 = check(trimesh.load(SRC+"frame-hip-and-shoulder-4x.stl"), "stock hip and shoulder")
A0 = check(trimesh.load(SRC+"frame-ankle-2x.stl"), "stock ankle")
print("stock overlap knee C0 %.3f C1 %.3f | hip %.3f | ankle %.3f" % (
    overlap(K0, lambda t: spool(t,0.0)), overlap(K0, lambda t: spool(t,6.0)),
    overlap(H0, lambda t: ball(t,(0,0,2.5))), overlap(A0, lambda t: ball(t,(0,0,2.5)))))
print("== ours")
for f in sorted(glob.glob(OUT+"*.stl")):
    tm = trimesh.load(f); lab = f.split("/")[-1]
    M = check(tm, lab)
    if "knee" in f:
        o = (overlap(M, lambda t: spool(t,0.0)), overlap(M, lambda t: spool(t,6.0)))
        # speling aan de punt (bodem van de V): kleinste afstand punt-rand tot spoel bij t=0 buiten de flanken
        print("   overlap C0 %.3f C1 %.3f" % o)
    else:
        print("   overlap kogel %.3f" % overlap(M, lambda t: ball(t,(0,0,2.5))))
