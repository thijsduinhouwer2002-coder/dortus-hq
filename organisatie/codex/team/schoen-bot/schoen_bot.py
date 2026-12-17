"""SCHOEN-BOT: fout per bot aan schoen en enkelnaad, en drie varianten van Click Bind-gewichten in dezelfde pose.

Draaien:
  blender -b --factory-startup -P schoen_bot.py -- <model.glb> <uitmap> <map die click_bind bevat> <label>

Pose (vast, als TEAM-BIND-SCHOEN): rechter dij 60 graden naar voren, rechter knie 85 graden naar achteren.
Eén keer binden met Click Bind uit <map>/click_bind, daarna op dezelfde gewichten (na beperk, zoals ze op het
model staan) de varianten:
  huidig        : Click Bind zoals hij is
  stijf         : voeten-stijf.patch van TEAM-BIND-SCHOEN (voet+tenen >= 0,5: alleen voet, tenen, onderbeen)
  gericht       : punt met >= 0,5 gewicht aan één beenketen (dij en alles eronder): gewicht van de andere
                  beenketen weg, opnieuw op 1
  gericht_stijf : gericht, daarna stijf
Puntsets (uit de EIGEN gewichten van het model, rechterbeen = gebogen been):
  schoen  : voet+tenen >= 0,5
  enkel   : onderbeen >= 0,5 en geen schoenpunt (kous/enkel boven de schoen, tot de knie)
  been_r  : hele rechterbeenketen >= 0,5 (vangt een naad waar dan ook aan het gebogen been)
  been_l  : hele linkerbeenketen >= 0,5 (het staande been mag niet slechter worden)
  alles   : alle punten
Maten per set: rek_max/p99 (randverlenging in % van rust, randen met beide punten in de set),
afw_max/p95 (verplaatsing t.o.v. de eigen gewichten in % van de modelhoogte).
Diagnose: gemiddeld Click Bind-gewicht per botgroep op schoen- en enkelpunten, en per bot de top.
"""
import importlib
import json
import math
import os
import sys

import bpy
import numpy as np
from mathutils import Matrix, Vector

ARGS = sys.argv[sys.argv.index("--") + 1:]
MODEL, UIT, CBMAP, LABEL = ARGS[0], os.path.abspath(ARGS[1]), ARGS[2], ARGS[3]
NAAM = os.path.splitext(os.path.basename(MODEL))[0]
DIJ, KNIE = 60.0, 85.0
DREMPEL = 0.5
sys.path.insert(0, CBMAP)
kern = importlib.import_module("click_bind.kern")
os.makedirs(UIT, exist_ok=True)


def laden():
    bpy.ops.import_scene.gltf(filepath=MODEL, bone_heuristic="TEMPERANCE")
    arm = max((o for o in bpy.context.scene.objects if o.type == "ARMATURE"), key=lambda a: len(a.data.bones))
    if arm.animation_data:
        arm.animation_data_clear()
    meshes = [o for o in bpy.context.scene.objects if o.type == "MESH"
              and any(m.type == "ARMATURE" and m.object == arm for m in o.modifiers)]
    for o in [o for o in bpy.context.scene.objects if o.type == "MESH" and o not in meshes]:
        bpy.data.objects.remove(o)
    for o in meshes:
        if o.data.shape_keys:
            o.shape_key_clear()
    rust(arm)
    return arm, meshes


def rust(arm):
    for pb in arm.pose.bones:
        pb.matrix_basis = Matrix.Identity(4)
    bpy.context.view_layer.update()


def is_dij(b):
    n = b.name.lower()
    return b.use_deform and any(x in n for x in ("upperleg", "upleg", "thigh")) and "ik" not in n


def benen(arm):
    """Rechter en linker beenketen (dij en vervormende kinderen), plus knie, voetboom en voorwaarts."""
    dijen = [b for b in arm.data.bones if is_dij(b)]
    x = lambda b: (arm.matrix_world @ b.head_local).x  # noqa: E731
    rechts = [b for b in dijen if any(t in b.name for t in ("_R_", ".R", "Right", "_R", "R_"))]
    links = [b for b in dijen if any(t in b.name for t in ("_L_", ".L", "Left", "_L", "L_"))]
    dij_r = rechts[0] if rechts else min(dijen, key=x)
    dij_l = links[0] if links else max(dijen, key=x)
    uit = {}
    for kant, dij in (("r", dij_r), ("l", dij_l)):
        knie = max((c for c in dij.children if c.use_deform), key=lambda c: len(c.children_recursive))
        voet = max((c for c in knie.children if c.use_deform), key=lambda c: len(c.children_recursive))
        keten = [dij.name] + [c.name for c in dij.children_recursive if c.use_deform]
        voetboom = [voet.name] + [c.name for c in voet.children_recursive]
        teen = next((c for c in voet.children_recursive), None)
        voor = Vector((0, -1, 0))
        if teen is not None:
            d = arm.matrix_world @ teen.tail_local - arm.matrix_world @ voet.head_local
            d.z = 0
            if d.length > 1e-6:
                voor = d.normalized()
        mw = arm.matrix_world
        uit[kant] = {"dij_z": (mw @ dij.head_local).z, "knie_z": (mw @ knie.head_local).z, "dij": dij.name, "knie": knie.name, "voet": voet.name, "voetboom": voetboom,
                     "keten": keten, "voor": voor}
    heup = dij_r.parent
    while heup is not None and dij_l not in heup.children_recursive:
        heup = heup.parent
    uit["heup"] = heup.name if heup else None
    uit["wortel"] = [a.name for a in (heup.parent_recursive if heup else []) if a.use_deform]
    return uit


def draai_naar(arm, naam, doel, graden):
    pb = arm.pose.bones[naam]
    bpy.context.view_layer.update()
    mw = arm.matrix_world
    kop, staart = mw @ pb.head, mw @ pb.tail
    as_ = (staart - kop).normalized().cross(doel)
    if as_.length < 1e-6:
        return
    as_l = (mw.to_3x3().inverted() @ as_.normalized()).normalized()
    k = mw.inverted() @ kop
    pb.matrix = Matrix.Translation(k) @ Matrix.Rotation(math.radians(graden), 4, as_l) @ Matrix.Translation(-k) @ pb.matrix
    bpy.context.view_layer.update()


def pose(arm, B):
    r = B["r"]
    rust(arm)
    draai_naar(arm, r["dij"], r["voor"], DIJ)
    draai_naar(arm, r["knie"], -r["voor"], KNIE)


def punten(meshes):
    dg = bpy.context.evaluated_depsgraph_get()
    uit = []
    for o in meshes:
        ev = o.evaluated_get(dg)
        me = ev.to_mesh()
        co = np.zeros(len(me.vertices) * 3)
        me.vertices.foreach_get("co", co)
        mw = np.array(o.matrix_world)
        uit.append(co.reshape(-1, 3) @ mw[:3, :3].T + mw[:3, 3])
        ev.to_mesh_clear()
    return uit


def lees(o, botten):
    """Gewichtsmatrix (punten x botten) uit de vertexgroepen; alleen groepen met een botnaam."""
    kol = {g.index: botten.index(g.name) for g in o.vertex_groups if g.name in botten}
    W = np.zeros((len(o.data.vertices), len(botten)))
    for v in o.data.vertices:
        for g in v.groups:
            j = kol.get(g.group)
            if j is not None:
                W[v.index, j] += g.weight
    return W


def schrijf(o, botten, W):
    for n in botten:
        g = o.vertex_groups.get(n)
        if g is not None:
            o.vertex_groups.remove(g)
    gr = [o.vertex_groups.new(name=n) for n in botten]
    rij, kol = np.nonzero(W)
    for i, j in zip(rij.tolist(), kol.tolist()):
        gr[j].add([i], float(W[i, j]), "REPLACE")
    o.data.update()


def randen(o):
    e = np.zeros(len(o.data.edges) * 2, dtype=np.int64)
    o.data.edges.foreach_get("vertices", e)
    return e.reshape(-1, 2)


def strip(meshes):
    for o in meshes:
        mw = o.matrix_world.copy()
        o.parent = None
        o.matrix_world = mw
        for m in [m for m in o.modifiers if m.type == "ARMATURE"]:
            o.modifiers.remove(m)
        o.vertex_groups.clear()


# ---------------------------------------------------------------- varianten (zelfde code als patch.diff)
def stijf(W, botten, B):
    W = W.copy()
    for k in ("r", "l"):
        voet = [botten.index(n) for n in B[k]["voetboom"] if n in botten]
        knie = botten.index(B[k]["knie"]) if B[k]["knie"] in botten else None
        sel = W[:, voet].sum(axis=1) >= DREMPEL
        if not sel.any():
            continue
        houd = voet + ([knie] if knie is not None else [])
        rest = np.ones(W.shape[1], dtype=bool)
        rest[houd] = False
        W[np.ix_(sel, np.flatnonzero(rest))] = 0.0
        W[sel] = W[sel] / np.maximum(W[sel].sum(axis=1, keepdims=True), 1e-9)
    return W


def gericht(W, botten, B):
    W = W.copy()
    kr = [botten.index(n) for n in B["r"]["keten"] if n in botten]
    kl = [botten.index(n) for n in B["l"]["keten"] if n in botten]
    wr, wl = W[:, kr].sum(axis=1), W[:, kl].sum(axis=1)
    for sel, weg in ((wr >= DREMPEL, kl), (wl >= DREMPEL, kr)):
        if sel.any():
            W[np.ix_(sel, weg)] = 0.0
    s = W.sum(axis=1, keepdims=True)
    return np.where(s > 0, W / np.maximum(s, 1e-12), W)


def wortel(W, botten, B):
    """Geen gewicht op botten boven de heup (Root/Global/Position: staan stil als het been beweegt)."""
    W = W.copy()
    weg = [botten.index(n) for n in B["wortel"] if n in botten]
    if not weg:
        return W
    rest = W.sum(axis=1) - W[:, weg].sum(axis=1)
    sel = rest > 1e-6  # punt dat alleen aan de wortel hangt, blijft zoals het is
    W[np.ix_(sel, weg)] = 0.0
    s = W.sum(axis=1, keepdims=True)
    return np.where(s > 0, W / np.maximum(s, 1e-12), W)


def wortel_onder(W, botten, B):
    """Als wortel, maar alleen onder de knie, met een zachte overgang: wortelgewicht maal (1 - f),
    f = (onderbeen+voet - 0,2) / 0,6 tussen 0 en 1. Zo blijft heup en kruis zoals Click Bind het gaf."""
    W = W.copy()
    weg = [botten.index(n) for n in B["wortel"] if n in botten]
    if not weg:
        return W
    for k in ("r", "l"):
        laag = [botten.index(n) for n in [B[k]["knie"]] + B[k]["voetboom"] if n in botten]
        f = np.clip((W[:, laag].sum(axis=1) - 0.2) / 0.6, 0.0, 1.0)
        f[W.sum(axis=1) - W[:, weg].sum(axis=1) <= 1e-6] = 0.0
        W[:, weg] *= (1.0 - f)[:, None]
    s = W.sum(axis=1, keepdims=True)
    return np.where(s > 0, W / np.maximum(s, 1e-12), W)


def wortel_knie(W, botten, B, R):
    """Wortelgewicht (Root/Global/Position) weg onder de knie, zacht naar 0 tussen knie en halverwege de dij.
    Op hoogte, niet op gewicht: de zool hangt juist vooral aan de wortel (die ligt op de vloer)."""
    W = W.copy()
    weg = [botten.index(n) for n in B["wortel"] if n in botten]
    if not weg:
        return W
    z = R[:, 2]
    zk = min(B[k]["knie_z"] for k in "rl")
    zd = min(B[k]["dij_z"] for k in "rl")
    z1 = zk + 0.5 * (zd - zk)
    f = np.clip((z1 - z) / max(z1 - zk, 1e-6), 0.0, 1.0)
    f[W.sum(axis=1) - W[:, weg].sum(axis=1) <= 1e-6] = 0.0
    W[:, weg] *= (1.0 - f)[:, None]
    s = W.sum(axis=1, keepdims=True)
    return np.where(s > 0, W / np.maximum(s, 1e-12), W)


VARIANTEN = {"huidig": lambda W, b, B: W, "stijf": stijf, "gericht": gericht,
             "wortel": wortel, "knie": None, "knie_stijf": None}


# ---------------------------------------------------------------- meten
def meet_set(R, P, Peig, sets, E, hoogte):
    rek, afw, zm = [], [], []
    for r, p, q, s, e in zip(R, P, Peig, sets, E):
        if not s.any():
            continue
        es = e[s[e[:, 0]] & s[e[:, 1]]]
        if len(es):
            l0 = np.linalg.norm(r[es[:, 0]] - r[es[:, 1]], axis=1)
            l1 = np.linalg.norm(p[es[:, 0]] - p[es[:, 1]], axis=1)
            ok = l0 > 1e-6
            rek.append((l1[ok] / l0[ok] - 1) * 100)
            zm.append((r[es[ok, 0], 2] + r[es[ok, 1], 2]) / 2)
        afw.append(np.linalg.norm(p[s] - q[s], axis=1) / hoogte * 100)
    if not afw:
        return None
    rek = np.concatenate(rek) if rek else np.zeros(1)
    zm = np.concatenate(zm) if zm else np.zeros(1)
    afw = np.concatenate(afw)
    return {"punten": int(len(afw)), "randen": int(len(rek)),
            "rek_max": round(float(rek.max()), 1), "rek_max_z_m": round(float(zm[rek.argmax()]), 3), "rek_p99": round(float(np.percentile(rek, 99)), 1),
            "afw_max": round(float(afw.max()), 2), "afw_p95": round(float(np.percentile(afw, 95)), 2)}


def diagnose(Ws, sets, botten, B):
    """Gemiddeld gewicht per botgroep en de top-botten op de punten van een set."""
    groepen = {"voet_r": B["r"]["voetboom"], "onderbeen_r": [B["r"]["knie"]], "dij_r": [B["r"]["dij"]],
               "been_l_totaal": B["l"]["keten"], "wortel": B["wortel"]}
    W = np.concatenate([w[s] for w, s in zip(Ws, sets)])
    if not len(W):
        return None
    uit = {"punten": int(len(W))}
    bekend = set()
    for g, namen in groepen.items():
        idx = [botten.index(n) for n in namen if n in botten]
        bekend |= set(idx)
        uit[g] = round(float(W[:, idx].sum(axis=1).mean()), 4)
    rest = [j for j in range(len(botten)) if j not in bekend]
    uit["overig"] = round(float(W[:, rest].sum(axis=1).mean()), 4)
    kl = [botten.index(n) for n in B["l"]["keten"] if n in botten]
    wl = W[:, kl].sum(axis=1)
    uit["been_l_max"] = round(float(wl.max()), 4)
    uit["punten_met_been_l_>0.01"] = int((wl > 0.01).sum())
    uit["punten_met_been_l_>0.10"] = int((wl > 0.10).sum())
    gem = W.mean(axis=0)
    uit["top_botten"] = {botten[j]: round(float(gem[j]), 4) for j in np.argsort(-gem)[:8] if gem[j] > 1e-4}
    return uit


def camera(sp, voor):
    sc = bpy.context.scene
    lo, hi = sp.min(axis=0), sp.max(axis=0)
    c = Vector(((lo + hi) / 2).tolist())
    h = float(max(hi - lo)) * 1.6
    cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam"))
    sc.collection.objects.link(cam)
    cam.data.type, cam.data.ortho_scale = "ORTHO", h
    zij = Vector((voor.y, -voor.x, 0)).normalized()
    richting = (zij + voor * 0.4).normalized()
    cam.location = c + richting * 5
    cam.rotation_euler = (-richting).to_track_quat("-Z", "Y").to_euler()
    cam.data.clip_end = 50
    sc.camera = cam


def render(arm, meshes, pad):
    sc = bpy.context.scene
    sc.render.engine = "BLENDER_WORKBENCH"
    sc.display.shading.light = "STUDIO"
    sc.display.shading.color_type = "OBJECT"
    sc.display.shading.show_cavity = True
    sc.render.resolution_x = sc.render.resolution_y = 600
    if sc.world is None:
        sc.world = bpy.data.worlds.new("w")
    sc.world.color = (0.05, 0.05, 0.06)
    for i, o in enumerate(meshes):
        o.color = [(0.85, 0.72, 0.6, 1), (0.55, 0.75, 0.8, 1), (0.8, 0.8, 0.85, 1), (0.6, 0.8, 0.6, 1)][i % 4]
    sc.render.filepath = pad
    arm.hide_render = True
    bpy.ops.render.render(write_still=True)


def main():
    arm, meshes = laden()
    B = benen(arm)
    botten = [b.name for b in arm.data.bones if b.use_deform]
    R = punten(meshes)
    E = [randen(o) for o in meshes]
    alle = np.concatenate(R)
    hoogte = float(alle[:, 2].max() - alle[:, 2].min())
    Weig = [lees(o, botten) for o in meshes]

    def som(Ws, namen):
        idx = [botten.index(n) for n in namen if n in botten]
        return [w[:, idx].sum(axis=1) for w in Ws]

    schoen = [w >= DREMPEL for w in som(Weig, B["r"]["voetboom"])]
    enkel = [(w >= DREMPEL) & ~s for w, s in zip(som(Weig, [B["r"]["knie"]]), schoen)]
    been_r = [w >= DREMPEL for w in som(Weig, B["r"]["keten"])]
    been_l = [w >= DREMPEL for w in som(Weig, B["l"]["keten"])]
    alles = [np.ones(len(r), dtype=bool) for r in R]
    SETS = {"schoen": schoen, "enkel": enkel, "been_r": been_r, "been_l": been_l, "alles": alles}

    pose(arm, B)
    Peig = punten(meshes)
    sp = np.concatenate([p[s | e] for p, s, e in zip(Peig, schoen, enkel)])
    camera(sp, B["r"]["voor"])
    uit = {"model": NAAM, "label": LABEL, "cb_map": os.path.abspath(CBMAP), "blender": bpy.app.version_string,
           "benen": {k: {x: v[x] for x in ("dij", "knie", "voet", "keten")} for k, v in B.items() if k in "rl"},
           "heup": B["heup"], "wortel_botten": B["wortel"],
           "hoogte_m": round(hoogte, 4), "eigen": {k: meet_set(R, Peig, Peig, s, E, hoogte) for k, s in SETS.items()},
           "diagnose": {"eigen": {"schoen": diagnose(Weig, schoen, botten, B), "enkel": diagnose(Weig, enkel, botten, B)}}}
    render(arm, meshes, os.path.join(UIT, f"{NAAM}-{LABEL}-eigen.png"))

    rust(arm)
    strip(meshes)
    r = kern.bind(meshes, arm)
    uit["bind"] = {k: r.get(k) for k in ("lege_punten", "pose_waarschuwingen", "versie")}
    Wcb = [lees(o, botten) for o in meshes]
    uit["diagnose"]["clickbind"] = {"schoen": diagnose(Wcb, schoen, botten, B), "enkel": diagnose(Wcb, enkel, botten, B)}
    for naam, f in VARIANTEN.items():
        rust(arm)
        if naam == "knie":
            Wv = [wortel_knie(w, botten, B, r_) for w, r_ in zip(Wcb, R)]
        elif naam == "knie_stijf":
            Wv = [stijf(wortel_knie(w, botten, B, r_), botten, B) for w, r_ in zip(Wcb, R)]
        else:
            Wv = [f(w, botten, B) for w in Wcb]
        for o, w in zip(meshes, Wv):
            schrijf(o, botten, w)
        pose(arm, B)
        P = punten(meshes)
        uit[naam] = {k: meet_set(R, P, Peig, s, E, hoogte) for k, s in SETS.items()}
        uit[naam]["gewijzigde_punten"] = int(sum((np.abs(a - b).max(axis=1) > 1e-6).sum() for a, b in zip(Wv, Wcb)))
        render(arm, meshes, os.path.join(UIT, f"{NAAM}-{LABEL}-{naam}.png"))
        print("CB_VARIANT", naam, json.dumps(uit[naam]), flush=True)
    with open(os.path.join(UIT, f"{NAAM}-{LABEL}.json"), "w", encoding="utf-8") as fh:
        json.dump(uit, fh, indent=1, default=str)
    print("CB_SCHOEN_BOT klaar", flush=True)


main()
