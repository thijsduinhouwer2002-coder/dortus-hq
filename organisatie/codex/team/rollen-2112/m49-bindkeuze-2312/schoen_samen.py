"""M49: schoen heel zonder de rok te scheuren. Tweede proef na M22; producten blijft dicht.

  blender -b --factory-startup --python-exit-code 1 -P schoen_samen.py -- <model.glb> <uitmap> [heur=TEMPERANCE|BLENDER]

Gebruikt de code, poses en maten van M22 (../m22-schoen-2312). Kolommen: eigen = maker, voor = 0.2.3, na = M22, nieuw = samen.py.
Gaat de poort dicht (geen vloergewicht aan de voet), dan is nieuw gelijk aan voor en wordt er niet verder gebonden.
Extra pose heup: heupbot 10% van de hoogte omhoog. Alles hoort mee te gaan; wat aan de vloer hangt blijft staan.
"""
import json
import os
import sys
import time

import bpy
import numpy as np
from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree

HIER = os.path.dirname(os.path.abspath(__file__))
sys.dont_write_bytecode = True
sys.path[:0] = [HIER, os.path.join(HIER, "..", "m22-schoen-2312")]
import samen  # noqa: E402
import schoen_vloer as M  # noqa: E402  (leest dezelfde argumenten)

hulp, kern, posecontrole = M.hulp, M.kern, M.posecontrole
NAAM, UIT = M.NAAM, M.UIT


def driehoeken(meshes):
    F, stuk, n = [], [], 0
    for i, o in enumerate(meshes):
        o.data.calc_loop_triangles()
        t = np.zeros(len(o.data.loop_triangles) * 3, dtype=np.int64)
        o.data.loop_triangles.foreach_get("vertices", t)
        F.append(t.reshape(-1, 3) + n)
        stuk.append(np.full(len(o.data.vertices), i))
        n += len(o.data.vertices)
    return np.concatenate(F), np.concatenate(stuk)


def zet(arm, B, armen, voor, pose, heup, hoogte):
    if pose != "heup":
        return M.zet_pose(arm, B, armen, voor, pose)
    M.rust(arm)
    mw = arm.matrix_world
    pb = arm.pose.bones[heup]
    pb.matrix = mw.inverted() @ Matrix.Translation((0, 0, 0.1 * hoogte)) @ mw @ pb.matrix
    bpy.context.view_layer.update()


def onder_rok(P, F, rok, been, hoogte):
    """Welke beenpunten zitten in deze pose onder de rok (straal langs de normaal naar buiten raakt de rok)?"""
    Fr, Fb = F[rok[F].all(axis=1)], F[~rok[F].any(axis=1)]
    uit = np.zeros(len(P), dtype=bool)
    if not len(Fr):
        return uit
    n = np.cross(P[Fb[:, 1]] - P[Fb[:, 0]], P[Fb[:, 2]] - P[Fb[:, 0]])
    N = np.zeros_like(P)
    for k in range(3):
        np.add.at(N, Fb[:, k], n)
    N /= np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-12)
    boom = BVHTree.FromPolygons([tuple(p) for p in P.tolist()], [tuple(f) for f in Fr.tolist()])
    for i in np.flatnonzero(been).tolist():
        uit[i] = boom.ray_cast(Vector(P[i] + N[i] * 1e-4 * hoogte), Vector(N[i]), 0.3 * hoogte)[0] is not None
    return uit


def main():
    t0 = time.time()
    os.makedirs(UIT, exist_ok=True)
    arm, meshes = M.laden()
    botten = [b.name for b in arm.data.bones if b.use_deform]
    nr = {n: j for j, n in enumerate(botten)}
    R, E = M.punten(meshes), M.randen(meshes)
    F, stuk = driehoeken(meshes)
    hoogte = float(np.ptp(R[:, 2]))
    B, armen, voor = M.benen(arm, botten, hoogte)
    uit = {"model": NAAM, "blender": bpy.app.version_string, "heur": M.HEUR, "hoogte": round(hoogte, 4), "punten": len(R),
           "bind": {}, "poses": {}}
    klaar = len(B) == 2 and all(b["voet"] for b in B.values())

    Weig = M.lees(meshes, botten)
    M.strip(arm, meshes)
    t = time.time()
    r = kern.bind(meshes, arm)
    W0 = M.lees(meshes, botten)
    uit["bind"]["voor"] = {"sec": round(time.time() - t, 1), "lege_punten": r["lege_punten"]}
    info = {"poort": False, "reden": "geen twee benen met voet"}
    if klaar:
        hulp.VLOERKETEN = True
        vloer = [n for n, reden in hulp.standaard(arm).items() if reden == "root on the floor"]
        hulp.VLOERKETEN = False
        mw = arm.matrix_world
        kop = lambda n: np.array(mw @ arm.data.bones[n].head_local)  # noqa: E731
        heup = arm.data.bones[B["a"]["dij"]].parent.name
        a, b = kop(B["a"]["dij"]), kop(B["b"]["dij"])
        zij = (R - (a + b) / 2) @ np.array(B["a"]["buiten"])
        z = {"enkel": min(kop(B[k]["voet"])[2] for k in B), "knie": min(kop(B[k]["knie"])[2] for k in B)}
        lab = samen.eilanden(R, F, stuk, hoogte)
        rok, hoog = samen.rokpunten(R, E, lab, zij, z["knie"], (a[2] + b[2]) / 2, hoogte)
        boom = lambda n: [nr[x] for x in [n] + [c.name for c in arm.data.bones[n].children_recursive] if x in nr]  # noqa: E731
        kol = {"vloer": [nr[n] for n in vloer], "heup": nr.get(heup)}
        for k in B:
            kol[k] = {"boom": boom(B[k]["dij"]), "knie": nr[B[k]["knie"]], "voet": nr[B[k]["voet"]]}
        _, info = samen.voeg_samen(W0, W0, R, zij, rok | hoog, z, kol)
        if kol["heup"] is None or heup in vloer:
            info = {**info, "poort": False, "reden": "geen los heupbot"}
    uit["samen"] = info

    if info["poort"]:
        M.strip(arm, meshes)
        hulp.VLOERKETEN = True
        try:
            t = time.time()
            r = kern.bind(meshes, arm)
            uit["bind"]["na"] = {"sec": round(time.time() - t, 1), "lege_punten": r["lege_punten"]}
        finally:
            hulp.VLOERKETEN = False
        W1 = M.lees(meshes, botten)
        Wn, uit["samen"] = samen.voeg_samen(W0, W1, R, zij, rok | hoog, z, kol)
        W = {"eigen": Weig, "voor": W0, "na": W1, "nieuw": Wn}
        uit["vloer_max_nieuw"] = round(float(Wn[:, kol["vloer"]].sum(axis=1).max()), 6)
        uit["bind"]["nieuw"] = {"lege_punten": int((Wn.sum(axis=1) <= 1e-6).sum()),
                                "som_fout": round(float(np.abs(Wn.sum(axis=1) - 1).max()), 6),
                                "botten_per_punt": int((Wn > 0).sum(axis=1).max())}

        som = lambda namen: Weig[:, [nr[n] for n in namen if n in nr]].sum(axis=1)  # noqa: E731
        SP, SR = {"rok": rok}, {"rok": rok[E].all(axis=1)}
        been = np.zeros(len(R), dtype=bool)
        for k, b_ in B.items():
            sch = (som(b_["voetboom"]) >= M.DREMPEL) & ~rok
            enk = (som([b_["knie"]]) >= M.DREMPEL) & ~sch & ~rok
            dij = (som([b_["dij"]]) >= M.DREMPEL) & ~sch & ~enk & ~rok
            SP[f"schoen_{k}"], SP[f"enkel_{k}"], SP[f"dij_{k}"] = sch, enk, dij
            SR[f"naad_{k}"] = (sch[E[:, 0]] & enk[E[:, 1]]) | (enk[E[:, 0]] & sch[E[:, 1]])
            been |= enk | dij
        for s, m in SP.items():
            SR[s] = m[E].all(axis=1)
        SR["rest"] = ~np.any(np.stack(list(SR.values())), axis=0)
        SP["rest"] = ~np.any(np.stack(list(SP.values())), axis=0)

        poses = [f"{p}_{k}" for p in ("knie", "stap", "zij") for k in B] + ["hurk", "heup"] + (["arm"] if armen else [])
        cam, tegels, plek, P = M.opzet(arm, meshes), {}, {}, {}
        grenzen = np.cumsum([0] + [len(o.data.vertices) for o in meshes])
        for v in W:
            for i, o in enumerate(meshes):
                kern._schrijf(o, botten, W[v][grenzen[i]:grenzen[i + 1]])
            waar, rek = posecontrole.controle(meshes, [W[v][grenzen[i]:grenzen[i + 1]] for i in range(len(meshes))],
                                              arm, botten, hoogte)
            uit["bind"].setdefault(v, {}).update(pose_rek=rek, pose_waarschuwingen=waar)
            for pose in poses:
                zet(arm, B, armen, voor, pose, heup, hoogte)
                P[v, pose] = M.punten(meshes)
                kijk = []
                if pose.startswith("knie_"):
                    k = pose[-1]
                    richting = (B[k]["buiten"] + voor * 0.4).normalized()
                    if v == "eigen":
                        sp = P[v, pose][SP[f"schoen_{k}"]]
                        plek[pose] = [("knie", mw @ arm.pose.bones[B[k]["knie"]].head, 0.45 * hoogte),
                                      ("schoen", Vector(((sp.min(axis=0) + sp.max(axis=0)) / 2).tolist()),
                                       float(np.ptp(sp, axis=0).max()) * 2.2)]
                    kijk = [(w, m, br, richting) for w, m, br in plek[pose]]
                elif pose in ("hurk", "stap_a"):
                    kijk = [("voorkant", Vector((a + b) / 2) - Vector((0, 0, 0.12 * hoogte)), 0.6 * hoogte, voor)]
                for wat, mid, breed, richting in kijk:
                    pad = os.path.join(UIT, f"_{NAAM}-{pose}-{wat}-{v}.png")
                    M.kiek(cam, mid, richting, breed, hoogte, pad)
                    tegels.setdefault((pose, wat), []).append(pad)
            M.rust(arm)

        for pose in poses:
            rk = {v: M.rek_van(R, P[v, pose], E, hoogte) for v in W}
            af = {v: np.linalg.norm(P[v, pose] - P["eigen", pose], axis=1) / hoogte * 100 for v in W}
            res = {"sets": {s: {v: M.maten(*rk[v], af[v], SR[s], SP.get(s)) for v in W} for s in SR}}
            abs_ = {v: np.abs(rk[v][0]) for v in W}
            for v in ("na", "nieuw"):
                d = abs_[v] - np.maximum(abs_["eigen"], abs_["voor"])
                zicht = np.minimum(np.abs(rk[v][1] - rk["voor"][1]), np.abs(rk[v][1] - rk["eigen"][1])) > 0.1
                erg = (d > 20) & zicht
                beter = abs_["voor"] - np.maximum(abs_[v], abs_["eigen"]) > 20
                res[v] = {"slechter_rok": int((erg & SR["rok"]).sum()), "slechter": int((erg & ~SR["rok"]).sum()),
                          "nieuwe_scheur": int((erg & ~SR["rok"] & (rk[v][0] > 100)).sum()), "beter": int(beter.sum())}
                if erg.any():
                    i = int(np.where(erg, d, -np.inf).argmax())
                    res[v]["ergste"] = {"hoogte_pct": round(float((R[E[i, 0], 2] - R[:, 2].min()) / hoogte * 100), 1),
                                        "rok": bool(SR["rok"][i]), **{x: round(float(rk[x][0][i]), 1) for x in W}}
            res["rok_verschoven"] = round(float(np.linalg.norm(P["nieuw", pose] - P["voor", pose], axis=1)[rok].max()
                                                / hoogte * 100), 4) if rok.any() else 0.0
            if rok.any():
                dek = {v: onder_rok(P[v, pose], F, rok, been, hoogte) for v in W}
                n = int(dek["eigen"].sum())
                res["door_de_rok"] = {"bedekt_eigen": n, **{v: round(float((dek["eigen"] & ~dek[v]).sum()) / max(n, 1) * 100, 1)
                                                            for v in ("voor", "na", "nieuw")}}
            uit["poses"][pose] = res
        uit["beeld"] = f"{NAAM}-samen.png"
        uit["beeld_uitleg"] = {"kolommen": list(W), "rijen": [f"{p}: {w}" for p, w in tegels]}
        M.plak(list(tegels.values()), os.path.join(UIT, uit["beeld"]))

    uit["sec_totaal"] = round(time.time() - t0, 1)
    with open(os.path.join(UIT, f"{NAAM}.json"), "w", encoding="utf-8") as fh:
        json.dump(uit, fh, indent=1, default=lambda x: x.item())
    print("CB_M49", NAAM, "klaar in", uit["sec_totaal"], "s", uit["samen"], flush=True)


if __name__ == "__main__":
    main()
