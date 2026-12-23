"""Click Bind: protect separate parts.

In a character built from separate hard parts (helmet, arm, tunic), the shared voxel skin merges everything, so a hand
next to a big head would get weight from the head. Steps:
  1. find the parts of each object: merge vertices at the same position, then take connected pieces;
  2. a deforming bone belongs to the part that contains most of it;
  3. a part with its own bones only gets weight from those bones, plus a narrow blend at the joints with other parts;
  4. weight that falls away is filled in by distance to the allowed bones.
A part without bones follows the part it touches, or keeps the weights from the skin.
"""
import re

import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree

from .huid import stukken

# control bones (IK, pole, target) often lie inside a foot or hand but only steer other bones, so they never count
# as a part's own bone
from .hulp import STUUR  # noqa: E402,F401
BINNEN_DEEL = 0.6      # a bone belongs to a part if at least this share of its length lies inside
BINNEN_LEEG = 0.25     # ... or this share, if the part has no other bone
OVERGANG = 0.35        # radius of the blend at a joint, as a share of the bone length
MIN_PUNTEN = 8         # smaller parts get no bone of their own, but follow the part they touch
LOS = 0.12            # farther than this from its parent (share of the height): a loose control bone
BOOM = 0.3             # a second bone tree in a part counts from this share of the largest one's length
KLEIN = 0.08          # a loose piece smaller than this (share of the height) is a joint piece, not a cloak
VREEMD = 0.95          # a part without bones keeps the skin weights if this share of them lies on other parts
AANSLUIT = 0.03        # touching another part: within this share of the model height


def _delen(obj, hoogte):
    """Label per vertex: which separate part of this object (vertices at the same position count as one)."""
    me = obj.data
    n = len(me.vertices)
    co = np.zeros(n * 3, dtype=np.float64)
    me.vertices.foreach_get("co", co)
    co = co.reshape(-1, 3)
    mw = np.array(obj.matrix_world)
    w = co @ mw[:3, :3].T + mw[:3, 3]
    sleutel = np.round(w / max(hoogte * 1e-5, 1e-7)).astype(np.int64)
    _, eerste = np.unique(sleutel, axis=0, return_inverse=True)
    eerste = eerste.reshape(-1)
    e = np.zeros(len(me.edges) * 2, dtype=np.int32)
    me.edges.foreach_get("vertices", e)
    e = e.reshape(-1, 2)
    # same position: connect each vertex to the first vertex there
    vertegenw = np.full(eerste.max() + 1, -1, dtype=np.int64)
    for i, k in enumerate(eerste.tolist()):
        if vertegenw[k] < 0:
            vertegenw[k] = i
    extra = np.stack([np.arange(n), vertegenw[eerste]], axis=1)
    extra = extra[extra[:, 0] != extra[:, 1]]
    randen = np.concatenate([e, extra]) if len(extra) else e
    return stukken(n, randen), w


RICHTINGEN = [Vector(v) for v in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))]


def _binnen(boom, p, maxd):
    """Inside a part: the nearest face points away from the point, and the part surrounds the point in at least 5 of
    6 directions. An open strip of hair or cloth encloses nothing, an arm with an open shoulder does."""
    loc, nrm, _i, d = boom.find_nearest(p, maxd)
    if loc is None or (p - loc).dot(nrm) >= 0:
        return False
    raak = sum(boom.ray_cast(p, r, maxd)[0] is not None for r in RICHTINGEN)
    return raak >= 5


def bescherm(objs, arm, botten, Ws, hoogte, auto=False):
    """Ws: list of (N x B) weights per object, in the order of botten (bones). Returns (new weights, report)."""
    mw = arm.matrix_world
    bones = [arm.data.bones[nm] for nm in botten]
    kop = [mw @ b.head_local for b in bones]
    staart = [mw @ b.tail_local for b in bones]
    lengte = np.array([max((s - k).length, 1e-6) for k, s in zip(kop, staart)])
    monsters = [[k.lerp(s, t) for t in (0.1, 0.3, 0.5, 0.7, 0.9)] for k, s in zip(kop, staart)]

    delen = []  # (object index, vertex indices, BVH tree, min, max)
    labels = []
    for oi, obj in enumerate(objs):
        lab, w = _delen(obj, hoogte)
        labels.append((lab, w))
        me = obj.data
        for k in np.unique(lab):
            idx = np.flatnonzero(lab == k)
            ins = set(idx.tolist())
            tris = [tuple(p.vertices) for p in me.polygons if p.vertices[0] in ins]
            if not tris:
                continue
            delen.append((oi, idx, BVHTree.FromPolygons([Vector(x) for x in w], tris, all_triangles=False),
                          w[idx].min(axis=0), w[idx].max(axis=0)))

    # each bone goes to the part that contains most of it. A loose bone, far from its parent (IK and control bones
    # under the root), is handled separately
    naam_j = {nm: j for j, nm in enumerate(botten)}
    ouder_van = lambda j: naam_j.get(bones[j].parent.name) if bones[j].parent else None  # noqa: E731
    eigen = {}  # part index -> set of bone indices
    twijfel = []  # (bone, part) for bones that are only partly inside
    for j in range(len(botten)):
        if STUUR.search(botten[j]):
            continue
        p = bones[j].parent
        los = False
        if p is not None:
            ph, pt = np.array((mw @ p.head_local)[:]), np.array((mw @ p.tail_local)[:])
            los = _segafstand(np.array([kop[j][:]]), ph, pt)[0] > LOS * hoogte
        beste, bf = None, 0.0
        for di, (_oi, idx, boom, lo, hi) in enumerate(delen):
            if len(idx) < MIN_PUNTEN:
                continue
            f = sum(bool(np.all(np.array(p[:]) >= lo) and np.all(np.array(p[:]) <= hi)) and _binnen(boom, p, hoogte)
                    for p in monsters[j]) / len(monsters[j])
            if f > bf:
                beste, bf = di, f
        if los:
            # a loose bone only gets a part that has no other bone, such as an IK foot in its own foot piece
            if beste is not None and bf >= BINNEN_DEEL:
                twijfel.append((j, beste))
        elif beste is not None and bf >= BINNEN_DEEL:
            eigen.setdefault(beste, set()).add(j)
        elif beste is not None and bf >= BINNEN_LEEG:
            twijfel.append((j, beste))
    # second round: a bone that is only partly inside a part gets that part if it has no bone yet, for example a
    # forearm piece. Auto decides on the strict result above, so a sleeve does not turn a continuous character into
    # one with separate parts
    streng = {di: set(B) for di, B in eigen.items()}
    for j, di in twijfel:
        if di not in eigen:
            eigen[di] = {j}
    # third round: a part without a bone gets a free bone whose head lies in it, such as an IK foot bone that points
    # up through the ankle
    vrij = set(range(len(botten))) - {j for B in eigen.values() for j in B}
    for j in sorted(vrij):
        if STUUR.search(botten[j]):
            continue
        p = kop[j]
        for di, (_oi, idx, boom, lo, hi) in enumerate(delen):
            if di in eigen or len(idx) < MIN_PUNTEN:
                continue
            if np.all(np.array(p[:]) >= lo) and np.all(np.array(p[:]) <= hi) and _binnen(boom, p, hoogte):
                eigen[di] = {j}
                break

    modulair = _modulair(arm, botten, {j: di for di, B in streng.items() for j in B}, hoogte)
    if auto and not modulair:  # Auto leaves this model alone
        return [W.copy() for W in Ws], {"delen": len(delen), "delen_met_botten": len(eigen), "modulair": False,
                                        "delen_aangesloten": 0, "punten_beperkt": 0, "indeling": []}

    # keep only the main bone tree(s) per part: bones connected through their parents inside the part. A much smaller
    # second tree (control bones next to the real leg) is dropped
    for di in list(eigen):
        B = eigen[di]
        boom_van = {}
        for j in B:
            w0 = j
            while ouder_van(w0) in B:
                w0 = ouder_van(w0)
            boom_van[j] = w0
        totaal = {}
        for j, w0 in boom_van.items():
            totaal[w0] = totaal.get(w0, 0) + lengte[j]
        grens = BOOM * max(totaal.values())
        eigen[di] = {j for j in B if totaal[boom_van[j]] >= grens}


    # a part without its own bone (finger, belt, buckle) follows the part with bones it touches in the same object
    rapport_aan = 0
    met = list(eigen)
    eigen_rest = {}
    diepte = []
    for b in bones:
        d, x = 0, b.parent
        while x is not None:
            d, x = d + 1, x.parent
        diepte.append(d)
    for di, (oi, idx, _boom, _lo, _hi) in enumerate(delen):
        if di in eigen:
            continue
        _lab, w = labels[oi]
        steek = w[idx[:: max(1, len(idx) // 40)]]
        raak = AANSLUIT * hoogte
        eigen_obj, ander_obj = [], []
        for dj in met:
            boom = delen[dj][2]
            # choose the part that most points touch, not a single contact: a jacket that touches the arm at the
            # shoulder but lies along the torso belongs to the torso
            ds = [boom.find_nearest(Vector(p), 4 * raak)[3] for p in steek]
            ds = np.array([4 * raak if x is None else x for x in ds])
            n = int((ds < raak).sum())
            if n > 0:
                (eigen_obj if delen[dj][0] == oi else ander_obj).append((n, -float(ds.mean()), dj))
        beste = None
        if eigen_obj:                      # a part in the same object comes first
            beste = max(eigen_obj)[2]
        elif ander_obj:
            # a separate object without bones (cape, cloak) against torso and arms hangs on the torso: use only the
            # common parent bone of all touching parts, and the bones above it
            paden = []
            for _n, _d, dj in ander_obj:
                for j in eigen[dj]:
                    pad, x = [], bones[j]
                    while x is not None:
                        if x.name in naam_j:
                            pad.append(naam_j[x.name])
                        x = x.parent
                    paden.append(pad)
            samen = set(paden[0]).intersection(*paden[1:])
            pts = w[idx]
            geraakt = [dj for _n, _d, dj in ander_obj]
            gewricht = any(ouder_van(j) in eigen[dk] for dj in geraakt for dk in geraakt if dj != dk for j in eigen[dj])
            if gewricht and float(np.max(np.ptp(pts, axis=0))) < KLEIN * hoogte:
                # a small loose piece between a part and its child part (a ball at the knee or elbow) bends with both
                eigen_rest[di] = set().union(*(eigen[dj] for _n, _d, dj in ander_obj))
                rapport_aan += 1
            elif samen:
                stam = max(samen, key=lambda j: diepte[j])
                eigen_rest[di] = {j for j in samen if diepte[j] <= diepte[stam] and not STUUR.search(botten[j])}
                rapport_aan += 1
            continue
        if beste is not None:
            eigen[di] = eigen[beste]
            rapport_aan += 1

    eigen.update({di: B for di, B in eigen_rest.items() if B})
    ouder = [naam_j.get(b.parent.name) if b.parent else None for b in bones]
    uit = [W.copy() for W in Ws]
    rapport = {"delen": len(delen), "delen_met_botten": len(met), "modulair": modulair, "delen_aangesloten": rapport_aan,
               "punten_beperkt": 0, "indeling": [sorted(botten[j] for j in eigen[d])[:6] for d in met][:12]}
    # bones that no part owns, such as an upper arm inside a wide sleeve, are not held back: weight is only removed
    # for a bone that clearly belongs to another part
    van_deel = {j for di in met for j in eigen[di]}
    vrije = [j for j in range(len(botten)) if j not in van_deel and not STUUR.search(botten[j])]
    for di, B in eigen.items():
        oi, idx = delen[di][:2]
        _lab, w = labels[oi]
        P = w[idx]
        A = np.zeros((len(idx), len(botten)), dtype=np.float32)
        A[:, sorted(B)] = 1
        A[:, vrije] = 1
        for j in range(len(botten)):
            if j in B:
                o = ouder[j]
                if o is not None and o not in B:       # root of the part: blend with the parent bone near the joint
                    d = np.linalg.norm(P - np.array(kop[j][:]), axis=1)
                    A[:, o] = np.maximum(A[:, o], np.clip(1 - d / (OVERGANG * lengte[j]), 0, 1))
            elif ouder[j] in B:                         # a child bone that leaves the part (arm out of the torso)
                d = np.linalg.norm(P - np.array(kop[j][:]), axis=1)
                A[:, j] = np.maximum(A[:, j], np.clip(1 - d / (OVERGANG * lengte[j]), 0, 1))
        Wd = uit[oi][idx] * A
        som = Wd.sum(axis=1)
        tekort = np.clip(1 - som, 0, 1)
        if di not in met and tekort.mean() > VREEMD:  # it touches that part, but the skin says it hangs elsewhere
            continue
        if (tekort > 1e-4).any():
            Bl = sorted(B)
            D = np.stack([_segafstand(P, np.array(kop[j][:]), np.array(staart[j][:])) for j in Bl], axis=1)
            G = 1.0 / np.maximum(D, 1e-4 * hoogte) ** 4
            G /= G.sum(axis=1, keepdims=True)
            Wd[:, Bl] += tekort[:, None] * G
        verschil = np.abs(Wd - uit[oi][idx]).sum(axis=1) > 1e-3
        rapport["punten_beperkt"] += int(verschil.sum())
        uit[oi][idx] = Wd
    return uit, rapport


def _modulair(arm, botten, deel_van, hoogte):
    """Is the character built from separate parts? Yes if an arm lies in another part than the torso it hangs on. A
    continuous skin has arm and chest in one part."""
    from .posecontrole import ledematen
    idx = {n: j for j, n in enumerate(botten)}
    for _s, kt in ledematen(arm, botten, hoogte)["arm"]:
        b0 = kt[0]
        armdeel = next((deel_van[idx[b.name]] for b in [b0] + sorted(b0.children_recursive, key=lambda x: len(x.parent_recursive))
                        if b.name in idx and idx[b.name] in deel_van), None)
        romp = next((deel_van[idx[b.name]] for b in b0.parent_recursive if b.name in idx and idx[b.name] in deel_van), None)
        if armdeel is not None and romp is not None and armdeel != romp:
            return True
    return False


def _segafstand(P, a, b):
    ab = b - a
    t = np.clip(((P - a) @ ab) / max(ab @ ab, 1e-12), 0, 1)
    return np.linalg.norm(P - (a + t[:, None] * ab), axis=1)
