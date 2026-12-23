"""M22: scheurt de VRoid-schoen in Click Bind doordat hij aan een bot op de vloer hangt?

Draaien, een model per keer:
  blender -b --factory-startup --python-exit-code 1 -P schoen_vloer.py -- <model.glb> <uitmap> [heur=TEMPERANCE|BLENDER]

Code: code/click_bind = Click Bind 0.2.3 met een schakelaar, hulp.VLOERKETEN (vloerketen.patch). Producten blijft dicht.
Per model: eigen gewichten van de maker, dan drie keer binden vanaf nul:
  voor  = schakelaar uit (0.2.3) | voor2 = nog eens, zo weten we de ruis | na = schakelaar aan
Poses (per been a = +x, b = -x, uit de vorm van de rig: posecontrole.ledematen):
  knie: dij 60 naar voren, knie 85 terug (schoen_bot.py) | stap: 30/20, andere dij 15 achter (beweging.py)
  zij : dij 30 naar buiten | hurk: beide dijen 80 naar voren, knieen 90 terug (kruis) | arm: beide bovenarmen 65 omhoog
Sets uit de EIGEN gewichten (>= 0,5): schoen = voet+tenen, enkel = onderbeen, dij = bovenbeen, naad = schoen tegen enkel,
  rest = alle andere randen. Maten per set: rek_max/p99 (% van rust), rek_h (% modelhoogte), afw_max/p95 (afstand tot de
  pose met eigen gewichten, % modelhoogte).
Per rand: slechter = |rek| na min het hoogste van |rek| voor, voor2 en eigen, in procentpunt.
Schrijft <uitmap>/<model>.json en <model>-schoen-knie.png. Het oordeel velt oordeel.py.
"""
import json
import math
import os
import sys
import time

import bpy
import numpy as np
from mathutils import Matrix, Vector

HIER = os.path.dirname(os.path.abspath(__file__))
ARGS = sys.argv[sys.argv.index("--") + 1:]
MODEL, UIT = ARGS[0], os.path.abspath(ARGS[1])
HEUR = next((a.split("=")[1] for a in ARGS[2:] if a.startswith("heur=")), "TEMPERANCE")
NAAM = os.path.splitext(os.path.basename(MODEL))[0]
sys.path.insert(0, os.path.join(HIER, "code"))
from click_bind import hulp, kern, posecontrole  # noqa: E402

DREMPEL = 0.5
TEGEL = 480
KLEUREN = [(0.85, 0.72, 0.6, 1), (0.55, 0.75, 0.8, 1), (0.8, 0.8, 0.85, 1), (0.6, 0.8, 0.6, 1)]


# ---------------------------------------------------------------- laden en poses (uit schoen_bot.py en beweging.py)
def rust(arm):
    for pb in arm.pose.bones:
        pb.matrix_basis = Matrix.Identity(4)
    bpy.context.view_layer.update()


def laden():
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o)
    bpy.ops.import_scene.gltf(filepath=MODEL, bone_heuristic=HEUR)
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
        if o.animation_data:
            o.animation_data_clear()
    rust(arm)
    return arm, meshes


def benen(arm, botten, hoogte):
    led = posecontrole.ledematen(arm, botten, hoogte)
    voor = posecontrole._voor(arm)
    uit = {}
    for s, keten in led["been"]:
        dij, knie = keten[0], keten[1]
        kids = [c for c in knie.children if c.use_deform]
        voet = max(kids, key=lambda c: len(c.children_recursive)) if kids else None
        uit["a" if s > 0 else "b"] = {
            "dij": dij.name, "knie": knie.name, "voet": voet.name if voet else None,
            "voetboom": [voet.name] + [c.name for c in voet.children_recursive] if voet else []}
    mw = arm.matrix_world
    if len(uit) == 2:
        d = mw @ arm.data.bones[uit["a"]["dij"]].head_local - mw @ arm.data.bones[uit["b"]["dij"]].head_local
        d.z = 0
        d.normalize()
        uit["a"]["buiten"], uit["b"]["buiten"] = d, -d
    return uit, [k[0].name for _s, k in led["arm"]], voor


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


def zet_pose(arm, B, armen, voor, pose):
    rust(arm)
    soort, _, k = pose.partition("_")
    if soort == "arm":
        for n in armen:
            draai_naar(arm, n, Vector((0, 0, 1)), 65)
    elif soort == "hurk":
        for b in B.values():
            draai_naar(arm, b["dij"], voor, 80)
            draai_naar(arm, b["knie"], -voor, 90)
    elif soort == "knie":
        draai_naar(arm, B[k]["dij"], voor, 60)
        draai_naar(arm, B[k]["knie"], -voor, 85)
    elif soort == "stap":
        draai_naar(arm, B[k]["dij"], voor, 30)
        draai_naar(arm, B[k]["knie"], -voor, 20)
        draai_naar(arm, B["b" if k == "a" else "a"]["dij"], -voor, 15)
    elif soort == "zij":
        draai_naar(arm, B[k]["dij"], B[k]["buiten"], 30)


# ---------------------------------------------------------------- punten, randen, gewichten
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


def randen(meshes):
    uit, n = [], 0
    for o in meshes:
        e = np.zeros(len(o.data.edges) * 2, dtype=np.int64)
        o.data.edges.foreach_get("vertices", e)
        uit.append(e.reshape(-1, 2) + n)
        n += len(o.data.vertices)
    return np.concatenate(uit)


def lees(meshes, botten):
    nr = {n: j for j, n in enumerate(botten)}
    uit = []
    for o in meshes:
        kol = {g.index: nr[g.name] for g in o.vertex_groups if g.name in nr}
        W = np.zeros((len(o.data.vertices), len(botten)))
        for v in o.data.vertices:
            for g in v.groups:
                j = kol.get(g.group)
                if j is not None:
                    W[v.index, j] += g.weight
        uit.append(W)
    return np.concatenate(uit)


def strip(arm, meshes):
    rust(arm)
    for o in meshes:
        mw = o.matrix_world.copy()
        o.parent = None
        o.matrix_world = mw
        for m in [m for m in o.modifiers if m.type == "ARMATURE"]:
            o.modifiers.remove(m)
        o.vertex_groups.clear()
    bpy.context.view_layer.update()


# ---------------------------------------------------------------- meten
def rek_van(R, P, E, hoogte):
    """(rek in % van rust, verlenging in % van de hoogte); randen korter dan 0,001% van de hoogte tellen als 0 rek."""
    l0 = np.linalg.norm(R[E[:, 0]] - R[E[:, 1]], axis=1)
    l1 = np.linalg.norm(P[E[:, 0]] - P[E[:, 1]], axis=1)
    ok = l0 > 1e-5 * hoogte
    return np.where(ok, (l1 / np.where(ok, l0, 1) - 1) * 100, 0.0), (l1 - l0) / hoogte * 100


def maten(rek, rek_h, afw, sr, sp):
    uit = {"randen": int(sr.sum())}
    if sr.any():
        uit.update(rek_max=round(float(rek[sr].max()), 2), rek_p99=round(float(np.percentile(rek[sr], 99)), 2),
                   rek_h=round(float(rek_h[sr].max()), 3))
    if sp is not None and sp.any():
        uit.update(afw_max=round(float(afw[sp].max()), 3), afw_p95=round(float(np.percentile(afw[sp], 95)), 3))
    return uit


def gewicht_op(W, kol, schoen):
    if not kol:
        return {"schoen_gem": 0.0, "schoen_max": 0.0, "alles_max": 0.0, "punten_>0.01": 0}
    w = W[:, kol].sum(axis=1)
    s = w[schoen] if schoen.any() else np.zeros(1)
    return {"schoen_gem": round(float(s.mean()), 4), "schoen_max": round(float(s.max()), 4),
            "alles_max": round(float(w.max()), 4), "punten_>0.01": int((w > 0.01).sum())}


# ---------------------------------------------------------------- beeld
def opzet(arm, meshes):
    sc = bpy.context.scene
    sc.render.engine = "BLENDER_WORKBENCH"
    sc.display.shading.light = "STUDIO"
    sc.display.shading.color_type = "OBJECT"
    sc.display.shading.show_cavity = True
    sc.view_settings.view_transform = "Standard"
    sc.render.resolution_x = sc.render.resolution_y = TEGEL
    sc.render.resolution_percentage = 100
    if sc.world is None:
        sc.world = bpy.data.worlds.new("w")
    sc.world.color = (0.05, 0.05, 0.06)
    for i, o in enumerate(meshes):
        o.color = KLEUREN[i % 4]
    arm.hide_render = True
    cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam"))
    sc.collection.objects.link(cam)
    sc.camera = cam
    return cam


def kiek(cam, midden, richting, breedte, hoogte, pad):
    cam.data.type, cam.data.ortho_scale = "ORTHO", breedte
    cam.data.clip_start, cam.data.clip_end = 0.001 * hoogte, 20 * hoogte
    cam.location = midden + richting * (5 * hoogte)
    cam.rotation_euler = (-richting).to_track_quat("-Z", "Y").to_euler()
    bpy.context.scene.render.filepath = pad
    bpy.ops.render.render(write_still=True)


def plak(rijen, pad):
    """rijen: lijst van lijsten met png-paden, bovenste rij eerst."""
    groot = []
    for rij in rijen:
        stuk = []
        for p in rij:
            im = bpy.data.images.load(p)
            a = np.zeros(im.size[0] * im.size[1] * 4, dtype=np.float32)
            im.pixels.foreach_get(a)
            stuk.append(a.reshape(im.size[1], im.size[0], 4))
            bpy.data.images.remove(im)
        groot.append(np.concatenate(stuk, axis=1))
    groot = np.concatenate(groot[::-1], axis=0)  # Blender telt pixels van onder naar boven
    h, w = groot.shape[:2]
    im = bpy.data.images.new("vergelijk", w, h, alpha=False)
    im.pixels.foreach_set(np.ascontiguousarray(groot, dtype=np.float32).ravel())
    im.filepath_raw, im.file_format = pad, "PNG"
    im.save()
    for rij in rijen:
        for p in rij:
            os.remove(p)


# ---------------------------------------------------------------- hoofdlijn
def main():
    t0 = time.time()
    os.makedirs(UIT, exist_ok=True)
    arm, meshes = laden()
    botten = [b.name for b in arm.data.bones if b.use_deform]
    nr = {n: j for j, n in enumerate(botten)}
    R, E = punten(meshes), randen(meshes)
    hoogte = float(np.ptp(R[:, 2]))
    B, armen, voor = benen(arm, botten, hoogte)

    lijst = {}
    for v, aan in (("voor", False), ("na", True)):
        hulp.VLOERKETEN = aan
        lijst[v] = hulp.standaard(arm)
    hulp.VLOERKETEN = False
    vloer = [n for n, reden in lijst["na"].items() if reden == "root on the floor"]
    vloerkol = [nr[n] for n in vloer]

    Weig = lees(meshes, botten)
    som = lambda namen: Weig[:, [nr[n] for n in namen if n in nr]].sum(axis=1)  # noqa: E731
    beide = lambda m: m[E[:, 0]] & m[E[:, 1]]  # noqa: E731
    SP, SR = {}, {}
    schoen = np.zeros(len(R), dtype=bool)
    for k, b in B.items():
        sch = som(b["voetboom"]) >= DREMPEL
        enk = (som([b["knie"]]) >= DREMPEL) & ~sch
        SP[f"schoen_{k}"], SP[f"enkel_{k}"], SP[f"dij_{k}"] = sch, enk, (som([b["dij"]]) >= DREMPEL) & ~sch & ~enk
        SR[f"naad_{k}"] = (sch[E[:, 0]] & enk[E[:, 1]]) | (enk[E[:, 0]] & sch[E[:, 1]])
        schoen |= sch
    for s, m in SP.items():
        SR[s] = beide(m)
    SR["rest"] = ~np.any(np.stack(list(SR.values())), axis=0) if SR else np.ones(len(E), dtype=bool)
    SP["rest"] = ~np.any(np.stack(list(SP.values())), axis=0) if SP else np.ones(len(R), dtype=bool)

    poses = [f"{p}_{k}" for p in ("knie", "stap", "zij") for k in B] if len(B) == 2 else [f"knie_{k}" for k in B]
    poses += (["hurk"] if B else []) + (["arm"] if armen else [])
    uit = {"model": NAAM, "blender": bpy.app.version_string, "heur": HEUR, "hoogte": round(hoogte, 4), "punten": len(R),
           "randen": len(E), "benen": {k: {x: b[x] for x in ("dij", "knie", "voet")} for k, b in B.items()},
           "armen": armen, "voorkant": [round(x, 2) for x in voor], "vloerbotten": vloer,
           "overgeslagen": {v: sorted(l) for v, l in lijst.items()}, "schoenpunten": int(schoen.sum()),
           "bind": {}, "gewicht_vloer": {"eigen": gewicht_op(Weig, vloerkol, schoen)}, "poses": {}}

    cam = opzet(arm, meshes)
    knieplek, tegels = {}, {}

    def beelden(v, P, k):
        b = B[k]
        richting = (b.get("buiten", Vector((1, 0, 0))) + voor * 0.4).normalized()
        if v == "eigen":
            mw = arm.matrix_world
            sp = P[SP[f"schoen_{k}"]]
            if len(sp):
                mid, maat = Vector(((sp.min(axis=0) + sp.max(axis=0)) / 2).tolist()), float(np.ptp(sp, axis=0).max()) * 2.2
            else:
                mid, maat = mw @ arm.pose.bones[b["knie"]].tail, 0.25 * hoogte
            knieplek[k] = [("knie", mw @ arm.pose.bones[b["knie"]].head, 0.32 * hoogte), ("schoen", mid, maat)]
        for wat, mid, maat in knieplek[k]:
            pad = os.path.join(UIT, f"_{NAAM}-{k}-{wat}-{v}.png")
            kiek(cam, mid, richting, maat, hoogte, pad)
            tegels.setdefault((k, wat), []).append(pad)

    P = {}
    for v in ("eigen", "voor", "voor2", "na"):
        if v != "eigen":
            strip(arm, meshes)
            hulp.VLOERKETEN = v == "na"
            t = time.time()
            try:
                r = kern.bind(meshes, arm)
            finally:
                hulp.VLOERKETEN = False
            uit["bind"][v] = {"sec": round(time.time() - t, 1)}
            for x in ("lege_punten", "hulpbotten", "delen", "delen_fout", "oppervlak_punten", "oppervlak_fout",
                      "pose_rek", "pose_waarschuwingen", "pose_fout", "botten_zonder_gewicht_echt", "huid_lege_punten"):
                uit["bind"][v][x] = r.get(x)
            uit["bind"][v]["handen"] = [h.get("status") for h in r.get("handen", [])]
            W = lees(meshes, botten)
            uit["gewicht_vloer"][v] = gewicht_op(W, vloerkol, schoen)
            if v == "voor":
                Wvoor = W
            else:
                halve = np.abs(W - Wvoor).sum(axis=1) / 2
                uit["bind"][v]["gewicht_tegen_voor"] = {"max": round(float(halve.max()), 6),
                                                        "punten_>1%": int((halve > 0.01).sum())}
        for pose in poses:
            zet_pose(arm, B, armen, voor, pose)
            P[v, pose] = punten(meshes)
            if pose.startswith("knie_") and v != "voor2":
                beelden(v, P[v, pose], pose[-1])
        rust(arm)

    for pose in poses:
        Q = P["eigen", pose]
        rk = {v: rek_van(R, P[v, pose], E, hoogte) for v in ("eigen", "voor", "voor2", "na")}
        af = {v: np.linalg.norm(P[v, pose] - Q, axis=1) / hoogte * 100 for v in rk}
        res = {"sets": {s: {v: maten(*rk[v], af[v], SR[s], SP.get(s)) for v in rk} for s in SR}}
        ref = np.maximum.reduce([np.abs(rk[v][0]) for v in ("eigen", "voor", "voor2")])
        d = np.abs(rk["na"][0]) - ref
        # alleen zichtbare randen: verlenging of krimp wijkt minstens 0,1% van de hoogte af van alle drie
        zicht = np.minimum.reduce([np.abs(rk["na"][1] - rk[v][1]) for v in ("eigen", "voor", "voor2")]) > 0.1
        res["rand"] = {"slechter_>5pp": int(((d > 5) & zicht).sum()), "slechter_>20pp": int(((d > 20) & zicht).sum()),
                       "beter_>5pp": int((np.abs(rk["voor"][0]) - np.maximum(np.abs(rk["na"][0]), np.abs(rk["eigen"][0])) > 5).sum())}
        if ((d > 5) & zicht).any():
            i = int(np.where(zicht, d, -np.inf).argmax())
            a = int(E[i, 0])
            res["rand"]["ergste"] = {
                "pp": round(float(d[i]), 1), "bot_eigen": botten[int(Weig[a].argmax())],
                "hoogte_pct": round(float((R[a, 2] - R[:, 2].min()) / hoogte * 100), 1),
                **{f"rek_{v}": round(float(rk[v][0][i]), 1) for v in rk}}
        dp = af["na"] - np.maximum(af["voor"], af["voor2"])
        res["punt"] = {"verder_>0.5%h": int((dp > 0.5).sum()), "dichter_>0.5%h": int((dp < -0.5).sum())}
        uit["poses"][pose] = res

    if tegels:
        uit["beeld"] = f"{NAAM}-schoen-knie.png"
        uit["beeld_uitleg"] = {"kolommen": ["eigen", "voor", "na"], "rijen": [f"been {k}: {wat}" for k, wat in tegels]}
        plak(list(tegels.values()), os.path.join(UIT, uit["beeld"]))
    uit["sec_totaal"] = round(time.time() - t0, 1)
    with open(os.path.join(UIT, f"{NAAM}.json"), "w", encoding="utf-8") as fh:
        json.dump(uit, fh, indent=1)
    print("CB_M22", NAAM, "klaar in", uit["sec_totaal"], "s, overgeslagen na:", ", ".join(sorted(lijst["na"])), flush=True)


if __name__ == "__main__":
    main()
