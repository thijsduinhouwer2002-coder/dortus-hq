# SPDX-License-Identifier: GPL-3.0-or-later
"""Recognise which bone is which on any humanoid rig.

find() is pure Python and numpy. from_armature() is a thin wrapper for Blender.

How it works: every bone name is split into words. Each limb is then searched as a
chain (upper arm > forearm > hand), so that ambiguous words such as "arm", "leg" and
"shoulder" are settled by their place in the chain. Limbs that names cannot settle are
found by structure: mirrored pairs of branches, two to the ground and two to the sides.
"""
import itertools
import re
import unicodedata

import numpy as np

LIMB = {'arm': ('up', 'lo', 'ha'), 'leg': ('th', 'kn', 'fo')}
LABEL = dict(sho='shoulder', up='upper arm', lo='forearm', ha='hand', th='thigh', kn='shin', fo='foot')
SIDE = {'L': 'left', 'R': 'right'}
VRM = dict(sho='Shoulder', up='UpperArm', lo='LowerArm', ha='Hand', th='UpperLeg', kn='LowerLeg', fo='Foot')

# Joined body words -> cost. A low cost is a sure name, a high cost needs help from the chain.
WORDS = dict(
    up=dict(upperarm=0, uparm=0, armupper=0, armup=0, humerus=0, shldr=0, bicep=1, arm=1, shoulder=3),
    lo=dict(forearm=0, lowerarm=0, lowarm=0, armlower=0, armlow=0, elbow=0, ulna=1, radius=1, arm=4),
    ha=dict(hand=0, wrist=0, palm=2, arm=5),
    sho=dict(shoulder=0, clavicle=0, clav=0, collar=0, collarbone=0, shoulderblade=0, scapula=1),
    th=dict(thigh=0, upperleg=0, upleg=0, legupper=0, legup=0, femur=0, hip=2.5, leg=2),
    kn=dict(calf=0, shin=0, lowerleg=0, lowleg=0, leglower=0, leglow=0, knee=0, tibia=1, leg=2),
    fo=dict(foot=0, ankle=0, feet=1, leg=4))
BODY = set('upper up lower low fore arm leg hand wrist elbow shoulder clavicle clav collar blade scapula shldr '
           'humerus bicep ulna radius palm thigh femur hip hips pelvis calf shin knee tibia foot feet ankle '
           'spine chest torso abdomen waist body neck head skull center'.split()) | {'collarbone', 'bone'}
FILL = set('joint joints jnt def deform j bip biped bone bones bend stretch base main skeleton rig armature '
           'character mixamorig cc valve sk x m b bn rigify hero player avatar'.split())
# Extra bones that never carry a limb.
HELP = set('twist roll ik fk pole target tgt end tip nub helper aim sec hair skirt breast bust boob sleeve weapon '
           'slot handslot prop socket attach attachment corrective share control ctrl mch org tweak vis gun sword '
           'shield axe staff bow arrow cloth cape cloak coat ear eye jaw tail wing strap rope tongue butt glute '
           'belly backpack bag pocket helmet hat hood visor glasses hairpin ribbon tie scarf dummy parent cancel '
           'groove mouth lip brow lid lash cheek nose teeth face pivot offset swing null locator loc effector '
           'constraint spring collider phys physics jiggle bounce wire rib ribs ponytail bang bangs brace muscle '
           'footsteps prop1 trans virtual correctiveroot'.split())
# Real parts of the body that are not one of our bones.
PART = set('thumb index middle ring pinky pinkie little finger fingers fingerbase toe toes ball heel metacarpal '
           'carpal instep'.split())
VOCAB = sorted(BODY | HELP | PART | {'left', 'right', 'joint', 'bone', 'stretch', 'bend'}, key=len, reverse=True)
VOCAB = [w for w in VOCAB if len(w) > 1]
JAPANESE = [  # longest first where one contains another
    ('腰キャンセル', 'waist cancel'), ('キャンセル', 'cancel'), ('上半身', 'upper body'), ('下半身', 'lower body'),
    ('センター', 'center'), ('グルーブ', 'groove'), ('つま先', 'toe'), ('つまさき', 'toe'), ('爪先', 'toe'),
    ('足首', 'ankle'), ('足先', 'toe'), ('足の甲', 'instep'), ('手首', 'wrist'), ('手捩', 'twist'), ('腕捩', 'twist'),
    ('手捻', 'twist'), ('腕捻', 'twist'), ('捩', 'twist'), ('捻', 'twist'), ('親指', 'thumb'), ('人差指', 'index'),
    ('人差し指', 'index'), ('人指', 'index'), ('中指', 'middle'), ('薬指', 'ring'), ('小指', 'pinky'), ('指', 'finger'),
    ('ひじ', 'elbow'), ('ヒジ', 'elbow'), ('肘', 'elbow'), ('ひざ', 'knee'), ('ヒザ', 'knee'), ('膝', 'knee'),
    ('かかと', 'heel'), ('踵', 'heel'), ('前腕', 'forearm'), ('上腕', 'upperarm'), ('太もも', 'thigh'), ('すね', 'shin'),
    ('肩', 'shoulder'), ('腕', 'arm'), ('腰', 'waist'), ('頭', 'head'), ('首', 'neck'), ('髪', 'hair'), ('目', 'eye'),
    ('胸', 'chest'), ('乳', 'breast'), ('足', 'leg'), ('脚', 'leg'), ('手', 'hand'), ('親', 'parent'), ('操作', 'control'),
    ('先', 'tip'), ('補助', 'helper'), ('スカート', 'skirt'), ('袖', 'sleeve'), ('ダミー', 'dummy'), ('耳', 'ear'),
    ('舌', 'tongue'), ('左', 'left'), ('右', 'right')]


def _segment(w):
    """Split a glued lower case word ('lupperarm', 'handslot') into known words, or None."""
    def go(s):
        if not s:
            return []
        for v in VOCAB:
            if s.startswith(v):
                r = go(s[len(v):])
                if r is not None:
                    return [v] + r
        return None
    r = go(w)
    if r is None and len(w) > 3:
        if w[0] in 'lr':
            t = go(w[1:])
            if t and t[0] in BODY:
                r = [w[0]] + t
        if r is None and w[-1] in 'lr':
            t = go(w[:-1])
            if t and t[0] in BODY:
                r = t + [w[-1]]
    return r


def _tokens(name):
    """-> (words, number of a Blender '.001' suffix or 0)"""
    s = re.split(r'[:|]', unicodedata.normalize('NFKC', name))
    s = next((p for p in reversed(s) if p.strip()), '')
    m = re.search(r'\.(\d{3})$', s)
    dup = int(m.group(1)) if m else 0
    if m:
        s = s[:m.start()]
    for a, b in JAPANESE:
        if a in s:
            s = s.replace(a, ' ' + b + ' ')
    out = []
    for t in re.findall(r'[A-Z]+(?=[A-Z][a-z])|[A-Z]?[a-z]+|[A-Z]+|[^\W\d_A-Za-z]+', s):
        t = t.lower()
        if t in BODY or t in FILL or t in HELP or t in PART or len(t) == 1:
            out.append(t)
        else:
            out += _segment(t) or [t]
    if out[:2] == ['c', 'root'] or (s.startswith('c_') and len(out) > 1):
        out.append('control')  # Auto-Rig Pro controllers
    return out, dup


class _Name:
    def __init__(s, name):
        s.tok, s.dup = _tokens(name)
        l = any(t in ('l', 'left', 'lt', 'lft') for t in s.tok)
        r = any(t in ('r', 'right', 'rt', 'rgt') for t in s.tok)
        s.side = 'L' if l and not r else 'R' if r and not l else None
        s.words = [t for t in s.tok if t not in ('l', 'left', 'lt', 'lft', 'r', 'right', 'rt', 'rgt')]
        s.help = any(t in HELP for t in s.words)
        s.part = any(t in PART for t in s.words)
        s.isdef = 'def' in s.tok
        s.core = ''.join(t for t in s.words if t in BODY and t not in FILL)
        s.extra = 0.

    def finish(s, common):
        for t in s.words:
            if t not in BODY and t not in FILL and t not in HELP and t not in PART and t not in common:
                s.extra += .5 if t == 'c' else 3
        s.extra += .5 if s.dup else 0


class _Rig:
    def __init__(s, names, parents, heads, tails, vrm):
        s.names = list(names)
        s.n = len(s.names)
        s.par = [int(p) if p is not None else -1 for p in parents]
        s.H = np.asarray(heads, float).reshape(-1, 3)
        s.T = None if tails is None else np.asarray(tails, float).reshape(-1, 3)
        s.kids = [[] for _ in s.names]
        for i, p in enumerate(s.par):
            if p >= 0:
                s.kids[p].append(i)
        s.anc = []  # ancestors including the bone itself, from the bone to the root
        for i in range(s.n):
            a, q = [i], s.par[i]
            while q >= 0 and len(a) <= s.n:
                a.append(q)
                q = s.par[q]
            s.anc.append(a)
        s.aset = [set(a) for a in s.anc]
        s.N = [_Name(n) for n in s.names]
        count = {}
        for x in s.N:
            for t in set(x.words):
                count[t] = count.get(t, 0) + 1
        common = {t for t, c in count.items() if c > max(4, .4 * s.n)}
        for x in s.N:
            x.finish(common)
        s.defrig = 10 <= sum(x.isdef for x in s.N) < s.n - 5  # a rig with both deform bones and controls
        if s.defrig:
            for x in s.N:
                x.extra += 0 if x.isdef else 2
        s.ix = {n: i for i, n in reversed(list(enumerate(s.names)))}
        s.vrm = {k: s.ix[v] for k, v in (vrm or {}).items() if v in s.ix}
        ok = [i for i in range(s.n) if not s.N[i].help] or list(range(s.n))
        s.size = max(float(np.ptp(s.H[ok], axis=0).max()), 1e-9)
        s.zmin, s.zmax = float(s.H[ok, 2].min()), float(s.H[ok, 2].max())
        s.height = max(s.zmax - s.zmin, 1e-9)

    def under(s, a, b):
        """a is b or a descendant of b"""
        return b in s.aset[a]

    def between(s, low, high):
        """bones strictly between, from high to low"""
        a = s.anc[low]
        return a[1:a.index(high)][::-1]

    def common(s, bones):
        c = [q for q in s.anc[bones[0]] if all(q in s.aset[b] for b in bones[1:])]
        return c[0] if c else -1

    def dist(s, a, b):
        return float(np.linalg.norm(s.H[a] - s.H[b]))

    # ---------------------------------------------------------------- names
    def candidates(s, slot, side):
        key = SIDE[side] + VRM[slot]
        out = [(-10., s.vrm[key])] if key in s.vrm else []
        for i, x in enumerate(s.N):
            if x.side != side or x.help or x.part or s.vrm.get(key) == i:
                continue
            c = WORDS[slot].get(x.core)
            if c is not None:
                out.append((c + x.extra, i))
        return sorted(out)[:14]

    def chain(s, kind, side):
        """Cheapest chain of three by name. Missing bones are None."""
        slots = LIMB[kind]
        opts = [s.candidates(k, side) + [(20., None)] for k in slots]
        best = (1e9, (None,) * 3)
        for combo in itertools.product(*opts):
            cost = sum(c for c, _ in combo)
            b = [i for _, i in combo]
            if cost >= best[0]:
                continue
            have = [(k, i) for k, i in zip(slots, b) if i is not None]
            for (_, hi), (k, lo) in zip(have, have[1:]):
                if lo == hi:
                    cost = 1e9
                elif s.under(lo, hi):
                    cost += .3 * sum(not s.N[q].help for q in s.between(lo, hi))
                    if s.dist(lo, hi) < .01 * s.size:
                        cost += 5
                elif k == 'fo' and b[1] is not None and s.H[lo][2] < s.H[hi][2] and not s.under(hi, lo):
                    cost += 6  # a loose foot that an IK chain used to follow
                else:
                    cost = 1e9
            if cost < best[0]:
                best = (cost, tuple(b))
        return dict(zip(slots, best[1])), best[0]

    def mirror(s):
        """A function that gives the bone at the mirrored place, or None if the names have no left/right pairs."""
        by, pair = {}, {}
        for i, x in enumerate(s.N):
            if x.side:
                by.setdefault((tuple(x.words), re.sub(r'\D', '', s.names[i])), {})[x.side] = i
        d, mid = [], []
        for v in by.values():
            if len(v) == 2:
                pair[v['L']], pair[v['R']] = v['R'], v['L']
                d.append((s.H[v['L']] - s.H[v['R']]) * [1, 1, 0])
                mid.append((s.H[v['L']] + s.H[v['R']]) / 2)
        if len(d) < 3 or np.linalg.norm(np.sum(d, axis=0)) < .05 * s.size:
            return None
        ax = np.sum(d, axis=0)
        ax = ax / np.linalg.norm(ax)
        c = float(np.median(np.array(mid) @ ax))

        def of(i):
            if i in pair:
                return pair[i]
            P = s.H[i] - 2 * (float(s.H[i] @ ax) - c) * ax
            e = np.linalg.norm(s.H - P, axis=1)
            ok = [q for q in range(s.n) if e[q] < .03 * s.size and q not in pair and not s.N[q].help and q != i]
            return min(ok, key=lambda q: (abs(len(s.anc[q]) - len(s.anc[i])), e[q])) if ok else None
        return of

    # ------------------------------------------------------------ structure
    def subtree(s, a):
        out, todo = [], [a]
        while todo:
            q = todo.pop()
            if s.N[q].help:
                continue
            out.append(q)
            todo += s.kids[q]
        return out

    def path(s, a, b):
        return s.anc[b][:s.anc[b].index(a) + 1][::-1]

    def triple(s, path, kind):
        """The three joints on a path that look most like a limb."""
        P = s.H[path]
        step = np.linalg.norm(np.diff(P, axis=0), axis=1)
        total = max(step.sum(), 1e-9)
        n, best = len(path), (1e9, None)
        fork = None
        if kind == 'arm':
            fork = next((k for k in range(n - 1, 1, -1) if sum(len(s.subtree(c)) > 0 for c in s.kids[path[k]]) >= 3), None)
        for i, j, k in itertools.combinations(range(min(n, 14)), 3):
            if fork is not None and k != fork:
                continue
            a, b = np.linalg.norm(P[j] - P[i]), np.linalg.norm(P[k] - P[j])
            if min(a, b) < .04 * total:
                continue
            c = abs(a - b) / (a + b) + .1 * (k - i - 2)
            if kind == 'arm':
                c += 1 - (a + b) / total + .05 * i
                # a joint skipped early on the way to the elbow is the real shoulder joint, i is the collarbone
                if any(.05 < np.linalg.norm(P[q] - P[i]) / a < .45 for q in range(i + 1, j)):
                    c += .3
            else:
                drop = max(P[0][2] - P[:, 2].min(), 1e-9)
                c += .5 * (1 - (P[i][2] - P[k][2]) / drop) + max(0, (P[k][2] - P[:, 2].min()) / drop - .3) * 2
                v = P[k] - P[k - 1]
                c += np.hypot(v[0], v[1]) / max(np.linalg.norm(v), 1e-9)
            if c < best[0]:
                best = (c, (path[i], path[j], path[k]))
        return best[1]

    def pair(s, kind, legs=None):
        """Two mirrored branches as (chain, chain, path, path) or None."""
        S = s.height
        best = (0, None)
        top = None
        if legs:
            top = max(s.H[c[0]][2] for c in legs)
        for c in range(-1, s.n):
            kids = s.kids[c] if c >= 0 else [i for i in range(s.n) if s.par[i] < 0]
            if len(kids) < 2 or (c >= 0 and s.N[c].help):
                continue
            info = []
            for a in kids:
                sub = s.subtree(a)
                if len(sub) < 3:
                    continue
                if legs and any(q in sub for ch in legs for q in ch):
                    continue
                if kind == 'leg':
                    e = min(sub, key=lambda q: s.H[q][2])
                    if s.H[e][2] > s.zmin + .15 * S or s.H[a][2] - s.H[e][2] < .15 * S:
                        continue
                    r = s.H[a][2] - s.H[e][2]
                else:
                    if top is not None and s.H[a][2] < top:
                        continue
                    run = {a: 0.}
                    for q in sub[1:]:
                        run[q] = run.get(s.par[q], 0.) + s.dist(q, s.par[q])
                    e = max(sub, key=lambda q: run.get(q, 0.))
                    r = run[e]
                    if r < .15 * S:
                        continue
                p = s.path(a, e)
                t = s.triple(p, kind)
                if t:
                    info.append((a, e, r, t, p, len(sub)))
            for A, B in itertools.combinations(info, 2):
                if abs(A[2] - B[2]) > .15 * max(A[2], B[2]) or abs(s.H[A[1]][2] - s.H[B[1]][2]) > .12 * S:
                    continue
                d = s.H[A[3][2]] - s.H[B[3][2]]
                if np.hypot(d[0], d[1]) < .04 * S:
                    continue
                if any(abs(s.H[x][2] - s.H[y][2]) > .1 * S for x, y in zip(A[3], B[3])):
                    continue
                score = A[2] + B[2]
                if kind == 'arm':
                    if min(A[5], B[5]) >= 9:  # fingers
                        score *= 1.5
                    if np.hypot(d[0], d[1]) < .1 * S:
                        score *= .3
                if score > best[0] * 1.02:
                    best = (score, (A[3], B[3], A[4], B[4]))
        return best[1]

    def facing(s, feet, knees, thighs):
        """Horizontal forward direction from the toes, or None."""
        f = np.zeros(3)
        for q in feet:
            sub = [b for b in s.subtree(q) if s.H[b][2] < s.H[q][2] + .03 * s.height]
            v = max((s.H[b] - s.H[q] for b in sub), key=lambda v: np.hypot(v[0], v[1]), default=np.zeros(3))
            if np.hypot(v[0], v[1]) < .015 * s.height and s.T is not None:
                v = s.T[q] - s.H[q]
            f += [v[0], v[1], 0]
        if np.linalg.norm(f) > .03 * s.height:
            return f / np.linalg.norm(f)
        f[:] = 0
        for t, k, a in zip(thighs, knees, feet):  # knees bend forward
            u = s.H[a] - s.H[t]
            v = s.H[k] - s.H[t]
            v = v - u * float(v @ u) / max(float(u @ u), 1e-12)
            f += [v[0], v[1], 0]
        if np.linalg.norm(f) > .01 * s.height:
            return f / np.linalg.norm(f)
        return None


def _limbs(r, problems):
    named = {k: {sd: r.chain(k, sd) for sd in 'LR'} for k in LIMB}
    got = {k: {sd: named[k][sd][0] for sd in 'LR'} for k in LIMB}
    # one side has a clear name and the other has not: copy the clear side to the mirrored bones
    of = None
    for k in LIMB:
        for good, bad in ('LR', 'RL'):
            if named[k][good][1] < 15 and named[k][bad][1] > named[k][good][1] + .25:
                of = of or r.mirror()
                new = {q: of(v) for q, v in got[k][good].items()} if of else {None: None}
                c = list(new.values())
                if None not in c and len(set(c)) == 3 and r.under(c[1], c[0]) and (
                        r.under(c[2], c[1]) or not r.under(*list(got[k][good].values())[:0:-1])):
                    got[k][bad] = new

    def full(k, sd):
        return None not in got[k][sd].values()

    def left_axis():
        v = np.zeros(3)
        for k in LIMB:
            a, b = (got[k][sd][LIMB[k][0]] for sd in 'LR')
            if a is not None and b is not None:
                v += r.H[a] - r.H[b]
        v[2] = 0
        n = np.linalg.norm(v)
        return v / n if n > .01 * r.size else None

    for kind in ('leg', 'arm'):
        if full(kind, 'L') and full(kind, 'R'):
            continue
        legs = None
        if kind == 'arm':
            legs = [tuple(got['leg'][sd].values()) for sd in 'LR' if full('leg', sd)] or None
        p = r.pair(kind, legs)
        if not p:
            continue
        A, B, pa, pb = p
        # which of the two is left: bones known by name, then side words, then the other limbs, then the toes
        vote = 0
        for ch, sg in ((pa, 1), (pb, -1)):
            for q in ch:
                known = [sd for sd in 'LR' if q in got[kind][sd].values()]
                sd = known[0] if known else r.N[q].side
                vote += {'L': sg, 'R': -sg}.get(sd, 0)
        if vote == 0:
            ax = left_axis()
            if ax is None:
                L = (A, B) if kind == 'leg' else legs
                f = r.facing([c[2] for c in L], [c[1] for c in L], [c[0] for c in L]) if L else None
                if f is None:
                    f = np.array([0, -1., 0])
                    problems.append('Could not tell front from back, so left and right may be swapped')
                ax = np.cross([0, 0, 1.], f)
            vote = float((r.H[A[0]] + r.H[A[2]] - r.H[B[0]] - r.H[B[2]]) @ ax)
        if vote < 0:
            A, B = B, A
        for sd, ch in (('L', A), ('R', B)):
            if full(kind, sd):
                continue
            named = {k: v for k, v in got[kind][sd].items() if v is not None}
            new = dict(zip(LIMB[kind], ch))
            if named and not all(new[k] == v for k, v in named.items()):
                merged = {**new, **named}
                c = [merged[k] for k in LIMB[kind]]
                if len(set(c)) < 3 or not (r.under(c[1], c[0]) and r.under(c[2], c[1])):
                    # keep the names unless they were only a weak guess
                    if len(named) > 1:
                        continue
                    merged = new
                new = merged
            got[kind][sd] = new
    return got


def _head(r, ups, ths):
    if 'head' in r.vrm:
        return r.vrm['head']
    limbs = [q for q in ups + ths if q is not None]
    c = []
    for i, x in enumerate(r.N):
        if x.core in ('head', 'skull') and not x.side and not x.help and not x.part \
                and not any(r.under(l, i) or r.under(i, l) for l in limbs) and (x.isdef or not r.defrig):
            c.append((x.extra, len(r.anc[i]), i))
    if c:
        return min(c)[2]
    # no name: climb from where the arms meet
    ups = [q for q in ups if q is not None]
    if len(ups) < 2:
        return None
    cur = r.common(ups)
    if cur < 0:
        return None
    spine = [i for i, x in enumerate(r.N) if x.core == 'spine' and not x.help and not x.side]
    if spine and all(r.N[i].dup or r.N[i].extra < 3 for i in spine):
        d = max(spine, key=lambda i: (r.N[i].isdef, r.H[i][2]))
        if (r.under(d, cur) or r.N[d].isdef) and d != cur and r.H[d][2] > max(r.H[u][2] for u in ups):
            return d
    ax = r.H[ups[0]] - r.H[ups[1]]
    ax = ax / max(np.linalg.norm(ax), 1e-9)
    mid = (r.H[ups[0]] + r.H[ups[1]]) / 2
    line = []
    while True:
        k = [q for q in r.kids[cur] if not r.N[q].help and not any(r.under(u, q) for u in ups + ths if u is not None)
             and abs(float((r.H[q] - mid) @ ax)) < .03 * r.height and r.H[q][2] > r.H[cur][2] - .01 * r.height
             and r.H[q][2] > mid[2] - .03 * r.height]
        if not k or (line and len(r.kids[cur]) >= 3):
            break
        cur = max(k, key=lambda q: (max(r.H[b][2] for b in r.subtree(q)), len(r.subtree(q))))
        line.append(cur)
    if not line:
        return None
    if len(line) < 3 or len(r.kids[line[-1]]) >= 3:
        return line[-1]
    return line[-2]


def find(names, parents, heads, tails=None, vrm=None):
    """Return (map, problems). See the module text. problems is empty when the rig is usable."""
    empty = dict(hips=None, spine=[], neck=None, head=None,
                 **{sd + k: None for sd in 'LR' for k in ('sho', 'up', 'lo', 'ha', 'th', 'kn', 'fo')})
    if len(names) == 0:
        return empty, ['This armature has no bones']
    r = _Rig(names, parents, heads, tails, vrm)
    problems = []
    got = _limbs(r, problems)
    M = dict(empty)
    for kind in LIMB:
        for sd in 'LR':
            for k, v in got[kind][sd].items():
                M[sd + k] = v
                if v is None:
                    problems.append('No %s %s bone found' % (SIDE[sd], LABEL[k]))
    ups, ths = [M['Lup'], M['Rup']], [M['Lth'], M['Rth']]

    # shoulders: a bone between the trunk and the upper arm
    for sd, other in ('LR', 'RL'):
        u, o = M[sd + 'up'], M[other + 'up']
        if u is None:
            continue
        trunk = r.common([u, o]) if o is not None else -1
        line = [q for q in (r.between(u, trunk) if trunk >= 0 else r.anc[u][1:][::-1])]
        c = r.vrm.get(SIDE[sd] + VRM['sho'])
        if c is None:
            named = [(p, i) for p, i in r.candidates('sho', sd) if i in line or r.defrig]
            c = min(named)[1] if named else None
        if c is None and trunk >= 0:
            c = next((q for q in line if not r.N[q].help and r.N[q].side in (sd, None)), None)
        M[sd + 'sho'] = c if c != u and (c is None or r.under(u, c) or r.defrig) else None

    head = M['head'] = _head(r, ups, ths)
    if head is None:
        problems.append('No head bone found')

    # hips
    legs, arms = [q for q in ths if q is not None], [q for q in ups if q is not None]
    limbs = legs + ([head] if head is not None else arms)
    knee = [M[sd + 'kn'] for sd in 'LR' if M[sd + 'kn'] is not None]
    floor = r.zmin
    if legs and knee:
        floor = (min(r.H[q][2] for q in legs) + 2 * max(r.H[q][2] for q in knee)) / 3
    hips = r.vrm.get('hips')
    if hips is not None and limbs and not any(r.under(q, hips) for q in limbs):
        hips = None
    if hips is None and limbs:
        c = []
        for i, x in enumerate(r.N):
            if x.core in ('hips', 'hip', 'pelvis') and (x.isdef or not r.defrig) and not x.side and not x.help and i not in limbs + arms:
                loose = (not all(r.under(q, i) for q in legs)) + (head is not None and not r.under(head, i))
                if loose < 2:
                    c.append((x.extra + loose + (0 if x.core == 'hips' else .1), len(r.anc[i]), i))
        top = r.common(limbs)
        if top in limbs:
            top = r.par[top]
        if head is not None and (top < 0 or r.H[top][2] < floor):  # loose legs, or a root on the ground
            up = [q for q in r.anc[head][1:][::-1] if r.H[q][2] >= floor and (r.N[q].isdef or not r.defrig)]
            top = up[0] if up else top
        if top >= 0:
            c.append((1.6, 0, top))
        hips = min(c)[2] if c else None
    M['hips'] = hips
    if hips is None:
        problems.append('No hips bone found')

    # spine and neck: the bones on the way from the hips to the head
    if head is not None and hips is not None:
        start = hips if r.under(head, hips) else r.common([head, hips])
        line = r.path(start, head)[1:-1] if start >= 0 else r.anc[head][1:][::-1]
        if start != hips:
            line = [q for q in line if r.H[q][2] >= r.H[hips][2] - .02 * r.height]
        carry = [q for q in line if arms and all(r.under(a, q) for a in arms)]
        if not carry and arms:  # arms hang elsewhere: go by height
            carry = [q for q in line if r.H[q][2] < max(r.H[a][2] for a in arms)]
        neck = r.vrm.get('neck')
        if neck not in line:
            neck = next((q for q in line if r.N[q].core.startswith('neck') and not r.N[q].side), None)
        if neck is None:
            after = [q for q in line if carry and q not in carry and not r.N[q].help]
            neck = after[0] if after else None
        M['neck'] = neck
        spine = line[:line.index(neck)] if neck is not None else line
        spine = [q for q in spine if not r.N[q].help] or spine
        told = [r.vrm[k] for k in ('spine', 'chest', 'upperChest') if r.vrm.get(k) in spine]
        spine = told or [q for q in spine if q in carry] or spine
        M['spine'] = spine
        if not spine:
            problems.append('No spine bone found between the hips and the head')
        elif arms and not all(r.under(a, spine[-1]) for a in arms):
            if r.defrig:
                problems.append('This is a control rig: its arms do not follow the deform spine. '
                                'Use a copy with only the deform bones, or the rig before "Generate Rig"')
            else:
                problems.append('The arms are not connected to the spine')

    _verify(r, M, problems)
    out = {k: [r.names[i] for i in v] if isinstance(v, list) else None if v is None else r.names[v]
           for k, v in M.items()}
    return out, problems


def _verify(r, M, problems):
    H = r.H

    def have(*k):
        return all(M[q] is not None for q in k)
    used = [v for k, v in M.items() if k != 'spine' and v is not None] + M['spine']
    if len(set(used)) < len(used):
        problems.append('One bone was found for two body parts')
    ax = []
    for a in ('up', 'th'):
        if have('L' + a, 'R' + a):
            v = (H[M['L' + a]] - H[M['R' + a]]) * [1, 1, 0]
            if np.linalg.norm(v) < .005 * r.size:
                problems.append('The left and right %s are in the same place' % LABEL[a])
            else:
                ax.append(v / np.linalg.norm(v))
    if len(ax) == 2 and float(ax[0] @ ax[1]) < 0:
        problems.append('Left and right are swapped between the arms and the legs')
    if have('Lfo', 'Rfo', 'head'):
        feet = max(H[M['Lfo']][2], H[M['Rfo']][2])
        up = H[M['head']] - (H[M['Lfo']] + H[M['Rfo']]) / 2
        if feet > H[M['head']][2] or up[2] < .6 * np.linalg.norm(up):
            problems.append('The character is not standing upright in its rest pose')
        elif have('hips'):
            v = H[M['head']] - H[M['hips']]
            if v[2] < .5 * np.linalg.norm(v):
                problems.append('The body is not upright, this does not look like a two-legged character')
        if have('Lth', 'Rth') and min(H[M['Lth']][2], H[M['Rth']][2]) <= feet:
            problems.append('The legs do not point down in the rest pose')


# -------------------------------------------------------------------- Blender
# direct-only >
def _vrm_names(data):
    """The bone mapping of the VRM add-on for Blender (VRM 0 and VRM 1) as {'leftUpperArm': bone name}."""
    ext = getattr(data, 'vrm_addon_extension', None)
    if ext is None:
        return {}

    def bone(node):
        for a in ('bone_name', 'value'):  # 'value' in old versions of the add-on
            v = getattr(node, a, None)
            if isinstance(v, str) and v:
                return v
        return ''

    def one():
        hb = ext.vrm1.humanoid.human_bones
        keys = ['hips', 'spine', 'chest', 'upperChest', 'neck', 'head'] + [s + v for s in SIDE.values()
                                                                         for v in VRM.values()]
        out = {}
        for k in keys:
            h = getattr(hb, re.sub(r'([A-Z])', lambda m: '_' + m.group(1).lower(), k), None)
            if h is not None and bone(h.node):
                out[k] = bone(h.node)
        return out

    def zero():
        return {h.bone: bone(h.node) for h in ext.vrm0.humanoid.human_bones if h.bone and bone(h.node)}

    order = (zero, one) if str(getattr(ext, 'spec_version', '')).startswith('0') else (one, zero)
    for f in order:
        try:
            m = f()
        except (AttributeError, TypeError, ReferenceError):
            continue
        if len(m) >= 10:
            return m
    return {}


# < direct-only
def from_armature(obj):
    """find() for a Blender armature object, in the world space of its rest pose."""
    bones = sorted(obj.data.bones, key=lambda b: len(b.parent_recursive))  # parents first, order kept
    ix = {b.name: i for i, b in enumerate(bones)}
    m = obj.matrix_world
    args = [[b.name for b in bones], [ix[b.parent.name] if b.parent else -1 for b in bones],
            np.array([m @ b.head_local for b in bones]).reshape(-1, 3),
            np.array([m @ b.tail_local for b in bones]).reshape(-1, 3)]
    # direct-only >
    args.append(_vrm_names(obj.data))
    # < direct-only
    return find(*args)
