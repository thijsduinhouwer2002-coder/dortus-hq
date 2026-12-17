import os, bpy, bmesh, math
from mathutils import Vector
from mathutils.bvhtree import BVHTree
W = os.path.dirname(os.path.abspath(__file__))
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
objs = {}
for n in ('head', 'torso'):
    bpy.ops.wm.stl_import(filepath=os.path.join(W, 'newd', 'Body_' + n + '.stl'))
    objs[n] = bpy.context.object
head = objs['head']
# zelfde orthocamera als controle15.py
cam_data = bpy.data.cameras.new('c'); cam = bpy.data.objects.new('c', cam_data); sc.collection.objects.link(cam)
cam.data.type = 'ORTHO'; cam.data.ortho_scale = 114; cam.location = (480, 2400, 380)
cam.rotation_euler = (Vector((0, 0, 259)) - cam.location).to_track_quat('-Z', 'Y').to_euler()
bpy.context.view_layer.update()
M = cam.matrix_world
dg = bpy.context.evaluated_depsgraph_get()
th = BVHTree.FromObject(head, dg)
v = (M.to_3x3() @ Vector((0, 0, -1))).normalized()
def ray(x, y):
    p = M @ Vector(((x + .5 - 420) * 114 / 840, (320 - y - .5) * 114 / 840, 0))
    hit, n, i, d = th.ray_cast(p, v)
    return hit, n, i, d
out = []
P = lambda *a: out.append(' '.join(str(x) for x in a))
# 1. mesh-gezondheid hoofd
bm = bmesh.new(); bm.from_mesh(head.data)
nm = [e for e in bm.edges if not e.is_manifold]
bnd = [e for e in bm.edges if e.is_boundary]
bm.verts.ensure_lookup_table()
# eilanden
seen = set(); islands = []
for f0 in bm.faces:
    if f0.index in seen: continue
    st = [f0]; seen.add(f0.index); cnt = 0; vs = set()
    while st:
        f = st.pop(); cnt += 1
        for e in f.edges:
            for g in e.link_faces:
                if g.index not in seen: seen.add(g.index); st.append(g)
        for vv in f.verts: vs.add(vv.index)
    islands.append(cnt)
P('HOOFD vlakken', len(bm.faces), 'niet-manifold randen', len(nm), 'open randen', len(bnd), 'eilanden', len(islands), sorted(islands, reverse=True)[:6])
# 2. dieptelijn rijen 412..424, kolommen 400..470
P('DIEPTE (mm, langs kijkrichting) per pixel x op rijen 414,418,422')
for y in (414, 418, 422):
    row = []
    for x in range(400, 471, 2):
        h, n, i, d = ray(x, y); row.append('%d:%s' % (x, '-' if d is None else '%.1f' % d))
    P('rij', y, ' '.join(row))
# 3. per punt: snijpunt, normaal, buren, diepte van de put en of hij doorloopt
for x in (417, 452):
    h, n, i, d = ray(x, 418)
    hf, nf, _, df = ray(x - 7, 418); hr, nr, _, dr = ray(x + 6, 418)
    P('PUNT x', x, 'hit', tuple(round(a, 2) for a in h), 'normaal', tuple(round(a, 2) for a in n), 'diepte', round(d - (df + dr) / 2, 2))
    # doorschieten door de put: alle snijpunten langs de straal
    p = M @ Vector(((x + .5 - 420) * 114 / 840, (320 - 418.5) * 114 / 840, 0)); hits = []
    q = p
    for k in range(12):
        hh, nn, ii, dd = th.ray_cast(q, v)
        if hh is None: break
        hits.append(round((hh - p).length, 2)); q = hh + v * 0.01
    P('  alle snijpunten hoofd langs straal (mm):', hits)
    # afstand tot de kom van de nekkogel: dichtstbijzijnde torso-punt en hoogte
    tt = BVHTree.FromObject(objs['torso'], dg)
    loc, nn, ii, dist = tt.find_nearest(h)
    P('  afstand tot torso', round(dist, 2), 'mm; hoofd z-bereik', round(min((head.matrix_world @ vv.co).z for vv in head.data.vertices), 1), round(max((head.matrix_world @ vv.co).z for vv in head.data.vertices), 1))
    # put-maat: straal over een ring rond het punt, oppervlak-normaal-diepte
    nrm = (Vector(n) if n else v).normalized()
    t1 = nrm.orthogonal().normalized(); t2 = nrm.cross(t1)
    for r in (0.5, 1.0, 1.5, 2.0, 3.0):
        ds = []
        for a in range(12):
            ang = a * math.pi / 6
            o = h + (t1 * math.cos(ang) + t2 * math.sin(ang)) * r + nrm * 8
            hh, _, _, _ = th.ray_cast(o, -nrm)
            if hh is not None: ds.append((hh - h).dot(nrm))
        P('  ring r=%.1f mm: hoogte t.o.v. puntbodem min %.2f gem %.2f max %.2f (n=%d)' % (r, min(ds), sum(ds) / len(ds), max(ds), len(ds)) if ds else '  ring r=%.1f geen' % r)
    # vlakken binnen 1.5 mm: grootte
    fs = [f for f in bm.faces if (head.matrix_world @ f.calc_center_median() - h).length < 1.5]
    P('  vlakken binnen 1.5 mm:', len(fs), 'gem oppervlak mm2', round(sum(f.calc_area() for f in fs) / max(1, len(fs)), 4))
    # doorsnede: vlak door het punt, loodrecht op t2, punten binnen 4 mm opslaan
    sec = []
    for f in bm.faces:
        vs = [head.matrix_world @ vv.co for vv in f.verts]
        s = [(w - h).dot(t2) for w in vs]
        for j in range(len(vs)):
            a, b = vs[j], vs[(j + 1) % len(vs)]; sa, sb = s[j], s[(j + 1) % len(vs)]
            if sa * sb < 0:
                c = a + (b - a) * (sa / (sa - sb))
                if (c - h).length < 4: sec.append(((c - h).dot(t1), (c - h).dot(nrm)))
    with open(os.path.join(W, 'doorsnede_%d.csv' % x), 'w') as fh:
        fh.write('u_mm,hoogte_mm\n'); [fh.write('%.3f,%.3f\n' % c) for c in sec]
    P('  doorsnede punten', len(sec), 'diepste', round(min(c[1] for c in sec), 2) if sec else '-')
with open(os.path.join(W, 'meting.txt'), 'w') as fh: fh.write('\n'.join(out) + '\n')
print('\n'.join(out))
