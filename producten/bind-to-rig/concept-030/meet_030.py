"""E11: een figuur in Blender, gestart door draai_030.py. De ONGEWIJZIGDE meting van M27 (zelfde laden, houding, maten) met alleen
Automatic Weights (ter controle dat het hetzelfde figuur is) en Click Bind 0.3.0, plus een beeld van de houding.
  blender -b --factory-startup --python-exit-code 1 -P meet_030.py -- <id> <uit.json> <map met click_bind> [methode=CLASSIC] [beeld=nee]
      [bron=<map met meting.py en maat.py van het cloudproject>] [figuren=<figurenlijst.json>]
Beeld, van links naar rechts: maker en Click Bind van voren, maker en Click Bind schuin van achteren. Rood: punt staat meer dan
2% van de hoogte verkeerd (de grens van M27).
"""
import hashlib
import json
import math
import os
import sys

import bpy
import numpy as np

sys.dont_write_bytecode = True
HIER = os.path.dirname(os.path.abspath(__file__))
EIGEN = dict(a.split("=", 1) for a in sys.argv[sys.argv.index("--") + 4:])
M27 = os.path.abspath(EIGEN.get("bron") or os.path.join(HIER, "..", "..", "..", "organisatie", "codex", "team", "rollen-2112", "m27-bindmeting-2312"))
FIGUREN = os.path.abspath(EIGEN.get("figuren") or os.path.join(M27, "figuren.json"))
# dezelfde vingerafdrukken als in proef-surface-heat/meet_shd.py: is M27 veranderd, dan tellen de oude uitslagen niet meer
SHA = {"meting.py": ("f0b931d6c8a6caa990cfc4df96a2c0f2bc46b1e03a6afea3080be178257bc4de",  # M27, op de HP
                     "ed0c60571f67e32e4690ac8ea0e00d2fdf195d5e30bd1b8e4306d97d927eaa2e"),  # surface-heat-2312 op ct-7f0jvz
       "maat.py": ("5f5fe8fcc8f1fd125c5d8b9394b2a708e9fc5a2078617afc05292ac7b11a3207",)}
WISSEL = (('    routes = [("automatisch", automatisch), ("splitsen", splitsen)]\n', '    routes = [("automatisch", automatisch)]\n', 1),
          ('os.path.join(HIER, "figuren.json")', "FIGUREN", 1),
          ('    routes.append(("voxelkopie", voxelkopie))\n', "", 0))  # alleen in de cloud; die uitslag ligt er al
sys.path[:0] = [M27]


def bron():
    for naam, sha in SHA.items():
        with open(os.path.join(M27, naam), "rb") as f:
            if hashlib.sha256(f.read().replace(b"\r\n", b"\n")).hexdigest() not in sha:
                raise SystemExit(f"{naam} van M27 is veranderd: de uitslagen zijn niet meer naast elkaar te zetten")
    with open(os.path.join(M27, "meting.py"), encoding="utf-8") as f:
        tekst = f.read()
    for oud, nieuw, nodig in WISSEL:
        if tekst.count(oud) not in {nodig, 1}:
            raise SystemExit(f"meting.py ziet er anders uit dan verwacht: {oud}")
        tekst = tekst.replace(oud, nieuw)
    kop, start = tekst.split("\ntry:\n    main()\n")
    return kop, start


def beeld(ns, arm, objs, kolom, n, P, W, pad):
    """Maker en Click Bind naast elkaar in de houding van M27. Tekent nieuwe meshes; de figuren zelf blijven staan."""
    maat = ns["maat"]
    with open(FIGUREN, encoding="utf-8") as f:
        fig = next(x for x in json.load(f) if x["id"] == ns["ID"])
    mw = arm.matrix_world
    kop = {b.name: np.array(mw @ b.head_local) for b in arm.data.bones}
    staart = {b.name: np.array(mw @ b.tail_local) for b in arm.data.bones}
    pose = maat.houding(kop, staart, {b.name: b.parent.name if b.parent else None for b in arm.data.bones}, fig)
    M = np.stack([pose[b] for b in kolom])
    W0 = ns["gewichten"](ns["BRON"], kolom, n, merk=False)[0]
    Qm, Q = maat.beweeg(P, W0, M), maat.beweeg(P, W, M)
    H = float(np.ptp(P[:, 2]))
    fout = (W0.sum(axis=1) > 1e-6) & (np.linalg.norm(Q - Qm, axis=1) / H > maat.VERPLAATST)
    voor = np.array(fig["voor"], dtype=float) if fig.get("voor") else (kop[fig["teen"]] if fig.get("teen") else staart[fig["voet"]]) - kop[fig["voet"]]
    draai = -math.pi / 2 - math.atan2(voor[1], voor[0])  # voorkant naar -Y, naar de camera
    vlakken, n0 = [], 0
    for o in objs:
        vlakken += [[i + n0 for i in p.vertices] for p in o.data.polygons]
        n0 += len(o.data.vertices)
    sc = bpy.data.scenes.new("beeld")
    midden = (P.min(axis=0) + P.max(axis=0)) / 2
    los, x, eigen = [], 0.0, []
    for X, graden in ((Qm, 0), (Q, 0), (Qm, 145), (Q, 145)):
        h = draai + math.radians(graden)
        R = np.array([[math.cos(h), -math.sin(h), 0], [math.sin(h), math.cos(h), 0], [0, 0, 1]])
        los.append((X - midden) @ R.T)
    for nr, Y in enumerate(los):
        Y = Y.copy()
        Y[:, 0] += x - Y[:, 0].min()
        x = Y[:, 0].max() + 0.08 * H
        me = bpy.data.meshes.new(f"beeld{nr}")
        me.from_pydata(Y.tolist(), [], vlakken)
        kl = me.color_attributes.new("fout", "FLOAT_COLOR", "POINT")
        kleur = np.tile(np.array([0.72, 0.72, 0.74, 1.0], dtype=np.float32), (n, 1))
        if nr % 2:
            kleur[fout] = 0.9, 0.05, 0.03, 1
        kl.data.foreach_set("color", kleur.ravel())
        me.color_attributes.active_color = kl
        ob = bpy.data.objects.new(f"beeld{nr}", me)
        sc.collection.objects.link(ob)
        eigen.append(ob)
        los[nr] = Y
    alle = np.concatenate(los)
    lo, hi = alle.min(axis=0), alle.max(axis=0)
    br, ho = (hi[0] - lo[0]) * 1.04, (hi[2] - lo[2]) * 1.06
    cam = bpy.data.objects.new("beeldcam", bpy.data.cameras.new("beeldcam"))
    sc.collection.objects.link(cam)
    cam.data.type, cam.data.ortho_scale, cam.data.sensor_fit = "ORTHO", br, "HORIZONTAL"
    cam.data.clip_start, cam.data.clip_end = 0.001 * H, 100 * H
    cam.location = ((lo[0] + hi[0]) / 2, lo[1] - 5 * H, (lo[2] + hi[2]) / 2)
    cam.rotation_euler = (math.pi / 2, 0, 0)
    sc.camera = cam
    sc.world = bpy.data.worlds.new("beeld")
    sc.world.color = (0.05, 0.05, 0.06)
    r = sc.render
    r.engine = "BLENDER_WORKBENCH"
    sc.display.shading.light, sc.display.shading.color_type = "STUDIO", "VERTEX"
    r.resolution_x, r.resolution_y, r.resolution_percentage = 1800, max(200, min(1800, int(1800 * ho / br))), 100
    r.filepath = pad
    bpy.ops.render.render(write_still=True, scene=sc.name)
    bpy.data.scenes.remove(sc)
    for ob in eigen + [cam]:
        d = ob.data
        bpy.data.objects.remove(ob)
        (bpy.data.meshes if isinstance(d, bpy.types.Mesh) else bpy.data.cameras).remove(d)


def click_bind(ns):
    """Zoals click_bind van M27: dezelfde aanroep als de knop, met de standaardkeuzes. Noteert ook welke methode liep."""
    def doe(arm, objs, kolom, n, P):
        import time
        sys.path.insert(0, ns["CBMAP"])
        from click_bind import kern
        voor = [(len(o.data.vertices), len(o.data.edges), len(o.data.polygons), ns["wereld"](o)) for o in objs]
        opt = {"methode": ns["OPT"]["methode"]} if "methode" in ns["OPT"] else {}
        t = time.perf_counter()
        r = kern.bind(objs, arm, **opt)
        sec = time.perf_counter() - t
        for o, (a, b, c, x) in zip(objs, voor):
            if (len(o.data.vertices), len(o.data.edges), len(o.data.polygons)) != (a, b, c) or np.abs(ns["wereld"](o) - x).max() > 1e-5 * max(np.ptp(x), 1e-9):
                raise RuntimeError(f"{o.name}: het figuur zelf is veranderd")
        W = ns["gewichten"](objs, kolom, n)[0]
        info = {k: r.get(k) for k in ("methode", "snel_fout", "snel_info", "delen", "delen_fout", "hulpbotten", "handen", "pose_waarschuwingen",
                                      "pose_fout", "oppervlak_fout")}
        if ns["OPT"].get("beeld") != "nee":
            pad = os.path.splitext(ns["UIT"])[0] + ".png"
            try:
                beeld(ns, arm, objs, kolom, n, P, W, pad)
                info["beeld"] = pad
            except Exception as x:  # noqa: BLE001  een mislukt plaatje mag de meting niet veranderen
                info["beeld_fout"] = f"{type(x).__name__}: {x}"[:300]
        return W, sec, info
    return doe


if __name__ == "__main__":
    kop_, start_ = bron()
    pad_ = os.path.join(M27, "meting.py")
    ns_ = {"__name__": "m27_meting", "__file__": pad_, "FIGUREN": FIGUREN}
    exec(compile(kop_, pad_, "exec"), ns_)
    ns_["click_bind"] = click_bind(ns_)
    exec(compile("try:\n    main()\n" + start_, pad_, "exec"), ns_)
