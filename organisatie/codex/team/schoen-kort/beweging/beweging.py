"""SCHOEN-KORT-KEUR: probeer kort.patch te weerleggen in stap- en zijstap-poses (VRoid D, E, F).

Draaien:
  blender -b --factory-startup --python-exit-code 1 -P beweging.py -- <model.glb> <uitmap> <map basis> <map kort>
Elke <map> bevat een eigen click_bind:
  basis = git archive HEAD (Click Bind 0.2.3), kern.py op LF
  kort  = basis + schoen-los.patch (-p4) + schoen-as/as.patch (-p1) + schoen-grens/kort.patch (-p1)

Per model: een keer binden per variant, gewichten bewaren en hergebruiken.
Poses (per kant k, gespiegeld voor r en l), alleen benen gedraaid, wortel en heup in rust:
  stap : dij k 30 graden naar voren, knie k 20 graden naar achteren, andere dij 15 graden naar achteren.
         bewegend = been k (voor), staand = het andere (achter)
  zij  : dij k 30 graden naar buiten (abductie), ander been in rust. bewegend = k, staand = het andere
Sets (uit de EIGEN VRoid-gewichten, drempel 0,5), randen met beide punten in de set:
  schoen  : voet+tenen (beide benen)
  enkel   : onderbeen en geen schoen (beide benen)
  naad    : randen met een punt in schoen en een in enkel
  staand  : hele beenketen van het staande been (dij, onderbeen, voet, tenen)
  bewegend: hele beenketen van het bewegende been
  rest    : alle randen die in geen van de sets hierboven vallen
Rek per rand = (lengte in pose / lengte in rust - 1) * 100 (verlenging in %).
Verschil per rand = |rek kort| - |rek basis| in procentpunt (positief = kort slechter; ook samendrukken telt).
"""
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
MAPPEN = {"basis": ARGS[2], "kort": ARGS[3]}
NAAM = os.path.splitext(os.path.basename(MODEL))[0]
DREMPEL = 0.5
STAP_VOOR, STAP_KNIE, STAP_ACHTER = 30.0, 20.0, 15.0
ZIJ = 30.0
TEGEL = 638
os.makedirs(UIT, exist_ok=True)


def laad_kern(map_):
    for k in [k for k in sys.modules if k == "click_bind" or k.startswith("click_bind.")]:
        del sys.modules[k]
    sys.path.insert(0, map_)
    importlib.invalidate_caches()
    kern = importlib.import_module("click_bind.kern")
    sys.path.remove(map_)
    return kern


def rust(arm):
    for pb in arm.pose.bones:
        pb.matrix_basis = Matrix.Identity(4)
    bpy.context.view_layer.update()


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


def is_dij(b):
    n = b.name.lower()
    return b.use_deform and any(x in n for x in ("upperleg", "upleg", "thigh")) and "ik" not in n


def benen(arm):
    """Zelfde herkenning als as_pose.py, plus de richting naar buiten per been."""
    dijen = [b for b in arm.data.bones if is_dij(b)]
    x = lambda b: (arm.matrix_world @ b.head_local).x  # noqa: E731
    rechts = [b for b in dijen if any(t in b.name for t in ("_R_", ".R", "Right", "_R", "R_"))]
    links = [b for b in dijen if any(t in b.name for t in ("_L_", ".L", "Left", "_L", "L_"))]
    dij_r = rechts[0] if rechts else min(dijen, key=x)
    dij_l = links[0] if links else max(dijen, key=x)
    mw = arm.matrix_world
    uit = {}
    for kant, dij, ander in (("r", dij_r, dij_l), ("l", dij_l, dij_r)):
        knie = max((c for c in dij.children if c.use_deform), key=lambda c: len(c.children_recursive))
        voet = max((c for c in knie.children if c.use_deform), key=lambda c: len(c.children_recursive))
        keten = [dij.name] + [c.name for c in dij.children_recursive if c.use_deform]
        voetboom = [voet.name] + [c.name for c in voet.children_recursive]
        teen = next((c for c in voet.children_recursive), None)
        voor = Vector((0, -1, 0))
        if teen is not None:
            d = mw @ teen.tail_local - mw @ voet.head_local
            d.z = 0
            if d.length > 1e-6:
                voor = d.normalized()
        buiten = mw @ dij.head_local - mw @ ander.head_local
        buiten.z = 0
        buiten.normalize()
        uit[kant] = {"dij": dij.name, "knie": knie.name, "voet": voet.name, "voetboom": voetboom,
                     "keten": keten, "voor": voor, "buiten": buiten}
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


def zet_pose(arm, B, pose, k):
    ander = "l" if k == "r" else "r"
    rust(arm)
    if pose == "stap":
        draai_naar(arm, B[k]["dij"], B[k]["voor"], STAP_VOOR)
        draai_naar(arm, B[k]["knie"], -B[k]["voor"], STAP_KNIE)
        draai_naar(arm, B[ander]["dij"], -B[ander]["voor"], STAP_ACHTER)
    else:
        draai_naar(arm, B[k]["dij"], B[k]["buiten"], ZIJ)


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
    return np.concatenate(uit)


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


def strip(meshes):
    for o in meshes:
        mw = o.matrix_world.copy()
        o.parent = None
        o.matrix_world = mw
        for m in [m for m in o.modifiers if m.type == "ARMATURE"]:
            o.modifiers.remove(m)
        o.vertex_groups.clear()


def rek(R, P, E):
    l0 = np.linalg.norm(R[E[:, 0]] - R[E[:, 1]], axis=1)
    l1 = np.linalg.norm(P[E[:, 0]] - P[E[:, 1]], axis=1)
    return (l1 / np.maximum(l0, 1e-9) - 1) * 100


def kleur(meshes, offsets, rood):
    """Puntkleur: grijs, punten van slechter geworden randen rood."""
    for o, (a, b) in zip(meshes, offsets):
        attr = o.data.color_attributes.get("keur") or o.data.color_attributes.new("keur", "FLOAT_COLOR", "POINT")
        c = np.tile(np.array([0.75, 0.75, 0.78, 1.0], dtype=np.float32), (b - a, 1))
        c[rood[a:b]] = (1.0, 0.0, 0.0, 1.0)
        attr.data.foreach_set("color", c.ravel())
        o.data.color_attributes.active_color = attr
        o.data.update()


def camera(c, richting, breedte):
    sc = bpy.context.scene
    cam = bpy.data.objects.get("cam")
    if cam is None:
        cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam"))
        sc.collection.objects.link(cam)
    cam.data.type, cam.data.ortho_scale = "ORTHO", breedte
    cam.location = c + richting * 5
    cam.rotation_euler = (-richting).to_track_quat("-Z", "Y").to_euler()
    cam.data.clip_end = 50
    sc.camera = cam


def render(arm, pad):
    sc = bpy.context.scene
    sc.render.engine = "BLENDER_WORKBENCH"
    sc.display.shading.light = "STUDIO"
    sc.display.shading.color_type = "VERTEX"
    sc.display.shading.show_cavity = True
    sc.render.resolution_x = sc.render.resolution_y = TEGEL
    if sc.world is None:
        sc.world = bpy.data.worlds.new("w")
    sc.world.color = (0.05, 0.05, 0.06)
    sc.render.filepath = pad
    arm.hide_render = True
    bpy.ops.render.render(write_still=True)


def plak(paden, pad):
    stuk = []
    for p in paden:
        im = bpy.data.images.load(p)
        stuk.append(np.array(im.pixels[:], dtype=np.float32).reshape(im.size[1], im.size[0], 4))
        bpy.data.images.remove(im)
    stuk.insert(1, np.ones((TEGEL, 4, 4), dtype=np.float32))  # witte scheidingslijn
    groot = np.concatenate(stuk, axis=1)
    h, w = groot.shape[:2]
    im = bpy.data.images.new("vergelijk", w, h, alpha=False)
    im.pixels.foreach_set(groot.ravel())
    sc = bpy.context.scene
    sc.render.image_settings.color_mode = "RGB"
    im.save_render(pad, scene=sc)
    for p in paden:
        os.remove(p)


def stats(x):
    if not len(x):
        return {"randen": 0}
    return {"randen": int(len(x)), "max": round(float(x.max()), 1), "p99": round(float(np.percentile(x, 99)), 1)}


def main():
    t0 = time.time()
    arm, meshes = laden()
    B = benen(arm)
    botten = [b.name for b in arm.data.bones if b.use_deform]
    R = punten(meshes)
    offsets, E, n = [], [], 0
    for o in meshes:
        e = np.zeros(len(o.data.edges) * 2, dtype=np.int64)
        o.data.edges.foreach_get("vertices", e)
        E.append(e.reshape(-1, 2) + n)
        offsets.append((n, n + len(o.data.vertices)))
        n += len(o.data.vertices)
    E = np.concatenate(E)
    zmin = float(R[:, 2].min())
    hoogte = float(R[:, 2].max() - zmin)
    Weig = np.concatenate([lees(o, botten) for o in meshes])
    som = lambda namen: Weig[:, [botten.index(x) for x in namen if x in botten]].sum(axis=1)  # noqa: E731
    schoen = (som(B["r"]["voetboom"]) >= DREMPEL) | (som(B["l"]["voetboom"]) >= DREMPEL)
    enkel = ((som([B["r"]["knie"]]) >= DREMPEL) | (som([B["l"]["knie"]]) >= DREMPEL)) & ~schoen
    been = {k: som(B[k]["keten"]) >= DREMPEL for k in "rl"}
    beide = lambda m: m[E[:, 0]] & m[E[:, 1]]  # noqa: E731
    naad = (schoen[E[:, 0]] & enkel[E[:, 1]]) | (enkel[E[:, 0]] & schoen[E[:, 1]])

    uit = {"model": NAAM, "blender": bpy.app.version_string, "hoogte_m": round(hoogte, 4),
           "randen_totaal": int(len(E)),
           "poses": {"stap": f"dij voor {STAP_VOOR} graden, knie {STAP_KNIE} graden, andere dij {STAP_ACHTER} graden achter",
                     "zij": f"dij {ZIJ} graden naar buiten, ander been in rust"},
           "benen": {k: {x: B[k][x] for x in ("dij", "knie", "voet")} for k in "rl"},
           "verschil": "|rek kort| - |rek basis| in procentpunt; positief = kort slechter",
           "bind": {}, "gewicht_kort_tegen_basis": {}, "uitslag": {}}

    W = {}
    for v, map_ in MAPPEN.items():
        kern = laad_kern(map_)
        kp = os.path.join(map_, "click_bind", "kern.py")
        tekst = open(kp, encoding="utf-8").read()
        rust(arm)
        strip(meshes)
        t = time.time()
        r = kern.bind(meshes, arm)
        uit["bind"][v] = {"sec": round(time.time() - t, 1), "lege_punten": r.get("lege_punten"),
                          "versie": r.get("versie"), "schoen_los": "def schoen_los" in tekst,
                          "kort_poort": "len(voeten) != 2" in tekst}
        W[v] = [lees(o, botten) for o in meshes]
    halve = np.concatenate([np.abs(a - b).sum(axis=1) / 2 for a, b in zip(W["kort"], W["basis"])])
    uit["gewicht_kort_tegen_basis"] = {"punten": int(len(halve)), "punten_>1%": int((halve > 0.01).sum()),
                                       "max_halve_som": round(float(halve.max()), 4)}

    def zet_gewichten(v):
        for o, w in zip(meshes, W[v]):
            schrijf(o, botten, w)

    ergste_model = None
    for pose in ("stap", "zij"):
        for k in "rl":
            ander = "l" if k == "r" else "r"
            sets = {"schoen": beide(schoen), "enkel": beide(enkel), "naad": naad,
                    "staand": beide(been[ander]), "bewegend": beide(been[k])}
            sets["rest"] = ~np.any(np.stack(list(sets.values())), axis=0)
            P, RK = {}, {}
            for v in MAPPEN:
                zet_gewichten(v)
                zet_pose(arm, B, pose, k)
                P[v] = punten(meshes)
                RK[v] = rek(R, P[v], E)
            d = np.abs(RK["kort"]) - np.abs(RK["basis"])
            res = {}
            for s, m in sets.items():
                dm = d[m]
                rij = {"basis": stats(RK["basis"][m]), "kort": stats(RK["kort"][m]),
                       "slechter_>5": int((dm > 5).sum()), "slechter_>20": int((dm > 20).sum()),
                       "beter_>5": int((dm < -5).sum()),
                       "verschil_max": round(float(dm.max()), 1) if len(dm) else None}
                if len(dm) and dm.max() > 0:
                    i = np.flatnonzero(m)[int(np.argmax(dm))]
                    a = int(E[i, 0])
                    rij["ergste"] = {"bot": botten[int(np.argmax(Weig[a]))],
                                     "hoogte_pct": round((float(R[a, 2]) - zmin) / hoogte * 100, 1),
                                     "rek_basis": round(float(RK["basis"][i]), 1),
                                     "rek_kort": round(float(RK["kort"][i]), 1)}
                res[s] = rij
            res["alles"] = {"basis": stats(RK["basis"]), "kort": stats(RK["kort"]),
                            "slechter_>5": int((d > 5).sum()), "slechter_>20": int((d > 20).sum()),
                            "beter_>5": int((d < -5).sum())}
            uit["uitslag"][f"{pose}_{k}"] = res
            print("KORT", NAAM, pose, k, json.dumps({s: (r["slechter_>5"], r["slechter_>20"], r.get("verschil_max"))
                                                       for s, r in res.items()}), flush=True)
            i = int(np.argmax(d))
            if ergste_model is None or d[i] > ergste_model[0]:
                ergste_model = (float(d[i]), pose, k, i, d.copy())

    # Beeld van de ergste verslechtering: basis links, kort rechts, slechter geworden randen (>5 pp) rood.
    dmax, pose, k, i, d = ergste_model
    rood = np.zeros(len(R), dtype=bool)
    slecht = E[d > 5]
    rood[slecht.ravel()] = True
    kleur(meshes, offsets, rood)
    a = int(E[i, 0])
    uit["beeld"] = {"pose": pose, "kant": k, "verschil_pp": round(dmax, 1),
                    "bot": botten[int(np.argmax(Weig[a]))],
                    "hoogte_pct": round((float(R[a, 2]) - zmin) / hoogte * 100, 1),
                    "links": "basis", "rechts": "kort", "rood": "randen met |rek kort| - |rek basis| > 5 pp"}
    paden = []
    for v in MAPPEN:
        zet_gewichten(v)
        zet_pose(arm, B, pose, k)
        P = punten(meshes)
        if v == "basis":
            c = Vector(((P[E[i, 0]] + P[E[i, 1]]) / 2).tolist())
            # kijk vanaf de kant waar het punt naar buiten wijst (horizontaal), anders van voren
            mid = P.mean(axis=0)
            rv = Vector((float(c.x - mid[0]), float(c.y - mid[1]), 0.0))
            richting = rv.normalized() if rv.length > 1e-4 else -B[k]["voor"]
            richting = (richting + Vector((0, 0, 0.25))).normalized()
            camera(c, richting, hoogte * 0.3)
        pad = os.path.join(UIT, f"_{NAAM}-{v}.png")
        render(arm, pad)
        paden.append(pad)
    plak(paden, os.path.join(UIT, f"{NAAM}-ergste.png"))
    uit["sec_totaal"] = round(time.time() - t0, 1)
    with open(os.path.join(UIT, f"{NAAM}.json"), "w", encoding="utf-8") as fh:
        json.dump(uit, fh, indent=1, default=str)
    print("KORT klaar", NAAM, json.dumps(uit["beeld"]), flush=True)


main()
