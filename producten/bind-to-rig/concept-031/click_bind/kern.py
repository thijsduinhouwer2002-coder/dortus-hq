"""Click Bind: the weighting itself.

Method Fast (the default) is in snel.py: weights straight from the distance between skin and bones. If it cannot handle
a model, or if you choose Classic, the steps below run instead.

Blender's Automatic Weights can fail on models with double vertices, loose or overlapping shells and open edges
("Bone Heat Weighting: failed to find solution for one or more bones"). Steps:
  1. all selected meshes go through one voxel remesh, which gives a single closed skin;
  2. Blender's own heat weighting runs on that skin, then the weights are smoothed;
  3. each hand gets its own finer skin, so fingers stay apart;
  4. the weights go back to every original vertex (nearest point on the skin, barycentric);
  5. left stays left: a vertex clearly left of the middle gets no weight from right-side bones;
  6. separate parts keep to their own bones (delen.py), and weight only spreads along the surface (oppervlak.py);
  7. at most 4 bones per vertex, normalize, pose check (posecontrole.py), parent and Armature modifier.
"""
import time

import bmesh
import bpy
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from mathutils.interpolate import poly_3d_calc

from . import bewaren as _bewaren
from . import controle
from .huid import _huid, _randen, _wereld_bmesh, stukken, voxelmaat  # noqa: F401
from . import delen as _delen
from . import hulp as _hulp
from . import oppervlak as _oppervlak
from . import posecontrole as _pose
from . import snel as _snel
from . import strikt as _strikt
from .botten import _hand_bol, _kanten, _vervormend, handen  # noqa: F401

HAND_FIJNHEID = 45      # fine voxel size = hand radius / HAND_FIJNHEID
HAND_MAX_VLAKKEN = 60000
GLAD_KEER = 3           # smoothing passes on the skin
GLAD_FACTOR = 0.5
MAX_BOTTEN = 4
FAST_GLAD = 4 / 3       # smoothing passes of the fast method per pass of the Smooth setting (3 gives 4)
VER = 2.0               # hands: ignore the fine skin beyond VER * voxel size from the vertex


def _alleen(actief, *ook):
    """Select only these objects and make actief the active one."""
    for o in bpy.context.view_layer.objects:
        if o is not None:
            o.select_set(False)
    for o in ook:
        o.select_set(True)
    actief.select_set(True)
    bpy.context.view_layer.objects.active = actief


def _weg(obj):
    me = obj.data
    bpy.data.objects.remove(obj)
    if me.users == 0:
        bpy.data.meshes.remove(me)


# ---------------------------------------------------------------- weights as a matrix
def _heat(huid, arm, botten):
    """Blender's heat weighting on the skin. Returns (N x B) weights in the order of botten (bones)."""
    _alleen(arm, huid)
    bpy.ops.object.parent_set(type="ARMATURE_AUTO")
    idx = {i: botten.index(g.name) for i, g in enumerate(huid.vertex_groups) if g.name in botten}
    W = np.zeros((len(huid.data.vertices), len(botten)), dtype=np.float32)
    for vt in huid.data.vertices:
        for g in vt.groups:
            j = idx.get(g.group)
            if j is not None:
                W[vt.index, j] = g.weight
    return W


def glad(W, randen, keer=GLAD_KEER, factor=GLAD_FACTOR, vast=None):
    """Laplacian smoothing over the edges. Vertices without weight are not used as a source."""
    if keer <= 0 or len(randen) == 0:
        return W
    kol = np.flatnonzero(W.max(axis=0) > 0)
    S = W[:, kol]
    a, b = randen[:, 0], randen[:, 1]
    for _ in range(keer):
        heeft = (S.sum(axis=1) > 1e-8).astype(np.float32)
        acc = np.zeros_like(S)
        np.add.at(acc, a, S[b])
        np.add.at(acc, b, S[a])
        tel = np.zeros(len(S), dtype=np.float32)
        np.add.at(tel, a, heeft[b])
        np.add.at(tel, b, heeft[a])
        gem = acc / np.maximum(tel, 1)[:, None]
        nieuw = np.where((tel > 0)[:, None], (1 - factor) * S + factor * gem, S)
        nieuw[heeft == 0] = S[heeft == 0]
        if vast is not None:
            nieuw[vast] = S[vast]
        S = nieuw
    W = W.copy()
    W[:, kol] = S
    return W


def _boom(huid, W):
    me = huid.data
    bm = bmesh.new()
    bm.from_mesh(me)
    bmesh.ops.triangulate(bm, faces=bm.faces)
    co = [v.co.copy() for v in bm.verts]
    tris = [tuple(v.index for v in f.verts) for f in bm.faces]
    bm.free()
    return BVHTree.FromPolygons(co, tris), co, tris, W


def _overzetten(boom, punten, normaal=None):
    """For each world point: the weights at the nearest point on the skin, and the distance."""
    tree, co, tris, W = boom
    uit = np.zeros((len(punten), W.shape[1]), dtype=np.float32)
    afst = np.full(len(punten), np.inf, dtype=np.float32)
    for i, p in enumerate(punten):
        loc, _n, fi, d = tree.find_nearest(p)
        if loc is None:
            continue
        t = tris[fi]
        b = poly_3d_calc([co[t[0]], co[t[1]], co[t[2]]], loc)
        uit[i] = b[0] * W[t[0]] + b[1] * W[t[1]] + b[2] * W[t[2]]
        afst[i] = d
    return uit, afst


# ---------------------------------------------------------------- limit, normalize, write
def beperk(W, n=MAX_BOTTEN):
    W = W.copy()
    if W.shape[1] > n:
        drempel = -np.partition(-W, n - 1, axis=1)[:, n - 1:n]
        # equal values can leave more than n: remove the smallest extra ones
        W[W < drempel] = 0
        while True:
            teveel = (W > 0).sum(axis=1) > n
            if not teveel.any():
                break
            r = np.flatnonzero(teveel)
            M = np.where(W[r] > 0, W[r], np.inf)
            W[r, M.argmin(axis=1)] = 0
    W[W < 1e-4] = 0
    s = W.sum(axis=1, keepdims=True)
    return np.where(s > 0, W / np.maximum(s, 1e-12), W)


def lege_punten(obj, botten=None):
    namen = None if botten is None else {obj.vertex_groups[n].index for n in botten if n in obj.vertex_groups}
    n = 0
    for vtx in obj.data.vertices:
        if sum(g.weight for g in vtx.groups if namen is None or g.group in namen) <= 1e-6:
            n += 1
    return n


def _schrijf(obj, botten, W):
    for naam in botten:
        g = obj.vertex_groups.get(naam)
        if g is not None:
            obj.vertex_groups.remove(g)
    groepen = [obj.vertex_groups.new(name=n) for n in botten]
    rij, kol = np.nonzero(W)
    for i, j in zip(rij.tolist(), kol.tolist()):
        groepen[j].add([i], float(W[i, j]), "REPLACE")
    # groups without weight stay, so you can paint them later


# ---------------------------------------------------------------- fast method
def _wereld(obj):
    co = np.zeros(len(obj.data.vertices) * 3)
    obj.data.vertices.foreach_get("co", co)
    m = np.array(obj.matrix_world)
    return co.reshape(-1, 3) @ m[:3, :3].T + m[:3, 3]


def _snelle_gewichten(objs, arm, botten, glad_keer, delen):
    """Weights per mesh from snel.py. Only reads the scene."""
    P, T, E, n = [], [], [], 0
    for o in objs:
        me = o.data
        P.append(_wereld(o))
        me.calc_loop_triangles()
        t = np.zeros(len(me.loop_triangles) * 3, dtype=np.int32)
        me.loop_triangles.foreach_get("vertices", t)
        T.append(t.reshape(-1, 3).astype(np.int64) + n)
        E.append(_randen(me).astype(np.int64) + n)
        n += len(P[-1])
    mw = arm.matrix_world
    nr = {b: i for i, b in enumerate(botten)}
    ouder = []
    for naam in botten:
        b = arm.data.bones[naam].parent
        while b is not None and b.name not in nr:  # skipped and control bones in between do not break the chain
            b = b.parent
        ouder.append(-1 if b is None else nr[b.name])
    kop = np.array([(mw @ arm.data.bones[b].head_local)[:] for b in botten])
    W, info = _snel.gewichten(np.concatenate(P), np.concatenate(T), kop, ouder, botten, np.concatenate(E),
                              glad=int(round(glad_keer * FAST_GLAD)), delen=delen)
    return np.split(W, np.cumsum([len(p) for p in P])[:-1]), info


# ---------------------------------------------------------------- main function
def bind(objs, arm, **opties):
    """Bind the meshes objs to arm and return a report (dict). Checks first (controle.py). If something fails later,
    only the objects and meshes made by this call are removed (not the saved copy of old weights)."""
    if not isinstance(objs, (list, tuple)):
        objs = [objs]
    p = controle.problemen(objs, arm)
    if p:
        raise ValueError("; ".join(p))
    voor_o = {o.as_pointer() for o in bpy.data.objects}
    voor_m = {m.as_pointer() for m in bpy.data.meshes}
    skip = opties.pop("overslaan", None)
    skip = _hulp.overslaan(arm) if skip is None else set(skip)
    skip = {n for n in skip if n in arm.data.bones and arm.data.bones[n].use_deform}
    if skip and len(skip) >= len(_vervormend(arm)):
        skip = set()
    try:
        # turn Deform off on helper bones while weighting, so heat weighting skips them; it is restored below
        for n in skip:
            arm.data.bones[n].use_deform = False
        r = _bind(objs, arm, skip=skip, **opties)
    except Exception:
        for o in [o for o in bpy.data.objects if o.as_pointer() not in voor_o]:
            bpy.data.objects.remove(o)
        for m in [m for m in bpy.data.meshes if m.as_pointer() not in voor_m and not m.get(_bewaren.KOPIE)]:
            bpy.data.meshes.remove(m)
        raise
    finally:
        for n in skip:
            arm.data.bones[n].use_deform = True
    r["hulpbotten"] = sorted(skip)
    return r


MIN_DELEN = 3          # Auto protects separate parts if the arms are separate and at least this many parts have bones


def _bind(objs, arm, v=None, glad_keer=GLAD_KEER, handen_fijn=True, los_houden=True, strikt=False, delen="AUTO",
          langs=True, skip=(), methode="FAST"):
    t0 = time.perf_counter()
    if bpy.context.mode != "OBJECT":
        bpy.ops.object.mode_set(mode="OBJECT")
    alle_objs, objs = objs, [o for o in objs if len(o.data.vertices)]
    ernaast = controle.ernaast(objs, arm)  # a floor or a second character that was selected too
    objs = [o for o in objs if o not in ernaast]
    botten = _vervormend(arm)
    r = {"botten_vervormend": len(botten), "handen": [], "handen_herkend": 0, "delen": "off",
         "ernaast": [o.name for o in ernaast], "in_pose": controle.in_pose(arm), "rustpose": arm.data.pose_position == "REST"}
    kant, mid, marge = _kanten(arm, botten)
    hoogte = float(np.ptp(np.array([(o.matrix_world @ Vector(c)).z for o in objs for c in o.bound_box])))
    klaar, tot_onzeker = None, 0
    if methode == "FAST" and not strikt:
        try:
            Ws, info = _snelle_gewichten(objs, arm, botten, glad_keer, delen)
            klaar = list(zip(objs, Ws))
            r["methode"], r["snel_info"] = "fast", info
            r["delen"] = "on" if info["delen"] or info.get("stijve_stukken") else "off"
        except Exception as e:  # noqa: BLE001  nothing was changed yet: use the classic method and report why
            r["snel_fout"] = f"{type(e).__name__}: {e}" if not isinstance(e, _snel.KanNiet) else str(e)
    if klaar is None:
        r["methode"] = "classic"
        klaar, tot_onzeker = _klassiek(objs, arm, botten, r, v, glad_keer, handen_fijn, los_houden, strikt, delen, langs,
                                       kant, mid, marge, hoogte, t0)
    klaar = [(o, beperk(W)) for o, W in klaar]

    # pose check on the new weights: arm raised, knee bent. Nothing in the scene moves
    try:
        r["pose_waarschuwingen"], r["pose_rek"] = _pose.controle([o for o, _ in klaar], [W for _, W in klaar],
                                                                 arm, botten, hoogte)
    except Exception as e:  # noqa: BLE001  a check never stops the bind
        r["pose_waarschuwingen"], r["pose_rek"] = [], None
        r["pose_fout"] = str(e)
    # old weights: save them first for every mesh, then write
    alle, sockets = {*botten, *skip}, _hulp.houders(arm, skip)
    oud = [_bewaren.lees(o, alle) for o, _ in klaar]
    rigs = [_bewaren.andere_rigs(o, arm, botten) for o, _ in klaar]
    weg = [[a for a, zelfde in rs if _bewaren.vervangt(zelfde, botten)] for rs in rigs]  # rigs that this one replaces
    r["kopieen"] = [k for k in [_bewaren.bewaar(o, w, alle, bool(x)) for (o, _), w, x in zip(klaar, oud, weg)] if k]
    r["rig"], r["rig_vervangen"] = arm.name, sorted({a.name for x in weg for a in x})
    r["rig_ook"] = sorted({a.name for rs, x in zip(rigs, weg) for a, _ in rs if a not in x})
    r["ouders"] = [p for p in [_bewaren.oude_ouder(o, arm, x, alle_objs) for (o, _), x in zip(klaar, weg)] if p]
    op_socket, gewist = set(), set()
    gebruikt = np.zeros(len(botten), dtype=bool)
    for (obj, Wo), w, x in zip(klaar, oud, weg):
        vast = _bewaren.vast_op(obj, w, sockets)
        for p in vast.values():
            Wo[p] = 0
        gebruikt |= Wo.max(axis=0) > 1e-4
        _schrijf(obj, botten, Wo)
        op_socket |= set(vast)
        gewist |= _bewaren.ruim(obj, w, skip, vast)
        obj.data[_bewaren.EIGEN] = _bewaren.afdruk(_bewaren.lees(obj, alle))
        if obj.parent != arm or obj.parent_type != "OBJECT":
            # only if needed: on a rotated rig this moves the mesh by a rounding error, and then binding again gives
            # slightly different weights
            mwc = obj.matrix_world.copy()
            obj.parent = arm
            obj.parent_type, obj.parent_bone = "OBJECT", ""  # a mesh parented to a bone would move twice
            obj.matrix_parent_inverse = arm.matrix_world.inverted()
            obj.matrix_world = mwc
        r.setdefault("modifiers", []).extend(_bewaren.modifier(obj, arm, x))

    r["op_socket"], r["hulp_gewist"] = sorted(op_socket), sorted(gewist)
    r["onzeker_ingevuld"] = tot_onzeker
    r["lege_punten"] = sum(lege_punten(o, [*botten, *r["op_socket"]]) for o in objs)
    r["punten"] = sum(len(o.data.vertices) for o in objs)
    r["botten_met_gewicht"] = int(gebruikt.sum())
    r["botten_zonder_gewicht"] = [botten[j] for j in np.flatnonzero(~gebruikt)]
    # tip bones (end of a chain, no children, name ends in 'end') are not expected to get weight
    eind = {n for n in botten if not arm.data.bones[n].children and n.lower().endswith("end")}
    r["botten_zonder_gewicht_echt"] = [n for n in r["botten_zonder_gewicht"] if n not in eind]
    r["botten_eind"] = len(eind)
    r["tijd_totaal_s"] = round(time.perf_counter() - t0, 2)
    return r


def _klassiek(objs, arm, botten, r, v, glad_keer, handen_fijn, los_houden, strikt, delen, langs, kant, mid, marge, hoogte, t0):
    """The method of version 0.2: heat weighting on a clean voxel skin. Fills in the report r."""
    # 1-2. coarse skin, heat weighting, smoothing
    mwa = arm.matrix_world
    botten_w = [(mwa @ arm.data.bones[n].head_local, mwa @ arm.data.bones[n].tail_local) for n in botten]
    botpunten = [np.array(p[:]) for k, s in botten_w for p in (k, s, (k + s) / 2)]
    bm = _wereld_bmesh(objs)
    v = v or voxelmaat(bm)
    vis = None
    if los_houden and strikt:
        bmz = bm.copy()
        bmesh.ops.triangulate(bmz, faces=bmz.faces)
        vis = BVHTree.FromBMesh(bmz)
        bmz.free()
    huid, r["huid_eilanden_voor"] = _huid(bm, v, "cb_huid", botpunten)
    r["voxel_m"] = round(v, 4)
    r["huid_vlakken"] = len(huid.data.polygons)
    r["tijd_remesh_s"] = round(time.perf_counter() - t0, 2)
    t1 = time.perf_counter()
    W = _heat(huid, arm, botten)
    r["tijd_heat_s"] = round(time.perf_counter() - t1, 2)
    r["huid_lege_punten"] = int((W.sum(axis=1) <= 1e-6).sum())
    W = glad(W, _randen(huid.data), glad_keer)
    grof = _boom(huid, W)
    _weg(huid)

    # 3. a finer skin per hand
    fijn = []
    r["handen_herkend"] = len(handen(arm))
    if handen_fijn:
        for hand in handen(arm):
            t1 = time.perf_counter()
            c, rad = _hand_bol(arm, hand)
            mw = arm.matrix_world
            kop = mw @ hand.head_local
            richting = (kop - mw @ (hand.parent.head_local if hand.parent else hand.head_local - hand.vector))
            richting = richting.normalized() if richting.length > 1e-9 else Vector((0, 0, 1))
            bmh = _wereld_bmesh(objs, (c, rad * 1.6), (kop - richting * rad * 0.35, richting))
            if len(bmh.faces) < 20:  # too little mesh around this hand: use the coarse skin and report it
                bmh.free()
                r["handen"].append({"bot": hand.name, "status": "coarse", "reden": "too little geometry",
                                    "terugval": True, "tijd_s": round(time.perf_counter() - t1, 2)})
                continue
            vh = max(min(v * 0.6, rad / HAND_FIJNHEID), voxelmaat(bmh, 1e9, HAND_MAX_VLAKKEN))
            beste = None
            for f in (1.0, 1.3, 0.75):  # heat weighting can fail at one voxel size and work at another
                h, _ = _huid(bmh.copy(), vh * f, "cb_hand", botpunten)
                Wh = _heat(h, arm, botten)
                leeg = int((Wh.sum(axis=1) <= 1e-6).sum())
                if beste is None or leeg < beste[2]:
                    if beste is not None:
                        _weg(beste[0])
                    beste = (h, Wh, leeg, vh * f)
                else:
                    _weg(h)
                if leeg < 0.05 * len(Wh):
                    break
            h, Wh, leeg, vh = beste
            bmh.free()
            Wh = glad(Wh, _randen(h.data), glad_keer)
            fijn.append((c, rad, _boom(h, Wh), vh))
            r["handen"].append({"bot": hand.name, "voxel_m": round(vh, 4), "vlakken": len(h.data.polygons),
                                "lege_punten_huid": leeg, "terugval": leeg > 0.5 * len(Wh),
                                "status": "coarse" if leeg > 0.5 * len(Wh) else "refined",
                                "tijd_s": round(time.perf_counter() - t1, 2)})
            _weg(h)

    # 4-5. back to each original mesh
    arm_inv = arm.matrix_world.inverted()
    tot_onzeker = 0
    klaar = []  # compute everything first, then write, so no mesh ends up half bound
    for obj in objs:
        me = obj.data
        mw = obj.matrix_world
        punten = [mw @ vt.co for vt in me.vertices]
        Wo, afst = _overzetten(grof, punten)
        onzeker = np.zeros(len(punten), dtype=bool)
        for c, rad, boom, vh in fijn:
            d = np.array([(p - c).length for p in punten], dtype=np.float32)
            binnen = np.flatnonzero(d < rad * 1.3)
            if not len(binnen):
                continue
            Wf, af = _overzetten(boom, [punten[i] for i in binnen])
            t = np.clip((rad * 1.3 - d[binnen]) / (rad * 0.3), 0, 1)  # 1 inside the hand, 0 at the edge
            ok = (Wf.sum(axis=1) > 1e-6) & (af < VER * max(vh, v))
            t = np.where(ok, t, 0)[:, None]
            Wo[binnen] = t * Wf + (1 - t) * Wo[binnen]
        randen = _randen(me)
        if los_houden and strikt:
            onzeker |= _strikt.zicht(punten, Wo, botten_w, vis, eps=0.25 * v)
            tot_onzeker += int(onzeker.sum())
            Wo = _strikt.invullen(Wo, onzeker, randen, stukken)
        if los_houden:
            if (kant != 0).any():
                x = np.array([(arm_inv @ p).x - mid for p in punten], dtype=np.float32)
                kantp = np.where(x > marge, 1, np.where(x < -marge, -1, 0))
                verkeerd = (kantp[:, None] * kant[None, :]) < 0
                Wn = np.where(verkeerd, 0, Wo)
                # only where some weight is left
                houd = Wn.sum(axis=1) > 1e-6
                Wo[houd] = Wn[houd]
        klaar.append((obj, Wo))

    # 6. separate parts: only their own bones
    if delen != "OFF":
        try:
            Ws, rd = _delen.bescherm([o for o, _ in klaar], arm, botten, [W for _, W in klaar], hoogte,
                                     auto=delen == "AUTO")
            r["delen_info"] = rd
            if delen == "ON" or (rd["modulair"] and rd["delen_met_botten"] >= MIN_DELEN):
                klaar = [(o, W) for (o, _), W in zip(klaar, Ws)]
                r["delen"] = "on"
        except Exception as e:  # if this step fails, keep the weights from the shared skin
            r["delen_fout"] = f"{type(e).__name__}: {e}"
    # weight only along the surface of its own limb, for example a hand resting on the hip
    if langs:
        try:
            Ws, r["oppervlak_punten"] = _oppervlak.langs_oppervlak([o for o, _ in klaar], arm, botten,
                                                                  [W for _, W in klaar], hoogte)
            klaar = [(o, W) for (o, _), W in zip(klaar, Ws)]
        except Exception as e:  # noqa: BLE001  if this step fails, keep the weights as they are
            r["oppervlak_fout"] = f"{type(e).__name__}: {e}"
    return klaar, tot_onzeker
