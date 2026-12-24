# SPDX-License-Identifier: GPL-3.0-or-later
"""The poses, and the search that moves two characters until they touch.

A pose is a function with a handful of free numbers (distance, height, elbow angles,
...). The search looks for the numbers where the wanted contacts are made and the
bodies do not go through each other. Everything slow is a generator, so that Blender
can keep drawing and the user can stop it.
"""
import math

import numpy as np
from mathutils import Vector

from .figure import Dist, RigError, SIZE, bvh, cross, depth, turn, unit
# direct-only >
from .figure import outer
# < direct-only

Z = np.array([0, 0, 1.])


class Pair:
    def __init__(s, a, b):
        ratio = max(a.H, b.H) / min(a.H, b.H)
        if ratio > 2:
            raise RigError('One character is %.1f times as tall as the other. '
                           'Make them roughly the same size first' % ratio)
        s.first, s.second, s.A, s.B = a, b, a, b
        k = SIZE / min(a.H, b.H)
        a.normalise(k)
        b.normalise(k)
        s.hp, s.fist, s.flat = 0., False, False
        # direct-only >
        s.variant = 0
        # < direct-only
        s.short = min(f.arml / f.H for f in (a, b)) < .226     # short arms and a big head
        s.h = min(a.H, b.H)

    def level(s, k):
        s.A.level(k)
        s.B.level(k)

    # -- placing and standing

    def place(s, f, xy, face):
        d = unit(np.array([face[0], face[1], 0.]))
        f.begin((0, 0, 0), math.atan2(d[1], d[0]) - math.atan2(f.fwd[1], f.fwd[0]))
        c = f.P[f.i('hips')]
        f.pos = np.array([xy[0] - c[0], xy[1] - c[1], 0])
        f.fk()
        f.face, f.left, f.want = d, np.cross(Z, d), []
        for sd, sg in (('L', 1), ('R', -1)):    # feet under the hips when the rest pose stands wide
            v = f.P[f.i(sd + 'fo')] - f.P[f.i(sd + 'th')]
            a = math.atan2(sg * (v @ f.left), -v[2]) - .045
            if a > 0:
                f.rotw(sd + 'th', turn(d, -sg * a))
                f.rotw(sd + 'fo', turn(d, sg * a))
        s.ground(f)

    def ground(s, f):
        f.pos[2] -= min(f.P[f.i(sd + 'fo')][2] - f.H0[f.i(sd + 'fo')][2] for sd in 'LR')
        f.fk()

    # direct-only >
    def hair(s, f):
        """How far the hair hangs below the shoulders."""
        m = np.isin(f.top, f.kids(f.i('head')))
        return max(0, (f.shz - np.percentile(f.V[m][:, 2], 2)) / f.H) if m.any() else 0

    # < direct-only
    def face_off(s, dist, lat, yaw, other=1):
        """Opposite each other, each with the busy arm turned forward, so big heads stay apart."""
        A, B = s.A, s.B
        dist = dist + math.sin(abs(yaw)) * (A.shw + B.shw) / 2
        c, q = math.cos(yaw), math.sin(yaw)
        s.place(A, (-dist / 2, 0), (c, q))
        s.place(B, (dist / 2, lat * s.h), (-c, -q * other))

    def relax(s, f, d, out=.17):
        l = f.left * (1 if d == 'L' else -1)
        T = f.P[f.i(d + 'up')] + unit(-Z + out * l + .1 * f.face) * f.arml * .93
        f.armik(d, T, 0, -f.face + .2 * l)
        f.orient(d, unit(f.P[f.i(d + 'ha')] - f.P[f.i(d + 'lo')]), -l + .2 * f.face)
        f.curl(d, 26, .45)

    def stance(s, f, deg, lead='L', knee=14):
        l = f.left
        for sd in 'LR':
            q = 1 if sd == lead else -1
            bend = knee if q > 0 else knee * .6
            f.rotw(sd + 'th', turn(l, math.radians(-deg * q - (knee * .5 if q > 0 else 0))))
            f.rotw(sd + 'kn', turn(l, math.radians(bend)))
            f.rotw(sd + 'fo', turn(l, math.radians(deg * q - (knee * .5 if q > 0 else knee * .6))))
        s.ground(f)

    def look(s, f, g, k=.6):
        t = g.P[g.i('head')] - f.P[f.i('head')]
        flat = unit(t * [1, 1, 0])
        yaw = np.clip(math.atan2(np.cross(f.face, flat)[2], f.face @ flat) * k, -.7, .7)
        pitch = np.clip(math.atan2(-t[2], np.linalg.norm(t[:2])) * k, -.3, .3)
        f.rotw('head', turn((0, 0, 1), yaw) @ turn(f.left, pitch))
    # direct-only >

    def torso(s, f):
        f.TT = f.tree(f.verts() if f.mode == 'mesh' else None, 'torF')

    def surface(s, f, direction, up, start):
        """Point on the body of f, seen from start in this direction."""
        o = start + Z * up
        r = outer(f.TT, o, direction, f.H * .45)
        return r if r else (o + unit(direction) * .08 * f.H, unit(direction))
    # < direct-only


# ------------------------------------------------------------------ the poses
# Each one sets both characters and returns the wanted contacts: (character + hand, target).
# Target 'BRh' is the right hand of B.
# direct-only >
# Target 'Bt' is the trunk, 'B' the whole body.
# < direct-only

def handshake(D, x):
    A, B = D.A, D.B
    d, lat, hz, sa, sb, pa, pb, pu, yo = x
    pu = pu * D.h
    D.face_off(d * (A.arml + B.arml), lat, yo)
    A.lean(pa)
    B.lean(pb)
    D.relax(A, 'L')
    D.relax(B, 'L')
    D.look(A, B)
    D.look(B, A)
    z = (A.shz - .62 * A.arml + B.shz - .62 * B.arml) * .5 + hz * D.h
    a, b = A.P[A.i('Rup')], B.P[B.i('Rup')]
    ta = A.arml / (A.arml + B.arml)
    m = a * (1 - ta) + b * ta
    m[2] = z
    fw = unit((b - a) * [1, 1, 0])
    n = unit(A.left - fw * (A.left @ fw))
    # the hands cross a little, so that the fingers can close around the other hand
    A.reach('R', m + n * pu, fw - .38 * Z, n, sa, curl=30)
    B.reach('R', m - n * pu, -fw - .38 * Z, -n, sb, curl=30)
    return [('AR', 'BRh'), ('BR', 'ARh')]


def highfive(D, x):
    A, B = D.A, D.B
    d, lat, hz, sa, sb, pa, pb, pu, kn, yo = x
    pu = pu * D.h
    D.face_off(d * (A.arml + B.arml), lat, yo)
    A.lean(pa)
    B.lean(pb)
    D.relax(A, 'L')
    D.relax(B, 'L')
    D.look(A, B)
    D.look(B, A)
    a, b = A.P[A.i('Rup')], B.P[B.i('Rup')]
    ta = A.arml / (A.arml + B.arml)
    m = a * (1 - ta) + b * ta
    m[2] = (a[2] + .55 * A.arml + b[2] + .55 * B.arml) * .5 + hz * D.h
    fw = unit((b - a) * [1, 1, 0])

    def pole(f):
        return -.8 * Z - .5 * f.left - .2 * f.face
    A.reach('R', m + fw * pu, Z + kn * fw, fw, sa, pole(A), curl=3)
    B.reach('R', m - fw * pu, Z - kn * fw, -fw, sb, pole(B), curl=3)
    return [('AR', 'BRh'), ('BR', 'ARh')]


def handhold(D, x):
    A, B = D.A, D.B
    d, lat, hz, sa, sb, pa, pb, pu = x
    w = (A.shw + B.shw) / 2 + d * (A.arml + B.arml) * .5
    pu = pu * D.h
    D.place(A, (lat * D.h, -w / 2), (1, 0))
    D.place(B, (0, w / 2), (1, 0))
    D.stance(A, 13)
    D.stance(B, 13)
    A.lean(.03, pa)
    B.lean(.03, pb)
    D.relax(A, 'R')
    D.relax(B, 'L')
    a, b = A.P[A.i('Lup')], B.P[B.i('Rup')]
    m = (a + b) / 2
    za = a[2] - .93 * A.arml
    zb = b[2] - .93 * B.arml
    m[2] = (max(za - A.hand['L']['L'] * .3, zb - B.hand['R']['L'] * .3) * .75 + .25 * min(za, zb) + hz * D.h)
    A.reach('L', m + A.left * pu, -Z + .35 * A.face + .15 * A.left, A.left - .3 * A.face, sa, -A.face, curl=30)
    B.reach('R', m - A.left * pu, -Z + .35 * A.face - .15 * A.left, -A.left + .3 * A.face, sb, -B.face, curl=30)
    return [('AL', 'BRh'), ('BR', 'ALh')]


# direct-only >
def hug(D, x):
    A, B = D.A, D.B
    d, lat, la, lb, sla, slb = x[:6]
    ha, hb, ya, yb = x[22:26]
    D.place(A, (-d * D.h / 2, 0), (1, 0))
    D.place(B, (d * D.h / 2, lat * D.h), (-1, 0))
    A.lean(la, sla)
    B.lean(lb, slb)
    A.rotw('head', turn(A.face, ha) @ turn(Z, ya))      # heads past each other
    B.rotw('head', turn(B.face, hb) @ turn(Z, yb))
    D.torso(A)
    D.torso(B)
    k = 6
    for f, g in ((A, B), (B, A)):
        taller = f.shz >= g.shz if A.shz != B.shz else f is A
        for sd in 'LR':
            up = (sd == 'R') if D.variant else taller
            az, z, sw, roll = x[k:k + 4]
            k += 4
            sg = 1 if sd == 'L' else -1
            chest, hips = g.P[g.i('spine_top')], g.P[g.i('hips')]
            l = f.left * sg
            base = chest * (.95 if up else .45) + hips * (.05 if up else .55)
            p, n = D.surface(g, -g.face * math.cos(az) + l * math.sin(az), z * D.h, base)
            fo = -l + (-.35 if up else 0) * Z + roll * Z
            f.reach(sd, p + n * .002 * D.h, fo, -n, sw * sg, l - (.35 if up else .6) * Z, curl=14)
    return [('AL', 'Bt'), ('AR', 'Bt'), ('BL', 'At'), ('BR', 'At')]


def shoulder(D, x):
    A, B = D.A, D.B
    d, lat, la, lb = x[:4]
    w = (A.shw + B.shw) / 2 * (1 + d)
    D.place(A, (lat * D.h, -w / 2), (1, 0))
    D.place(B, (0, w / 2), (1, 0))
    A.lean(.02, la)
    B.lean(.02, lb)
    D.relax(A, 'R')
    D.relax(B, 'L')
    B.TT = B.tree(B.verts() if B.mode == 'mesh' else None, 'Fs')
    D.torso(A)
    az, z, sw, roll = x[4:8]
    far = B.P[B.i('Rup' if D.short else 'Lup')]
    p, n = D.surface(B, B.left * math.cos(az) - B.face * math.sin(az) + .45 * Z, z * D.h, far)
    A.reach('L', p + n * .002 * D.h, B.left * .6 - Z * .75 + B.face * (.35 + roll), -n, sw, -A.face + .3 * Z, curl=16)
    az, z, sw, roll = x[8:12]
    mid = A.P[A.i('hips')] * .55 + A.P[A.i('spine_top')] * .45
    p, n = D.surface(A, -A.left * math.cos(az) - A.face * math.sin(az), z * D.h, mid)
    B.reach('R', p + n * .002 * D.h, -A.left * .7 + A.face * .6 + roll * Z, -n, sw, -B.face - .5 * Z, curl=16)
    return [('AL', 'B'), ('BR', 'At')]


# < direct-only
def punch(D, x):
    A, B = D.A, D.B
    d, lat, la, ta, lb, tb, f1, z, y, sw, sw2, roll, pu, yo = x
    D.face_off(d * (A.arml + B.arml), lat, yo, -1)
    D.stance(A, 20, 'L', 24)
    D.stance(B, 16, 'L', 20)
    A.lean(la, 0, ta)
    B.lean(lb, 0, tb)
    D.look(A, B)
    D.look(B, A)
    a, b = A.P[A.i('Rup')], B.P[B.i('Lup')]
    ri = unit((a - b) * [1, 1, 0])
    m = b + ri * f1 * B.arml - B.left * (.25 + y) * B.arml * (0 if D.short else 1)
    m[2] = .5 * (a[2] + b[2]) + z * D.h
    fo = unit(m - a)
    A.reach('R', m, fo, -Z + .3 * A.left, sw, -Z - .4 * A.left, kind='tip', curl=0)
    A.fist('R', m + fo * pu * D.h, fo)
    B.reach('L', m, Z + .25 * B.left * roll * 4, -fo, sw2, -Z * .8 + .5 * B.left, curl=22)
    g = A.P[A.i('Lup')] + (.45 * A.face - .12 * A.left + .05 * Z) * A.arml
    A.reach('L', g, Z + .3 * A.face, -A.left, 0, -Z + .4 * A.left, curl=2)
    A.curl('L', 80, 1.)
    g = B.P[B.i('Rup')] + (.45 * B.face + .1 * B.left) * B.arml
    B.reach('R', g, Z + .3 * B.face, B.left, 0, -Z - .4 * B.left, curl=2)
    B.curl('R', 80, 1.)
    return [('AR', 'BLh'), ('BL', 'ARh')]


# pose: function, bounds of the free numbers
POSES = dict(
    handshake=(handshake, [(.55, .85), (-.15, .15), (-.08, .12), (-.7, .7), (-.7, .7), (-.02, .25), (-.02, .25),
                           (-.025, .025), (0, .15)]),
    highfive=(highfive, [(.45, .85), (-.15, .15), (-.1, .12), (-.8, .8), (-.8, .8), (-.05, .2), (-.05, .2),
                         (-.03, .03), (-.1, .35), (0, .15)]),
    handhold=(handhold, [(.3, .8), (-.05, .05), (-.05, .1), (-.6, .6), (-.6, .6), (-.08, .08), (-.08, .08),
                         (-.025, .025)]),
    # direct-only >
    hug=(hug, [(.12, .45), (-.01, .11), (-.02, .25), (-.02, .25), (-.12, .12), (-.12, .12)]
         + [(.0, 1.0), (-.12, .12), (-.9, .9), (-.35, .35)] * 4 + [(0, .5), (0, .5), (-.5, .5), (-.5, .5)]),
    shoulder=(shoulder, [(-.1, .9), (-.08, .08), (-.12, .12), (-.12, .12), (-.6, 1.2), (-.08, .05), (-.9, .9),
                         (-.5, .5), (-.3, 1.3), (-.1, .1), (-.9, .9), (-.5, .5)]),
    # < direct-only
    punch=(punch, [(.5, .95), (-.12, .12), (-.02, .3), (-.1, .7), (-.1, .2), (-.4, .4), (.4, .85), (-.08, .12),
                   (-.3, .3), (-.6, .6), (-.7, .7), (-.5, .5), (-.03, .03), (0, .1)]))


# ------------------------------------------------------------------ how good is it

def _hand_points(D, con, kind, k):
    q = []
    for c in con:
        f, d = (D.A if c[0][0] == 'A' else D.B), c[0][1]
        fist = D.fist and c[0][0] == 'A'
        h = f.i(d + 'ha')
        v = f.hand[d]['tip'] * .6 if fist and kind == 'palm' else f.hand[d][kind] * k
        q.append(f.P[h] + f.Q[h] @ v)
    return float(np.linalg.norm(q[0] - q[1]))


# direct-only >
def _gap_body(g, v, target):
    """The same for a hand on the trunk or on the whole body."""
    if g.mode == 'sdf':
        return max(0., float(Dist(g, 'tor' if target.endswith('t') else 'full').dist(v).min()))
    if len(v) > 300:
        v = v[np.linspace(0, len(v) - 1, 300).astype(int)]
    T = g.TT if target.endswith('t') else g.T
    return min((T.find_nearest(Vector(p))[3] or 9) for p in v.tolist())


# < direct-only
def _gap(D, c):
    """Distance between a hand and its target. Also notes how deep the hands go into each other."""
    f, g = (D.A, D.B) if c[0][0] == 'A' else (D.B, D.A)
    v = f.V_[f.hand[c[0][1]]['vi']]
    # direct-only >
    if len(c[1]) != 3:
        return _gap_body(g, v, c[1])
    # < direct-only
    if g.mode == 'sdf':
        m = float(Dist(g, c[1][1]).dist(v).min())
        D.hp = max(D.hp, -m / D.h)
        return max(0., m)
    faces = g.hand_faces(c[1][1])
    T = bvh(g.V_, faces if len(faces) else g.Fs)
    D.hp = max(D.hp, depth(v, T, .1 * D.h).max() / D.h)
    return min((T.find_nearest(Vector(p))[3] or 9) for p in v.tolist())


def cost(D, fn, x):
    A, B, h = D.A, D.B, D.h
    A.miss = B.miss = 0
    con = fn(D, x)
    for f in (A, B):
        f.V_ = f.verts()
        f.T, f.TT = f.tree(f.V_, 'Fs'), f.tree(f.V_, 'torF')
    D.hp = 0.
    gaps = [_gap(D, c) / h for c in con]
    lo = np.maximum(A.V_.min(0), B.V_.min(0))
    hi = np.minimum(A.V_.max(0), B.V_.max(0))
    total, worst = 0, 0
    for f, g in ((A, B), (B, A)):
        P = f.V_[np.unique(np.r_[f.samp, f.lowsamp, f.hot])]
        P = P[((P >= lo) & (P <= hi)).all(1)]
        if len(P):
            de = depth(P, g.T, .35 * h, mind=.004 * h) / h
            worst = max(worst, de.max())
            ex = np.sort(np.maximum(0, de + (.003 if g.mode == 'sdf' else 0) * (de > 0) - .007))[-16:]
            total += ex.sum() / 16 + 1.5 * (ex.max() + math.sqrt((ex ** 2).sum() / 16)) / 2
    own = 0
    for f in (A, B):
        P = f.V_[f.lowsamp]
        if len(P):
            r = depth(P, f.TT, .2 * h, mind=.01 * h) / h
            own += np.maximum(0, r - .012).mean() + .3 * max(0, r.max() - .02)
    bend = max(max(f.bend.values()) for f in (A, B))
    twist = sum(max(0, w - 70) / 100 for f in (A, B) for w in f.wt.values())
    c = sum(min(g, .3) * 8 + (g > .012) * .15 for g in gaps) + 3 * max(0, worst - .007) + 11 * total + 3 * own
    c += .15 * twist + .02 * max(0, bend - 135) + 4 * (A.miss + B.miss) / h
    info = dict(gap=float(max(gaps)), pen=float(worst))
    # direct-only >
    if len(con[0][1]) != 3:
        return float(c), info
    # < direct-only
    c += 12 * max(0, D.hp - .0025)
    c += 4 * max(0, _hand_points(D, con, 'palm', 1) / h - (.008 if D.flat else .016))
    if D.flat:
        c += 5 * max(0, _hand_points(D, con, 'tip', .85) / h - .012)
    return float(c), info


def find_overlap(D, fn, x):
    """Look on the full meshes where it goes wrong now, and watch those points from here on."""
    D.level(None)
    fn(D, x)
    A, B, h = D.A, D.B, D.h
    A.V_, B.V_ = A.verts(), B.verts()
    lo = np.maximum(A.V_.min(0), B.V_.min(0))
    hi = np.minimum(A.V_.max(0), B.V_.max(0))
    worst = 0
    for f, g in ((A, B), (B, A)):
        k = np.where(((f.V_ >= lo) & (f.V_ <= hi)).all(1))[0]
        if len(k) > 25000:
            k = k[np.argsort(Dist(g, 'full').dist(f.V_[k]))[:25000]]
        if len(k):
            d = depth(f.V_[k], bvh(g.V_, g.F), .35 * h, mind=.004 * h)
            worst = max(worst, d.max() / h)
            f.hotg = np.unique(np.r_[f.hotg, k[np.argsort(-d)[:70]]])
    return float(worst)


def fit_fingers(D, fn, x, kind):
    """Lay every finger as far around the other as it goes without cutting into it."""
    D.level('sdf')
    fn(D, x)
    for f, g in ((D.A, D.B), (D.B, D.A)):
        if D.fist and f is D.A:
            continue
        for d in f.want:
            part = 'L' if kind == 'handhold' and f is D.B else 'R'
            # direct-only >
            if kind in ('hug', 'shoulder'):
                part = 'full'
            # < direct-only
            T = Dist(g, part)
            h, H = f.i(d + 'ha'), f.hand[d]
            roots = [j for j in H['fingers'] if f.par[j] == h]
            if len(roots) < 2:
                roots = [c for j in f.sub[h] if f.par[j] == h for c in f.sub[h] if f.par[c] == j]
            base = {j: f.loc.get(j) for j in H['fingers']}
            ax = cross(H['f'], H['n'])
            f.fx = dict(f.fx)
            for r in roots:
                ch = [j for j in f.sub[r] if j in base]
                vi = np.where(np.isin(f.top, ch))[0]
                if len(ch) == 0 or len(vi) == 0:
                    continue
                if len(vi) > 90:
                    vi = vi[np.linspace(0, len(vi) - 1, 90).astype(int)]
                old, best, keep, f.vid = f.fx.get(ch[0], 0), None, f.vid, None
                for a in range(-49, 50, 7):
                    if not -49 <= old + a <= 56:
                        continue
                    for j in ch:
                        f.loc[j] = base[j] if base[j] is not None else np.eye(3)
                    f.fk(r)
                    for j in ch:
                        f.rotw(j, turn(f.Q[j] @ ax, math.radians(a)))
                    q = T.dist(f.verts(vi)).min() / D.h
                    s = 20 * max(0, -q - .001) + .5 * min(.05, abs(q)) + .0004 * abs(old + a)
                    if best is None or s < best[0]:
                        best = (s, a)
                f.vid = keep
                for j in ch:
                    f.fx[j] = old + best[1]
                    f.loc[j] = base[j] if base[j] is not None else np.eye(3)
                f.fk(r)


# ------------------------------------------------------------------ the search

def cma(F, m, sg, n, ev, rng):
    """Small CMA-ES. Generator: yields after every generation, returns ((cost, point), evals)."""
    lam = 4 + int(3 * math.log(n)) + 2
    mu = lam // 2
    w = np.log(mu + .5) - np.log(np.arange(1, mu + 1))
    w /= w.sum()
    me = 1 / (w ** 2).sum()
    cc, cs = 4 / (n + 4), (me + 2) / (n + me + 5)
    c1 = 2 / ((n + 1.3) ** 2 + me)
    cm = min(1 - c1, 2 * (me - 2 + 1 / me) / ((n + 2) ** 2 + me))
    dmp = 1 + cs
    pc, ps, C = np.zeros(n), np.zeros(n), np.eye(n)
    chi = math.sqrt(n) * (1 - 1 / (4 * n) + 1 / (21 * n * n))
    best, k, hist = (F(m), m.copy()), 0, []
    while k < ev:
        d2, Bm = np.linalg.eigh(C)
        d1 = np.sqrt(np.maximum(d2, 1e-12))
        Y = rng.standard_normal((lam, n)) * d1 @ Bm.T
        X = m + sg * Y
        fs = [F(np.clip(u, 0, 1)) + 2 * np.sum(np.maximum(0, np.abs(u - .5) - .5)) for u in X]
        k += lam
        o = np.argsort(fs)
        if fs[o[0]] < best[0]:
            best = (fs[o[0]], np.clip(X[o[0]], 0, 1))
        yw = w @ Y[o[:mu]]
        m = m + sg * yw
        ps = (1 - cs) * ps + math.sqrt(cs * (2 - cs) * me) * (Bm @ ((Bm.T @ yw) / d1))
        hs = np.linalg.norm(ps) < 1.6 * chi
        pc = (1 - cc) * pc + hs * math.sqrt(cc * (2 - cc) * me) * yw
        C = (1 - c1 - cm) * C + c1 * np.outer(pc, pc) + cm * (Y[o[:mu]].T * w) @ Y[o[:mu]]
        sg = min(sg * math.exp((cs / dmp) * (np.linalg.norm(ps) / chi - 1)), .35)
        hist.append(best[0])
        yield
        if len(hist) > 12 and hist[-13] - hist[-1] < .004:
            break
    return best, k


def _bounds(D, kind):
    bd = list(POSES[kind][1])
    if D.short:
        # direct-only >
        if kind == 'hug':
            for k in (6, 10, 14, 18):
                bd[k] = (.2, 2.8)
            bd[0], bd[2], bd[3] = (.2, .85), (-.4, .15), (-.4, .15)
        if kind == 'shoulder':
            bd[0], bd[2], bd[3], bd[4], bd[8] = (.1, 2.6), (-.35, .35), (-.35, .35), (-.6, 2.6), (-.3, 2.6)
        # < direct-only
        if kind in ('handshake', 'highfive', 'punch'):
            bd[-1], bd[0] = (.3, 1.45), (bd[0][0], 1.0)
        if kind == 'handhold':
            bd[0], bd[6], bd[7] = (.3, 1.9), (-.25, .25), (-.25, .25)
    return np.array([b[0] for b in bd]), np.array([b[1] for b in bd])


def solve(D, kind, seed=0):
    """Generator: yields progress from 0 to 1, returns a dict with the outcome."""
    fn = POSES[kind][0]
    D.fist, D.flat = kind == 'punch', kind == 'highfive'
    # direct-only >
    ds = (D.B.shz - D.A.shz) / D.h
    if kind == 'shoulder' and (ds > .09 or (ds > -.09 and D.hair(D.B) > D.hair(D.A) + .04)):
        D.A, D.B = D.B, D.A     # the arm goes over the shoulder of the one without long hair
    # < direct-only
    lo, hi = _bounds(D, kind)
    n, rng = len(lo), np.random.default_rng(seed)
    X = lambda u: lo + (hi - lo) * np.clip(u, 0, 1)
    F = lambda u: cost(D, fn, X(u))[0] + .05 * np.mean((u - .5) ** 2)
    for f in (D.A, D.B):
        f.hotg, f.fx = np.zeros(0, int), {}
    D.level('sdf')

    def starts(count):
        out = []
        for i, u in enumerate([np.full(n, .5)] + [.5 + .4 * rng.uniform(-1, 1, n) for _ in range(count)]):
            out.append((F(u), i, u))
            if i % 10 == 9:
                yield
        return sorted(out, key=lambda t: t[:2])

    def tick(gen, a, b, steps):
        """Run a generator and turn its yields into progress between a and b."""
        k = 0
        while True:
            try:
                next(gen)
            except StopIteration as e:
                return e.value
            k += 1
            yield a + (b - a) * min(1, k / steps)

    first = yield from tick(starts(8 * n - 1), 0, .1, .8 * n)
    lam = 6 + int(3 * math.log(n))
    found = []

    def search():
        for q in range(2):
            if q and found[0][0] < .06:
                break
            b, _ = yield from tick(cma(F, first[q][2].copy(), .16, n, 34 * n, rng), .1 + .25 * q, .35 + .25 * q,
                                   34 * n / lam)
            found.append(b)
        return min(found, key=lambda t: t[0])[1]

    # direct-only >
    def search_hug():   # one hugs high and one low, or each has one arm high and one low
        D.variant = 1
        other = yield from tick(starts(4 * n), .1, .15, .4 * n)
        for v, s in ((0, first[0]), (1, other[0])):
            D.variant = v
            b, _ = yield from tick(cma(F, s[2].copy(), .16, n, 12 * n, rng), .15 + .15 * v, .3 + .15 * v, 12 * n / lam)
            found.append((b[0], b[1], v))
        u, D.variant = min(found, key=lambda t: t[0])[1:]
        b, _ = yield from tick(cma(F, u.copy(), .1, n, 24 * n, rng), .45, .6, 24 * n / lam)
        return b[1]

    if kind == 'hug':
        search = search_hug
    # < direct-only
    u = yield from search()
    top = None
    for r in range(3):
        p0 = .6 + .13 * r
        if not D.fist:
            fit_fingers(D, fn, X(u), kind)
        yield p0
        find_overlap(D, fn, X(u))
        D.level('sdf')
        b, _ = yield from tick(cma(F, u.copy(), .06 if r == 0 else .035, n, 18 * n, rng), p0, p0 + .06, 18 * n / lam)
        find_overlap(D, fn, X(b[1]))
        D.level('fine')
        here = F(u)
        if F(b[1]) < here:
            u = b[1]
        yield p0 + .07
        b, _ = yield from tick(cma(F, u.copy(), .025, n, 6 * n, rng), p0 + .07, p0 + .12, 6 * n / lam)
        u = b[1]
        if not D.fist:
            fit_fingers(D, fn, X(u), kind)
        pen = find_overlap(D, fn, X(u))
        yield p0 + .13
        D.level('fine')
        _, info = cost(D, fn, X(u))
        bend = max(f.bend[d] for f in (D.A, D.B) for d in f.want)
        score = max(pen, .012) + 1.5 * max(0, D.hp - .003) + max(0, info['gap'] - .006) * 3 + (.01 if bend > 148 else 0)
        if top is None or score < top[0]:
            top = (score, u.copy(), dict(D.A.fx), dict(D.B.fx),
                   dict(gap=info['gap'], pen=pen, hand=D.hp, bend=float(bend), rounds=r + 1))
        if max(pen, info['pen']) < (.013 if r == 0 else .0165) and info['gap'] < .004:
            break
    _, u, D.A.fx, D.B.fx, info = top
    D.level(None)
    fn(D, X(u))
    info['ok'] = bool(info['gap'] <= .015 and info['pen'] <= .02 and info['bend'] <= 150)
    return info


FACING = ['handshake', 'highfive', 'punch']
# direct-only >
FACING.append('hug')
# < direct-only


def to_scene(D, kind):
    """From our own frame to the scene: the first character stays where its object stands.

    Side by side it also keeps looking the same way. Face to face it turns towards the
    second one. If both stand on the same spot it turns sideways, so that the front view
    shows both.
    """
    f, g = D.first, D.second
    hip = f.P[f.i('hips')]
    if kind in FACING:
        now = g.P[g.i('hips')] - hip
        want = (f.C[:3, :3] @ (g.home - f.home)) * [1, 1, 0]
        if np.linalg.norm(want) < .3 * f.H:
            want = np.array([1., 0, 0])
    else:
        now, want = f.face, f.fwd
    back = np.eye(4)
    back[:3, :3] = turn((0, 0, 1), math.atan2(want[1], want[0]) - math.atan2(now[1], now[0]))
    back[:3, 3] = -back[:3, :3] @ np.array([hip[0], hip[1], 0])
    return np.linalg.inv(f.C) @ back
