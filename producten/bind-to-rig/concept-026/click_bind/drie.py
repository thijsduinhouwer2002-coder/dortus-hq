"""Click Bind: try three ways. The own weights are ready first. Two other ways are worked out on temporary copies in the
scene, never on the user's meshes:
  own    Click Bind's own weights (kern.py)
  copy   heat weighting on one closed voxel copy of everything together, sent back to the nearest point
  parts  heat weighting on every loose part by itself
A way drops out if it fails, leaves vertices empty, takes too long, or does not really bend a shoulder, elbow, hip or
knee: skin that stays behind does not stretch either. Of the ways that are left, the one that stretches the character
least in two test poses is used. If none is left, the own weights stay.
The test poses here are only used to choose. The pose check with its warnings (posecontrole.py) uses other poses."""
import time

import bpy
import numpy as np
from mathutils import Vector

from . import posecontrole as _pose
from . import skelet as _skelet
from .botten import _kanten
from .huid import DOEL_VLAKKEN, stukken

EIGEN, KOPIE, LOS = "own", "copy", "parts"
ZIN = {EIGEN: "Kept Click Bind's own way", KOPIE: "Used the weights from a temporary closed copy", LOS: "Used the weights of each loose part by itself"}
TIJDELIJK = "cb_try"
MAX_SEC = 30.0          # a way that needs longer than this drops out (checked between steps, a step itself cannot stop)
MAX_PUNTEN = 40000      # above this many vertices only the own way: the wait gets too long, and the other ways rarely help
GROOT = 20000           # from here the panel says that Blender will not respond for a while
MAX_DEEL = 25000        # one loose part with more vertices than this cannot be stopped halfway: drop out
MAX_STUKKEN = 2000      # more loose parts than this: weld first, still more: drop out
GROEP_STUKKEN, GROEP_PUNTEN = 60, 6000  # loose parts weighted in one go
FIJNHEID = 150          # voxel size of the closed copy = height / FIJNHEID
LEEG = 0.01             # a way with a larger share of vertices without weight drops out
KERN, MIN_KERN = 0.4, 4  # joints: of the vertices around a limb, this share closest to the bone counts, and at least so many
MIN_BOVEN = 0.35        # shoulder and hip: least share of the weight on the bones below (hand-made weights: 0.40 and up)
MIN_ONDER = 0.5         # elbow and knee (hand-made weights: 0.57 and up)
NAAST = 0.5             # and at least this share of what the best of the ways gives there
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
        if len(delen[0][0]) > MAX_DEEL:
            raise ValtAf("a loose part is too large")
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
    """[(name, {bone: rotation})]. Two poses that the pose check does not use: arms
    forward with bent elbows, and legs apart. A pose for a limb this rig does not have is left out."""
    arm = _skelet.beweegt_als(arm)
    mw = arm.matrix_world
    led, voor = _pose.ledematen(arm, botten, hoogte, gedeeld=True), _pose._voor(arm)
    links, op = Vector((0, 0, 1)).cross(voor), Vector((0, 0, 1))
    kop = lambda b: mw @ b.head_local  # noqa: E731
    uit = []
    armen, benen = [kt for _s, kt in led["arm"]], [kt for _s, kt in led["been"]]
    armen = _skelet.voorbij_schouder(armen, lambda b: _pose._hand(b, botten), hoogte, mw)
    if armen:
        eigen = {}
        for boven, el, *rest in armen:
            hand = rest[0] if rest else _pose._hand(el, botten)
            eigen[boven.name] = _pose._draai(kop(boven), kop(el), voor, HOEK_ARM)
            eigen[el.name] = _pose._draai(kop(el), kop(hand) if hand is not None else mw @ el.tail_local, op, HOEK_ELLEBOOG)
        uit.append(("arms forward", eigen))
    if len(benen) > 1:
        mid = sum((kop(kt[0]) for kt in benen[1:]), kop(benen[0][0])) / len(benen)
        eigen = {}
        for dij, knie, *_voet in benen:
            d = kop(dij) - mid
            zij = 1 if d.x * links.x + d.y * links.y + d.z * links.z >= 0 else -1
            eigen[dij.name] = _pose._draai(kop(dij), kop(knie), links * zij, HOEK_BEEN)
        uit.append(("legs apart", eigen))
    return uit


def _gewrichten(arm, botten, hoogte):
    """[(name, bone below the joint, next bone down the limb or None, least share)] for shoulders, elbows, hips and knees."""
    mw = arm.matrix_world
    led, uit = _pose.ledematen(arm, botten, hoogte, gedeeld=True), []
    armen = _skelet.voorbij_schouder([kt for _s, kt in led["arm"]], lambda b: _pose._hand(b, botten), hoogte, mw)
    for namen, kts in ((("shoulder", "elbow"), armen), (("hip", "knee"), [kt for _s, kt in led["been"]])):
        for boven, onder, *rest in kts:
            eind = rest[0] if rest else _pose._hand(onder, botten)
            uit.append((f"{namen[0]} {boven.name}", boven, onder, MIN_BOVEN))
            uit.append((f"{namen[1]} {onder.name}", onder, eind, MIN_ONDER))
    return uit


def gewrichtspunten(P, arm, botten, hoogte):
    """[(name, vertices, columns, least share)]. For each joint the vertices that surely belong to the limb below it: a
    bone of that piece is the nearest bone, they lie around the middle of the piece, and of those only the ones closest
    to the bone. So a coat, a belt or the torso next to a hip does not count. The columns are all bones that move along."""
    arm = _skelet.beweegt_als(arm)
    mw, idx = arm.matrix_world, {n: j for j, n in enumerate(botten)}
    plek = lambda p: np.array((mw @ p)[:])  # noqa: E731
    dichtst, bij = np.full(len(P), np.inf), np.full(len(P), -1)
    for n, j in idx.items():  # a bone runs to its children; the tail can point anywhere after an import
        b = arm.data.bones[n]
        k = plek(b.head_local)
        for s in [plek(c.head_local) for c in b.children if c.name in idx] or [plek(b.tail_local)]:
            t = np.clip((P - k) @ (s - k) / max(float((s - k) @ (s - k)), 1e-18), 0, 1)
            d = np.linalg.norm(P - k - t[:, None] * (s - k), axis=1)
            m = d < dichtst
            dichtst[m], bij[m] = d[m], j
    uit = []
    for naam, b, volgende, minst in _gewrichten(arm, botten, hoogte):
        onder = {c.name for c in [b, *b.children_recursive]} & set(idx)
        verder = {c.name for c in [volgende, *volgende.children_recursive]} if volgende is not None else set()
        k, s = plek(b.head_local), plek(volgende.head_local if volgende is not None else b.tail_local)
        t = (P - k) @ (s - k) / max(float((s - k) @ (s - k)), 1e-18)
        d = np.linalg.norm(P - k - t[:, None] * (s - k), axis=1)
        # a coarse model may only have vertices at the joints: then those at the lower end, whatever bone below is nearest
        for randen, wie in (((.3, .5, .7, .9), onder - verder), ((.5, 1.1), onder)):
            eigen = np.isin(bij, [idx[n] for n in wie])
            kies = [np.flatnonzero(eigen & (t >= a) & (t < z)) for a, z in zip(randen, randen[1:])]
            punten = np.concatenate([q[d[q] <= np.quantile(d[q], KERN)] for q in kies if len(q)] or [np.zeros(0, dtype=np.int64)])
            if len(punten) >= MIN_KERN:
                uit.append((naam, punten, [idx[n] for n in sorted(onder)], minst))
                break
    return uit


def buigt_niet(Ws, gewrichten):
    """{way: joints that do not really bend}. Ws: {way: weights}. A joint bends if the limb below it hangs on the bones
    below it: for a fixed share at least, and not much less than in the way that does it best."""
    deel = {n: [float(W[p][:, k].sum(axis=1).mean()) for _naam, p, k, _m in gewrichten] for n, W in Ws.items()}
    best = [max(x) for x in zip(*deel.values())]
    return {n: [f"{g[0]} {100 * x:.0f}%" for x, g, m in zip(d, gewrichten, best) if x < max(g[3], NAAST * m)] for n, d in deel.items()}, deel


def rek(P, E, W, arm, botten, hoogte, hs):
    """Per pose: how much longer the worst edge or seam gets, as a share of the height."""
    arm = _skelet.beweegt_als(arm)
    H, l0 = np.concatenate([P, np.ones((len(P), 1))], axis=1), np.linalg.norm(P[E[:, 0]] - P[E[:, 1]], axis=1)
    som, uit = W.sum(axis=1, keepdims=True), []
    for _naam, eigen in hs:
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


def _links_rechts(W, P, arm, botten):
    """Keep left and right apart, the same rule as in kern.py: a vertex clearly on one side gets no weight from bones on
    the other side, if some weight is left."""
    kant, mid, marge = _kanten(arm, botten)
    inv = np.array(arm.matrix_world.inverted())
    x = P @ inv[0, :3] + inv[0, 3] - mid
    zij = np.where(x > marge, 1, np.where(x < -marge, -1, 0))
    Wn = np.where((zij[:, None] * kant[None, :]) < 0, 0, W)
    return np.where(Wn.sum(axis=1, keepdims=True) > 1e-6, Wn, W).astype(np.float32)


def alleen_eigen(punten, delen, glad_anders):
    """Why only the own way is used, in words for the panel, or "" to try all three. A setting that only works in the own
    way must not be ignored without a word."""
    if delen != "AUTO":
        return "Separate parts is not on Auto"
    if glad_anders:
        return "Smooth was changed"
    if punten > MAX_PUNTEN:
        return f"Large mesh, {punten:,} vertices"
    return ""


def beste(klaar, arm, botten, hoogte, handen=(), los_houden=True, alles=False, melden=lambda deel: None):
    """klaar: [(object, own weights)]. Returns the same list with the weights of the way that stretches least, and a
    report. handen: [(bone, middle, radius)] of the hands with a finer skin. alles: also put every matrix in the report."""
    from . import kern
    t0 = time.perf_counter()
    objs = [o for o, _ in klaar]
    eigen = np.concatenate([W for _, W in klaar])
    r = {"gekozen": EIGEN, "rek": {}, "sec": {}, "afgevallen": {}}
    hs = houdingen(arm, botten, hoogte)
    r["houdingen"] = [h[0] for h in hs]
    if not hs:  # no arms or legs found: nothing to choose with, so do not make the user wait
        r["afgevallen"] = {n: "no limbs found" for n in (KOPIE, LOS)}
        return klaar, r
    P, F, E = _figuur(objs)
    W = {EIGEN: eigen}
    voor_o, voor_m = {o.as_pointer() for o in bpy.data.objects}, {m.as_pointer() for m in bpy.data.meshes}
    for nr, (naam, doe) in enumerate(((KOPIE, _dichte_kopie), (LOS, _losse_delen))):
        t = time.perf_counter()

        def klok():
            if time.perf_counter() - t > MAX_SEC:  # noqa: B023  used within this round only
                raise ValtAf("too slow")
        try:
            w = doe(P, F, arm, botten, klok)
            leeg = w.sum(axis=1) <= 1e-6
            if leeg.mean() > LEEG:
                raise ValtAf(f"{100 * leeg.mean():.1f}% of the vertices without weight")
            if los_houden:
                w = _links_rechts(w, P, arm, botten)
            w = kern.beperk(w)
            w[leeg] = eigen[leeg]
            W[naam] = kern.beperk(_handen_houden(w, eigen, P, arm, botten, handen))
        except Exception as e:  # noqa: BLE001  a way that fails drops out
            r["afgevallen"][naam] = str(e)[:200] if isinstance(e, ValtAf) else f"{type(e).__name__}: {e}"[:200]
        finally:  # also when the user breaks it off
            _opruimen(voor_o, voor_m)
            r["sec"][naam] = round(time.perf_counter() - t, 2)
        melden(0.45 * (nr + 1))
    per = {n: rek(P, E, w, arm, botten, hoogte, hs) for n, w in W.items()}
    r["rek_per_houding"] = {n: [round(x, 4) for x in v] for n, v in per.items()}
    r["rek"] = {n: round(max(v, default=0.0), 4) for n, v in per.items()}
    # skin that stays behind does not stretch: a way must really bend every joint
    gewrichten = gewrichtspunten(P, arm, botten, hoogte)
    r["stijf"], deel = buigt_niet(W, gewrichten)
    r["gewrichten"] = {n: {g[0]: round(x, 3) for g, x in zip(gewrichten, d)} for n, d in deel.items()}
    goed = [n for n in W if hs and not r["stijf"][n] and (n != EIGEN or (eigen.sum(axis=1) <= 1e-6).mean() <= LEEG)]
    for n in W:
        if n not in goed and n != EIGEN:
            r["afgevallen"][n] = ("does not bend: " + ", ".join(r["stijf"][n]))[:200]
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
    """One line for the panel: which way was used, in plain words."""
    g, goed = r.get("gekozen"), r.get("goed") or []
    if g is None:
        return ""
    if r.get("alleen_eigen"):
        return f"{r['alleen_eigen']}: only Click Bind's own way was used"
    if not r.get("rek"):
        return "Only Click Bind's own way was used" + (": no arms or legs found to test the other two" if "fout" not in r else "")
    if goed in ([], [EIGEN]):
        return f"{ZIN[EIGEN]}. The other two ways did not work on this model"
    pct = lambda n: f"{r['rek'][n] * 100:.0f}%"  # noqa: E731
    eigen = "" if g == EIGEN else f", Click Bind's own way {pct(EIGEN)}" if EIGEN in goed else ". Click Bind's own way " + ("did not bend every joint" if r["stijf"].get(EIGEN) else "left vertices without weight")
    waarom = "least stretch of the ways that bend every joint" if len(goed) > 1 else "the only way that worked"
    return f"Tried 3 ways. {ZIN[g]}: {waarom} ({pct(g)} of the height" + (f"{eigen})" if not eigen.startswith(".") else f"){eigen}")
