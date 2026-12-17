"""D-ARM-RUIMTE meting: voor en na per kant.
blender -b --factory-startup --python-exit-code 1 -P meet.py -- <parts voor> <parts na>
Buigproef: eigen STL-lezer, onderarm draait om dezelfde as als keuring-meet.py (D-SCHARNIER), BVH-overlap epsilon 0.
"""
import math, struct, sys
from pathlib import Path
import numpy as np
import bmesh
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree

a = sys.argv[sys.argv.index('--') + 1:]
VOOR, NA = Path(a[0]), Path(a[1])
G = [('links', 'left_upper_arm', 'left_forearm', (-61.476417541503906, -2.3288172600951977, 237.1263), -1),
     ('rechts', 'right_upper_arm', 'right_forearm', (61.57621764873301, -2.3282276723248585, 237.1269), 1)]
Z = Vector((0, 0, 1))


def lees(p):
    d = p.read_bytes(); n = struct.unpack('<I', d[80:84])[0]
    return np.frombuffer(d[84:84 + 50 * n], dtype=np.dtype([('n', '<f4', 3), ('v', '<f4', (3, 3)), ('a', '<u2')]))['v'].astype(np.float64)


def bvh(t):
    p = t.reshape(-1, 3)
    return BVHTree.FromPolygons(p.tolist(), np.arange(len(p)).reshape(-1, 3).tolist(), all_triangles=True)


def draai(t, piv, g):
    m = np.array(Matrix.Translation(piv) @ Matrix.Rotation(math.radians(g), 4, Z) @ Matrix.Translation(-Vector(piv)))
    return t @ m[:3, :3].T + m[:3, 3]


def eerste(boom, tb, piv, rich, maximum=140.0):
    g = 100.0
    while g <= maximum + 1e-9:
        if boom.overlap(bvh(draai(tb, piv, rich * g))):
            lo, hi = g - 1.0, g
            while hi - lo > 0.01:
                m = (lo + hi) / 2
                if boom.overlap(bvh(draai(tb, piv, rich * m))): hi = m
                else: lo = m
            return round(lo, 2)
        g += 1.0
    return None


def paren(boom, ta, tb, piv, rich, g):
    t = draai(tb, piv, rich * g); pr = boom.overlap(bvh(t))
    if not pr: return 0, None
    p = np.array(piv)
    r = [np.linalg.norm(((ta[i].mean(0) + t[j].mean(0)) / 2 - p)[:2]) for i, j in pr]
    return len(pr), (min(r), max(r))


def welded(tri):
    bm = bmesh.new()
    vs = [bm.verts.new(v) for v in tri.reshape(-1, 3)]
    for k in range(len(tri)):
        try: bm.faces.new(vs[3 * k:3 * k + 3])
        except ValueError: pass
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    # dubbele vlakken na lassen weghalen zoals de STL-import
    bm.faces.ensure_lookup_table(); return bm


def doorsnede(tri, punt, n):
    """Oppervlak van de doorsnede van een gesloten mesh met een vlak (georienteerde lijnstukken, Green)."""
    n = np.array(n, float); n /= np.linalg.norm(n); p0 = np.array(punt, float)
    u = np.cross(n, [1, 0, 0] if abs(n[0]) < 0.9 else [0, 1, 0]); u /= np.linalg.norm(u); v = np.cross(n, u)
    d = (tri - p0) @ n
    opp = 0.0
    for t, dd in zip(tri, d):
        if dd.max() <= 0 or dd.min() > 0: continue
        pts = []
        for i in range(3):
            j = (i + 1) % 3
            if (dd[i] > 0) != (dd[j] > 0):
                s = dd[i] / (dd[i] - dd[j]); pts.append(t[i] + s * (t[j] - t[i]))
        if len(pts) != 2: continue
        nt = np.cross(t[1] - t[0], t[2] - t[0])
        rich = np.cross(n, nt)  # richting van het lijnstuk zodat het binnengebied links ligt (of rechts: abs volgt)
        a2, b2 = pts
        if (b2 - a2) @ rich < 0: a2, b2 = b2, a2
        x1, y1 = (a2 - p0) @ u, (a2 - p0) @ v; x2, y2 = (b2 - p0) @ u, (b2 - p0) @ v
        opp += 0.5 * (x1 * y2 - x2 * y1)
    return abs(opp)


for kant, boven, onder, piv, rich in G:
    tb = lees(VOOR / f'Body_{onder}.stl')
    p = np.array(piv)
    res = {}
    for lab, map_ in (('voor', VOOR), ('na', NA)):
        ta = lees(map_ / f'Body_{boven}.stl'); boom = bvh(ta)
        e = eerste(boom, tb, piv, rich)
        n130, r130 = paren(boom, ta, tb, piv, rich, 130)
        n135, r135 = paren(boom, ta, tb, piv, rich, 135)
        bm = welded(ta)
        nm = [e for e in bm.edges if not e.is_manifold]
        nmr = sorted(round(float(np.linalg.norm(((np.array(e.verts[0].co) + np.array(e.verts[1].co)) / 2 - p)[:2])), 1) for e in nm)
        vol = bm.calc_volume(signed=True)
        bm.free()
        secs = [doorsnede(ta, piv, (0, 0, 1))] + [doorsnede(ta, p + np.array([-rich * dx, 0, 0]), (1, 0, 0)) for dx in (0, 4, 8, 12, 16, 20, 24, 28)]
        res[lab] = dict(ta=ta, eerste=e, n130=n130, r130=r130, n135=n135, r135=r135, nm=len(nm), nmr=nmr, vol=vol, secs=secs)
        print(f'[{kant} {lab}] eerste contact {e} graden; 130: {n130} paren r {r130}; 135: {n135} paren r {r135}; '
              f'niet-manifold randen {len(nm)} op r {nmr}; volume {vol:.2f} mm3', flush=True)
        print(f'[{kant} {lab}] doorsnede vlak z=as: {secs[0]:.3f} mm2; dwars op de arm op 0/4/8/12/16/20/24/28 mm naar de schouder: '
              + ' / '.join(f'{s:.3f}' for s in secs[1:]), flush=True)
    # mechanisme onaangeroerd: afstand van alle punten binnen 19 mm van de as (en <25 mm van het draaipunt) tot het andere oppervlak
    tv, tn = res['voor']['ta'], res['na']['ta']
    bv, bn = bvh(tv), bvh(tn)
    def maxafw(src, dst_bvh, rmax=18.0):
        pts = src.reshape(-1, 3); rr = np.linalg.norm((pts - p)[:, :2], axis=1); sel = pts[rr <= rmax]
        return max((dst_bvh.find_nearest(Vector(q))[3] for q in sel), default=0.0), len(sel)
    m1, k1 = maxafw(tv, bn); m2, k2 = maxafw(tn, bv)
    print(f'[{kant}] binnen 18 mm van de as: grootste afstand voor->na {m1:.6f} mm ({k1} punten), na->voor {m2:.6f} mm ({k2} punten)', flush=True)
    # nieuwe vlakken: middelpunt ligt niet op het oude oppervlak
    c = tn.mean(axis=1)
    afst = np.array([bv.find_nearest(Vector(q))[3] for q in c])
    nieuw = np.where(afst > 0.01)[0]
    nrm = np.cross(tn[:, 1] - tn[:, 0], tn[:, 2] - tn[:, 0]); ln = np.linalg.norm(nrm, axis=1); ok = ln > 1e-12
    nrm[ok] /= ln[ok, None]
    def wand(tri, idx, boom):
        uit = []
        cc = tri.mean(axis=1)
        nn = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0]); l = np.linalg.norm(nn, axis=1)
        for i in idx:
            if l[i] < 1e-12: continue
            d = Vector(-nn[i] / l[i]); s = Vector(cc[i]) + d * 1e-4
            hit = boom.ray_cast(s, d, 50.0)
            if hit[0] is not None: uit.append(hit[3] + 1e-4)
        return np.array(uit)
    if len(nieuw):
        cn = c[nieuw]; rr = np.linalg.norm((cn - p)[:, :2], axis=1)
        w = wand(tn, nieuw, bn)
        # zelfde gebied in het origineel: oude vlakken binnen de bbox van de uitsparing plus 2 mm
        lo, hi = cn.min(0) - 2, cn.max(0) + 2
        cv = tv.mean(axis=1); oud = np.where(((cv >= lo) & (cv <= hi)).all(axis=1))[0]
        wv = wand(tv, oud, bv)
        # wand rond de uitsparing in het nieuwe deel: alle vlakken in hetzelfde gebied
        cn_all = tn.mean(axis=1); rond = np.where(((cn_all >= lo) & (cn_all <= hi)).all(axis=1))[0]
        wr = wand(tn, rond, bn)
        print(f'[{kant}] uitsparing: {len(nieuw)} nieuwe vlakken, r tot as {rr.min():.2f}..{rr.max():.2f} mm, '
              f'diepte (afstand tot oud oppervlak) max {afst[nieuw].max():.3f} mm, bbox {lo.round(2).tolist()}..{hi.round(2).tolist()}', flush=True)
        dun = w < 1.2
        ww = []
        for i in nieuw:
            ww.append(i)
        print(f'[{kant}] vlakken met wand < 1,2 mm: {int(dun.sum())} van {len(w)}', flush=True)
        print(f'[{kant}] wanddikte loodrecht (straal naar binnen): uitsparing min {w.min():.3f} p1 {np.percentile(w,1):.3f} mediaan {np.median(w):.3f} mm; '
              f'gebied na min {wr.min():.3f} p1 {np.percentile(wr,1):.3f}; zelfde gebied voor min {wv.min():.3f} p1 {np.percentile(wv,1):.3f} mm', flush=True)
print('KLAAR')
