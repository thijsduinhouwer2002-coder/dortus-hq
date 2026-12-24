# SPDX-License-Identifier: GPL-3.0-or-later
"""Cut a prop, grow a mouth and eyes, and put it all on bones."""
import math
import uuid
import bpy
import bmesh
import numpy as np
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree
from mathutils.geometry import delaunay_2d_cdt
from . import shape, clips

STYLES = {
    #          gums               throat             teeth            tongue             iris              lids
    'FLESH': ((.62, .09, .11), (.10, .008, .015), (.90, .82, .62), (.72, .10, .16), (1.0, .55, .03), (.45, .10, .09)),
    'VENOM': ((.16, .30, .06), (.02, .05, .01), (.86, .90, .60), (.38, .62, .06), (.95, .06, .04), (.12, .22, .05)),
    'VOID': ((.13, .05, .26), (.012, .004, .035), (.80, .78, .92), (.42, .10, .72), (.10, .95, .90), (.10, .05, .20)),
    'CANDY': ((.95, .22, .48), (.35, .03, .16), (1.0, .96, .92), (.98, .32, .55), (.08, .50, .95), (.90, .30, .55)),
    'UNDEAD': ((.24, .22, .19), (.03, .03, .03), (.70, .62, .42), (.30, .24, .26), (.45, 1.0, .25), (.22, .21, .18)),
}
FRONT = {'-Y': 0.0, '+X': -math.pi / 2, '+Y': math.pi, '-X': math.pi / 2}
MAX_FACES = 1_500_000
# how fine the new parts are: outline, gum surface, lip, tooth, eyeball, pupil, eyelid, tongue, cut
DETAIL = {'LOW': dict(line=.11, gum=.20, lip=3, tooth=(3, 1), ball=(5, 8), disc=8, lid=(6, 2), tongue=(5, 1), cut=3),
          'MEDIUM': dict(line=.06, gum=.13, lip=4, tooth=(4, 2), ball=(6, 10), disc=10, lid=(6, 3), tongue=(6, 1), cut=6),
          'HIGH': dict(line=.028, gum=.055, lip=8, tooth=(7, 5), ball=(10, 16), disc=20, lid=(12, 6), tongue=(12, 3), cut=14)}
TONGUE = 8


class MimicError(Exception):
    """A problem to show to the user in plain words."""


def smooth(x):
    x = np.clip(x, 0, 1)
    return x * x * (3 - 2 * x)


# ---------------------------------------------------------------- input
def collect(context, objects, front):
    """One bmesh with everything, in metres, front looking to -Y, standing on the origin."""
    deps = context.evaluated_depsgraph_get()
    bm = bmesh.new()
    nl = bm.loops.layers.float_vector.new('mm_normal')
    mats, uvname, total = [], None, 0
    turn = Matrix.Rotation(FRONT[front], 4, 'Z')
    metas = []
    for ob in objects:
        me = bpy.data.meshes.new_from_object(ob.evaluated_get(deps), depsgraph=deps)
        total += len(me.polygons)
        metas.append((ob, me))
    try:
        if not total:
            raise MimicError("This object has no faces. Pick a normal mesh, not an empty or a line")
        if total > MAX_FACES:
            raise MimicError(f"This model has {total:,} faces. Bring it under {MAX_FACES:,} first, for example with a Decimate modifier")
        for ob, me in metas:
            if not len(me.polygons):
                continue
            mw = turn @ ob.matrix_world
            me.transform(mw)
            if mw.determinant() < 0:
                me.flip_normals()
            remap = []
            for i in range(max(1, len(me.materials))):
                m = ob.material_slots[i].material if i < len(ob.material_slots) else None
                if m is None:
                    m = bpy.data.materials.get('Mimic Plain') or plain_material('Mimic Plain', (.5, .5, .5), .7)
                if m not in mats:
                    mats.append(m)
                remap.append(mats.index(m))
            v0, f0 = len(bm.verts), len(bm.faces)
            uvs = me.uv_layers.active
            if uvs:                       # one shared name, so parts from different files keep their textures
                active = uvs.name
                for n in [u.name for u in me.uv_layers if u.name != active]:
                    me.uv_layers.remove(me.uv_layers[n])
                me.uv_layers[0].name = 'UVMap'
            nrm = np.empty(len(me.loops) * 3, np.float32)
            me.corner_normals.foreach_get('vector', nrm)
            nrm = nrm.reshape(-1, 3)
            uvd = None
            if uvs:
                uvd = np.empty(len(me.loops) * 2, np.float32)
                me.uv_layers[0].data.foreach_get('uv', uvd)
                uvd = uvd.reshape(-1, 2)
            col = me.color_attributes.active_color if len(me.color_attributes) else None
            cdata = None
            if col:
                cdata = np.empty(len(col.data) * 4, np.float32)
                col.data.foreach_get('color', cdata)
                cdata = (cdata.reshape(-1, 4), col.domain, col.name)
            uvl = bm.loops.layers.uv.get('UVMap') or (bm.loops.layers.uv.new('UVMap') if uvs else None)
            cl = None
            if cdata:
                cl = bm.loops.layers.float_color.get(cdata[2]) or bm.loops.layers.float_color.new(cdata[2])
            nl = bm.loops.layers.float_vector['mm_normal']
            vs = [bm.verts.new(v.co) for v in me.vertices]
            for p in me.polygons:
                try:
                    f = bm.faces.new([vs[i] for i in p.vertices])
                except ValueError:        # the same face twice
                    continue
                f.smooth = p.use_smooth
                f.material_index = remap[min(p.material_index, len(remap) - 1)]
                for l, li in zip(f.loops, p.loop_indices):
                    l[nl] = nrm[li]
                    if uvs:
                        l[uvl].uv = uvd[li]
                    if cdata:
                        l[cl] = cdata[0][li if cdata[1] == 'CORNER' else p.vertices[li - p.loop_start]]
    except Exception:
        bm.free()
        raise
    finally:
        for _, me in metas:
            bpy.data.meshes.remove(me)
    co = np.array([v.co for v in bm.verts])
    if not np.isfinite(co).all():
        bm.free()
        raise MimicError("This model has broken points (not a number). Clean it up first")
    lo, hi = co.min(0), co.max(0)
    size = hi - lo
    if size.max() < 1e-6 or np.sort(size)[1] < 1e-6 or size[2] < size.max() * .004:
        bm.free()
        raise MimicError("This object is too flat to get a mouth. Give it some height, or turn it upright")
    base = Vector(((lo[0] + hi[0]) / 2, (lo[1] + hi[1]) / 2, lo[2]))
    bmesh.ops.translate(bm, verts=bm.verts, vec=-base)
    return bm, mats, base, turn, size


# ---------------------------------------------------------------- where does the mouth go
class Mouth:
    pass


def smile_fn(m):
    def f(x, y):
        x, y = np.asarray(x, float), np.asarray(y, float)
        back = smooth((m.yback - y) / (m.d * .75))
        return m.h + m.smile * (np.clip(np.abs(x - m.xc) / (m.w * .5), 0, 1.3) ** 2 - .35) * back
    return f


def find_mouth(co, tris, bvh, opt):
    H = co[:, 2].max()
    eps = H * 1e-6
    if opt.auto_height:
        # a good mouth has a big closed opening and room for teeth above and below it
        best, h, fill, slack = -1, H * .55, 0, 1
        wide = np.ptp(co[:, 0]) * np.ptp(co[:, 1])

        def rate(ks):
            nonlocal best, h, fill, slack
            for k in ks:
                v = co.copy()
                v[:, 2] -= H * k
                s = shape.Slice(shape.slice_segments(v, tris, eps), 70)
                if not s.ok:
                    continue
                s.largest()
                room = []
                for x, y in s.points(24):
                    r = []
                    for sg in (1, -1):
                        hit = bvh.ray_cast(Vector((x, y, H * k)), Vector((0, 0, sg)))
                        # nothing above, like in a cup, is room as well
                        r.append(hit[3] if hit[0] is not None else H * (1 - k if sg > 0 else k))
                    room.append(min(r))
                a = s.area()
                whole = min(1, s.solid() / .6)      # an open cabinet gives a U, and a U is no mouth
                score = min(a / wide, .8) * whole * (.25 + min(1, np.mean(room) / (.22 * min(H, math.sqrt(a))))) * (1 - 1.1 * abs(k - .6))
                if score > best:
                    best, h, fill, slack = score, H * k, a / wide * whole, np.mean(room) / math.sqrt(a)
        rate((.34, .42, .5, .58, .66, .74, .82))
        if fill < .35 or slack < .05:
            # only legs, posts or open sides there, or right under a surface: try the middle of every board, seat and table top as well
            z = np.unique(np.round(co[:, 2] / H * 500)) / 500
            gap = np.diff(z)
            pick = np.argsort(-gap)[:40]
            near = 1 if fill < .35 else .27     # the height was good, only too close to a surface: stay in that part of the prop
            rate([k for k in ((z[i] + z[i + 1]) / 2 for i in sorted(pick) if gap[i] > .006) if abs(k - h / H) < near])
    else:
        h = H * opt.height
    v = co.copy()
    v[:, 2] -= h
    s = shape.Slice(shape.slice_segments(v, tris, eps))
    if not s.ok:
        raise MimicError("No room for a mouth at this height. Move the Mouth Height slider")
    s.largest()
    c = s.contour(math.sqrt(s.area()) * .03)
    if c is None:
        raise MimicError("No room for a mouth at this height. Move the Mouth Height slider")
    m = Mouth()
    m.q = q = DETAIL[opt.detail]
    m.H, m.h = H, h
    m.w, m.d = np.ptp(c[:, 0]), np.ptp(c[:, 1])
    m.xc, m.yback, m.yfront = (c[:, 0].min() + c[:, 0].max()) / 2, c[:, 1].max(), c[:, 1].min()
    m.S = min(math.sqrt(s.area()) * 1.05, 1.3 * H, 1.6 * m.w, 2.2 * m.d)
    m.smile = opt.smile * min(.22 * m.w, .45 * min(h, H - h))
    m.f = smile_fn(m)
    # the outline again, now along the smiling cut itself. In a thin board the smile has to stay flat
    want = m.smile
    for part in (1, .5, .25, .1, 0):
        m.smile = want * part
        v = co.copy()
        v[:, 2] -= m.f(v[:, 0], v[:, 1])
        s2 = shape.Slice(shape.slice_segments(v, tris, eps))
        if s2.ok and s2.largest().area() > .8 * s.area():
            s = s2
            break
    m.slice = s
    thin = s.area() < .02 * np.ptp(co[:, 0]) * np.ptp(co[:, 1]) and s.solid() < .5      # like the frame of glasses
    if thin or m.S < .06 * max(H, np.ptp(co[:, 0]), np.ptp(co[:, 1])):
        raise MimicError("Too thin here for a mouth you can see. Move the Mouth Height slider, or turn the prop")
    m.lip = .028 * m.S * opt.lips
    # flat, wide props have a long outline: a limit on the points keeps them light
    rim = 2 * (m.w + m.d) * .9
    step = max(m.S, rim / 5) * q['line']
    m.outline = s.contour(step)
    m.inner = s.contour(step * 1.2, inset=.02 * m.S)
    m.grid = max(m.S, .75 * math.sqrt(s.area())) * q['gum']
    if m.inner is None or m.outline is None:
        raise MimicError("No room for a mouth at this height. Move the Mouth Height slider")
    return m


def cut(bm, m):
    """Split along the smile. Returns (lower verts, upper verts)."""
    tag = bm.verts.layers.int.new('mm_up')      # before anything is stored: a new layer moves the points
    size = m.S / m.q['cut']
    m.skin = (0, None)
    for _ in range(6):
        co = np.array([v.co for v in bm.verts])
        g = co[:, 2] - m.f(co[:, 0], co[:, 1])
        bm.verts.index_update()
        long = []
        # only faces the cut goes through, or could touch because a straight edge can't follow the curve
        faces = list(bm.faces)
        idx = np.array([v.index for f in faces for v in f.verts])
        at = np.concatenate([[0], np.cumsum([len(f.verts) for f in faces])[:-1]]).astype(int)

        def span(a):
            return np.minimum.reduceat(a[idx], at), np.maximum.reduceat(a[idx], at)
        (lo, hi), (x0, x1), (y0, y1) = span(g), span(co[:, 0]), span(co[:, 1])
        sag = abs(m.smile) * (((x1 - x0) / m.w) ** 2 + ((y1 - y0) / m.d) ** 2)
        for i in np.flatnonzero((lo <= sag) & (hi >= -sag)).tolist():
            long += [e for e in faces[i].edges if e.calc_length() > size]
        long = list(set(long))
        if not long or len(bm.faces) > 400_000 or m.smile == 0:
            break
        faces = [f for f in {f for e in long for f in e.link_faces} if len(f.verts) > 3]
        if faces:
            bmesh.ops.triangulate(bm, faces=faces)
        bmesh.ops.subdivide_edges(bm, edges=[e for e in long if e.is_valid], cuts=1, use_grid_fill=False)
        bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4])
    lab = sort_faces(bm, m)
    eps = m.H * 1e-6

    def warp(sg):
        co = np.array([v.co for v in bm.verts])
        z = co[:, 2] + sg * (m.f(co[:, 0], co[:, 1]))
        for v, zz in zip(bm.verts, z):
            v.co.z = zz
    warp(-1)
    low = list(bm.verts) + list(bm.edges) + list(bm.faces)
    dup = bmesh.ops.duplicate(bm, geom=low)['geom']
    for g in dup:
        if isinstance(g, bmesh.types.BMVert):
            g[tag] = 1
    bmesh.ops.delete(bm, geom=[f for f in bm.faces if f[lab] == 1 - f.verts[0][tag]], context='FACES')
    for side in (0, 1):
        fs = [f for f in bm.faces if f[lab] == CUT and f.verts[0][tag] == side]
        geom = list({v for f in fs for v in f.verts}) + list({e for f in fs for e in f.edges}) + fs
        bmesh.ops.bisect_plane(bm, geom=geom, dist=eps, plane_co=(0, 0, 0), plane_no=(0, 0, 1))
        # new points on the cut belong to the side their faces are on
        if side:
            for f in bm.faces:
                if f[lab] == CUT and any(v[tag] == 1 for v in f.verts):
                    for v in f.verts:
                        v[tag] = 1
    bmesh.ops.delete(bm, geom=[f for f in bm.faces if f[lab] == CUT and (f.calc_center_median().z > 0) != bool(f.verts[0][tag])], context='FACES')
    if not any(v[tag] == 0 for v in bm.verts) or not any(v[tag] == 1 for v in bm.verts):
        raise MimicError("The mouth ended up outside the model. Move the Mouth Height slider")
    if m.beside:
        close_cuts(bm, m, tag, eps)
    warp(1)
    bm.faces.layers.int.remove(bm.faces.layers.int['mm_lab'])
    return tag


LOW, UP, CUT = 0, 1, 2


def join(n, a, b):
    """Groups of numbers below n, connected by the pairs a-b. Returns the lowest member for each."""
    g = np.arange(n)
    while len(a):
        x, y = g[a], g[b]
        k = x != y
        if not k.any():
            break
        a, b, x, y = a[k], b[k], x[k], y[k]
        np.minimum.at(g, np.maximum(x, y), np.minimum(x, y))
        while True:
            h = g[g]
            if (h == g).all():
                break
            g = h
    return g


def sort_faces(bm, m):
    """Which half gets each face: LOW, UP, or CUT in two.
    A handle, sleeve or spout next to the mouth stays whole on the half it hangs on, when it hangs on only one."""
    lab = bm.faces.layers.int.new('mm_lab')
    bm.verts.index_update()
    co = np.array([v.co for v in bm.verts])
    g = co[:, 2] - m.f(co[:, 0], co[:, 1])
    side = np.where(np.abs(g) < m.H * 1e-6, 0, np.sign(g)).astype(int)
    faces = list(bm.faces)
    fv = [[v.index for v in f.verts] for f in faces]
    sl, gl = side.tolist(), g.tolist()
    cross, out = [], []
    for i, vs in enumerate(fv):
        q = [sl[v] for v in vs]
        a, b = min(q), max(q)
        out.append(CUT if a < 0 < b else UP if b > 0 else LOW)
        if a < 0 < b:
            cross.append(i)
    if cross:
        f = max((faces[i] for i in cross), key=lambda f: f.calc_area())
        uv = bm.loops.layers.uv.get('UVMap')
        m.skin = (f.material_index, tuple(f.loops[0][uv].uv) if uv else None)
    m.beside = False
    spots = []
    for i in cross:
        vs, p = fv[i], []
        for a, b in zip(vs, vs[1:] + vs[:1]):
            if sl[a] * sl[b] < 0:
                t = gl[a] / (gl[a] - gl[b])
                p.append(co[a] * (1 - t) + co[b] * t)
            elif not sl[a]:
                p.append(co[a])
        spots.append(np.mean(p, 0)[:2])
    main = m.slice.near(np.array(spots), 3) if spots else np.ones(0, bool)
    if not main.all():
        m.beside = True
        # pieces that hang together on one side of the cut
        key = np.round(co / (m.H * 2e-5)).astype(np.int64)
        _, w = np.unique(shape.one_key(np.column_stack([key, side >= 0])), return_inverse=True)
        a, b = [], []
        for i, vs in enumerate(fv):
            for u, v in zip(vs, vs[1:] + vs[:1]):
                if sl[u] * sl[v] > 0:
                    a.append(u)
                    b.append(v)
        n = w.max() + 1
        piece = join(n, w[np.array(a, int)], w[np.array(b, int)])
        # loose parts that touch each other count as one
        tri = np.array([(vs[0], vs[k], vs[k + 1]) for vs in fv for k in range(1, len(vs) - 1)])
        # a point of each face below and above the cut, or -1
        own = np.array([[next((v for v in vs if sl[v] == q), -1) for q in (-1, 1)] for vs in fv for _ in range(len(vs) - 2)])
        if len(tri):
            cell = np.ptp(co, axis=0).max() / 120
            pt, idx = shape.scatter(co, tri, cell * .7)
            above = (pt[:, 2] > m.f(pt[:, 0], pt[:, 1])).astype(int)
            of = own[idx, above]
            pt, above, of = pt[of >= 0], above[of >= 0], of[of >= 0]
            k = np.column_stack([np.floor((pt - co.min(0)) / cell).astype(np.int64), above])
            both = np.unique(shape.one_key(k) * n + piece[w[of]])
            bx, pc = both // n, both % n
            same = bx[1:] == bx[:-1]
            g2 = join(n, pc[1:][same], pc[:-1][same])
            piece = g2[piece]
        half = {}
        links = []
        for i, mn in zip(cross, main):
            lo = {piece[w[v]] for v in fv[i] if sl[v] < 0}
            hi = {piece[w[v]] for v in fv[i] if sl[v] > 0}
            if mn:
                half.update({p: LOW for p in lo})
                half.update({p: UP for p in hi})
            else:
                links += [(p, q) for p in lo for q in hi]
        links = list(set(links))
        for v in np.flatnonzero(co[:, 2] < .01 * m.H).tolist():     # what stands on the floor stays there
            half.setdefault(piece[w[v]], LOW)
        moved = True
        while moved:
            moved = False
            for p, q in links:
                for x, y in ((p, q), (q, p)):
                    if x in half and y not in half:
                        half[y] = half[x]
                        moved = True
        for p, q in links:              # hangs on nothing, like another letter of a word
            half.setdefault(p, LOW)
            half.setdefault(q, LOW)
        for i, vs in enumerate(fv):
            got = {half[p] for p in {piece[w[v]] for v in vs if sl[v]} if p in half}
            if out[i] == CUT:
                if len(got) == 1:
                    out[i] = got.pop()
            elif got:
                out[i] = got.pop()
    for f, k in zip(faces, out):
        f[lab] = k
    return lab


def close_cuts(bm, m, tag, eps):
    """Something next to the mouth that had to be cut anyway, like the handle of a mug, gets a solid end."""
    uv = bm.loops.layers.uv.get('UVMap')
    nl = bm.loops.layers.float_vector['mm_normal']
    es = [e for e in bm.edges if len(e.link_faces) == 1 and all(abs(v.co.z) < eps * 4 and not v[tag] for v in e.verts)]
    if not es:
        return
    mid = np.array([((e.verts[0].co + e.verts[1].co) / 2)[:2] for e in es])
    es = [e for e, k in zip(es, m.slice.near(mid, 3)) if not k]
    if not es:
        return
    pts, seg, look = [], [], []
    for e in es:
        l = e.link_loops[0]
        for v in e.verts:
            pts.append(Vector(v.co[:2]))
            look.append((l.face.material_index, l[uv].uv.copy() if uv else None))
        seg.append((len(pts) - 2, len(pts) - 1))
    vo, _, fo, ov, *_ = delaunay_2d_cdt(pts, seg, [], 3, m.S * 1e-5)
    for side in (0, 1):
        vs = [bm.verts.new((p[0], p[1], 0)) for p in vo]
        for v in vs:
            v[tag] = side
        for q in fo:
            f = bm.faces.new([vs[i] for i in (q if not side else q[::-1])])
            src = next((o for i in q for o in ov[i]), 0)
            f.material_index = look[src][0]
            for l, i in zip(f.loops, q if not side else q[::-1]):
                l[nl] = (0, 0, -1 if side else 1)
                if uv:
                    l[uv].uv = look[ov[i][0] if ov[i] else src][1]
        for v in vs:
            if not v.link_faces:
                bm.verts.remove(v)


# ---------------------------------------------------------------- new parts
class Parts:
    """Collects new geometry: points, faces, material, bone weights."""

    def __init__(self):
        self.v, self.f, self.w, self.n = [], [], [], 0

    def add(self, verts, faces, mat, weights):
        """weights: a bone name, or a list with a dict per point. mat: a number or a list per face."""
        o = self.n
        verts = np.asarray(verts, float)
        self.v.append(verts)
        mats = mat if isinstance(mat, (list, tuple, np.ndarray)) else [mat] * len(faces)
        self.f += [(tuple(i + o for i in f), k) for f, k in zip(faces, mats)]
        self.w += [{weights: 1.0}] * len(verts) if isinstance(weights, str) else weights
        self.n += len(verts)


def tube_faces(rows, ring, closed_rows=False, flip=False):
    out = []
    for i in range(rows if closed_rows else rows - 1):
        j = (i + 1) % rows
        for k in range(ring):
            l = (k + 1) % ring
            q = (i * ring + k, i * ring + l, j * ring + l, j * ring + k)
            out.append(q[::-1] if flip else q)
    return out


GUM, THROAT, TEETH, TONG, WHITE, IRIS, PUPIL, LID = range(8)
SKIN = -1                                # the prop's own material


def depth_at(bvh, m, pts, sg):
    """How far you can go up or down from the cut before leaving the model."""
    out = np.zeros(len(pts))
    z = m.f(pts[:, 0], pts[:, 1])
    for i, (p, zz) in enumerate(zip(pts, z)):
        hit = bvh.ray_cast(Vector((p[0], p[1], zz + sg * m.H * 1e-4)), Vector((0, 0, sg)))
        out[i] = hit[3] if hit[0] is not None else 0
    return out


def clear_inside(bm, m, bvh):
    """Legs and planks that end inside the prop would stick into the open mouth. Take them out, but only what nobody could see."""
    def reaching(faces):
        """The faces that come into the hollow of the mouth, with their half (-1 or 1)."""
        if not faces:
            return []
        c = np.array([f.calc_center_median() for f in faces])
        ids = np.flatnonzero(np.abs(c[:, 2] - m.f(c[:, 0], c[:, 1])) < m.S)
        ids = ids[shape.inside(m.inner, c[ids, :2])] if len(ids) else ids
        ids = ids[shape.dist_to(m.inner, c[ids, :2]) > .03 * m.S] if len(ids) else ids
        if not len(ids):
            return []
        vs = [[v.co[:] for v in faces[i].verts] for i in ids]
        n = np.array([len(q) for q in vs])
        p = np.array([v for q in vs for v in q])
        d = p[:, 2] - m.f(p[:, 0], p[:, 1])
        at = np.concatenate([[0], np.cumsum(n)[:-1]])
        away, up = np.minimum.reduceat(np.abs(d), at), np.add.reduceat(d, at) > 0
        deep = np.zeros(len(ids))
        for sg in (-1, 1):
            pv, dep, _ = m.room[sg]
            for k in np.array_split(np.flatnonzero(up == (sg > 0)), max(1, len(ids) // 2000)):
                if len(k):
                    deep[k] = dep[((pv[None] - c[ids[k], None, :2]) ** 2).sum(2).argmin(1)]
        ok = away <= deep + .01 * m.S
        return [(faces[i], 1 if u else -1) for i, u in zip(ids[ok], up[ok])]

    def hidden(f, spots):
        f.normal_update()
        return not any(bvh.ray_cast(q + n * m.S * 1e-4, w)[0] is None for w in LOOK for n in (f.normal, -f.normal) if w.dot(n) > 0 for q in spots)

    def sort(found):
        """Split into faces nobody can see and faces that have to stay."""
        gone, stay, crowd = [], [], {}
        for f, sg in found:
            p = f.calc_center_median()
            if max(e.calc_length() for e in f.edges) < .04 * m.S:       # many small ones: look at a few for each spot
                crowd.setdefault((sg, *(int(q // (m.S / 15)) for q in p)), []).append((f, sg))
            elif hidden(f, [p] + [p.lerp(v.co, .8) for v in f.verts]):
                gone.append(f)
            else:
                stay.append((f, sg))
        for group in crowd.values():
            step = max(1, len(group) // 4)
            if all(hidden(f, [f.calc_center_median()]) for f, _ in group[::step]):
                gone += [f for f, _ in group]
            else:
                stay += group
        return gone, stay
    total = len(bm.faces)
    gone, stay = sort(reaching(list(bm.faces)))
    # a leg that starts inside and comes out at the other end: split it just past the gums, and look again at the inner end
    for sg in (-1, 1):
        fs = [f for f, q in stay if q == sg]
        if not fs or len(fs) > 5000:
            continue
        pv, dep, _ = m.room[sg]
        z = m.f(pv[:, 0], pv[:, 1]) + sg * dep
        z = (z.max() if sg > 0 else z.min()) + sg * .012 * m.S
        fs = [f for f in fs if min(v.co.z for v in f.verts) < z < max(v.co.z for v in f.verts)]
        if fs:
            geom = list({v for f in fs for v in f.verts}) + list({e for f in fs for e in f.edges}) + fs
            new = bmesh.ops.bisect_plane(bm, geom=geom, dist=m.H * 1e-6, plane_co=(0, 0, float(z)), plane_no=(0, 0, 1))['geom']
            gone += sort(reaching([f for f in new if isinstance(f, bmesh.types.BMFace) and (f.calc_center_median().z - z) * sg < 0]))[0]
    if gone and len(gone) < total * .5:
        bmesh.ops.delete(bm, geom=list(set(gone)), context='FACES')


# 160 directions, spread evenly
LOOK = [Vector((math.sqrt(1 - z * z) * math.cos(2.39996 * i), math.sqrt(1 - z * z) * math.sin(2.39996 * i), z)) for i in range(160) for z in (1 - (2 * i + 1) / 160,)]


def grow_mouth(P, m, bvh, opt, rng):
    c = m.inner
    n = len(c)
    # points inside the outline for a clean gum surface
    step = m.grid
    gx, gy = np.meshgrid(np.arange(c[:, 0].min(), c[:, 0].max(), step), np.arange(c[:, 1].min(), c[:, 1].max(), step), indexing='ij')
    gx = gx + (np.arange(gx.shape[1]) % 2) * step * .5
    g = np.stack([gx.ravel(), gy.ravel()], 1)
    g = g[shape.inside(c, g)]
    if len(g):
        g = g[shape.dist_to(c, g) > step * .6]
    reach = max(.24 * min(m.w, m.d), step * .8)
    ring = shape.resample(c - shape.normals2(c) * reach, step)      # clean edge between gums and throat
    ring = ring[shape.inside(c, ring)]
    if len(ring):
        ring = ring[shape.dist_to(c, ring) > reach * .97]
    if len(ring) and len(g):
        g = g[np.min(np.linalg.norm(g[:, None] - ring[None], axis=2), axis=1) > step * .7]
    pts = np.vstack([c, g, ring])
    vo, _, fo, *_ = delaunay_2d_cdt([Vector(p) for p in pts], [], [list(range(n))], 1, step * 1e-3)
    pv = np.array([[p[0], p[1]] for p in vo])
    e = shape.dist_to(c, pv)
    m.room = {}
    fo = [tuple(f) for f in fo if len(f) >= 3]
    nb = [set() for _ in pv]
    for f in fo:
        for a, b in zip(f, f[1:] + f[:1]):
            nb[a].add(b)
            nb[b].add(a)
    for sg, bone in ((-1, 'body'), (1, 'jaw')):
        room = depth_at(bvh, m, pv, sg)
        dep = np.minimum(.42 * m.S * opt.mouth_depth * smooth(e / (reach * 1.35)), .6 * room)
        for _ in range(3):              # soften, but never deeper than there is room
            avg = np.array([np.mean(dep[list(k)]) if k else d for k, d in zip(nb, dep)])
            dep = np.minimum(dep * .4 + avg * .6, .7 * room) * (e > step * .2)
        # just off the cut, but never through a thin top
        z = m.f(pv[:, 0], pv[:, 1]) + sg * (dep + np.where(room > 0, np.minimum(m.lip * .2, .2 * room), m.lip * .2))
        mats = [THROAT if np.mean(e[list(f)]) > reach * 1.02 else GUM for f in fo]
        # the ring of flesh follows the gums
        P.add(np.column_stack([pv, z]), [f if sg < 0 else f[::-1] for f in fo], mats, 'gum_low' if sg < 0 else 'gum_up')
        m.room[sg] = (pv, dep, room)
        if np.mean(room[e > step * .2] == 0) > .3:
            # an open cup or box: from above you see its own bottom, not the back of the gums
            z = m.f(pv[:, 0], pv[:, 1]) + sg * (np.maximum(dep + m.lip * .2, m.lip) + .012 * m.S)
            P.add(np.column_stack([pv, z]), [f if sg > 0 else f[::-1] for f in fo], SKIN, 'gum_low' if sg < 0 else 'gum_up')
    q = pv[int(np.argmax(e))]            # the spot with most room around it
    m.core = (float(q[0]), float(q[1]), float(m.f(q[0], q[1])))
    # lips
    o = m.outline
    nrm = shape.normals2(o)
    k = m.q['lip']
    wob = 1 + .16 * np.sin(np.arange(len(o)) * 2 * math.pi * max(3, round(len(o) / 9)) / len(o)) + rng.uniform(-.1, .1, len(o))
    r = m.lip * wob
    mid = o - nrm * (r * .25)[:, None]
    a = np.arange(k) * 2 * math.pi / k
    for sg, bone in ((-1, 'gum_low'), (1, 'gum_up')):
        ring = np.empty((len(o), k, 3))
        ring[:, :, :2] = mid[:, None] + nrm[:, None] * (np.cos(a)[None] * r[:, None])[..., None]
        ring[:, :, 2] = (m.f(o[:, 0], o[:, 1]) + sg * r * .55)[:, None] + np.sin(a)[None] * r[:, None] * .9
        P.add(ring.reshape(-1, 3), tube_faces(len(o), k, True, flip=True), GUM, bone)
    # the skin at the back that stretches when the mouth opens
    web = o[:, 1] > m.yback - .42 * m.d
    if web.any() and not web.all():
        i0 = next(i for i in range(len(o)) if web[i] and not web[i - 1])
        idx = []
        while web[(i0 + len(idx)) % len(o)]:
            idx.append((i0 + len(idx)) % len(o))
        idx = np.array(idx)
        if len(idx) >= 3:
            b = o[idx]
            t = smooth(np.minimum(np.arange(len(idx)), np.arange(len(idx))[::-1]) / 4)
            z = m.f(b[:, 0], b[:, 1])
            rows, ws = [], []
            for q, inn in ((0, .03), (.25, .10), (.5, .14), (.75, .10), (1, .03)):
                p = b - nrm[idx] * (inn * m.S * (.35 + .65 * t))[:, None]
                rows.append(np.column_stack([p, z + (q - .5) * m.lip * .5]))
                ws += [{'gum_low': 1 - q, 'gum_up': q} if 0 < q < 1 else {'gum_up' if q else 'gum_low': 1.0}] * len(b)
            L = len(b)
            fs = [(i * L + j, i * L + j + 1, (i + 1) * L + j + 1, (i + 1) * L + j) for i in range(4) for j in range(L - 1)]
            P.add(np.vstack(rows), fs, GUM, ws)


def tooth(base, out, down, length, width, thick, curve, round_tip, fine):
    """A tooth from base in direction down (+1 up, -1 down), curling in."""
    k, rows = fine
    tan = np.array([-out[1], out[0]])
    vs = []
    a = np.arange(k) * 2 * math.pi / k
    for i in range(rows):
        t = i / rows
        s = (1 - t ** (3.2 if round_tip else 1.25)) if i else .92
        off = -curve * t * t * length
        c = base[:2] + out * off
        for q in a:
            p = c + tan * math.cos(q) * width * .5 * s + out * math.sin(q) * thick * .5 * s
            vs.append((p[0], p[1], base[2] + down * t * length))
    tip = base[:2] - out * curve * length
    vs.append((tip[0], tip[1], base[2] + down * length))
    fs = tube_faces(rows, k, flip=down < 0)
    top = (rows - 1) * k
    for q in range(k):
        f = (top + q, top + (q + 1) % k, rows * k)
        fs.append(f[::-1] if down < 0 else f)
    return vs, fs


def grow_teeth(P, m, bvh, opt, rng):
    if opt.teeth == 'NONE':
        return 0
    dens, wide, lng, curl, rnd = {'FANGS': (1, 1, 1, .16, False), 'SHARK': (.8, 1.25, .8, .02, False),
                                  'NEEDLE': (.55, .5, 1.25, .10, False), 'BLUNT': (1.15, 1.35, .6, .0, True)}[opt.teeth]
    o = m.outline
    nrm = shape.normals2(o)
    seg = np.linalg.norm(np.roll(o, -1, 0) - o, axis=1)
    s = np.concatenate([[0], np.cumsum(seg)])
    ok = (o[:, 1] < m.yback - .38 * m.d)
    if not ok.any():
        return 0
    wd = .085 * m.S * wide * opt.tooth_size ** .5
    gap = wd * 1.18 * dens / max(.2, opt.tooth_count)
    n = max(6, int(round(s[-1] / gap)))
    # start in the middle of the front so left and right match
    front = int(np.argmin(np.where(np.abs(o[:, 0] - m.xc) < .1 * m.w, o[:, 1], 1e9)))
    count = 0
    for sg in (1, -1):                   # 1: teeth of the upper jaw, pointing down
        opp = m.room[-sg]
        for i in range(n):
            pos = (s[front] + (i + (0 if sg > 0 else .5)) * s[-1] / n) % s[-1]
            j = min(int(np.searchsorted(s, pos, 'right')) - 1, len(o) - 1)
            f = (pos - s[j]) / max(seg[j], 1e-12)
            p = o[j] * (1 - f) + o[(j + 1) % len(o)] * f
            nn = nrm[j] * (1 - f) + nrm[(j + 1) % len(o)] * f
            nn /= max(np.linalg.norm(nn), 1e-9)
            if p[1] > m.yback - .38 * m.d:
                continue
            side = abs(p[0] - m.xc) / (m.w * .5)
            L = .23 * m.S * lng * opt.tooth_size * rng.uniform(.72, 1.1)
            if not rnd:
                L *= 1 + .55 * math.exp(-((side - (.62 if sg > 0 else .8)) / .16) ** 2) * (nn[1] < -.3)
            L *= .55 + .45 * smooth((m.yback - .38 * m.d - p[1]) / (.3 * m.d))
            if sg < 0 and opt.tongue and abs(p[0] - m.xc) < m.tw * .56 and p[1] < m.yback - .6 * m.d:
                continue                 # here lies the tongue
            b = p - nn * (m.lip * 1.0 + wd * .42)
            # with the mouth shut, a tooth has to fit in the jaw across from it
            near = np.argmin(((opp[0] - b) ** 2).sum(1))
            L = min(L, max(.8 * opp[2][near], .07 * m.S))
            zz = float(m.f(b[0], b[1])) + sg * m.lip * .9
            w = wd * rng.uniform(.85, 1.1)
            v, fc = tooth(np.array([b[0], b[1], zz]), nn, -sg, L + m.lip, w, w * (.75 if not rnd else .6), curl, rnd, m.q['tooth'])
            P.add(v, fc, TEETH, 'teeth_up' if sg > 0 else 'teeth_low')
            count += 1
    return count


def size_tongue(m, bvh, opt):
    """The tongue hangs over whatever sticks out below the mouth, and stops above the floor."""
    m.tw = min(.40 * m.w, .42 * m.S) * opt.tongue_size ** .3
    hang = .62 * m.S * opt.tongue_size
    ylip, m.floor = m.yfront, 0.0
    z0 = float(m.f(m.xc, m.yfront))
    for i in range(1, 25):
        z = z0 - hang * 1.1 * i / 24
        if z <= 0:
            break
        y = [h[0].y for h in (bvh.ray_cast(Vector((m.xc + q * m.tw, m.yfront - 20 * m.S, z)), Vector((0, 1, 0))) for q in (-.4, 0, .4)) if h[0] is not None]
        if y and min(y) < m.yfront - .30 * m.S:      # a seat, a saucer or a step: lie down above it
            m.floor = z + hang * 1.1 / 24
            break
        if y:
            ylip = min(ylip, min(y))
    m.ty = m.yback - .26 * m.d
    m.tlip = m.ty - ylip                  # the part that lies in the mouth
    m.tl = m.tlip + max(min(hang, .95 * (z0 - m.floor)), .16 * m.S)


def grow_tongue(P, m, opt):
    k, per = m.q['tongue']
    L = m.tl
    n = TONGUE * per + 1
    y0 = m.ty
    pv, _, room = m.room[-1]
    deep = room[int(np.argmin(((pv - (m.xc, y0)) ** 2).sum(1)))]
    z0 = float(m.f(m.xc, y0)) - min(.05 * m.S, .5 * deep)
    m.tz = z0
    vs, ws = [], []
    a = np.arange(k) * 2 * math.pi / k
    for i in range(n):
        t = i / (n - 1)
        w = m.tw * .5 * (.8 + .32 * math.sin(math.pi * min(t * 1.25, 1))) * (1 - smooth((t - .72) / .30) * .93)
        h = .034 * m.S * (1.25 - .75 * t)
        x = np.cos(a) * w
        z = np.sin(a) * h
        z = np.where(np.sin(a) > .2, z - h * .75 * np.exp(-(np.cos(a) / .28) ** 2), z)      # groove
        for q in range(k):
            vs.append((m.xc + x[q], y0 - L * t, z0 + z[q]))
        b = min(t * TONGUE, TONGUE - 1e-6)
        i0 = int(b)
        f = b - i0
        w1 = max(0, .5 - f) if i0 else 0
        w2 = max(0, f - .5) if i0 < TONGUE - 1 else 0
        d = {f'tongue_{i0 + 1}': 1 - w1 - w2}
        if w1:
            d[f'tongue_{i0}'] = w1
        if w2:
            d[f'tongue_{i0 + 2}'] = w2
        ws += [d] * k
    fs = tube_faces(n, k)
    fs.append(tuple(range((n - 1) * k, n * k)))
    P.add(vs, fs, TONG, ws)


def ball(r, rows=10, seg=16):
    """Sphere with its pole to -Y."""
    v = [(0, -r, 0)]
    for i in range(1, rows):
        t = math.pi * i / rows
        v += [(r * math.sin(t) * math.cos(a), -r * math.cos(t), r * math.sin(t) * math.sin(a)) for a in np.arange(seg) * 2 * math.pi / seg]
    v.append((0, r, 0))
    f = [(0, 1 + (k + 1) % seg, 1 + k)[::-1] for k in range(seg)]
    for i in range(rows - 2):
        for k in range(seg):
            l = (k + 1) % seg
            f.append((1 + i * seg + k, 1 + i * seg + l, 1 + (i + 1) * seg + l, 1 + (i + 1) * seg + k))
    e = len(v) - 1
    b = 1 + (rows - 2) * seg
    f += [(b + k, b + (k + 1) % seg, e) for k in range(seg)]
    return np.array(v), f


def disc(r, rx, rz, seg=20):
    """A flat patch on the front of the ball."""
    v = [(0, -r, 0)]
    for q in (.5, 1):
        for a in np.arange(seg) * 2 * math.pi / seg:
            x, z = rx * q * math.cos(a), rz * q * math.sin(a)
            v.append((x, -math.sqrt(max(r * r - x * x - z * z, 0)), z))
    f = [(0, 1 + k, 1 + (k + 1) % seg) for k in range(seg)]
    f += [(1 + k, 1 + seg + k, 1 + seg + (k + 1) % seg, 1 + (k + 1) % seg) for k in range(seg)]
    return np.array(v), f


def lid(r, up, na, nb):
    """Half a shell with a thick rim; closed when built, rotates open around X."""
    v, f = [], []
    for rr in (r * 1.17, r * 1.03):
        for i in range(nb + 1):
            b = math.pi * .5 * i / nb        # 0 at the rim, 90 degrees at the top
            for j in range(na + 1):
                a = math.pi * j / na         # from right to left around the front
                a = -.25 + a * (math.pi + .5) / math.pi
                x, y = math.cos(a) * math.cos(b), -math.sin(a) * math.cos(b)
                v.append((x * rr, y * rr, math.sin(b) * rr * (1 if up else -1)))
    w = na + 1
    o = w * (nb + 1)
    for i in range(nb):
        for j in range(na):
            q = (i * w + j, i * w + j + 1, (i + 1) * w + j + 1, (i + 1) * w + j)
            f.append(q if not up else q[::-1])
            f.append(tuple(o + c for c in (q[::-1] if not up else q)))
    for j in range(na):
        q = (j, j + 1, o + j + 1, o + j)
        f.append(q if up else q[::-1])
    return np.array(v), f


# where people look at a prop from
AHEAD = [Vector((x, -1, z)).normalized() for x in (-.35, 0, .35) for z in (0, .3)]


def place_eyes(m, co, up, bvh, opt, rng):
    """Eyes on the front of the upper half, or on top when the front is too low."""
    want = opt.eyes
    m.eyes = []
    if not want:
        return
    top = co[up][:, 2].max() if up.any() else m.H
    hu = top - m.h
    base = opt.eye_size * min(.115 * m.w, .2 * m.S)
    found = []

    def front(x, z, r):
        hit = bvh.ray_cast(Vector((x, m.yfront - m.S * 3, z)), Vector((0, 1, 0)))
        if hit[0] is None or hit[1].y > -.25 and abs(hit[1].y) < .25 or hit[0].y > m.yfront + .42 * m.d:
            return None
        # asleep, an eye sinks into the prop, but never so far that it comes out on the other side
        thru = bvh.ray_cast(hit[0] + Vector((0, m.S * 1e-3, 0)), Vector((0, 1, 0)))
        deep = min(.5 * r, .5 * thru[3]) if thru[0] is not None else .3 * r
        return np.array([x, hit[0].y + r * .30, z]), (0, deep - r * .30, 0)

    def above(x, r):
        for q in (.18, .28, .4, .55):
            hit = bvh.ray_cast(Vector((x, m.yfront + q * m.d, top + m.S)), Vector((0, 0, -1)))
            if hit[0] is not None and hit[0].z > m.h + min(m.lip, .4 * hu):
                thru = bvh.ray_cast(hit[0] - Vector((0, 0, m.S * 1e-3)), Vector((0, 0, -1)))
                deep = min(.5 * r, .5 * thru[3]) if thru[0] is not None else .3 * r
                # on a thin board the whole eye sits on top, or it would hang in the mouth
                lift = max(r * .45, r * 1.03 - .35 * thru[3]) if thru[0] is not None else r
                return np.array([x, hit[0].y, hit[0].z + lift]), (0, 0, -deep - lift)
        return None

    def free(p, r):
        return all(np.linalg.norm(p - q) > (r + s) * 1.22 for q, s, _ in found)
    def seen(p, r):
        """How much of an eye you can see from the front: behind a turret, a lens or a rim it is lost."""
        n = 0
        for dx, dz in ((0, 0), (-.6, 0), (.6, 0), (0, .6), (0, -.5)):
            q = Vector((p[0] + dx * r, p[1] - .85 * r, p[2] + dz * r))
            n += sum(bvh.ray_cast(q, w)[0] is None for w in AHEAD)
        return n / (5 * len(AHEAD))

    r = base
    low_z = m.h + m.lip * 1.6
    fits = min(r, .40 * hu)
    pairs = []
    if fits > .72 * r:
        z = max(m.h + .52 * hu, low_z + fits * 1.15) if hu < 1.2 * m.S else m.h + .45 * m.S
        for dx in (.23, .17, .30, .11):
            a, b = front(m.xc - dx * m.w, z, fits), front(m.xc + dx * m.w, z, fits)
            if a is not None and b is not None and abs(a[0][1] - b[0][1]) < .5 * m.S:
                pairs.append((a, b, fits))
    for dx in (.23, .16, .30, .1):
        a, b = above(m.xc - dx * m.w, base), above(m.xc + dx * m.w, base)
        if a is not None and b is not None and abs(a[0][2] - b[0][2]) < .4 * m.S:
            pairs.append((a, b, base))
    # the first pair you can see well, or else the one you see best
    pair, most = None, -1
    for a, b, q in pairs:
        see = min(seen(a[0], q), seen(b[0], q))
        if see > most + .15:
            pair, r, most = (a, b), q, see
        if see > .7:
            break
    if want == 1:
        x = m.xc
        R = min(base * 1.6, .42 * hu)
        p = front(x, m.h + .52 * hu if hu < 1.2 * m.S else m.h + .5 * m.S, R) if R > .6 * base else None
        if p is None:
            R = base * 1.4
            p = above(x, R)
        if p is not None:
            found.append((p[0], R, p[1]))
    elif pair:
        found += [(a[0], r, a[1]) for a in pair]
    tries = 0
    zmax = min(top, m.h + 1.1 * m.S)
    while len(found) < want and tries < 500:
        tries += 1
        rr = base * rng.uniform(.38, .75)
        x = m.xc + rng.uniform(-.45, .45) * m.w
        p = front(x, rng.uniform(low_z + rr, max(zmax - rr * .5, low_z + rr * 1.01)), rr) if rng.random() < .75 else above(x, rr)
        if p is not None and p[0][2] > low_z + rr * .8 and free(p[0], rr):
            found.append((p[0], rr, p[1]))
    m.eyes = found


def grow_eyes(P, m, opt):
    for i, (p, r, _) in enumerate(m.eyes, 1):
        v, f = ball(r, *m.q['ball'])
        P.add(v + p, f, WHITE, f'eye_{i}_ball')
        q = {'ROUND': (.30, .30), 'SLIT': (.13, .52), 'GOAT': (.50, .15)}[opt.pupil]
        v, f = disc(r * 1.012, r * .62, r * .62, m.q['disc'])
        P.add(v + p, f, IRIS, f'eye_{i}_ball')
        v, f = disc(r * 1.024, r * q[0], r * q[1], m.q['disc'])
        P.add(v + p, f, PUPIL, f'eye_{i}_ball')
        for up, bone in ((True, 'lid_up'), (False, 'lid_low')):
            v, f = lid(r, up, *m.q['lid'])
            P.add(v + p, f, LID, f'eye_{i}_{bone}')


# ---------------------------------------------------------------- materials
def plain_material(name, rgb, rough, glow=0, coat=0):
    mt = bpy.data.materials.new(name)
    if mt.node_tree is None:
        mt.use_nodes = True
    mt.diffuse_color = (*rgb, 1)
    b = next((n for n in mt.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'), None)
    if b:
        b.inputs['Base Color'].default_value = (*rgb, 1)
        b.inputs['Roughness'].default_value = rough
        if coat and 'Coat Weight' in b.inputs:
            b.inputs['Coat Weight'].default_value = coat
        if glow:
            b.inputs['Emission Color'].default_value = (*rgb, 1)
            b.inputs['Emission Strength'].default_value = glow
    return mt


def mimic_materials(style):
    gum, thr, tee, ton, iris, li = STYLES[style]
    out = []
    for name, rgb, ro, glow in (('Gums', gum, .28, 0), ('Throat', thr, .5, 0), ('Teeth', tee, .3, 0), ('Tongue', ton, .25, 0),
                                ('Eye White', (.88, .85, .76), .15, 0), ('Iris', iris, .2, .55), ('Pupil', (.004, .004, .004), .1, 0), ('Eyelid', li, .5, 0)):
        nm = f'Mimic {style.title()} {name}'
        old = bpy.data.materials.get(nm)
        mt = old if old else plain_material(nm, rgb, ro, glow)
        mt['mimic'] = 1                   # the export puts these together in one material
        out.append(mt)
    return out


# ---------------------------------------------------------------- all together
def bone_list(m, opt):
    """(name, parent, head, length). Every bone points to +Y, so its axes are the axes of the model."""
    s = m.S * .2
    hinge = (m.xc, m.yback, float(m.f(m.xc, m.yback)))
    mid = m.core
    out = [('root', None, (0, 0, 0), s * 1.5), ('body', 'root', (m.xc, (m.yback + m.yfront) / 2, 0), s),
           ('jaw', 'body', hinge, s), ('gum_low', 'body', mid, s * .6), ('gum_up', 'jaw', mid, s * .6),
           ('teeth_low', 'gum_low', mid, s * .4), ('teeth_up', 'gum_up', mid, s * .4)]
    if opt.tongue:
        for i in range(TONGUE):
            out.append((f'tongue_{i + 1}', f'tongue_{i}' if i else 'body', (m.xc, m.ty - m.tl * i / TONGUE, m.tz), s * .5))
    for i, (p, r, _) in enumerate(m.eyes, 1):
        e = f'eye_{i}'
        out += [(e, 'jaw', tuple(p), r), (e + '_ball', e, tuple(p), r * .7), (e + '_lid_up', e, tuple(p), r * .6), (e + '_lid_low', e, tuple(p), r * .5)]
    return out


def make_rig(context, name, bones, coll):
    arm = bpy.data.armatures.new(name)
    rig = bpy.data.objects.new(name, arm)
    coll.objects.link(rig)
    context.view_layer.objects.active = rig
    bpy.ops.object.select_all(action='DESELECT')
    rig.select_set(True)
    bpy.ops.object.mode_set(mode='EDIT')
    for n, par, head, ln in bones:
        b = arm.edit_bones.new(n)
        b.head = head
        b.tail = (head[0], head[1] + ln, head[2])
        b.roll = 0
        if par:
            b.parent = arm.edit_bones[par]
        b.use_deform = True
    bpy.ops.object.mode_set(mode='OBJECT')
    for pb in rig.pose.bones:
        pb.rotation_mode = 'XYZ'
    arm.display_type = 'STICK'
    rig.show_in_front = False
    return rig


def make_mimic(context, objects, opt, name=None):
    """Build one mimic from one prop (one or more objects). Returns (rig, info). The originals stay untouched."""
    objects = [o for o in objects if o.type in {'MESH', 'CURVE', 'SURFACE', 'FONT', 'META'}]
    if not objects:
        raise MimicError("Select a mesh object first")
    short = (name or objects[0].name)[:40]
    name = short + ' Mimic'
    rng = np.random.default_rng(opt.seed)
    bm, mats, base, turn, _ = collect(context, objects, opt.front)
    try:
        co = np.array([v.co for v in bm.verts])
        bm.verts.index_update()
        tris = np.array([[l.vert.index for l in t] for t in bm.calc_loop_triangles()])
        bvh = BVHTree.FromPolygons([Vector(c) for c in co], tris.tolist())
        m = find_mouth(co, tris, bvh, opt)
        size_tongue(m, bvh, opt)
        low = co[co[:, 2] < .04 * m.H]
        mid = (m.yback + m.yfront) / 2
        m.foot = (max(0, mid - low[:, 1].min()), max(0, low[:, 1].max() - mid), max(abs(low[:, 0] - m.xc)))
        up = co[:, 2] > m.f(co[:, 0], co[:, 1])
        place_eyes(m, co, up, bvh, opt, rng)
        tag = cut(bm, m)
        P = Parts()
        grow_mouth(P, m, bvh, opt, rng)
        clear_inside(bm, m, bvh)
        teeth = grow_teeth(P, m, bvh, opt, rng)
        if opt.tongue:
            grow_tongue(P, m, opt)
        grow_eyes(P, m, opt)
        bones = bone_list(m, opt)
        groups = {b[0]: i for i, b in enumerate(bones)}
        dl = bm.verts.layers.deform.verify()
        nl = bm.loops.layers.float_vector['mm_normal']
        uv = bm.loops.layers.uv.get('UVMap')
        for v in bm.verts:
            v[dl][groups['jaw' if v[tag] else 'body']] = 1.0
        prop_faces = len(bm.faces)
        allv = np.vstack(P.v)
        vs = [bm.verts.new(p) for p in allv]
        for v, w in zip(vs, P.w):
            for g, x in w.items():
                v[dl][groups[g]] = x
        new = []
        for f, k in P.f:
            if len(set(f)) < 3:
                continue
            nf = bm.faces.new([vs[i] for i in f])
            nf.smooth = True
            nf.material_index = len(mats) + k if k >= 0 else m.skin[0]
            if k < 0 and uv and m.skin[1]:
                for l in nf.loops:
                    l[uv].uv = m.skin[1]
            new.append(nf)
        for f in new:
            f.normal_update()
        for v in vs:
            v.normal_update()
        for f in new:
            for l in f.loops:
                l[nl] = l.vert.normal
        bm.verts.layers.int.remove(bm.verts.layers.int['mm_up'])
        me = bpy.data.meshes.new(name)
        bm.to_mesh(me)
    finally:
        bm.free()
    for mt in mats + mimic_materials(opt.style):
        me.materials.append(mt)
    att = me.attributes['mm_normal']
    nr = np.empty(len(me.loops) * 3, np.float32)
    att.data.foreach_get('vector', nr)
    me.attributes.remove(att)
    nr = nr.reshape(-1, 3)
    ln = np.linalg.norm(nr, axis=1, keepdims=True)
    nr = np.where(ln > 1e-6, nr / np.maximum(ln, 1e-9), 0)
    me.normals_split_custom_set(nr.tolist())
    coll = bpy.data.collections.new(name)
    context.scene.collection.children.link(coll)
    coll['mimic'] = 1
    rig = make_rig(context, name, bones, coll)
    ob = bpy.data.objects.new(name + ' Mesh', me)
    coll.objects.link(ob)
    for b in bones:
        ob.vertex_groups.new(name=b[0])
    ob.parent = rig
    md = ob.modifiers.new('Armature', 'ARMATURE')
    md.object = rig
    # back to the place and direction of the prop
    rig.matrix_world = turn.inverted() @ Matrix.Translation(base)
    m.open = min(math.degrees(math.atan2(.40 * m.S, m.d)), 26 if m.H - m.h < 1.5 * m.d else 20) * opt.opening
    rig['mimic'] = 1
    rig['mimic_mesh'] = ob.name
    rig['mimic_name'] = short
    rig['mimic_faces'] = prop_faces
    rig['mimic_tris'] = sum(len(p.vertices) - 2 for p in me.polygons)
    rig['mimic_place'] = [x for r in rig.matrix_world for x in r]
    rig['mimic_id'] = uuid.uuid4().hex
    m.weak = m.S < .28 * max(m.H, np.ptp(co[:, 0]), np.ptp(co[:, 1]))
    acts = clips.make_all(context, rig, m, opt, short)
    info = {'teeth': teeth, 'eyes': len(m.eyes), 'height': m.h / m.H, 'prop_faces': prop_faces, 'faces': len(me.polygons), 'tris': sum(len(p.vertices) - 2 for p in me.polygons), 'clips': [a.name for a in acts], 'mouth': m, 'mesh': ob, 'weak': bool(m.weak)}
    return rig, info
