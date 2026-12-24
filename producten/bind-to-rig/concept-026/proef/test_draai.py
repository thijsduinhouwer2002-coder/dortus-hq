"""E47: het tellen en het meetscript nalopen zonder Blender.
  python -B -X utf8 test_draai.py <map producten/bind-to-rig/proef van tak ct-7f0jvz>
1. draai_026.oordeel op nagemaakte uitslagen: 0.2.4 is "eigen", voxelkopie is "copy", losse delen is "parts", keuze op de oude rek. Dat moet precies
   de telling van E45 en E47 geven: 57 bruikbaar, 31 dichterbij en 5 verder, 59 tegen Surface Heat.
2. meet_026.click_bind met een nagedane kern: json en npz moeten kloppen.
Laatste regel: DRAAI GOED of FOUT."""
import contextlib
import io
import json
import os
import sys
import tempfile
from types import SimpleNamespace as N

import numpy as np

sys.dont_write_bytecode = True
HIER = os.path.dirname(os.path.abspath(__file__))
C26 = os.path.dirname(HIER)
sys.path.insert(0, C26)
WOLK = os.path.abspath(sys.argv[1])
sys.argv = ["x"]
import draai_026 as d  # noqa: E402

fout = []


def proef(naam, goed, extra=""):
    print("GOED" if goed else "FOUT", naam, extra, flush=True)
    if not goed:
        fout.append(naam)


with tempfile.TemporaryDirectory() as uit:
    a = N(uit=uit, code="c", hp=False, wolk=WOLK, nieuw=None, streng=False)
    d.bevroren = lambda: "c"
    lijst, bron = [], os.path.join(WOLK, "surface-heat-2312")
    sys.path.insert(0, bron)
    import maat  # noqa: E402
    for m, f in d.WOLK:
        lijst += [dict(x, bron_map=bron, oud=os.path.join(WOLK, m, "uitslag", x["id"] + ".json")) for x in d.lees(os.path.join(WOLK, m, f))]
    for x in lijst:
        u = d.lees(x["oud"])
        r = u["routes"]
        eigen = dict(r.get("click_bind_024") or r["click_bind"])
        man = {"eigen": eigen, "copy": dict(r["voxelkopie"]), "parts": dict(r["splitsen"])}
        for v in man.values():
            v["keuze_rek_pct"], v["stijf"] = v["rek_max_pct"], []
        k = min(man, key=lambda q: 1e9 if maat.mislukt(man[q]) else man[q]["rek_max_pct"])
        u["routes"] = {"automatisch": r["automatisch"], **man, "click_bind": dict(man[k], gekozen=k, tijd_s=sum(v["tijd_s"] for v in man.values()))}
        u["code"] = "c"
        json.dump(u, open(os.path.join(uit, x["id"] + ".json"), "w"))
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        rc = d.oordeel(lijst, a)
    t = buf.getvalue()
    print("\n".join(t.splitlines()[-18:]))
    proef("telling gelijk aan E45 en E47", all(s in t for s in ("'eigen': 45, 'click_bind': 57", "(31, 62, 5)", "(59, 5, 34)")), rc)
    proef("alle 98 tellen mee en de grens geeft een besluit", "98 figuren." in t and "TELT NIET MEE" not in t and rc == 0, rc)
    # een figuur weg: geen oordeel; andere code: geen oordeel
    os.remove(os.path.join(uit, lijst[3]["id"] + ".json"))
    with contextlib.redirect_stdout(buf):
        proef_rc = d.oordeel(lijst, a)
    proef("een figuur mist: geen oordeel", proef_rc == 2)
    a.streng, buf = True, io.StringIO()
    with contextlib.redirect_stdout(buf):
        proef_rc = d.oordeel(lijst, a)
    proef("--streng: dat figuur telt als mislukt en er is een besluit", proef_rc in (0, 1) and "98 figuren." in buf.getvalue() and "'click_bind': 5" in buf.getvalue(), proef_rc)
    a.streng = False
    a.wolk, a.nieuw = None, "x"
    with contextlib.redirect_stdout(buf):
        proef("nieuwe figuren: te weinig is geen oordeel", d.oordeel(lijst[:5], a) == 2)

# 2. het meetscript
sys.path.insert(0, os.path.join(d.BTR, "concept-030", "proef"))
import nepblender as nb  # noqa: E402
sys.path.insert(0, C26)
with tempfile.TemporaryDirectory() as uit:
    sys.argv = ["blender", "--", "nep", os.path.join(uit, "nep.json"), C26]
    import meet_026 as m26  # noqa: E402
    from click_bind import kern  # noqa: E402
    sys.argv = ["x"]
    namen = ["Heup", "Borst", "Arm.L", "Onderarm.L", "Hand.L", "Arm.R", "Onderarm.R", "Hand.R", "Been.L", "Scheen.L", "Voet.L", "Been.R", "Scheen.R", "Voet.R", "IK_x"]
    ouder = [-1, 0, 1, 2, 3, 1, 5, 6, 0, 8, 9, 0, 11, 12, -1]
    kop = np.array([(0, 0, 1), (0, 0, 1.2), (.2, 0, 1.5), (.5, 0, 1.5), (.8, 0, 1.5), (-.2, 0, 1.5), (-.5, 0, 1.5), (-.8, 0, 1.5),
                    (.12, 0, .95), (.12, -.02, .5), (.12, 0, .1), (-.12, 0, .95), (-.12, -.02, .5), (-.12, 0, .1), (0, 0, .1)], float)
    staart = np.array([(0, 0, 1.2), (0, 0, 1.6), (.5, 0, 1.5), (.8, 0, 1.5), (.95, 0, 1.5), (-.5, 0, 1.5), (-.8, 0, 1.5), (-.95, 0, 1.5),
                       (.12, -.02, .5), (.12, 0, .1), (.12, -.2, .03), (-.12, -.02, .5), (-.12, 0, .1), (-.12, -.2, .03), (0, 0, .3)], float)
    arm = nb.rig(namen, ouder, kop, staart)
    rng = np.random.default_rng(1)
    P = np.concatenate([k + (s - k) * rng.random((30, 1)) + rng.normal(0, .03, (30, 3)) for k, s in zip(kop[:14], staart[:14])])
    T = np.array([[i, i + 1, i + 2] for i in range(0, len(P) - 2)])
    o = nb.mesh("lijf", P, T)
    o.data.polygons = [N(vertices=t.tolist()) for t in T]
    n, mee = len(P), namen[:14]
    kolom = {x: i for i, x in enumerate(namen)}
    from click_bind import drie  # noqa: E402
    W1 = np.eye(14, dtype=np.float32)[np.repeat(np.arange(14), 30)]
    W2 = .7 * W1 + .3 * np.roll(W1, 1, axis=1)
    W2 = W2.astype(np.float32)
    geschreven = {}

    def nepbind(objs, a_, manier, alles):
        assert manier == "THREE"
        for x in a_.data.bones:
            x.use_deform = x.name != "IK_x"
        echt = drie._dichte_kopie, drie._losse_delen
        drie._dichte_kopie, drie._losse_delen = (lambda *a: W1.copy()), (lambda *a: 1 / 0)
        try:
            kl, r = drie.beste([(objs[0], W2.astype(np.float32))], a_, mee, 1.6, (), False, alles)
        finally:
            drie._dichte_kopie, drie._losse_delen = echt
            for x in a_.data.bones:
                x.use_deform = True
        geschreven["W"] = np.concatenate([kl[0][1], np.zeros((n, 1))], axis=1)
        return {"drie": r, "hulpbotten": ["IK_x"], "delen": "off", "handen": [], "pose_waarschuwingen": []}

    nb.bpy.data = N(objects=[], meshes=[])
    kern.bind = nepbind
    W0 = np.concatenate([W1, np.zeros((n, 1), dtype=np.float32)], axis=1)
    ns = {"CBMAP": C26, "maat": maat, "wereld": lambda x: P, "BRON": [o], "UIT": os.path.join(uit, "nep.json"),
          "gewichten": lambda objs, k, n_, merk=True: (geschreven["W"] if merk else W0, None),
          "randen": lambda ms: np.array([[i, i + 1] for i in range(n - 1)])}
    fig = dict(bovenarm="Arm.L", onderarm="Onderarm.L", dij="Been.R", knie="Scheen.R", voet="Voet.R")
    W, sec, info = m26.click_bind(ns, fig)(arm, [o], kolom, n, P)
    print({k: v for k, v in info.items() if k in ("gekozen", "afgevallen", "scheiding_min_graden", "te_dicht", "houdingen")})
    print({k: (v["fout_pct"], v["rek_max_pct"], v["keuze_rek_pct"], v["tijd_s"]) for k, v in m26.KEUS.items() if k != "_gratis"})
    proef("meetscript: alleen eigen en copy, deling door nul valt af", set(m26.KEUS) == {"eigen", "copy"} and "ZeroDivision" in info["afgevallen"]["parts"])
    proef("meetscript: gewichten van de maker geven nul fout, houdingen gescheiden", m26.KEUS["copy"]["fout_pct"] == 0 and info["te_dicht"] == [] and info["maker_stijf"] == [] and m26.KEUS["copy"]["elleboog_fout_pct"] == 0 and info["scheiding_min_graden"] >= 25)
    np.savez_compressed(os.path.join(uit, "x.npz"), **m26.NPZ)
    with np.load(os.path.join(uit, "x.npz")) as z:
        proef("npz: alles erin, zonder pickle te lezen", {"W_own", "W_copy", "P", "randen", "W0", "M", "namen", "kop", "staart", "ouder", "hoogte"} <= set(z.files) and z["W_own"].shape == (n, 15) and len(z["ouder"]) == 15, sorted(z.files))
kop_, start_ = m26.bron()
proef("meting.py van M27 herkend, laatste stuk gevonden", "def main" in kop_ and "FIGUREN" in kop_ and start_.startswith("except"))
print("DRAAI", "FOUT: " + "; ".join(fout) if fout else "GOED")
sys.exit(bool(fout))
