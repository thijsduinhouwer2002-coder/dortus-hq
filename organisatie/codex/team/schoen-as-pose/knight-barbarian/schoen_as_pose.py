"""SCHOEN-AS-POSE (Knight, Barbarian): voet en enkel bij een diepe kniebuiging, drie varianten van Click Bind.

Draaien (uit een map met daarin los/click_bind = 0.2.3 + schoen-los.patch, as/click_bind = idem + as.patch):
  blender -b --factory-startup -P schoen_as_pose.py -- <model.glb|.fbx> <uitmap> <map met los/ en as/>

Eén echte binding met los/click_bind. De stap kern.schoen_los wordt omwikkeld: de invoer daarvan is precies wat
ongewijzigd 0.2.3 schrijft (variant 1, HEAD), de uitvoer is variant 2 (schoen-los). Op dezelfde invoer, hetzelfde
object en dezelfde botlijst draait daar ook schoen_los uit as/click_bind/kern.py (variant 3, schoen-los + as.patch).
Referentie: de eigen huidgewichten van het model (voor de binding gelezen).
Pose per kant apart: dij 60 graden naar voren, knie 85 graden naar achteren (as = botrichting x doelrichting,
dus de knie buigt per constructie naar achteren; zie de beelden).
Sets uit de eigen gewichten, per gebogen kant k:
  voet  = voetboom (voet+tenen) >= 0,5     enkel = onderbeen >= 0,5 en geen voet
  grens = randen met één punt in voet en één in enkel     been = hele beenketen >= 0,5     alles = alle punten
Maten: rek (randverlenging in % van rust, max en p99), afw (verplaatsing t.o.v. eigen gewichten in % modelhoogte),
naad (opening tussen punten die in rust samenvallen, < 1e-5 m, glTF/FBX-splitsing, in % modelhoogte, max).
"""
import ast
import importlib
import json
import math
import os
import sys

import bpy
import numpy as np
from mathutils import Matrix, Vector
from mathutils.kdtree import KDTree

ARGS = sys.argv[sys.argv.index("--") + 1:]
MODEL, UIT, MAP = os.path.abspath(ARGS[0]), os.path.abspath(ARGS[1]), os.path.abspath(ARGS[2])
NAAM = os.path.splitext(os.path.basename(MODEL))[0]
DIJ, KNIE, DREMPEL = 60.0, 85.0, 0.5
os.makedirs(UIT, exist_ok=True)
sys.path.insert(0, os.path.join(MAP, "los"))
kern = importlib.import_module("click_bind.kern")


def uit_bron(pad):
    """schoen_los en helpers uit een gepatchte kern.py, zonder de rest van het pakket te laden."""
    bron = open(pad, encoding="utf-8").read()
    boom = ast.parse(bron)
    houd = [n for n in boom.body if (isinstance(n, ast.FunctionDef) and n.name in ("_wortel_en_benen", "schoen_los"))
            or (isinstance(n, ast.Assign) and any(getattr(t, "id", "") == "VOET_DREMPEL" for t in n.targets))]
    ns = {"np": np}
    exec(compile(ast.Module(body=houd, type_ignores=[]), pad, "exec"), ns)
    return ns["schoen_los"]


schoen_as = uit_bron(os.path.join(MAP, "as", "click_bind", "kern.py"))
VANG = {}
_echt = kern.schoen_los


def omwikkeld(obj, W, arm, botten):
    uit = _echt(obj, W, arm, botten)
    VANG[obj.name] = {"botten": list(botten), "v1": W.copy(), "v2": uit.copy(), "v3": schoen_as(obj, W.copy(), arm, botten)}
    return uit


kern.schoen_los = omwikkeld


def laden():
    if MODEL.lower().endswith(".fbx"):
        bpy.ops.import_scene.fbx(filepath=MODEL, use_anim=False)
    else:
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
    dijen = [b for b in arm.data.bones if is_dij(b)]
    x = lambda b: (arm.matrix_world @ b.head_local).x  # noqa: E731
    dij_r, dij_l = min(dijen, key=x), max(dijen, key=x)  # rechts = -x (Blender-voorkant -Y)
    uit = {}
    for kant, dij in (("r", dij_r), ("l", dij_l)):
        knie = max((c for c in dij.children if c.use_deform), key=lambda c: len(c.children_recursive))
        voet = max((c for c in knie.children if c.use_deform), key=lambda c: len(c.children_recursive))
        teen = next(iter(voet.children_recursive), None)
        voor = Vector((0, -1, 0))
        if teen is not None:
            d = arm.matrix_world @ teen.tail_local - arm.matrix_world @ voet.head_local
            d.z = 0
            if d.length > 1e-6:
                voor = d.normalized()
        uit[kant] = {"dij": dij.name, "knie": knie.name, "voet": voet.name,
                     "voetboom": [voet.name] + [c.name for c in voet.children_recursive],
                     "keten": [dij.name] + [c.name for c in dij.children_recursive if c.use_deform], "voor": voor}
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


def pose(arm, b):
    rust(arm)
    draai_naar(arm, b["dij"], b["voor"], DIJ)
    draai_naar(arm, b["knie"], -b["voor"], KNIE)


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
    kol = {g.index: botten.index(g.name) for g in o.vertex_groups if g.name in botten}
    W = np.zeros((len(o.data.vertices), len(botten)))
    for v in o.data.vertices:
        for g in v.groups:
            j = kol.get(g.group)
            if j is not None:
                W[v.index, j] += g.weight
    return W


def schrijf(o, botten, W):
    o.vertex_groups.clear()
    gr = [o.vertex_groups.new(name=n) for n in botten]
    rij, kol = np.nonzero(W > 1e-9)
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


def naadparen(R):
    """Paren punten (ook over meshes heen) die in rust samenvallen: daar kan een naad openscheuren."""
    alle = np.concatenate(R)
    plek = np.concatenate([np.stack([np.full(len(r), i), np.arange(len(r))], 1) for i, r in enumerate(R)])
    kd = KDTree(len(alle))
    for i, p in enumerate(alle):
        kd.insert(p.tolist(), i)
    kd.balance()
    paren = set()
    for i, p in enumerate(alle):
        for _, j, _ in kd.find_range(p.tolist(), 1e-5):
            if j > i:
                paren.add((i, j))
    return np.array(sorted(paren), dtype=np.int64).reshape(-1, 2), plek


def meet(R, P, Peig, sets, E, hoogte, paren, grens=None):
    rek, afw, plek = [], [], []
    for i, (r, p, q, s, e) in enumerate(zip(R, P, Peig, sets, E)):
        if grens is not None:
            a, b = grens[i]
            es = e[(a[e[:, 0]] & b[e[:, 1]]) | (b[e[:, 0]] & a[e[:, 1]])]
        else:
            es = e[s[e[:, 0]] & s[e[:, 1]]]
        if len(es):
            l0 = np.linalg.norm(r[es[:, 0]] - r[es[:, 1]], axis=1)
            l1 = np.linalg.norm(p[es[:, 0]] - p[es[:, 1]], axis=1)
            ok = l0 > 1e-7
            rek.append((l1[ok] / l0[ok] - 1) * 100)
            plek.append(np.stack([np.full(ok.sum(), i), es[ok, 0], es[ok, 1], r[es[ok, 0], 2]], 1))
        if s.any():
            afw.append(np.linalg.norm(p[s] - q[s], axis=1) / hoogte * 100)
    rek = np.concatenate(rek) if rek else np.zeros(0)
    plek = np.concatenate(plek) if plek else np.zeros((0, 4))
    afw = np.concatenate(afw) if afw else np.zeros(0)
    Pa, Sa = np.concatenate(P), np.concatenate(sets)
    pn = paren[Sa[paren[:, 0]] | Sa[paren[:, 1]]] if len(paren) else paren
    naad = np.linalg.norm(Pa[pn[:, 0]] - Pa[pn[:, 1]], axis=1) / hoogte * 100 if len(pn) else np.zeros(0)
    r1 = lambda x: round(float(x), 1)  # noqa: E731
    return {"punten": int(sum(s.sum() for s in sets)), "randen": int(len(rek)),
            "rek_max": r1(rek.max()) if len(rek) else None, "rek_p99": r1(np.percentile(rek, 99)) if len(rek) else None,
            "rek_max_plek": ([int(plek[rek.argmax(), 0]), int(plek[rek.argmax(), 1]), int(plek[rek.argmax(), 2]), round(float(plek[rek.argmax(), 3]), 3)] if len(rek) else None),
            "afw_max": round(float(afw.max()), 2) if len(afw) else None,
            "afw_p95": round(float(np.percentile(afw, 95)), 2) if len(afw) else None,
            "naadparen": int(len(pn)), "naad_max": round(float(naad.max()), 3) if len(naad) else None}


def camera(sp, voor):
    sc = bpy.context.scene
    cam = sc.camera
    if cam is None:
        cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam"))
        sc.collection.objects.link(cam)
        sc.camera = cam
    lo, hi = sp.min(axis=0), sp.max(axis=0)
    c = Vector(((lo + hi) / 2).tolist())
    cam.data.type, cam.data.ortho_scale = "ORTHO", float(max(hi - lo)) * 1.25
    zij = Vector((voor.y, -voor.x, 0)).normalized()
    richting = (zij + voor * 0.15).normalized()
    cam.location = c + richting * 5
    cam.rotation_euler = (-richting).to_track_quat("-Z", "Y").to_euler()
    cam.data.clip_end = 50


def render(arm, meshes, pad, kant):
    sc = bpy.context.scene
    sc.render.engine = "BLENDER_WORKBENCH"
    sc.display.shading.light = "STUDIO"
    sc.display.shading.color_type = "OBJECT"
    sc.display.shading.show_cavity = True
    sc.render.resolution_x = sc.render.resolution_y = 360
    if sc.world is None:
        sc.world = bpy.data.worlds.new("w")
    sc.world.color = (0.05, 0.05, 0.06)
    for o in meshes:
        n = o.name.lower()
        gebogen = ("right" in n and kant == "r") or ("left" in n and kant == "l")
        o.color = (0.95, 0.6, 0.35, 1) if gebogen else (0.6, 0.7, 0.8, 1)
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
    paren, _ = naadparen(R)
    Weig = [lees(o, botten) for o in meshes]
    som = lambda Ws, namen: [w[:, [botten.index(n) for n in namen if n in botten]].sum(axis=1) for w in Ws]  # noqa: E731

    rust(arm)
    strip(meshes)
    r = kern.bind(meshes, arm)
    Wcb = [lees(o, botten) for o in meshes]
    V = {}
    for v in ("v1", "v2", "v3"):
        V[v] = []
        for o in meshes:
            g = VANG[o.name]
            M = np.zeros((len(o.data.vertices), len(botten)))
            for j, n in enumerate(g["botten"]):
                M[:, botten.index(n)] = g[v][:, j]
            V[v].append(M)
    controle = max(float(np.abs(a - b).max()) for a, b in zip(Wcb, V["v2"]))
    uit = {"model": NAAM, "blender": bpy.app.version_string, "hoogte_m": round(hoogte, 4),
           "benen": {k: {x: B[k][x] for x in ("dij", "knie", "voet", "voetboom")} for k in "rl"},
           "bind": {k: r.get(k) for k in ("lege_punten", "pose_waarschuwingen", "versie")},
           "controle_geschreven_vs_v2_max": controle, "naadparen_totaal": int(len(paren))}

    def diff(A, Bm):
        d = np.concatenate([np.abs(a - b).sum(axis=1) / 2 for a, b in zip(A, Bm)])
        return {"boven_1pct": int((d > 0.01).sum()), "max": round(float(d.max()), 4)}

    uit["gewichtsverschil"] = {"v1_v2": diff(V["v1"], V["v2"]), "v1_v3": diff(V["v1"], V["v3"]),
                               "v2_v3": diff(V["v2"], V["v3"]), "eigen_v1": diff(Weig, V["v1"])}
    # gewicht van wortel/IK-botten op voetpunten (diagnose)
    rest_namen = [b.name for b in arm.data.bones if b.use_deform and not any(b.name in B[k]["keten"] for k in "rl")]
    uit["kanten"] = {}
    for kant in ("r", "l"):
        b = B[kant]
        voet = [w >= DREMPEL for w in som(Weig, b["voetboom"])]
        enkel = [(w >= DREMPEL) & ~s for w, s in zip(som(Weig, [b["knie"]]), voet)]
        been = [w >= DREMPEL for w in som(Weig, b["keten"])]
        alles = [np.ones(len(x), dtype=bool) for x in R]
        grens = [(a, c) for a, c in zip(voet, enkel)]
        voetenkel = [a | c for a, c in zip(voet, enkel)]
        SETS = {"voet": (voet, None), "enkel": (enkel, None), "grens": (voetenkel, grens), "been": (been, None), "alles": (alles, None)}
        diag = {}
        for v in ("v1", "v2", "v3"):
            Wv = np.concatenate([w[s] for w, s in zip(V[v], voet)])
            diag[v] = {"voetpunten": int(len(Wv)),
                       "voetboom": round(float(Wv[:, [botten.index(n) for n in b["voetboom"]]].sum(axis=1).mean()), 4) if len(Wv) else None,
                       "onderbeen": round(float(Wv[:, botten.index(b["knie"])].mean()), 4) if len(Wv) else None,
                       "buiten_been": round(float(Wv[:, [botten.index(n) for n in rest_namen]].sum(axis=1).mean()), 4) if len(Wv) else None}
        rust(arm)
        for o, w in zip(meshes, Weig):
            schrijf(o, botten, w)
        pose(arm, b)
        Peig = punten(meshes)
        # zelfcontrole buigrichting: enkel moet achter de knie komen (tegen de voorwaartse richting in)
        pb_k, pb_v = arm.pose.bones[b["knie"]], arm.pose.bones[b["voet"]]
        mw = arm.matrix_world
        d = (mw @ pb_v.head) - (mw @ pb_k.head)
        voor = b["voor"]
        sp = np.concatenate([Peig[i][been[i]] for i in range(len(Peig))])
        camera(sp, voor)
        k = {"knie_buigt_naar_achteren": bool(d.dot(voor) < 0), "enkel_achter_knie_m": round(float(-d.dot(voor)), 4),
             "sets": {n: int(sum(x.sum() for x in s)) for n, (s, _) in SETS.items()}, "diagnose_voet": diag}
        k["eigen"] = {n: meet(R, Peig, Peig, s, E, hoogte, paren, g) for n, (s, g) in SETS.items()}
        render(arm, meshes, os.path.join(UIT, f"{NAAM}-{kant}-0eigen.png"), kant)
        for v in ("v1", "v2", "v3"):
            rust(arm)
            for o, w in zip(meshes, V[v]):
                schrijf(o, botten, w)
            pose(arm, b)
            P = punten(meshes)
            k[v] = {n: meet(R, P, Peig, s, E, hoogte, paren, g) for n, (s, g) in SETS.items()}
            render(arm, meshes, os.path.join(UIT, f"{NAAM}-{kant}-{v}.png"), kant)
        uit["kanten"][kant] = k
        print("CB_KANT", kant, json.dumps(k), flush=True)
    with open(os.path.join(UIT, f"{NAAM}.json"), "w", encoding="utf-8") as fh:
        json.dump(uit, fh, indent=1, default=str)
    print("CB_KLAAR", json.dumps(uit["gewichtsverschil"]), controle, flush=True)


main()
