"""E47: een figuur in Blender, gestart door draai_026.py. De ONGEWIJZIGDE meting van M27 (laden, houding, maten), met daarin Click Bind
0.2.6 "Try three ways". Een keer rekenen geeft de uitslag van elke manier apart, van de keuze, en de gewichten.
  blender -b --factory-startup --python-exit-code 1 -P meet_026.py -- <id> <uit.json> <map met click_bind> [bron=<map met meting.py>]
      [figuren=<lijst.json>] [gratis=ja] [shd=<map van Surface Heat>] [beeld=ja]
Uitslag: routes.eigen (dit is 0.2.5), routes.copy, routes.parts, routes.click_bind (de keuze). gratis=ja meet ook de gratis wegen opnieuw.
Naast de json: <id>-gewichten.npz met de gewichten van elke manier en elke weg (float16), P, randen, W0 van de maker, M van de meethouding, en
kop, staart, ouder en namen van de botten. Daarmee is elk ander signaal later te rekenen zonder Blender.
Twee soorten houdingen, streng gescheiden: de MEETHOUDING van M27 bepaalt of het goed is, de KEUZEHOUDINGEN in drie.py bepalen wat Click Bind
kiest. Los daarvan, alleen om te melden: de ELLEBOOGPROEF (linkerelleboog 90 graden naar voren), want de meethouding van M27 buigt geen elleboog en
zag een stijve elleboog als 0% fout. Verschilt een meetbot minder dan 25 graden, dan staat dat als "te_dicht" in de uitslag en telt het figuur niet mee."""
import hashlib
import json
import os
import sys
import time

import bpy
import numpy as np

sys.dont_write_bytecode = True
HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HIER)
import scheiding  # noqa: E402

NR = sys.argv.index("--")
EIGEN = dict(a.split("=", 1) for a in sys.argv[NR + 4:])
BRON = os.path.abspath(EIGEN.get("bron") or scheiding.M27)
FIGUREN = os.path.abspath(EIGEN.get("figuren") or os.path.join(BRON, "figuren.json"))
# dezelfde vingerafdrukken als meet_030.py: is M27 veranderd, dan zijn oude uitslagen niet meer te vergelijken
SHA = {"meting.py": ("f0b931d6c8a6caa990cfc4df96a2c0f2bc46b1e03a6afea3080be178257bc4de",  # M27, op de HP
                     "ed0c60571f67e32e4690ac8ea0e00d2fdf195d5e30bd1b8e4306d97d927eaa2e"),  # surface-heat-2312 op ct-7f0jvz
       "maat.py": ("5f5fe8fcc8f1fd125c5d8b9394b2a708e9fc5a2078617afc05292ac7b11a3207",)}
NPZ, KEUS = {}, {}


def bron():
    for naam, sha in SHA.items():
        with open(os.path.join(BRON, naam), "rb") as f:
            if hashlib.sha256(f.read().replace(b"\r\n", b"\n")).hexdigest() not in sha:
                raise SystemExit(f"{naam} van M27 is veranderd: de uitslagen zijn niet meer naast elkaar te zetten")
    with open(os.path.join(BRON, "meting.py"), encoding="utf-8") as f:
        tekst = f.read()
    if tekst.count('os.path.join(HIER, "figuren.json")') != 1 or tekst.count("\ntry:\n    main()\n") != 1:
        raise SystemExit("meting.py ziet er anders uit dan verwacht")
    return tekst.replace('os.path.join(HIER, "figuren.json")', "FIGUREN").split("\ntry:\n    main()\n")


def bewaard(naam, doe):
    """Een gratis weg uit M27, maar houd de gewichten vast."""
    def nieuw(arm, objs, kolom, n, P):
        W, sec, info = doe(arm, objs, kolom, n, P)
        NPZ["W_" + naam] = W.astype(np.float16)
        return W, sec, info
    return nieuw


def overslaan(naam):
    def nieuw(*_a):
        raise RuntimeError("niet opnieuw gemeten")
    return nieuw


def click_bind(ns, fig):
    def doe(arm, objs, kolom, n, P):
        sys.path.insert(0, ns["CBMAP"])
        from click_bind import drie, kern
        wereld, maat = ns["wereld"], ns["maat"]
        voor = [(len(o.data.vertices), len(o.data.edges), len(o.data.polygons), wereld(o)) for o in objs]
        t = time.perf_counter()
        r = kern.bind(objs, arm, manier="THREE", alles=True)
        sec = time.perf_counter() - t
        for o, (a, b, c, x) in zip(objs, voor):
            if (len(o.data.vertices), len(o.data.edges), len(o.data.polygons)) != (a, b, c) or np.abs(wereld(o) - x).max() > 1e-5 * max(np.ptp(x), 1e-9):
                raise RuntimeError(f"{o.name}: het figuur zelf is veranderd")
        W, d = ns["gewichten"](objs, kolom, n)[0], r["drie"]
        if "fout" in d:
            raise RuntimeError("best of three liep stuk: " + d["fout"])
        if "W" not in d:  # te groot voor drie manieren, of geen ledematen: dan is de keuze gewoon de eigen manier
            mee_ = [i for i, x in enumerate(kolom) if x not in r["hulpbotten"]]
            d.update(W={"own": W[:, mee_]}, rek={}, sec={}, afgevallen={}, sec_totaal=0.0)
        # de uitslag per manier, met de maten en de houding van M27
        namen = list(kolom)
        W0 = ns["gewichten"](ns["BRON"], kolom, n, merk=False)[0]
        kop = {b.name: np.array(arm.matrix_world @ b.head_local) for b in arm.data.bones}
        staart = {b.name: np.array(arm.matrix_world @ b.tail_local) for b in arm.data.bones}
        pose = maat.houding(kop, staart, {b.name: b.parent.name if b.parent else None for b in arm.data.bones}, fig)
        M, H = np.stack([pose[b] for b in namen]), float(np.ptp(P[:, 2]))
        e = np.concatenate([ns["randen"](ns["BRON"]), maat.naden(P, H)])
        mee = [x for x in namen if x not in r["hulpbotten"]]  # zo staan de kolommen in d["W"]
        Me = elleboog(maat, arm, fig, kop, staart, namen)
        for naam, w in d["W"].items():
            vol = np.zeros((n, len(namen)), dtype=np.float32)
            # objecten zonder punten doen niet mee in kern.py; punten staan verder in dezelfde volgorde
            vol[:, [namen.index(x) for x in mee]] = w
            NPZ["W_" + naam] = vol.astype(np.float16)
            KEUS[{"own": "eigen"}.get(naam, naam)] = dict(maat.meet(P, e, W0, vol, M, H), elleboog_fout_pct=maat.meet(P, e, W0, vol, Me, H)["fout_pct"], tijd_s=d["sec"].get(naam),
                                                        gewrichten=d.get("gewrichten", {}).get(naam), stijf=d.get("stijf", {}).get(naam),
                                                        **({"keuze_rek_pct": round(100 * d["rek"][naam], 2), "keuze_rek_per_houding":
                                                            [round(100 * x, 2) for x in d["rek_per_houding"][naam]]} if d["rek"] else {}))
        KEUS["eigen"]["tijd_s"] = round(sec - d["sec_totaal"], 2)
        gekozen = {"own": "eigen"}.get(d["gekozen"], d["gekozen"])
        if np.abs(NPZ["W_" + d["gekozen"]].astype(np.float32) - W).max() > 2e-3:
            raise RuntimeError("wat geschreven is, is niet wat gekozen is")
        NPZ.update(P=P.astype(np.float32), randen=e, W0=W0.astype(np.float16), M=M, namen=np.array(namen), hoogte=H,
                   kop=np.stack([kop[x] for x in namen]), staart=np.stack([staart[x] for x in namen]),
                   ouder=np.array([arm.data.bones[x].parent.name if arm.data.bones[x].parent else "" for x in namen]))
        # keuzerek en posecontrole ook op de gratis wegen, als die nu gemeten zijn
        hs = drie.houdingen(arm, namen, H)
        for naam in ("automatisch", "splitsen", "voxelkopie", "surface_heat"):
            if "W_" + naam in NPZ:
                w = NPZ["W_" + naam].astype(np.float32)
                KEUS.setdefault("_gratis", {})[naam] = [round(100 * x, 2) for x in drie.rek(P, e, w, arm, namen, H, hs)]
        uit_ = [x for x in r["hulpbotten"] if arm.data.bones[x].use_deform]
        try:  # precies zoals tijdens het kiezen: hulpbotten doen niet mee
            for x in uit_:
                arm.data.bones[x].use_deform = False
            g = scheiding.graden(arm, mee, H, fig, drie)
            Wm = W0[:, [namen.index(x) for x in mee]]
            maker, deel = drie.buigt_niet({"maker": Wm / np.maximum(Wm.sum(axis=1, keepdims=True), 1e-9)}, drie.gewrichtspunten(P, arm, mee, H))
        finally:
            for x in uit_:
                arm.data.bones[x].use_deform = True
        info = {k: r.get(k) for k in ("delen", "delen_fout", "hulpbotten", "handen", "pose_waarschuwingen", "pose_fout", "oppervlak_fout")}
        info.update(gekozen=gekozen, goed=d.get("goed"), afgevallen=d["afgevallen"], houdingen=d.get("houdingen"), keuze_sec=d["sec"],
                    alleen_eigen=d.get("alleen_eigen"), maker_stijf=maker["maker"], maker_gewrichten=[round(x, 2) for x in deel["maker"]],
                    elleboog_fout_pct=KEUS[gekozen]["elleboog_fout_pct"],
                    scheiding_min_graden=min(g.values()) if g else None, te_dicht=[k for k, x in g.items() if x < scheiding.MINSTENS])
        if EIGEN.get("beeld") == "ja":
            beelden(ns, arm, objs, kolom, n, P, W, gekozen, info)
        return W, sec, info
    return doe


def elleboog(maat, arm, fig, kop, staart, namen):
    """Matrix per bot met alleen de linkerelleboog 90 graden naar voren gebogen, met de rekenwijze van maat.py."""
    ouder = {b.name: b.parent.name if b.parent else None for b in arm.data.bones}
    ouder.update(fig.get("ouders", {}))
    if fig.get("voor"):
        voor = np.array(fig["voor"], dtype=float)
    else:
        voor = (kop[fig["teen"]] if fig.get("teen") else staart[fig["voet"]]) - kop[fig["voet"]]
    voor = np.array([voor[0], voor[1], 0.0])
    o, M = fig["onderarm"], {}
    # de richting van de onderarm: naar het verste bot dat eraan hangt, want een staart kan na een import alle kanten op wijzen
    eind = max((kop[b.name] for b in arm.data.bones[o].children), key=lambda p: np.linalg.norm(p - kop[o]), default=staart[o])
    buig = maat.draai(kop[o], eind, voor / max(np.linalg.norm(voor), 1e-9), 90)

    def m(n):
        if n not in M:
            M[n] = (m(ouder[n]) if ouder.get(n) else np.eye(4)) @ (buig if n == o else np.eye(4))
        return M[n]
    return np.stack([m(n) for n in namen])


def beelden(ns, arm, objs, kolom, n, P, W, gekozen, info):
    """Maker en Click Bind in de meethouding (tekenaar van E11, meet_030.py). Won een andere manier, dan ook een beeld van de eigen."""
    try:
        sys.path.append(os.path.join(HIER, "..", "concept-030"))
        import meet_030
        stam = os.path.splitext(ns["UIT"])[0]
        meet_030.beeld(ns, arm, objs, kolom, n, P, W, stam + ".png")
        if gekozen != "eigen":
            meet_030.beeld(ns, arm, objs, kolom, n, P, NPZ["W_own"].astype(np.float32), stam + "-eigen.png")
    except Exception as x:  # noqa: BLE001  een mislukt plaatje mag de meting niet veranderen
        info["beeld_fout"] = f"{type(x).__name__}: {x}"[:300]


if __name__ == "__main__":
    kop_, start_ = bron()
    pad_ = os.path.join(BRON, "meting.py")
    ns = {"__name__": "m27_meting", "__file__": pad_, "FIGUREN": FIGUREN}
    exec(compile(kop_, pad_, "exec"), ns)
    with open(FIGUREN, encoding="utf-8") as f_:
        fig_ = next(x for x in json.load(f_) if x["id"] == ns["ID"])
    for weg in ("automatisch", "splitsen", "voxelkopie", "surface_heat", "surface_heat_zonder_hulpbotten"):
        if weg in ns:
            nodig = weg == "automatisch" or EIGEN.get("gratis") == "ja"
            ns[weg] = bewaard(weg, ns[weg]) if nodig else overslaan(weg)
    if EIGEN.get("gratis") == "ja" and "voxelkopie" not in ns:
        raise SystemExit("gratis=ja vraagt de meting.py van het cloudproject (met voxelkopie): geef bron=<map surface-heat-2312>")
    ns["click_bind"] = click_bind(ns, fig_)
    try:
        exec(compile("try:\n    main()\n" + start_, pad_, "exec"), ns)
    finally:  # ook na een fout: wat er is, is er. De manieren komen erbij in de json, naast routes van M27
        U = ns["UITSLAG"]
        if U.get("routes"):
            U["routes"].update({k: x for k, x in KEUS.items() if k != "_gratis"})
            U["keuze_rek_gratis"] = KEUS.get("_gratis", {})
            U["routes"] = {k: x for k, x in U["routes"].items() if x.get("geweigerd", "").find("niet opnieuw gemeten") < 0}
            ns["bewaar"]()
        if NPZ:
            np.savez_compressed(ns["UIT"][:-5] + "-gewichten.npz", **NPZ)
