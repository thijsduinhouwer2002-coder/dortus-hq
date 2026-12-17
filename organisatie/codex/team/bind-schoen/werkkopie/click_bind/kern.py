"""Click Bind, de rekenkern: gewichten die niet mislukken.

Blender's Automatic Weights (bone heat) faalt op modellen met dubbele punten, losse of overlappende
schillen en open randen ("Bone Heat Weighting: failed to find solution for one or more bones").
Werkwijze:
  1. alle gekozen meshes samen door een voxel-remesh tot één gesloten huid (grootste stuk blijft);
  2. Blender's eigen heat weighting op die schone huid (daar lukt het wel), daarna gladstrijken;
  3. handen apart: een fijnere huid rond elk hand-bot, zodat vingers los blijven;
  4. gewichten terug op elk origineel (dichtstbijzijnde punt op de huid, barycentrisch);
     proef, standaard uit (strikt.py): punten met gewicht van botten die je vanaf het punt niet kunt zien
     opnieuw invullen vanuit hun buren (idee uit Robust Skin Weights Transfer, Abdrashitov 2023);
  5. links blijft links: een punt duidelijk links van het midden krijgt geen gewicht van rechtse botten;
  6. losse delen (delen.py, v0.2): bij een figuur uit losse harde delen (armen los van de romp) krijgt elk deel
     alleen gewicht van de botten die erin liggen, met een smalle overgang bij de gewrichten;
  7. hooguit 4 botten per punt, normaliseren, posecontrole (posecontrole.py: arm omhoog, knie gebogen, waarschuwen
     als een rand ver uitrekt), parent en Armature-modifier erop.
"""
import time

import bmesh
import bpy
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from mathutils.interpolate import poly_3d_calc

from . import controle
from .huid import _huid, _randen, _wereld_bmesh, stukken, voxelmaat  # noqa: F401  (stukken ook voor strikt)
from . import delen as _delen
from . import hulp as _hulp
from . import oppervlak as _oppervlak
from . import posecontrole as _pose
from . import strikt as _strikt
from .botten import _hand_bol, _kanten, _vervormend, handen  # noqa: F401  (ook gebruikt door proef/meet.py)
from .botten import staart as _staart

HAND_FIJNHEID = 45      # fijne voxelmaat = handstraal / HAND_FIJNHEID
HAND_MAX_VLAKKEN = 60000
GLAD_KEER = 3           # gladstrijken op de huid
GLAD_FACTOR = 0.5
MAX_BOTTEN = 4
VER = 2.0               # hand: fijne huid verder dan VER * voxel van het punt telt niet


def _alleen(actief, *ook):
    """Alleen actief en ook geselecteerd, actief is het actieve object."""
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


# ---------------------------------------------------------------- gewichten als matrix
def _heat(huid, arm, botten):
    """Blender's heat weighting op de huid; geeft (N x B) gewichten in de volgorde van botten."""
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
    """Laplace-gladstrijken over de randen. Punten zonder gewicht (sommen 0) doen niet mee als bron."""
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
    """Voor elk punt (wereld): gewichten van het dichtstbijzijnde punt op de huid en de afstand."""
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


# ---------------------------------------------------------------- invullen en opschonen
def beperk(W, n=MAX_BOTTEN):
    W = W.copy()
    if W.shape[1] > n:
        drempel = -np.partition(-W, n - 1, axis=1)[:, n - 1:n]
        # bij gelijke waarden kunnen er meer dan n overblijven: dan de kleinste extra weg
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


VOET_DREMPEL = 0.5     # punt hoort bij de voet als voet plus tenen minstens zoveel gewicht hebben


def _voeten(arm, botten):
    """(voetkolommen, onderbeenkolom) per voet: bot met foot/ankle in de naam, met zijn vervormende kinderen."""
    idx = {n: j for j, n in enumerate(botten)}
    uit = []
    for b in arm.data.bones:
        n = b.name.lower()
        if b.name not in idx or not any(x in n for x in ("foot", "ankle")) or "ik" in n:
            continue
        if b.parent is not None and b.parent.name in idx and any(x in b.parent.name.lower() for x in ("foot", "ankle")):
            continue  # alleen het bovenste voetbot
        voet = [idx[b.name]] + [idx[c.name] for c in b.children_recursive if c.name in idx]
        knie = idx.get(b.parent.name) if b.parent is not None else None
        uit.append((voet, knie))
    return uit


def voeten_stijf(W, arm, botten):
    W = W.copy()
    for voet, knie in _voeten(arm, botten):
        wv = W[:, voet].sum(axis=1)
        sel = wv >= VOET_DREMPEL
        if not sel.any():
            continue
        houd = voet + ([knie] if knie is not None else [])
        rest = np.ones(W.shape[1], dtype=bool)
        rest[houd] = False
        W[np.ix_(sel, np.flatnonzero(rest))] = 0.0
        s = W[sel].sum(axis=1, keepdims=True)
        W[sel] = W[sel] / np.maximum(s, 1e-9)
    return W


def _schrijf(obj, botten, W):
    for naam in botten:
        g = obj.vertex_groups.get(naam)
        if g is not None:
            obj.vertex_groups.remove(g)
    groepen = [obj.vertex_groups.new(name=n) for n in botten]
    rij, kol = np.nonzero(W)
    for i, j in zip(rij.tolist(), kol.tolist()):
        groepen[j].add([i], float(W[i, j]), "REPLACE")
    # lege groepen (bot zonder gewicht) blijven staan: zo kun je later zelf schilderen


# ---------------------------------------------------------------- hoofdfunctie
def bind(objs, arm, **opties):
    """Bindt de meshes objs aan arm. Geeft een rapport (dict) terug. Eerst de controle vooraf (controle.py);
    gaat het daarna toch mis, dan verdwijnt alleen wat deze aanroep zelf maakte (op identiteit, niet op naam)."""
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
        # hulpbotten tijdens het rekenen even zonder Deform, zodat heat weighting ze niet ziet; daarna terug
        for n in skip:
            arm.data.bones[n].use_deform = False
        r = _bind(objs, arm, **opties)
    except Exception:
        for o in [o for o in bpy.data.objects if o.as_pointer() not in voor_o]:
            bpy.data.objects.remove(o)
        for m in [m for m in bpy.data.meshes if m.as_pointer() not in voor_m]:
            bpy.data.meshes.remove(m)
        raise
    finally:
        for n in skip:
            arm.data.bones[n].use_deform = True
    # oude gewichten van overgeslagen botten weg, anders trekken ze nog aan de mesh
    for o in objs:
        for n in skip:
            g = o.vertex_groups.get(n)
            if g is not None:
                o.vertex_groups.remove(g)
    r["hulpbotten"] = sorted(skip)
    return r


MIN_DELEN = 3          # AUTO: losse delen beschermen als de armen los van de romp zijn en minstens zoveel delen eigen botten hebben


def _bind(objs, arm, v=None, glad_keer=GLAD_KEER, handen_fijn=True, los_houden=True, strikt=False, delen="AUTO",
          langs=True):
    objs = [o for o in objs if len(o.data.vertices)]
    t0 = time.perf_counter()
    if bpy.context.mode != "OBJECT":
        bpy.ops.object.mode_set(mode="OBJECT")
    botten = _vervormend(arm)
    r = {"botten_vervormend": len(botten)}

    # 1-2. grove huid, heat, gladstrijken
    mwa = arm.matrix_world
    botten_w = [(mwa @ arm.data.bones[n].head_local, mwa @ _staart(arm.data.bones[n])) for n in botten]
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

    # 3. handen: fijne huid per hand
    fijn = []
    r["handen"] = []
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
            if len(bmh.faces) < 20:  # hand herkend, maar te weinig model eromheen: grove huid, wel melden
                bmh.free()
                r["handen"].append({"bot": hand.name, "status": "coarse", "reden": "too little geometry",
                                    "terugval": True, "tijd_s": round(time.perf_counter() - t1, 2)})
                continue
            vh = max(min(v * 0.6, rad / HAND_FIJNHEID), voxelmaat(bmh, 1e9, HAND_MAX_VLAKKEN))
            beste = None
            for f in (1.0, 1.3, 0.75):  # heat faalt soms op één voxelmaat; een andere maat lukt dan vaak wel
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

    # 4-6. per origineel
    kant, mid, marge = _kanten(arm, botten)
    arm_inv = arm.matrix_world.inverted()
    tot_onzeker = 0
    gebruikt = np.zeros(len(botten), dtype=bool)
    klaar = []  # eerst alles rekenen, pas daarna schrijven: gaat er iets mis, dan is geen model half gebonden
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
            t = np.clip((rad * 1.3 - d[binnen]) / (rad * 0.3), 0, 1)  # 1 binnen de hand, 0 aan de rand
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
                # alleen als er iets overblijft
                houd = Wn.sum(axis=1) > 1e-6
                Wo[houd] = Wn[houd]
        klaar.append((obj, Wo))

    # 6b. losse delen: alleen de eigen botten (delen.py)
    r["delen"] = "off"
    hoogte = float(np.ptp(np.array([(o.matrix_world @ Vector(c)).z for o in objs for c in o.bound_box])))  # zoals Codex
    if delen != "OFF":
        try:
            Ws, rd = _delen.bescherm([o for o, _ in klaar], arm, botten, [W for _, W in klaar], hoogte,
                                     auto=delen == "AUTO")
            r["delen_info"] = rd
            if delen == "ON" or (rd["modulair"] and rd["delen_met_botten"] >= MIN_DELEN):
                klaar = [(o, W) for (o, _), W in zip(klaar, Ws)]
                r["delen"] = "on"
        except Exception as e:  # nooit een binding breken die zonder deze stap wel lukt: dan de gewone huid
            r["delen_fout"] = f"{type(e).__name__}: {e}"
    # 6b2. gewicht alleen langs het oppervlak van het eigen ledemaat (oppervlak.py, v0.2.3): hand tegen heup
    if langs:
        try:
            Ws, r["oppervlak_punten"] = _oppervlak.langs_oppervlak([o for o, _ in klaar], arm, botten,
                                                                  [W for _, W in klaar], hoogte)
            klaar = [(o, W) for (o, _), W in zip(klaar, Ws)]
        except Exception as e:  # noqa: BLE001  nooit een binding breken die zonder deze stap wel lukt
            r["oppervlak_fout"] = f"{type(e).__name__}: {e}"
    klaar = [(o, beperk(W)) for o, W in klaar]
    # 6b3. voeten stijf (TEAM-BIND-SCHOEN): waar de voet de baas is, alleen voet en onderbeen laten trekken
    klaar = [(o, voeten_stijf(W, arm, botten)) for o, W in klaar]
    r["voeten_stijf"] = len(_voeten(arm, botten))

    # 6c. posecontrole: arm omhoog, knie gebogen, op de nieuwe gewichten (posecontrole.py), niets in de scène
    try:
        r["pose_waarschuwingen"], r["pose_rek"] = _pose.controle([o for o, _ in klaar], [W for _, W in klaar],
                                                                 arm, botten, hoogte)
    except Exception as e:  # noqa: BLE001  een controle mag het binden nooit tegenhouden
        r["pose_waarschuwingen"], r["pose_rek"] = [], None
        r["pose_fout"] = str(e)
    for _o, Wo in klaar:
        gebruikt |= Wo.max(axis=0) > 1e-4
    for obj, Wo in klaar:
        _schrijf(obj, botten, Wo)
        mwc = obj.matrix_world.copy()
        obj.parent = arm
        obj.parent_type, obj.parent_bone = "OBJECT", ""  # een mesh die aan een bot hing, beweegt anders dubbel
        obj.matrix_parent_inverse = arm.matrix_world.inverted()
        obj.matrix_world = mwc
        mod = next((m for m in obj.modifiers if m.type == "ARMATURE"), None) or obj.modifiers.new("Armature", "ARMATURE")
        mod.object = arm

    r["onzeker_ingevuld"] = tot_onzeker
    r["lege_punten"] = sum(lege_punten(o, botten) for o in objs)
    r["punten"] = sum(len(o.data.vertices) for o in objs)
    r["botten_met_gewicht"] = int(gebruikt.sum())
    r["botten_zonder_gewicht"] = [botten[j] for j in np.flatnonzero(~gebruikt)]
    # eindbotjes (puntje van een keten, geen kinderen, naam op _end) horen geen gewicht te krijgen
    eind = {n for n in botten if not arm.data.bones[n].children and n.lower().endswith("end")}
    r["botten_zonder_gewicht_echt"] = [n for n in r["botten_zonder_gewicht"] if n not in eind]
    r["botten_eind"] = len(eind)
    r["tijd_totaal_s"] = round(time.perf_counter() - t0, 2)
    return r
