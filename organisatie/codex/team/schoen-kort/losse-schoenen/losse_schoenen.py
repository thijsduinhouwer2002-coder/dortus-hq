"""SCHOEN-KORT-KEUR: losse schoenen. Probeert kort.patch te weerleggen op meshes die anders zijn opgedeeld.

Draaien (een testmodel per keer):
  blender -b --factory-startup --python-exit-code 1 -P losse_schoenen.py -- <model.glb> <uitmap> <map basis> <map kort> <testmodel>
testmodel:
  orig      : de meshes zoals ze uit het bestand komen (VRoid: schoen zit in Body)
  los       : vlakken waarvan alle punten voet+tenen >= 0,5 (eigen VRoid-gewichten, een van beide kanten) naar mesh "Schoenen"
  pervoet   : idem, maar linker- en rechterschoen elk een eigen mesh ("Schoen_r", "Schoen_l")
  materiaal : vlakken met een materiaal dat "Shoes" in de naam heeft naar mesh "Schoenen" (Separate by Material)
Laden, pose, puntsets en maten komen letterlijk uit team/schoen-as-pose/def/as_pose.py.
Naad: punten in verschillende meshes die in rust samenvallen (afstand < 1e-5); opening = afstand in pose.
"""
import hashlib
import importlib
import json
import math
import os
import sys
import time

import bmesh
import bpy
import numpy as np
from mathutils import Matrix, Vector, kdtree

ARGS = sys.argv[sys.argv.index("--") + 1:]
MODEL, UIT = ARGS[0], os.path.abspath(ARGS[1])
CBMAPPEN = {"basis": ARGS[2], "kort": ARGS[3]}
TEST = ARGS[4]
NAAM = os.path.splitext(os.path.basename(MODEL))[0] + "-" + TEST
DIJ, KNIE = 60.0, 85.0
DREMPEL = 0.5
TEGEL = 420
SAMEN = 1e-5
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


def afsplitsen(o, vlakmasker, naam):
    """Nieuwe mesh met de vlakken uit vlakmasker; die vlakken gaan uit o weg. Randpunten worden verdubbeld."""
    nieuw = o.copy()
    nieuw.data = o.data.copy()
    nieuw.name = nieuw.data.name = naam
    for c in o.users_collection:
        c.objects.link(nieuw)
    for obj, weg in ((nieuw, ~vlakmasker), (o, vlakmasker)):
        bm = bmesh.new()
        bm.from_mesh(obj.data)
        bm.faces.ensure_lookup_table()
        bmesh.ops.delete(bm, geom=[bm.faces[i] for i in np.flatnonzero(weg).tolist()], context="FACES")
        losse = [v for v in bm.verts if not v.link_faces]
        if losse:
            bmesh.ops.delete(bm, geom=losse, context="VERTS")
        bm.to_mesh(obj.data)
        bm.free()
        obj.data.update()
    return nieuw


def vlakken_alle(o, pmasker):
    n = len(o.data.polygons)
    uit = np.zeros(n, dtype=bool)
    for p in o.data.polygons:
        uit[p.index] = bool(pmasker[list(p.vertices)].all())
    return uit


def opdelen(arm, meshes, B, botten):
    """Maakt het testmodel. Geeft de nieuwe lijst meshes en de namen van de afgesplitste meshes."""
    if TEST == "orig":
        return meshes, []
    nieuw = []
    for o in list(meshes):
        W = lees(o, botten)
        som = {k: W[:, [botten.index(n) for n in B[k]["voetboom"] if n in botten]].sum(axis=1) >= DREMPEL for k in "rl"}
        if TEST == "materiaal":
            idx = [i for i, s in enumerate(o.material_slots) if s.material and "shoes" in s.material.name.lower()]
            mat = np.zeros(len(o.data.polygons), dtype=np.int64)
            o.data.polygons.foreach_get("material_index", mat)
            groepen = {"Schoenen": np.isin(mat, idx)} if idx else {}
        elif TEST == "los":
            groepen = {"Schoenen": vlakken_alle(o, som["r"] | som["l"])}
        elif TEST == "pervoet":
            groepen = {"Schoen_r": vlakken_alle(o, som["r"]), "Schoen_l": vlakken_alle(o, som["l"])}
        else:
            raise SystemExit("onbekend testmodel " + TEST)
        for nm, vm in groepen.items():
            if not vm.any():
                continue
            # vlakindex verschuift na eerdere afsplitsing: opnieuw berekenen op de huidige o
            if nm == "Schoen_l" and TEST == "pervoet":
                W = lees(o, botten)
                vm = vlakken_alle(o, W[:, [botten.index(n) for n in B["l"]["voetboom"] if n in botten]].sum(axis=1) >= DREMPEL)
            n = afsplitsen(o, vm, nm if not nieuw or nm not in [x.name for x in nieuw] else nm + "_" + o.name)
            nieuw.append(n)
    return meshes + nieuw, [x.name for x in nieuw]


def naadparen(meshes, R):
    """Paren (mesh a, punt i, mesh b, punt j) die in rust samenvallen maar in verschillende meshes zitten."""
    alle = np.concatenate(R)
    eigen = np.concatenate([np.full(len(r), k) for k, r in enumerate(R)])
    loc = np.concatenate([np.arange(len(r)) for r in R])
    kd = kdtree.KDTree(len(alle))
    for i, c in enumerate(alle):
        kd.insert(c.tolist(), i)
    kd.balance()
    paren = []
    for i, c in enumerate(alle):
        for _, j, _ in kd.find_range(c.tolist(), SAMEN):
            if j > i and eigen[j] != eigen[i]:
                paren.append((int(eigen[i]), int(loc[i]), int(eigen[j]), int(loc[j])))
    return paren


def opening(P, paren, hoogte, namen):
    """Max opening per meshpaar in mm (aanname: eenheid meter) en in % van de modelhoogte."""
    per = {}
    for a, i, b, j in paren:
        d = float(np.linalg.norm(P[a][i] - P[b][j]))
        sl = " + ".join(sorted((namen[a], namen[b])))
        per[sl] = max(per.get(sl, 0.0), d)
    return {k: {"mm": round(v * 1000, 2), "pct_hoogte": round(v / hoogte * 100, 3)} for k, v in sorted(per.items())}


def main():
    t0 = time.time()
    arm, meshes = laden()
    B = benen(arm)
    botten = [b.name for b in arm.data.bones if b.use_deform]
    meshes, afgesplitst = opdelen(arm, meshes, B, botten)
    namen = [o.name for o in meshes]
    R = punten(meshes)
    E = [randen(o) for o in meshes]
    alle = np.concatenate(R)
    hoogte = float(alle[:, 2].max() - alle[:, 2].min())
    Weig = [lees(o, botten) for o in meshes]
    paren = naadparen(meshes, R)

    def som(Ws, nm):
        idx = [botten.index(n) for n in nm if n in botten]
        return [w[:, idx].sum(axis=1) for w in Ws]

    been_r = [w >= DREMPEL for w in som(Weig, B["r"]["keten"])]
    been_l = [w >= DREMPEL for w in som(Weig, B["l"]["keten"])]
    allesm = [np.ones(len(r), dtype=bool) for r in R]
    SETS = {}
    for k in "rl":
        schoen = [w >= DREMPEL for w in som(Weig, B[k]["voetboom"])]
        enkel = [(w >= DREMPEL) & ~s for w, s in zip(som(Weig, [B[k]["knie"]]), schoen)]
        SETS[k] = {"schoen": schoen, "enkel": enkel, "grens": None, "been_r": been_r, "been_l": been_l, "alles": allesm}

    uit = {"model": NAAM, "testmodel": TEST, "blender": bpy.app.version_string, "hoogte_m": round(hoogte, 4),
           "pose": f"dij {DIJ} graden voor, knie {KNIE} graden achter, ander been in rust",
           "meshes": {o.name: len(o.data.vertices) for o in meshes}, "afgesplitst": afgesplitst,
           "schoenpunten_per_mesh_r_l": {o.name: [int(SETS[k]["schoen"][i].sum()) for k in "rl"] for i, o in enumerate(meshes)},
           "naadparen": len(paren),
           "naadparen_per_meshpaar": {},
           "kern_sha1": {}, "bind": {}, "kanten": {k: {} for k in "rl"}, "naad": {k: {} for k in "rl"}}
    for a, _, b, _ in paren:
        sl = " + ".join(sorted((namen[a], namen[b])))
        uit["naadparen_per_meshpaar"][sl] = uit["naadparen_per_meshpaar"].get(sl, 0) + 1
    print("CB_LOS", NAAM, json.dumps({x: uit[x] for x in ("meshes", "schoenpunten_per_mesh_r_l", "naadparen_per_meshpaar")}), flush=True)
    tegels = {k: [] for k in "rl"}
    Peig = {}
    for k in "rl":
        pose(arm, B, k)
        Peig[k] = punten(meshes)
        uit["kanten"][k]["eigen"] = meet(R, Peig[k], Peig[k], E, SETS[k], hoogte)
        uit["naad"][k]["eigen"] = opening(Peig[k], paren, hoogte, namen)
        sp = np.concatenate([p[s | e] for p, s, e in zip(Peig[k], SETS[k]["schoen"], SETS[k]["enkel"])])
        camera(sp, B[k]["voor"], k)
        pad = os.path.join(UIT, f"_{NAAM}-{k}-eigen.png")
        render(arm, meshes, pad)
        tegels[k].append(pad)

    Wv = {}
    for v, map_ in CBMAPPEN.items():
        kern = laad_kern(map_)
        kp = os.path.join(map_, "click_bind", "kern.py")
        tekst = open(kp, encoding="utf-8").read()
        uit["kern_sha1"][v] = hashlib.sha1(open(kp, "rb").read()).hexdigest()[:12]
        uit.setdefault("kern_bevat", {})[v] = {"schoen_los": "def schoen_los" in tekst, "dijas": "aslijn" in tekst,
                                                "kort": "0.15 * (zd - zk)" in tekst}
        rust(arm)
        strip(meshes)
        t = time.time()
        r = kern.bind(meshes, arm)
        uit["bind"][v] = {"sec": round(time.time() - t, 1), **{x: r.get(x) for x in ("lege_punten", "versie")}}
        Wv[v] = [lees(o, botten) for o in meshes]
        if v == "basis":
            # Voorwaarde van kort.patch nagerekend op de basisgewichten, per mesh
            kk = laad_kern(CBMAPPEN["kort"])
            wortel, _, _, voeten = kk._wortel_en_benen(arm, botten)
            uit["voorwaarde_op_basis"] = {}
            for o, W in zip(meshes, Wv[v]):
                rij = []
                for voet, _ in voeten:
                    s = W[:, voet].sum(axis=1) >= kk.VOET_DREMPEL
                    rij.append({"schoenpunten": int(s.sum()),
                                "wortel_gem": round(float(W[s][:, wortel].sum(axis=1).mean()), 4) if s.any() else None})
                uit["voorwaarde_op_basis"][o.name] = rij
        for k in "rl":
            pose(arm, B, k)
            P = punten(meshes)
            uit["kanten"][k][v] = meet(R, P, Peig[k], E, SETS[k], hoogte)
            uit["naad"][k][v] = opening(P, paren, hoogte, namen)
            sp = np.concatenate([p[s | e] for p, s, e in zip(Peig[k], SETS[k]["schoen"], SETS[k]["enkel"])])
            camera(sp, B[k]["voor"], k)
            pad = os.path.join(UIT, f"_{NAAM}-{k}-{v}.png")
            render(arm, meshes, pad)
            tegels[k].append(pad)
            print("CB_LOS", NAAM, k, v, json.dumps(uit["kanten"][k][v]), json.dumps(uit["naad"][k][v]), flush=True)

    uit["kort_tegen_basis_punten_>1%"] = {}
    for o, a, b in zip(meshes, Wv["kort"], Wv["basis"]):
        halve = np.abs(a - b).sum(axis=1) / 2
        uit["kort_tegen_basis_punten_>1%"][o.name] = {"punten": int(len(halve)), ">1%": int((halve > 0.01).sum()),
                                                      "max_halve_som": round(float(halve.max()), 4) if len(halve) else 0}
    plak([tegels["r"], tegels["l"]], os.path.join(UIT, f"{NAAM}.png"))
    uit["sec_totaal"] = round(time.time() - t0, 1)
    with open(os.path.join(UIT, f"{NAAM}.json"), "w", encoding="utf-8") as fh:
        json.dump(uit, fh, indent=1, default=str)
    print("CB_LOS klaar", NAAM, json.dumps(uit["kort_tegen_basis_punten_>1%"]), flush=True)


main()
