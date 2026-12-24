"""Click Bind: best of three. The own weights are ready first. Two other ways are worked out on temporary copies in the
scene, never on the user's meshes, and the way that stretches the character least in two test poses is kept:
  own    Click Bind's own weights (kern.py)
  copy   heat weighting on one closed voxel copy of everything together, sent back to the nearest point
  parts  heat weighting on every loose part by itself
A way that fails, leaves vertices empty or takes too long drops out. Then the own weights stay.
The test poses here are only used to choose. The pose check with its warnings (posecontrole.py) uses other poses."""
import time

import bpy
import numpy as np
from mathutils import Vector

from . import posecontrole as _pose
from . import skelet as _skelet
from .huid import DOEL_VLAKKEN, stukken

EIGEN, KOPIE, LOS = "own", "copy", "parts"
NAAM = {EIGEN: "Click Bind's own way", KOPIE: "one closed copy of the whole character", LOS: "every loose part by itself"}
TIJDELIJK = "cb_try"
MAX_SEC = 30.0          # a way that needs longer than this drops out (checked between steps, a step itself cannot stop)
MAX_STUKKEN = 2000      # more loose parts than this: weld first, still more: drop out
GROEP_STUKKEN, GROEP_PUNTEN = 60, 6000  # loose parts weighted in one go
FIJNHEID = 150          # voxel size of the closed copy = height / FIJNHEID
LEEG = 0.01             # a way with a larger share of vertices without weight drops out
MIN_DEEL = 0.25         # a way that gives a limb less than this share of the weight another way gives it drops out
HOEK_ARM, HOEK_ELLEBOOG, HOEK_BEEN = 60, 60, 35


class ValtAf(Exception):
    """This way does not work here. The text goes into the report, not to the user."""


# ---------------------------------------------------------------- the character as plain numbers
def _figuur(objs):
    """World points, faces, and edges plus seams (vertices at the same position belong together)."""
    P, F, E, n0 = [], [], [], 0
    for o in objs:
        me = o.data
        n = len(me.vertices)
        co = np.zeros(n * 3)
        me.vertices.foreach_get("co", co)
        mw = np.array(o.matrix_world)
        P.append(co.reshape(-1, 3) @ mw[:3, :3].T + mw[:3, 3])
        e = np.zeros(len(me.edges) * 2, dtype=np.int64)
        me.edges.foreach_get("vertices", e)
        E.append(e.reshape(-1, 2) + n0)
        F += [[i + n0 for i in p.vertices] for p in me.polygons]
        n0 += n
    P = np.concatenate(P)
    maat = max(float(np.ptp(P, axis=0).max()), 1e-9)
    _, eerste, terug = np.unique(np.round(P / (maat * 1e-5)).astype(np.int64), axis=0, return_index=True, return_inverse=True)
    naad = np.stack([np.arange(len(P)), eerste[terug.reshape(-1)]], axis=1)
    return P, F, np.concatenate(E + [naad[naad[:, 0] != naad[:, 1]]])


# ---------------------------------------------------------------- the two other ways
def _maak(P, F):
    me = bpy.data.meshes.new(TIJDELIJK)
    me.from_pydata(P.tolist(), [], F)
    me.update()
    o = bpy.data.objects.new(TIJDELIJK, me)
    bpy.context.scene.collection.objects.link(o)
    return o


def _opruimen(voor_o, voor_m):
    """Remove what was made here and nothing else: compared by identity with what existed before."""
    for o in [o for o in bpy.data.objects if o.as_pointer() not in voor_o]:
        bpy.data.objects.remove(o)
    for m in [m for m in bpy.data.meshes if m.as_pointer() not in voor_m]:
        bpy.data.meshes.remove(m)


def _heat(objs, arm, botten):
    """Blender's heat weighting on temporary objects. Returns a matrix (vertices x bones) per object."""
    from . import kern
    kern._alleen(arm, *objs)
    try:
        bpy.ops.object.parent_set(type="ARMATURE_AUTO")
    except RuntimeError as e:  # one part without a solution: that part stays empty, the rest is fine
        if "Bone Heat" not in str(e):
            raise
    kol, uit = {n: j for j, n in enumerate(botten)}, []
    for o in objs:
        idx = {g.index: kol[g.name] for g in o.vertex_groups if g.name in kol}
        W = np.zeros((len(o.data.vertices), len(botten)), dtype=np.float32)
        for i, vtx in enumerate(o.data.vertices):
            for g in vtx.groups:
                if g.group in idx:
                    W[i, idx[g.group]] = g.weight
        uit.append(W)
    return uit


def _dichte_kopie(P, F, arm, botten, klok):
    from . import kern
    o = _maak(P, F)
    v = max(float(np.ptp(P[:, 2])), 0.5 * float(np.ptp(P, axis=0).max())) / FIJNHEID
    opp = 0.5 * sum(p.area for p in o.data.polygons)
    while opp / (v * v) > DOEL_VLAKKEN:
        v *= 1.25
    kern._alleen(o)
    o.data.remesh_voxel_size = v
    if "FINISHED" not in bpy.ops.object.voxel_remesh() or not len(o.data.polygons):
        raise ValtAf("no closed copy")
    klok()
    W = _heat([o], arm, botten)[0]
    klok()
    return kern._overzetten(kern._boom(o, W), [Vector(p) for p in P.tolist()])[0]


def _verdeel(n, F):
    """[(vertices, faces with their own numbering)] per loose part, the largest first."""
    e = [(f[0], i) for f in F for i in f[1:]]
    lab = stukken(n, np.array(e, dtype=np.int64).reshape(-1, 2))
    per = {}
    for f in F:
        per.setdefault(int(lab[f[0]]), []).append(f)
    nieuw, uit = np.zeros(n, dtype=np.int64), []
    for fs in per.values():
        idx = np.unique(np.concatenate([np.array(f, dtype=np.int64) for f in fs]))
        nieuw[idx] = np.arange(len(idx))
        uit.append((idx, [nieuw[f].tolist() for f in fs]))
    return sorted(uit, key=lambda x: -len(x[0]))


def _las(P, F):
    """Vertices at (almost) the same position become one. Returns points, faces and the new number of each old vertex."""
    maat = max(float(np.ptp(P, axis=0).max()), 1e-9)
    _, eerste, terug = np.unique(np.round(P / (maat * 5e-5)).astype(np.int64), axis=0, return_index=True, return_inverse=True)
    terug = terug.reshape(-1)
    G, gezien = [], set()
    for f in F:
        g = list(dict.fromkeys(terug[f].tolist()))
        sleutel = tuple(sorted(g))
        if len(g) >= 3 and sleutel not in gezien:  # a face that collapsed or lies there twice adds nothing
            gezien.add(sleutel)
            G.append(g)
    return P[eerste], G, terug


def _losse_delen(P, F, arm, botten, klok):
    from . import kern
    beste = None
    for lassen in (False, True):  # as in the manual route: weld only if it does not work without
        Q, G, terug = _las(P, F) if lassen else (P, F, np.arange(len(P)))
        delen = _verdeel(len(Q), G)
        if not delen or len(delen) > MAX_STUKKEN:
            continue
        W = np.zeros((len(Q), len(botten)), dtype=np.float32)
        while delen:
            groep, punten = [], 0
            while delen and len(groep) < GROEP_STUKKEN and (not groep or punten + len(delen[0][0]) <= GROEP_PUNTEN):
                groep.append(delen.pop(0))
                punten += len(groep[-1][0])
            objs = [_maak(Q[idx], fs) for idx, fs in groep]
            for (idx, _fs), w in zip(groep, _heat(objs, arm, botten)):
                W[idx] = w
            for o in objs:
                kern._weg(o)
            klok()
        W = W[terug]
        leeg = float((W.sum(axis=1) <= 1e-6).mean())
        if beste is None or leeg < beste[0]:
            beste = leeg, W
        if leeg <= LEEG:
            break
    if beste is None:
        raise ValtAf("too many loose parts")
    return beste[1]


# ---------------------------------------------------------------- choose
def houdingen(arm, botten, hoogte):
    """[(name, {bone: rotation}, bones that must carry weight)]. Two poses that the pose check does not use: arms
    forward with bent elbows, and legs apart. A pose for a limb this rig does not have is left out."""
    arm = _skelet.beweegt_als(arm)
    mw = arm.matrix_world
    led, voor = _pose.ledematen(arm, botten, hoogte, gedeeld=True), _pose._voor(arm)
    links, op = Vector((0, 0, 1)).cross(voor), Vector((0, 0, 1))
    kop = lambda b: mw @ b.head_local  # noqa: E731
    onder = lambda bs: {c.name for b in bs for c in [b, *b.children_recursive]} & set(botten)  # noqa: E731
    uit = []
    armen, benen = [kt for _s, kt in led["arm"]], [kt for _s, kt in led["been"]]
    armen = _skelet.voorbij_schouder(armen, lambda b: _pose._hand(b, botten), hoogte, mw)
    if armen:
        eigen = {}
        for boven, el, *rest in armen:
            hand = rest[0] if rest else _pose._hand(el, botten)
            eigen[boven.name] = _pose._draai(kop(boven), kop(el), voor, HOEK_ARM)
            eigen[el.name] = _pose._draai(kop(el), kop(hand) if hand is not None else mw @ el.tail_local, op, HOEK_ELLEBOOG)
        uit.append(("arms forward", eigen, [onder([kt[0]]) for kt in armen]))
    if len(benen) > 1:
        mid = sum((kop(kt[0]) for kt in benen[1:]), kop(benen[0][0])) / len(benen)
        eigen = {}
        for dij, knie, *_voet in benen:
            d = kop(dij) - mid
            zij = 1 if d.x * links.x + d.y * links.y + d.z * links.z >= 0 else -1
            eigen[dij.name] = _pose._draai(kop(dij), kop(knie), links * zij, HOEK_BEEN)
        uit.append(("legs apart", eigen, [onder([kt[0]]) for kt in benen]))
    return uit


def rek(P, E, W, arm, botten, hoogte, hs):
    """Per pose: how much longer the worst edge or seam gets, as a share of the height."""
    arm = _skelet.beweegt_als(arm)
    H, l0 = np.concatenate([P, np.ones((len(P), 1))], axis=1), np.linalg.norm(P[E[:, 0]] - P[E[:, 1]], axis=1)
    som, uit = W.sum(axis=1, keepdims=True), []
    for _naam, eigen, _moet in hs:
        M = _pose._bot_matrices(arm, botten, eigen)
        Q = np.zeros_like(P)
        for j in np.flatnonzero(W.max(axis=0) > 0):
            Q += W[:, j:j + 1] * (H @ M[j].T)[:, :3]
        Q = np.where(som > 1e-6, Q / np.maximum(som, 1e-6), P)
        uit.append(float((np.linalg.norm(Q[E[:, 0]] - Q[E[:, 1]], axis=1) - l0).max(initial=0)) / hoogte)
    return uit


def _handen_houden(W, eigen, P, arm, botten, handen):
    """The own way gives each hand a finer skin, which keeps fingers apart. The other ways do not, and the test poses
    do not move fingers. So the own weights stay on the hands: the more a vertex belongs to the hand, the more."""
    idx = {n: j for j, n in enumerate(botten)}
    for naam, c, rad in handen:
        h = arm.data.bones[naam]
        kol = [idx[b.name] for b in [h, *h.children_recursive] if b.name in idx]
        d = np.linalg.norm(P - np.array(c[:]), axis=1)
        t = (np.clip((rad * 1.3 - d) / (rad * 0.3), 0, 1) * eigen[:, kol].sum(axis=1))[:, None]
        W = t * eigen + (1 - t) * W
    return W.astype(np.float32)


def beste(klaar, arm, botten, hoogte, handen=(), alles=False):
    """klaar: [(object, own weights)]. Returns the same list with the weights of the way that stretches least, and a
    report. handen: [(bone, middle, radius)] of the hands with a finer skin. alles: also put every matrix in the report."""
    from . import kern
    t0 = time.perf_counter()
    objs = [o for o, _ in klaar]
    eigen = np.concatenate([W for _, W in klaar])
    r = {"gekozen": EIGEN, "rek": {}, "sec": {}, "afgevallen": {}}
    hs = houdingen(arm, botten, hoogte)
    r["houdingen"] = [h[0] for h in hs]
    if not hs and not alles:  # no arms or legs found: nothing to choose with, so do not make the user wait
        r["afgevallen"] = {n: "no limbs found" for n in (KOPIE, LOS)}
        return klaar, r
    P, F, E = _figuur(objs)
    W = {EIGEN: eigen}
    voor_o, voor_m = {o.as_pointer() for o in bpy.data.objects}, {m.as_pointer() for m in bpy.data.meshes}
    for naam, doe in ((KOPIE, _dichte_kopie), (LOS, _losse_delen)):
        t = time.perf_counter()

        def klok():
            if time.perf_counter() - t > MAX_SEC:  # noqa: B023  used within this round only
                raise ValtAf("too slow")
        try:
            w = doe(P, F, arm, botten, klok)
            leeg = w.sum(axis=1) <= 1e-6
            if leeg.mean() > LEEG:
                raise ValtAf(f"{100 * leeg.mean():.1f}% of the vertices without weight")
            w = kern.beperk(w)
            w[leeg] = eigen[leeg]
            W[naam] = kern.beperk(_handen_houden(w, eigen, P, arm, botten, handen))
        except Exception as e:  # noqa: BLE001  a way that fails drops out
            r["afgevallen"][naam] = str(e)[:200] if isinstance(e, ValtAf) else f"{type(e).__name__}: {e}"[:200]
        finally:  # also when the user breaks it off
            _opruimen(voor_o, voor_m)
            r["sec"][naam] = round(time.perf_counter() - t, 2)
    per = {n: rek(P, E, w, arm, botten, hoogte, hs) for n, w in W.items()}
    r["rek_per_houding"] = {n: [round(x, 4) for x in v] for n, v in per.items()}
    r["rek"] = {n: round(max(v, default=0.0), 4) for n, v in per.items()}
    # an arm without weight does not move, so it does not stretch either: that is not a good way
    kol = [[botten.index(n) for n in s] for _h, _e, moet in hs for s in moet if s]
    draagt = {n: np.array([w[:, k].sum() for k in kol]) for n, w in W.items()}
    meest = np.max(list(draagt.values()), axis=0) if kol else 0
    goed = [n for n in W if hs and (not kol or (draagt[n] >= MIN_DEEL * meest).all())
            and (n != EIGEN or (eigen.sum(axis=1) <= 1e-6).mean() <= LEEG)]
    for n in W:
        if n not in goed and n != EIGEN:
            r["afgevallen"][n] = "a limb without weight"
    if goed:
        r["gekozen"] = min(goed, key=lambda n: max(per[n]))  # equal: the own way comes first
    r["goed"] = goed
    r["sec_totaal"] = round(time.perf_counter() - t0, 2)
    if alles:
        r["W"], r["P"], r["E"] = W, P, E
    if r["gekozen"] == EIGEN:
        return klaar, r
    grens = np.cumsum([len(w) for _, w in klaar])[:-1]
    return list(zip(objs, np.split(W[r["gekozen"]], grens))), r


def regel(r):
    """One line for the panel: which way won, in plain words. Empty if there was nothing to choose from."""
    goed, g = r.get("goed") or [], r.get("gekozen")
    if g is None:
        return ""
    if len(goed) < 2 and g == EIGEN:
        return f"Kept {NAAM[EIGEN]}"
    t = f"{r['rek'][g] * 100:.0f}% of the height"
    if g != EIGEN and EIGEN in goed:
        t += f", {NAAM[EIGEN]} {r['rek'][EIGEN] * 100:.0f}%"
    n = len(r["rek"])
    return f"Tried {n} ways and kept {NAAM[g]}: it stretched least in the test poses ({t})"
