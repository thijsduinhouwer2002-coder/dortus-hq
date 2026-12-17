"""SCHOEN-AS-POSE: drie varianten van Click Bind op een VRoid-model in een diepe kniebuiging, beide benen.

Draaien:
  blender -b --factory-startup -P as_pose.py -- <model.glb> <uitmap> <map v1> <map v2> <map v3>
Elke <map> bevat een eigen kopie van click_bind:
  v1 = Click Bind 0.2.3 (git HEAD), v2 = v1 + schoen-los.patch, v3 = v2 + as.patch (hoogte langs de dijas).

Gebouwd op schoen_bot.py (SCHOEN-BOT): zelfde laden, beenherkenning, pose, puntsets en maten.
Pose per kant k (r of l): dij k 60 graden naar voren, knie k 85 graden naar achteren, het andere been in rust.
Puntsets uit de EIGEN VRoid-gewichten, per gebogen kant k:
  schoen : voet+tenen van kant k >= 0,5
  enkel  : onderbeen van kant k >= 0,5 en geen schoenpunt
  grens  : randen met één punt in schoen en één in enkel (de naad tussen schoen en kous)
  been_r, been_l, alles: zoals schoen_bot.py
Maten: rek_max/p99 (randverlenging in % van rust), afw_max/p95 (verplaatsing t.o.v. eigen gewichten in
% van de modelhoogte). Plus per model: punten waar v3 meer dan 1% gewicht anders geeft dan v2.
"""
import hashlib
import importlib
import json
import math
import os
import sys
import time

import bpy
import numpy as np
from mathutils import Matrix, Vector

ARGS = sys.argv[sys.argv.index("--") + 1:]
MODEL, UIT = ARGS[0], os.path.abspath(ARGS[1])
CBMAPPEN = {"v1": ARGS[2], "v2": ARGS[3], "v3": ARGS[4]}
NAAM = os.path.splitext(os.path.basename(MODEL))[0]
DIJ, KNIE = 60.0, 85.0
DREMPEL = 0.5
TEGEL = 380
os.makedirs(UIT, exist_ok=True)


def laad_kern(map_):
    """Importeer click_bind.kern uit een bepaalde map (oude click_bind-modules eerst weg)."""
    for k in [k for k in sys.modules if k == "click_bind" or k.startswith("click_bind.")]:
        del sys.modules[k]
    while map_ in sys.path:
        sys.path.remove(map_)
    sys.path.insert(0, map_)
    importlib.invalidate_caches()
    kern = importlib.import_module("click_bind.kern")
    sys.path.remove(map_)
    return kern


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
        uit[kant] = {"dij": dij.name, "knie": knie.name, "voet": voet.name, "voetboom": voetboom,
                     "keten": keten, "voor": voor}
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


def pose(arm, B, kant):
    b = B[kant]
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


def statistiek(rek, afw):
    out = {}
    if rek is not None:
        out.update({"randen": int(len(rek)),
                    "rek_max": round(float(rek.max()), 1) if len(rek) else None,
                    "rek_p99": round(float(np.percentile(rek, 99)), 1) if len(rek) else None})
    if afw is not None and len(afw):
        out.update({"punten": int(len(afw)), "afw_max": round(float(afw.max()), 2),
                    "afw_p95": round(float(np.percentile(afw, 95)), 2)})
    return out


def rek_van(R, P, E, kies):
    """kies(e, mesh_index) geeft een bool-masker over randen."""
    rek = []
    for i, (r, p, e) in enumerate(zip(R, P, E)):
        es = e[kies(e, i)]
        if not len(es):
            continue
        l0 = np.linalg.norm(r[es[:, 0]] - r[es[:, 1]], axis=1)
        l1 = np.linalg.norm(p[es[:, 0]] - p[es[:, 1]], axis=1)
        ok = l0 > 1e-6
        rek.append((l1[ok] / l0[ok] - 1) * 100)
    return np.concatenate(rek) if rek else np.zeros(0)


def meet(R, P, Peig, E, sets, hoogte):
    uit = {}
    for naam, s in sets.items():
        if naam == "grens":
            continue
        rek = rek_van(R, P, E, lambda e, i, s=s: s[i][e[:, 0]] & s[i][e[:, 1]])
        afw = np.concatenate([np.linalg.norm(p[m] - q[m], axis=1) for p, q, m in zip(P, Peig, s)]) / hoogte * 100
        uit[naam] = statistiek(rek, afw if naam in ("schoen", "enkel") else None)
    sch, enk = sets["schoen"], sets["enkel"]
    rek = rek_van(R, P, E, lambda e, i: (sch[i][e[:, 0]] & enk[i][e[:, 1]]) | (enk[i][e[:, 0]] & sch[i][e[:, 1]]))
    uit["grens"] = statistiek(rek, None)
    return uit


def camera(sp, voor, kant):
    sc = bpy.context.scene
    lo, hi = sp.min(axis=0), sp.max(axis=0)
    c = Vector(((lo + hi) / 2).tolist())
    h = float(max(hi - lo)) * 1.6
    cam = bpy.data.objects.get("cam")
    if cam is None:
        cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam"))
        sc.collection.objects.link(cam)
    cam.data.type, cam.data.ortho_scale = "ORTHO", h
    zij = Vector((voor.y, -voor.x, 0)).normalized()
    if kant == "l":
        zij = -zij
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
    sc.render.resolution_x = sc.render.resolution_y = TEGEL
    if sc.world is None:
        sc.world = bpy.data.worlds.new("w")
    sc.world.color = (0.05, 0.05, 0.06)
    for i, o in enumerate(meshes):
        o.color = [(0.85, 0.72, 0.6, 1), (0.55, 0.75, 0.8, 1), (0.8, 0.8, 0.85, 1), (0.6, 0.8, 0.6, 1)][i % 4]
    sc.render.filepath = pad
    arm.hide_render = True
    bpy.ops.render.render(write_still=True)


def plak(rijen, pad):
    """rijen = [[png, ...], ...]; plakt tegels tot één png (boven: rechterbeen, onder: linkerbeen)."""
    beelden = []
    for rij in rijen:
        stuk = []
        for p in rij:
            im = bpy.data.images.load(p)
            a = np.array(im.pixels[:], dtype=np.float32).reshape(im.size[1], im.size[0], 4)
            bpy.data.images.remove(im)
            stuk.append(a)
        beelden.append(np.concatenate(stuk, axis=1))
    groot = np.concatenate(beelden[::-1], axis=0)  # pixels lopen van onder naar boven
    h, w = groot.shape[:2]
    im = bpy.data.images.new("vergelijk", w, h, alpha=False)
    im.pixels.foreach_set(groot.ravel())
    im.filepath_raw = pad
    im.file_format = "PNG"
    sc = bpy.context.scene
    sc.render.image_settings.color_mode = "RGB"
    sc.render.image_settings.compression = 100
    im.save_render(pad, scene=sc)
    for p in [p for rij in rijen for p in rij]:
        os.remove(p)


def main():
    t0 = time.time()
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

    been_r = [w >= DREMPEL for w in som(Weig, B["r"]["keten"])]
    been_l = [w >= DREMPEL for w in som(Weig, B["l"]["keten"])]
    alles = [np.ones(len(r), dtype=bool) for r in R]
    SETS = {}
    for k in "rl":
        schoen = [w >= DREMPEL for w in som(Weig, B[k]["voetboom"])]
        enkel = [(w >= DREMPEL) & ~s for w, s in zip(som(Weig, [B[k]["knie"]]), schoen)]
        SETS[k] = {"schoen": schoen, "enkel": enkel, "grens": None, "been_r": been_r, "been_l": been_l, "alles": alles}

    uit = {"model": NAAM, "blender": bpy.app.version_string, "hoogte_m": round(hoogte, 4),
           "pose": f"dij {DIJ} graden voor, knie {KNIE} graden achter, ander been in rust",
           "benen": {k: {x: B[k][x] for x in ("dij", "knie", "voet")} for k in "rl"},
           "kern_sha1": {}, "bind": {}, "kanten": {k: {} for k in "rl"}}
    tegels = {k: [] for k in "rl"}
    Peig = {}
    for k in "rl":
        pose(arm, B, k)
        Peig[k] = punten(meshes)
        uit["kanten"][k]["eigen"] = meet(R, Peig[k], Peig[k], E, SETS[k], hoogte)
        sp = np.concatenate([p[s | e] for p, s, e in zip(Peig[k], SETS[k]["schoen"], SETS[k]["enkel"])])
        camera(sp, B[k]["voor"], k)
        pad = os.path.join(UIT, f"_{NAAM}-{k}-eigen.png")
        render(arm, meshes, pad)
        tegels[k].append(pad)

    Wv = {}
    for v, map_ in CBMAPPEN.items():
        kern = laad_kern(map_)
        kp = os.path.join(map_, "click_bind", "kern.py")
        uit["kern_sha1"][v] = hashlib.sha1(open(kp, "rb").read()).hexdigest()[:12]
        uit.setdefault("kern_bevat", {})[v] = {"schoen_los": "def schoen_los" in open(kp, encoding="utf-8").read(),
                                                "dijas": "aslijn" in open(kp, encoding="utf-8").read()}
        rust(arm)
        strip(meshes)
        t = time.time()
        r = kern.bind(meshes, arm)
        uit["bind"][v] = {"sec": round(time.time() - t, 1), **{x: r.get(x) for x in ("lege_punten", "versie")}}
        Wv[v] = [lees(o, botten) for o in meshes]
        for k in "rl":
            pose(arm, B, k)
            P = punten(meshes)
            uit["kanten"][k][v] = meet(R, P, Peig[k], E, SETS[k], hoogte)
            sp = np.concatenate([p[s | e] for p, s, e in zip(Peig[k], SETS[k]["schoen"], SETS[k]["enkel"])])
            camera(sp, B[k]["voor"], k)
            pad = os.path.join(UIT, f"_{NAAM}-{k}-{v}.png")
            render(arm, meshes, pad)
            tegels[k].append(pad)
            print("CB_AS", NAAM, k, v, json.dumps(uit["kanten"][k][v]), flush=True)

    def verschil(a, b):
        halve = np.concatenate([np.abs(x - y).sum(axis=1) / 2 for x, y in zip(a, b)])
        maxabs = np.concatenate([np.abs(x - y).max(axis=1) for x, y in zip(a, b)])
        return halve, maxabs

    halve, maxabs = verschil(Wv["v3"], Wv["v2"])
    sch = {k: np.concatenate(SETS[k]["schoen"]) for k in "rl"}
    enk = {k: np.concatenate(SETS[k]["enkel"]) for k in "rl"}
    uit["v3_tegen_v2"] = {
        "punten_totaal": int(len(halve)),
        "punten_halve_som_>1%": int((halve > 0.01).sum()),
        "punten_max_bot_>1%": int((maxabs > 0.01).sum()),
        "max_halve_som": round(float(halve.max()), 4),
        "in_schoen_r_l": [int(((halve > 0.01) & sch[k]).sum()) for k in "rl"],
        "in_enkel_r_l": [int(((halve > 0.01) & enk[k]).sum()) for k in "rl"],
    }
    h2, _ = verschil(Wv["v2"], Wv["v1"])
    uit["v2_tegen_v1_punten_>1%"] = int((h2 > 0.01).sum())
    plak([tegels["r"], tegels["l"]], os.path.join(UIT, f"{NAAM}-vergelijk.png"))
    uit["sec_totaal"] = round(time.time() - t0, 1)
    with open(os.path.join(UIT, f"{NAAM}.json"), "w", encoding="utf-8") as fh:
        json.dump(uit, fh, indent=1, default=str)
    print("CB_AS klaar", NAAM, json.dumps(uit["v3_tegen_v2"]), flush=True)


main()
