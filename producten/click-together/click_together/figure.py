# SPDX-License-Identifier: GPL-3.0-or-later
"""A character as plain arrays: rest mesh, weights and bones, plus fast distance tests.

Everything is stored in a frame of our own: feet on z = 0, facing -Y, about 1.6 units
tall. The solver works in that frame only. apply() turns the outcome back into pose
bone transforms in the scene.
"""
import math

import bpy
import numpy as np
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree
from mathutils.kdtree import KDTree

from . import bones

SIZE = 1.6        # height that the smallest character gets in our own frame
MAX_VERTS = 60000  # above this, subdivision is switched off while reading the mesh


class RigError(Exception):
    """Something about this character that the user has to know. Text is shown as is."""


# ---------------------------------------------------------------- small maths helpers

def unit(v):
    return v / (math.sqrt(float(v @ v)) + 1e-12)


def cross(a, b):
    return np.array([a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]])


def turn(axis, angle):
    return np.array(Matrix.Rotation(angle, 3, Vector(axis)))


def turn_between(a, b):
    return np.array(Vector(unit(a)).rotation_difference(Vector(unit(b))).to_matrix())


DIRS = [Vector(unit(np.array(v))) for v in ((.31, .92, .23), (-.83, .21, .51), (.11, -.37, .92))]


def bvh(verts, faces):
    return BVHTree.FromPolygons(verts.tolist(), faces.tolist())


def _inside(tree, q):
    """Majority vote over three rays, so that open meshes such as clothes also work."""
    vote = 0
    for r in DIRS:
        o, count = q, 0
        for _ in range(24):
            hit, normal, _index, _dist = tree.ray_cast(o, r)
            if hit is None:
                break
            count += 1 if normal.dot(r) > 0 else -1
            o = hit + r * 1e-4
        vote += count > 0
    return vote >= 2


def depth(points, tree, near, mind=0):
    """How deep each point lies inside the other body, 0 when it is outside."""
    if isinstance(tree, Dist):
        return np.maximum(0, -tree.dist(points))
    out = np.zeros(len(points))
    for k, q in enumerate(points.tolist()):
        q = Vector(q)
        co, no, _index, d = tree.find_nearest(q, near)
        if co is None or (q - co).dot(no) > 0 or d < mind:
            continue
        if _inside(tree, q):
            out[k] = d
    return out


# direct-only >
def outer(tree, origin, direction, reach):
    """Outermost point of the surface, seen from origin in this direction, and its normal."""
    if isinstance(tree, Dist):
        d = unit(np.array(direction, float))
        n = int(reach / (.009 * tree.f.H)) + 2
        t = np.linspace(0, reach, n)
        v = tree.dist(origin + t[:, None] * d)
        k = np.nonzero(v < 0)[0]
        if len(k) == 0 or k[-1] == n - 1:
            return None
        k = k[-1]
        a = t[k] + (t[k + 1] - t[k]) * v[k] / (v[k] - v[k + 1])
        p = origin + a * d
        e = .012 * tree.f.H
        g = np.minimum(tree.dist(p + np.vstack([np.eye(3), -np.eye(3)]) * e), .05 * tree.f.H)
        nn = g[:3] - g[3:]
        return p, (unit(nn) if np.linalg.norm(nn) > 1e-9 else d)
    o = Vector(origin)
    r = Vector(unit(np.array(direction)))
    best, gone = None, 0
    for _ in range(24):
        hit, normal, _index, d = tree.ray_cast(o, r, reach - gone)
        if hit is None:
            break
        normal = np.array(normal)
        best = (np.array(hit), normal if normal @ np.array(r) > 0 else -normal)
        gone += d + 1e-4
        o = hit + r * 1e-4
    return best


# ---------------------------------------------------------------- distance grid

# < direct-only
class Grid:
    """Signed distance to the rest mesh on a regular grid, with the body part of each cell."""

    def __init__(g, f, tree, face_part, face_part2, lo, hi, cell, band):
        g.lo, g.c, g.band = lo - 2 * cell, cell, band
        g.n = np.maximum(3, np.ceil((hi + 2 * cell - g.lo) / cell).astype(int) + 1)
        axes = [g.lo[k] + cell * np.arange(g.n[k]) for k in range(3)]
        X = np.stack(np.meshgrid(*axes, indexing='ij'), -1).reshape(-1, 3)
        g.sd = np.full(len(X), band, np.float32)
        g.lb = np.full(len(X), -1, np.int32)
        g.l2 = g.lb.copy()
        g.step = np.array([g.n[1] * g.n[2], g.n[2], 1])
        near = tree.find_nearest
        for k, q in enumerate(X.tolist()):
            q = Vector(q)
            co, no, index, d = near(q, band)
            if co is None:
                continue
            g.lb[k] = face_part[index]
            g.l2[k] = face_part2[index]
            if (q - co).dot(no) <= 0 and _inside(tree, q):
                d = -d
            g.sd[k] = d

    def query(g, X, part, owner, n):
        """X: points in rest space, part: body part per point, owner: which point it was."""
        out = np.full(n, g.band, np.float32)
        U = (X - g.lo) / g.c
        I = np.floor(U).astype(np.int64)
        k = ((I >= 0) & (I < g.n - 1)).all(1)
        U, I, part, owner = U[k], I[k], part[k], owner[k]
        f = (U - I).astype(np.float32)
        b = I @ g.step
        nn = b + ((f > .5) @ g.step)
        k = (g.lb[nn] == part) | (g.l2[nn] == part)
        b, f, owner = b[k], f[k], owner[k]
        x, y, z = f[:, 0], f[:, 1], f[:, 2]
        s = g.sd
        a, e, _ = g.step
        p, q = 1 - z, 1 - y
        v = (((s[b] * p + s[b + 1] * z) * q + (s[b + e] * p + s[b + e + 1] * z) * y) * (1 - x)
             + ((s[b + a] * p + s[b + a + 1] * z) * q + (s[b + a + e] * p + s[b + a + e + 1] * z) * y) * x)
        np.minimum.at(out, owner, v)
        return out


class Dist:
    """Distance from points to a posed character, through the grid of its rest pose."""

    def __init__(t, f, which):
        t.f, t.p = f, f.pt[which]
        t.g = f.hand_grid[which] if which in ('L', 'R') else f.grid

    def dist(t, P):
        f = t.f
        Q, R = f.Q[t.p], f.P[t.p]
        c = R + np.einsum('pij,pj->pi', Q, f.pc[t.p])
        m = f.pr[t.p] + t.g.band
        d2 = (P * P).sum(1)[None] - 2 * c @ P.T + (c * c).sum(1)[:, None]
        pi, ni = np.nonzero(d2 < (m * m)[:, None])
        if len(pi) == 0:
            return np.full(len(P), t.g.band, np.float32)
        X = np.einsum('nji,nj->ni', Q[pi], P[ni] - R[pi]) + f.H0[t.p[pi]]
        return t.g.query(X, t.p[pi], ni, len(P))


# ---------------------------------------------------------------- reading from Blender

def meshes_of(arm):
    """All visible meshes that follow this armature."""
    out = []
    bpy.context.view_layer.update()
    for o in bpy.context.view_layer.objects:
        if o is None or o.type != 'MESH' or not o.visible_get():
            continue
        if any(m.type == 'ARMATURE' and m.object == arm and m.show_viewport for m in o.modifiers):
            out.append(o)
        elif o.parent == arm and o.parent_type in ('ARMATURE', 'BONE'):
            out.append(o)
    return out


def curves_of(obj):
    """Animation curves of the action on this object, in old and new Blender versions."""
    ad = obj.animation_data
    action = ad.action if ad else None
    if action is None:
        return []
    if not getattr(action, 'layers', None):
        return list(getattr(action, 'fcurves', []))
    return [c for layer in action.layers for strip in layer.strips for bag in strip.channelbags
            if bag.slot == ad.action_slot for c in bag.fcurves]


def bone_path(name):
    return 'pose.bones["%s"]' % bpy.utils.escape_identifier(name)


def check_controls(arm, wanted):
    """Rigs that are steered by constraints or drivers would undo our pose."""
    chain = set()
    for n in wanted:
        b = arm.pose.bones[n]
        while b:
            chain.add(b.name)
            b = b.parent
    for n in chain:
        if any(not c.mute and c.influence > 0 for c in arm.pose.bones[n].constraints):
            return n
    ad = arm.animation_data
    for d in (ad.drivers if ad else ()):
        for n in chain:
            if d.data_path.startswith(bone_path(n)) and 'constraints' not in d.data_path:
                return n
    return None


class Figure:
    def __init__(s, arm):
        s.arm, s.name, s.fx = arm, arm.name, {}
        if arm.mode == 'EDIT':
            raise RigError('%s is in Edit Mode. Go to Object Mode or Pose Mode first' % arm.name)
        if arm.data.pose_position == 'REST':
            raise RigError('%s is set to Rest Position. Switch it to Pose Position in the Data tab' % arm.name)
        s.map, problems = bones.from_armature(arm)
        if problems:
            held = sum(any(not c.mute for c in b.constraints) for b in arm.pose.bones)
            if held > .1 * len(arm.pose.bones):
                raise RigError('%s looks like a control rig (Rigify, IK and so on). '
                               'Those do not work yet, only plain skeletons' % arm.name)
            raise RigError('%s: %s' % (arm.name, problems[0]))
        need = [v for k, v in s.map.items() if isinstance(v, str) and k[1:] != 'sho'] + list(s.map['spine'])
        held = check_controls(arm, need)
        if held:
            raise RigError('%s: bone "%s" is steered by a constraint or driver. Control rigs do not work yet, '
                           'only plain skeletons' % (arm.name, held))
        s._read_mesh()

    # -- arrays in world space, rest pose

    def _read_mesh(s):
        arm = s.arm
        objs = meshes_of(arm)
        if not objs:
            raise RigError('%s: no visible mesh follows this armature' % arm.name)
        blist = sorted(arm.data.bones, key=lambda b: len(b.parent_recursive))
        s.bn = [b.name for b in blist]
        s.ix = {n: i for i, n in enumerate(s.bn)}
        s.par = [s.ix[b.parent.name] if b.parent else -1 for b in blist]
        s.aw = np.array(arm.matrix_world)
        scale = np.linalg.norm(s.aw[:3, :3], axis=0)
        if scale.min() <= 0 or scale.max() / scale.min() > 1.02:
            raise RigError('%s: the armature is stretched. Apply its scale first (Ctrl+A)' % arm.name)
        s.G0 = np.array([s.aw @ np.array(b.matrix_local) for b in blist])
        deform = {b.name for b in blist if b.use_deform}
        subs = [m for o in objs for m in o.modifiers if m.type in ('SUBSURF', 'MULTIRES') and m.show_viewport]
        was = arm.data.pose_position
        off = []
        try:
            arm.data.pose_position = 'REST'
            bpy.context.view_layer.update()
            dg = bpy.context.evaluated_depsgraph_get()
            if subs and sum(len(o.evaluated_get(dg).data.vertices) for o in objs) > MAX_VERTS:
                for m in subs:
                    m.show_viewport = False
                    off.append(m)
                bpy.context.view_layer.update()
                dg = bpy.context.evaluated_depsgraph_get()
            V, WI, WW, F, base = [], [], [], [], 0
            for o in objs:
                e = o.evaluated_get(dg)
                me = e.to_mesh(preserve_all_data_layers=True, depsgraph=dg)
                n = len(me.vertices)
                if n == 0 or len(me.polygons) == 0:
                    e.to_mesh_clear()
                    continue
                co = np.empty(n * 3)
                me.vertices.foreach_get('co', co)
                mw = np.array(e.matrix_world)
                V.append(co.reshape(-1, 3) @ mw[:3, :3].T + mw[:3, 3])
                wi, ww = np.zeros((n, 4), int), np.zeros((n, 4))
                if o.parent == arm and o.parent_type == 'BONE' and o.parent_bone in s.ix:
                    wi[:, 0], ww[:, 0] = s.ix[o.parent_bone], 1
                else:
                    group = {g.index: s.ix[g.name] for g in o.vertex_groups if g.name in deform}
                    for v in me.vertices:
                        ws = [(g.weight, group[g.group]) for g in v.groups if g.group in group and g.weight > 0]
                        if len(ws) > 4:
                            ws = sorted(ws, reverse=True)[:4]
                        for k, (w, b) in enumerate(ws):
                            wi[v.index, k], ww[v.index, k] = b, w
                    ww[ww.sum(1) <= 0, 0] = 1
                WI.append(wi)
                WW.append(ww / ww.sum(1, keepdims=True))
                me.calc_loop_triangles()
                t = np.empty(len(me.loop_triangles) * 3, int)
                me.loop_triangles.foreach_get('vertices', t)
                F.append(t.reshape(-1, 3) + base)
                base += n
                e.to_mesh_clear()
        finally:
            for m in off:
                m.show_viewport = True
            arm.data.pose_position = was
            bpy.context.view_layer.update()
        if not V:
            raise RigError('%s: the mesh is empty' % arm.name)
        s.V, s.wi, s.ww, s.F = np.vstack(V), np.vstack(WI), np.vstack(WW), np.vstack(F)
        s.top = s.wi[np.arange(len(s.V)), s.ww.argmax(1)]
        for d in 'LR':
            if not np.isin(s.top, s.kids(s.ix[s.map[d + 'up']])).any():
                raise RigError('%s: the mesh does not follow the %s arm bones'
                               % (arm.name, 'left' if d == 'L' else 'right'))
        s.H = s.V[:, 2].max() - s.V[:, 2].min()

    def normalise(s, k):
        """To our own frame: scale k, facing -Y, hips above the origin, feet on z = 0."""
        p = lambda n: s.G0[s.ix[s.map[n]]][:3, 3]
        side = (p('Lup') - p('Rup')) * [1, 1, 0]
        fwd = unit(np.cross(unit(side), [0, 0, 1.]))
        r = -math.pi / 2 - math.atan2(fwd[1], fwd[0])
        feet = np.isin(s.top, s.kids(s.ix[s.map['Lfo']]) + s.kids(s.ix[s.map['Rfo']]))
        floor = s.V[feet if feet.any() else slice(None)][:, 2].min()
        hip = p('hips')
        s.home = np.array(hip)      # where the hips are in the scene, at rest
        C = np.eye(4)
        C[:3, :3] = k * turn((0, 0, 1), r)
        C[:3, 3] = -C[:3, :3] @ np.array([hip[0], hip[1], floor])
        s.C = C
        s.V = s.V @ C[:3, :3].T + C[:3, 3]
        s.G0 = np.array([C @ g for g in s.G0])
        s.H0 = s.G0[:, :3, 3].copy()
        s.H = s.V[:, 2].max() - s.V[:, 2].min()
        s.fwd = np.array([0, -1., 0])
        s._parts()

    def _parts(s):
        n = len(s.bn)
        s.sub = [s.kids(i) for i in range(n)]
        s.d0 = np.array([s.H0[i] - (s.H0[s.par[i]] if s.par[i] >= 0 else 0) for i in range(n)])
        s.hand, s.armset = {}, {}
        cx = s.p('hips')
        for d in 'LR':
            h = s.ix[s.map[d + 'ha']]
            sub = s.kids(h)
            vi = np.isin(s.top, sub)
            wr = s.p(d + 'ha')
            if vi.sum() < 4:
                vi = s.top == s.ix[s.map[d + 'lo']]
            if vi.sum() < 4:
                raise RigError('%s: no mesh found around the hands' % s.name)
            pts = s.V[vi]
            f, ref = unit(pts.mean(0) - wr), unit(wr - s.p(d + 'lo'))
            if f @ ref < .7:
                f = ref
            nrm = np.array([0, 0, -1.]) + .5 * unit(np.array([cx[0] - wr[0], 0, 0]))
            nrm = unit(nrm - f * (nrm @ f))
            knuckles = s._palm_from_fingers(d, sub, f)
            if knuckles is not None and knuckles @ nrm < .94:
                nrm = knuckles
            L = max(((pts - wr) @ f).max(), 1e-3 * s.H)
            rel = pts - wr
            near = np.abs(rel @ f - .45 * L) < .25 * L
            th = np.percentile((rel[near] if near.sum() > 3 else rel) @ nrm, 90)
            fingers = [j for j in sub if j != h and 'handslot' not in s.bn[j] and 'IK' not in s.bn[j]]
            s.hand[d] = dict(vi=np.where(vi)[0], f=f, n=nrm, L=L, tip=f * L, fingers=fingers,
                             palm=f * .45 * L + nrm * max(th, .0025 * s.H))
            s.armset[d] = set(s.kids(s.ix[s.map[d + 'up']]))
        s.armv = np.isin(s.top, list(s.armset['L'] | s.armset['R']))
        lower = [j for d in 'LR' for j in s.armset[d] - {s.ix[s.map[d + 'up']]}]
        s.lowarm = np.where(np.isin(s.top, lower))[0]
        s.arml = np.linalg.norm(s.p('Llo') - s.p('Lup')) + np.linalg.norm(s.p('Lha') - s.p('Llo'))
        s.shz = (s.p('Lup')[2] + s.p('Rup')[2]) / 2
        s.shw = np.linalg.norm(s.p('Lup') - s.p('Rup'))
        s.hm = {d: np.isin(s.top, s.kids(s.i(d + 'ha'))) for d in 'LR'}
        s.hotg = np.zeros(0, int)

    def _palm_from_fingers(s, d, sub, f):
        """Palm direction from the row of knuckles, for hands that do not rest palm down."""
        def root(words):
            for j in sub:
                nm = s.bn[j].lower()
                if any(w in nm for w in words):
                    return s.H0[j]
            return None
        a, b = root(('index', '人')), root(('pinky', 'little', '小指'))
        if b is None:
            b = root(('ring', '薬'))
        if a is None or b is None or np.linalg.norm(a - b) < .004 * s.H:
            return None
        n = np.cross(f, unit(a - b)) * (1 if d == 'L' else -1)
        return unit(n) if np.linalg.norm(n) > .3 else None

    def prepare(s):
        """Fewer faces and points for searching, and the distance grids. Generator: slow."""
        rng = np.random.default_rng(1)
        s.lev = {}
        few = s.F if len(s.F) < 4000 else s._simplify(3200)
        yield
        for k, (ns, nl, nh) in dict(sdf=(800, 150, 120), fine=(900, 110, 150)).items():
            F = few if k == 'fine' else np.zeros((0, 3), int)
            low = s.lowarm
            s.lev[k] = dict(
                Fs=F, torF=F[~s.armv[F].any(1)] if len(F) else F,
                samp=rng.choice(len(s.V), min(ns, len(s.V)), False),
                low=rng.choice(low, min(nl, len(low)), False) if len(low) else low,
                vi={d: v if len(v) <= nh else rng.choice(v, nh, False)
                    for d, v in ((d, s.hand[d]['vi']) for d in 'LR')})
        s.full_vi = {d: s.hand[d]['vi'] for d in 'LR'}
        yield from s._grids()

    def _simplify(s, n):
        me = bpy.data.meshes.new('click_together_tmp')
        o = None
        try:
            me.from_pydata(s.V.tolist(), [], s.F.tolist())
            o = bpy.data.objects.new('click_together_tmp', me)
            bpy.context.scene.collection.objects.link(o)
            m = o.modifiers.new('d', 'DECIMATE')
            m.ratio = n / len(s.F)
            bpy.context.view_layer.update()
            e = o.evaluated_get(bpy.context.evaluated_depsgraph_get())
            m2 = e.to_mesh()
            m2.calc_loop_triangles()
            tree = KDTree(len(s.V))
            for i, v in enumerate(s.V):
                tree.insert(v, i)
            tree.balance()
            back = np.array([tree.find(v.co)[1] for v in m2.vertices])
            F = np.array([[back[i] for i in t.vertices] for t in m2.loop_triangles])
            e.to_mesh_clear()
        finally:
            if o:
                bpy.data.objects.remove(o)
            bpy.data.meshes.remove(me)
        return F[(F[:, 0] != F[:, 1]) & (F[:, 1] != F[:, 2]) & (F[:, 0] != F[:, 2])]

    def _grids(s):
        H = s.H
        main = {s.ix[v] for v in s.map.values() if isinstance(v, str)} | {s.ix[b] for b in s.map['spine']}
        fin = {j for d in 'LR' for j in s.hand[d]['fingers']}
        main |= fin
        lab = np.zeros(len(s.bn), int)
        for i in range(len(s.bn)):
            j = i
            while j != -1 and j not in main:
                j = s.par[j]
            lab[i] = j if j != -1 else s.i('hips')
        vl = lab[s.top]
        plab = np.unique(vl)
        L, w = lab[s.wi], s.ww.copy()
        w[L == vl[:, None]] = 0
        tot = np.stack([(w * (L == L[:, k:k + 1])).sum(1) for k in range(4)], 1)
        k = tot.argmax(1)
        row = np.arange(len(vl))
        second = L[row, k]
        second[(tot[row, k] < .15) | ~np.isin(second, plab)] = -1
        part, part2 = vl[s.F[:, 0]], second[s.F[:, 0]]
        tree = bvh(s.V, s.F)
        yield
        s.grid = Grid(s, tree, part, part2, s.V.min(0), s.V.max(0), .0125 * H, .09 * H)
        yield
        s.hand_grid = {}
        for d in 'LR':
            P = s.V[s.full_vi[d]]
            s.hand_grid[d] = Grid(s, tree, part, part2, P.min(0) - .01 * H, P.max(0) + .01 * H, .0045 * H, .03 * H)
            yield
        s.pc, s.pr = np.zeros((len(s.bn), 3)), np.zeros(len(s.bn))
        for p in plab:
            P = s.V[vl == p]
            m = (P.min(0) + P.max(0)) / 2
            s.pc[p] = m - s.H0[p]
            s.pr[p] = np.linalg.norm(P - m, axis=1).max()
        arm = s.armset['L'] | s.armset['R']
        pick = lambda ok: np.array([p for p in plab if ok(p)], int)
        s.pt = dict(full=pick(lambda p: p not in fin), tor=pick(lambda p: p not in arm),
                    L=pick(lambda p: p in s.kids(s.i('Lha'))), R=pick(lambda p: p in s.kids(s.i('Rha'))))

    def level(s, k):
        """Which set of points and faces the search uses. None is the full mesh."""
        s.mode = 'sdf' if k == 'sdf' else 'mesh'
        if k is None:
            s.vid = None
            for d in 'LR':
                s.hand[d]['vi'] = s.full_vi[d]
            return
        g = s.lev[k]
        v = np.unique(np.concatenate([g['Fs'].ravel(), g['samp'], g['low'], g['vi']['L'], g['vi']['R'], s.hotg]))
        m = np.full(len(s.V), -1)
        m[v] = np.arange(len(v))
        s.vid = v
        s.Fs, s.torF, s.samp, s.lowsamp, s.hot = m[g['Fs']], m[g['torF']], m[g['samp']], m[g['low']], m[s.hotg]
        for d in 'LR':
            s.hand[d]['vi'] = m[g['vi'][d]]
        s.cwi, s.cww, s.cV = s.wi[v], s.ww[v][:, :, None], s.V[v]

    def tree(s, V, which):
        if s.mode == 'sdf':
            return Dist(s, 'full' if which == 'Fs' else 'tor')
        return bvh(V, getattr(s, which))

    def hand_faces(s, d):
        m, g = s.hm[d], s.vid[s.Fs]
        return s.Fs[m[g].all(1)]

    # -- bones

    def kids(s, i):
        out = {i}
        for j in range(i + 1, len(s.par)):
            if s.par[j] in out:
                out.add(j)
        return sorted(out)

    def p(s, k):
        return s.H0[s.ix[s.map[k]]]

    def i(s, k):
        return s.ix[s.map['spine'][-1]] if k == 'spine_top' else s.ix[s.map[k]]

    def begin(s, pos, yaw):
        s.loc, s.bend, s.wt = {}, {}, {}
        s.pos, s.Rroot = np.array(pos, float), turn((0, 0, 1), yaw)
        s.fk()

    def fk(s, start=None):
        n = len(s.bn)
        if start is None:
            s.Q, s.P = np.empty((n, 3, 3)), np.empty((n, 3))
            todo = range(n)
        else:
            todo = s.sub[start]
        Q, P, par, d0, loc = s.Q, s.P, s.par, s.d0, s.loc
        for i in todo:
            pa, r = par[i], loc.get(i)
            if pa < 0:
                q = s.Rroot
                P[i] = q @ s.H0[i] + s.pos
            else:
                q = Q[pa]
                P[i] = P[pa] + q @ d0[i]
            Q[i] = q if r is None else r @ q

    def rotw(s, k, R):
        """Extra rotation, in world axes, on one bone."""
        j = s.i(k) if isinstance(k, str) else k
        r = s.loc.get(j)
        s.loc[j] = R if r is None else R @ r
        s.fk(j)

    def lean(s, pitch, side=0, twist=0):
        n = len(s.map['spine'])
        f = s.Rroot @ s.fwd
        l = cross([0, 0, 1], f)
        for b in s.map['spine']:
            s.rotw(s.ix[b], turn(f, side / n) @ turn((0, 0, 1), twist / n) @ turn(l, pitch / n))

    def armik(s, d, wrist, swivel, pole0):
        u, l, h = s.i(d + 'up'), s.i(d + 'lo'), s.i(d + 'ha')
        S = s.P[u]
        a, b = np.linalg.norm(s.H0[l] - s.H0[u]), np.linalg.norm(s.H0[h] - s.H0[l])
        v = wrist - S
        D = np.linalg.norm(v)
        dd = np.clip(D, abs(a - b) * 1.02 + .15 * min(a, b), (a + b) * .995)
        e = v / (D + 1e-9)
        ca = np.clip((a * a + dd * dd - b * b) / (2 * a * dd), -1, 1)
        po = pole0 - e * (pole0 @ e)
        po = turn(e, swivel) @ unit(po)
        E = S + a * (ca * e + math.sqrt(1 - ca * ca) * po)
        T = S + e * dd
        s.rotw(d + 'up', turn_between(s.Q[u] @ (s.H0[l] - s.H0[u]), E - S))
        s.rotw(d + 'lo', turn_between(s.Q[l] @ (s.H0[h] - s.H0[l]), T - s.P[l]))
        s.bend[d] = math.degrees(math.pi - math.acos(np.clip((a * a + b * b - dd * dd) / (2 * a * b), -1, 1)))
        return max(0, D - dd)

    def orient(s, d, f, n):
        H, h = s.hand[d], s.i(d + 'ha')
        f = unit(f)
        n = unit(n - f * (n @ f))
        A = np.c_[H['f'], H['n'], cross(H['f'], H['n'])]
        T = np.c_[f, n, cross(f, n)] @ A.T
        # half of the twist goes to the forearm
        ax = unit(s.P[h] - s.P[s.i(d + 'lo')])
        q = Matrix((T @ s.Q[h].T).tolist()).to_quaternion()
        tw = 2 * math.atan2(np.array([q.x, q.y, q.z]) @ ax, q.w)
        tw = (tw + math.pi) % (2 * math.pi) - math.pi
        s.rotw(d + 'lo', turn(ax, tw * .5))
        s.loc[h] = T @ s.Q[s.par[h]].T
        s.fk(h)
        s.wt[d] = math.degrees(Matrix((T @ s.Q[s.i(d + 'lo')].T).tolist()).to_quaternion().angle)

    def curl(s, d, deg, thumb=.35):
        """Bend the fingers. The thumb turns towards the palm: 0 as in rest, 1 fully closed."""
        H = s.hand[d]
        ax = cross(H['f'], H['n'])
        fs, h = set(H['fingers']), s.i(d + 'ha')
        Q, P = s.Q, s.P
        for j in s.sub[h]:
            if j != h:
                pa = s.par[j]
                q = Q[pa]
                P[j] = P[pa] + q @ s.d0[j]
                r = s.loc.get(j)
                Q[j] = q if r is None else r @ q
            if j not in fs:
                continue
            nm, R = s.bn[j].lower(), None
            if 'thumb' in nm or '親指' in nm:
                ch = [c for c in s.sub[j] if s.par[c] == j]
                up = s.bn[s.par[j]].lower()
                root, closed = 'thumb' not in up and '親指' not in up, thumb > .9
                if ch and thumb > 0 and (root or closed):
                    side = s.H0[ch[0]] - s.H0[h]
                    side = unit(side - H['f'] * (side @ H['f']) - H['n'] * (side @ H['n']))
                    if not closed:
                        d3, m = H['f'] * .8 + H['n'] * .6, thumb
                    elif root:
                        d3, m = H['f'] * .85 + H['n'] * .42 - side * .25, 1.
                    else:
                        d3, m = H['f'] * .3 + H['n'] * .12 - side * .95, 1.
                    v = unit(Q[j] @ (s.H0[ch[0]] - s.H0[j]))
                    goal = unit(Q[h] @ d3)
                    k = cross(v, goal)
                    sn = math.sqrt(k @ k)
                    if sn > 1e-6:
                        R = turn(k / sn, math.atan2(sn, v @ goal) * m)
                x = s.fx.get(j, 0) + deg * .25 * (1 if R is None and not closed else 0)
                if x:
                    r2 = turn(Q[j] @ ax, math.radians(x))
                    R = r2 if R is None else r2 @ R
            else:
                x = deg + s.fx.get(j, 0)
                if x:
                    R = turn(Q[j] @ ax, math.radians(x))
            if R is not None:
                s.loc[j] = R @ s.loc[j] if j in s.loc else R
                Q[j] = R @ Q[j]

    def reach(s, d, point, f, n, swivel=0, pole=None, kind='palm', curl=8):
        """Bring the palm (or fingertips) to a point. f: finger direction, n: palm direction."""
        H = s.hand[d]
        f = unit(f)
        n = unit(n - f * (n @ f))
        A = np.c_[H['f'], H['n'], cross(H['f'], H['n'])]
        T = np.c_[f, n, cross(f, n)] @ A.T
        fw = s.Rroot @ s.fwd
        l = cross([0, 0, 1], fw) * (1 if d == 'L' else -1)
        s._swivel, s._pole = swivel, pole
        if pole is None:
            pole = np.array([0, 0, -1.]) + .6 * l - .3 * fw
        s.want.append(d)
        m = s.armik(d, point - T @ H[kind], swivel, pole)
        s.orient(d, f, n)
        if curl:
            s.curl(d, curl)
        s.miss += m
        return m

    def fist(s, d, p, fo):
        """Close the hand, then slide it until the front of the fist reaches p."""
        s.curl(d, 84, 1.)
        H, h = s.hand[d], s.i(d + 'ha')
        for _ in range(2):
            v = s.verts(H['vi'])
            ext = np.percentile((v - s.P[h]) @ fo, 97)
            s.loc.pop(s.i(d + 'up'), None)
            s.loc.pop(s.i(d + 'lo'), None)
            keep = s.Q[h].copy()
            s.fk()
            s.armik(d, p - fo * ext, s._swivel, s._pole)
            s.loc[h] = keep @ s.Q[s.par[h]].T
            s.fk(h)

    def verts(s, idx=None):
        wi, ww, V = (s.wi, s.ww[:, :, None], s.V) if s.vid is None else (s.cwi, s.cww, s.cV)
        if idx is not None:
            wi, ww, V = wi[idx], ww[idx], V[idx]
        t = s.P - np.einsum('nij,nj->ni', s.Q, s.H0)
        out = 0
        for k in range(4):
            b = wi[:, k]
            out = out + ww[:, k] * (np.einsum('vij,vj->vi', s.Q[b], V) + t[b])
        return out

    # -- back to the scene

    def pose_matrices(s, D):
        """Pose matrix per bone in armature space. D: from our own frame to the scene."""
        inv = np.linalg.inv(s.aw)
        out = []
        for i in range(len(s.bn)):
            G = np.eye(4)
            G[:3, :3] = s.Q[i] @ s.G0[i][:3, :3]
            G[:3, 3] = s.P[i]
            out.append(Matrix((inv @ D @ G).tolist()))
        return out

    def moved(s):
        """All bones we set: everything but the face and hair, those stay as the user had them."""
        keep = set(s.kids(s.i('head'))) - {s.i('head')}
        return [i for i in range(len(s.bn)) if i not in keep]

    def keyframe(s, frame):
        """Store the pose in the animation.

        A file such as a Mixamo character has an animation that only stands still. There the
        pose goes on every key, so that it stays when the timeline moves. A real movement only
        gets keys on this frame.
        """
        curves = curves_of(s.arm)
        still = bool(curves) and all(np.ptp([k.co[1] for k in c.keyframe_points] or [0]) < 1e-3 for c in curves)
        names = {s.bn[i] for i in s.moved()}
        for n in names:
            pb = s.arm.pose.bones[n]
            turned = {'QUATERNION': 'rotation_quaternion', 'AXIS_ANGLE': 'rotation_axis_angle'}
            for path in ('location', turned.get(pb.rotation_mode, 'rotation_euler'), 'scale'):
                pb.keyframe_insert(path, frame=frame, group=n)
        if still:
            ours = tuple(bone_path(n) for n in names)
            for c in curves_of(s.arm):
                if c.data_path.startswith(ours):
                    v = c.evaluate(frame)
                    for k in c.keyframe_points:
                        k.co[1] = k.handle_left[1] = k.handle_right[1] = v
                    c.update()
        return still

    def apply(s, D):
        """Set the pose. Returns how far the bones end up from where we want them."""
        pose = s.pose_matrices(D)
        for i in s.moved():
            n = s.bn[i]
            b, pa = s.arm.data.bones[n], s.par[i]
            kw = {}
            if pa >= 0:
                kw = dict(parent_matrix=pose[pa], parent_matrix_local=s.arm.data.bones[s.bn[pa]].matrix_local)
            pb = s.arm.pose.bones[n]
            pb.matrix_basis = b.convert_local_to_pose(pose[i], b.matrix_local, invert=True, **kw)
        bpy.context.view_layer.update()
        # did the rig really take the pose?
        off = 0
        for k in ('hips', 'head', 'Lha', 'Rha', 'Lfo', 'Rfo'):
            i = s.i(k)
            off = max(off, (s.arm.pose.bones[s.bn[i]].matrix.translation - pose[i].translation).length)
        height = s.H / np.linalg.norm(s.C[:3, 0]) / np.linalg.norm(s.aw[:3, 0])
        return off / height
