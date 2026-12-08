# trimesh check for /tools/thread/: watertight, one body where expected, sizes, right-hand thread.
import trimesh, glob, numpy as np, re
ok = True
SIZES = {'M3':(3,.5),'M4':(4,.7),'M5':(5,.8),'M6':(6,1),'M8':(8,1.25),'M10':(10,1.5),'M12':(12,1.75),'M16':(16,2),'M20':(20,2.5),'M24':(24,3),'M30':(30,3.5),'M40x3':(40,3)}
def crest_turn(m, z, P):
    out = []
    for zz in (z, z + P / 4):
        s = m.section(plane_origin=[0, 0, zz], plane_normal=[0, 0, 1]); v = s.vertices[:, :2]; r = np.hypot(*v.T)
        a = np.arctan2(*v[r > r.max() - 0.02][:, ::-1].T); out.append(np.arctan2(np.sin(a).mean(), np.cos(a).mean()))
    return (np.degrees(out[1] - out[0]) + 540) % 360 - 180
for f in sorted(glob.glob('out/*.stl')):
    m = trimesh.load(f); e = m.extents; name = f[4:]
    key = name.split('_')[0]; d, P = SIZES[key]
    line = f"{name:26s} dicht={m.is_watertight} vol={m.volume:9.1f} delen={m.body_count} maat={'x'.join(f'{v:.2f}' for v in e)}"
    bad = not m.is_watertight or m.volume <= 0
    if name.endswith('_bolt.stl'):
        L = float(re.search(r'_x([0-9p]+)', name).group(1).replace('p', '.')); z0 = m.bounds[1][2] - L / 2
        s = m.section(plane_origin=[0, 0, z0], plane_normal=[0, 0, 1]); r = np.hypot(*s.vertices[:, :2].T)
        line += f" buiten={2*r.max():.3f} kern={2*r.min():.3f} (moet {d} en {d-1.0825*P:.3f})"
        # crest within 0.06 mm, root within 0.1 mm (the root may come out a bit deeper: harmless, the flanks carry the fit)
        if abs(2 * r.max() - d) > 0.06 or abs(2 * r.min() - (d - 1.0825 * P)) > 0.1: bad = True
        t = crest_turn(m, z0, P); line += f" draai={t:+.0f}gr"
        if abs(t - 90) > 3: bad = True; line += " LINKSDRAAIEND"
        if m.body_count != 1: bad = True
    if name.endswith('_nut.stl') and m.body_count != 1: bad = True
    if bad: ok = False; line += "  FOUT"
    print(line)
print("TRIMESH ALLES GOED" if ok else "TRIMESH FOUT")
