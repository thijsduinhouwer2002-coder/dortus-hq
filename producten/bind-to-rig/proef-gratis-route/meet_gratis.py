"""E12: een figuur in Blender. Wordt gestart door draai_gratis.py. Draait de ONGEWIJZIGDE meting van M27 (zelfde laden, houding,
punten en maten) met andere gratis manieren erin, en maakt daarna beelden van precies de gemeten standen.
  blender -b --factory-startup --python-exit-code 1 -P meet_gratis.py -- <id> <uit.json> <map met click_bind> oud=<json van M27> tijd=<s> [alles=ja]

  samenvoegen     Merge by Distance (0,0001, de standaard van Blender), dan Automatic Weights
  gratis_eerlijk  onze gids: Merge by Distance, By Loose Parts, Automatic Weights, weer samenvoegen (Ctrl+J)
  gratis_stap4    hetzelfde, met stap 4 van de gids erbij: Deform uit op de stuurbotten. Welke dat zijn komt uit het rapport van
                  Click Bind in M27, zodat de gratis route dezelfde kans krijgt.
  alles=ja        ook splitsen zonder samenvoegen (gratis oud) en Click Bind opnieuw, voor een beeld naast elkaar
"""
import hashlib
import json
import math
import os
import sys
import threading
import time

import numpy as np

sys.dont_write_bytecode = True
HIER = os.path.dirname(os.path.abspath(__file__))
M27 = os.path.abspath(os.path.join(HIER, "..", "..", "..", "organisatie", "codex", "team", "rollen-2112", "m27-bindmeting-2312"))
SHA = {"meting.py": "f0b931d6c8a6caa990cfc4df96a2c0f2bc46b1e03a6afea3080be178257bc4de",
       "maat.py": "5f5fe8fcc8f1fd125c5d8b9394b2a708e9fc5a2078617afc05292ac7b11a3207"}
WISSEL = (('routes = [("automatisch", automatisch), ("splitsen", splitsen)]', "routes = ROUTES()"),
          ('routes.append(("click_bind", click_bind))', "pass"))
AFSTAND = 0.0001
MAAT_PX = (480, 600)


def bron():
    """De meting van M27 in twee stukken: alles tot en met main(), en het starten."""
    for naam, sha in SHA.items():
        with open(os.path.join(M27, naam), "rb") as f:
            if hashlib.sha256(f.read().replace(b"\r\n", b"\n")).hexdigest() != sha:
                raise SystemExit(f"{naam} van M27 is veranderd: de uitslagen zijn niet meer naast elkaar te zetten")
    with open(os.path.join(M27, "meting.py"), encoding="utf-8") as f:
        tekst = f.read()
    for oud, nieuw in WISSEL:
        if tekst.count(oud) != 1:
            raise SystemExit(f"niet precies een keer gevonden: {oud}")
        tekst = tekst.replace(oud, nieuw)
    kop, start = tekst.split("\ntry:\n    main()\n")
    return kop, "try:\n    main()\n" + start


# ------------------------------------------------------------------ de gratis route
def gratis(ns, splits, uitzetten=()):
    def doe(arm, objs, kolom, n, P):
        import bpy
        t = time.perf_counter()
        uit = [arm.data.bones[b] for b in uitzetten]
        voor = {o.as_pointer() for o in bpy.data.objects} - {o.as_pointer() for o in objs}
        try:
            for b in uit:
                b.use_deform = False
            ns["kies"](objs[0], objs)
            bpy.ops.object.mode_set(mode="EDIT")
            bpy.ops.mesh.select_all(action="SELECT")
            bpy.ops.mesh.remove_doubles(threshold=AFSTAND)
            bpy.ops.object.mode_set(mode="OBJECT")
            over = sum(len(o.data.vertices) for o in objs)
            if splits:
                ns["kies"](objs[0], objs)
                bpy.ops.mesh.separate(type="LOOSE")
            delen = [o for o in bpy.data.objects if o.as_pointer() not in voor and o.type == "MESH"]
            aantal = len(delen)
            fouten = ns["ctrl_p"](arm, delen)
            per = {}
            for o in delen:
                per.setdefault(stuknummer(ns, o), []).append(o)
            heel = []
            for groep in per.values():
                if len(groep) > 1:
                    ns["kies"](groep[0], groep)
                    bpy.ops.object.join()  # het gekozen deel blijft over en houdt de Armature-modifier
                heel.append(groep[0])
        finally:
            for b in uit:
                b.use_deform = True
        sec = time.perf_counter() - t
        objs[:] = heel
        W, ver = terug(ns, heel, kolom, n, P)
        return W, sec, {"foutmeldingen": fouten, "delen": aantal, "punten_na_samenvoegen": over, "deform_uit": len(uit),
                        "terugzoeken_max": round(ver, 6)}
    return doe


def stuknummer(ns, o):
    x = np.zeros(len(o.data.vertices), dtype=np.int32)
    o.data.attributes[ns["STUK"]].data.foreach_get("value", x)
    if x.min() != x.max():
        raise RuntimeError("deel hoort bij twee objecten")
    return int(x[0])


def terug(ns, heel, kolom, n, P):
    """Elk oorspronkelijk punt krijgt de gewichten van het samengevoegde punt op zijn plek, uit zijn eigen object."""
    W, ver, n0, op_nr = np.zeros((n, len(kolom)), dtype=np.float32), 0.0, 0, {stuknummer(ns, o): o for o in heel}
    for nr, o in enumerate(ns["BRON"]):
        m = len(o.data.vertices)
        if nr in op_nr:
            q = op_nr[nr]
            Pg, Wg = ns["wereld"](q), ns["gewichten"]([q], kolom, len(q.data.vertices), merk=False)[0]
            kd = ns["kdtree"].KDTree(len(Pg))
            for i, p in enumerate(Pg.tolist()):
                kd.insert(p, i)
            kd.balance()
            vind = [kd.find(p) for p in P[n0:n0 + m].tolist()]
            W[n0:n0 + m] = Wg[[v[1] for v in vind]]
            ver = max(ver, max(v[2] for v in vind))
        elif m:
            raise RuntimeError(f"object {nr} is kwijt na het samenvoegen")
        n0 += m
    if ver > 0.002 * float(np.ptp(P[:, 2])):
        raise RuntimeError(f"samenvoegen verschoof punten te ver: {ver}")
    return W, ver


# ------------------------------------------------------------------ beelden
def kader(Q, richting, marge, verhouding):
    """Midden en orthografische schaal (hoogte van het beeld) zodat alle punten Q erin passen, gezien vanuit richting."""
    rechts = np.array([-richting[1], richting[0], 0.0])
    a, z = Q @ rechts, Q[:, 2]
    diep = Q @ richting
    midden = rechts * (a.min() + a.max()) / 2 + np.array([0, 0, (z.min() + z.max()) / 2]) + richting * (diep.min() + diep.max()) / 2
    return midden, max(np.ptp(z), np.ptp(a) / verhouding, 1e-6) * marge


def kijkrichting(kop, staart, fig):
    """Schuin van voren, aan de kant van de linkerarm. Zelfde voorkant als maat.houding."""
    if fig.get("voor"):
        voor = np.array(fig["voor"], dtype=float)
    else:
        voor = np.asarray(kop[fig["teen"]] if fig.get("teen") else staart[fig["voet"]], dtype=float) - np.asarray(kop[fig["voet"]], dtype=float)
    h = math.atan2(voor[0], -voor[1]) + math.radians(25)
    return np.array([math.sin(h), -math.cos(h), 0.0])


def armpunten(W0, kolom, ouder, bot):
    """Punten van onderarm en hand: het zwaarste bot van de maker is dit bot of hangt eronder."""
    def eronder(b):
        while b:
            if b == bot:
                return True
            b = ouder.get(b)
        return False
    namen = np.array([eronder(b) for b in kolom])
    return namen[W0.argmax(axis=1)] & (W0.max(axis=1) > 0)


def beelden(ns, vang, standen, map_):
    import bpy
    from mathutils import Vector
    maat, P, W0, M, hoogte = ns["maat"], vang["P"], vang["W0"], vang["M"], vang["hoogte"]
    kop, staart, ouder, fig = vang["houding"]
    vlak, n0 = [], 0
    for o in ns["BRON"]:
        vlak += [[i + n0 for i in p.vertices] for p in o.data.polygons]
        n0 += len(o.data.vertices)
    sc = bpy.context.scene
    for o in bpy.data.objects:
        o.hide_render = True
    me = bpy.data.meshes.new("stand")
    me.from_pydata(P.tolist(), [], vlak)
    ob = bpy.data.objects.new("stand", me)
    cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam"))
    sc.collection.objects.link(ob)
    sc.collection.objects.link(cam)
    kl = me.color_attributes.new("kleur", "FLOAT_COLOR", "POINT")
    me.color_attributes.active_color = kl
    sc.camera, cam.data.type = cam, "ORTHO"
    sc.render.engine = "BLENDER_WORKBENCH"
    sc.display.shading.light, sc.display.shading.color_type = "STUDIO", "VERTEX"
    sc.view_settings.view_transform = "Standard"
    sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = *MAAT_PX, 100
    sc.render.image_settings.file_format = "PNG"
    sc.world = sc.world or bpy.data.worlds.new("w")
    sc.world.color = (0.05, 0.05, 0.06)
    Qm = maat.beweeg(P, W0, M)
    kijk = kijkrichting(kop, staart, fig)
    hand = armpunten(W0, vang["kolom"], ouder, fig["onderarm"])
    zicht = {"heel": kader(Qm, kijk, 1.12, MAAT_PX[0] / MAAT_PX[1])}
    if hand.sum() > 3:
        zicht["hand"] = kader(Qm[hand], kijk, 1.7, MAAT_PX[0] / MAAT_PX[1])
    os.makedirs(map_, exist_ok=True)
    for naam, W in [("maker", W0), *standen.items()]:
        Q = maat.beweeg(P, W, M)
        fout = np.linalg.norm(Q - Qm, axis=1) > maat.VERPLAATST * hoogte
        me.vertices.foreach_set("co", Q.astype(np.float32).ravel())
        kleur = np.where(fout[:, None], (0.80, 0.10, 0.08, 1.0), (0.62, 0.62, 0.60, 1.0)).astype(np.float32)
        kl.data.foreach_set("color", kleur.ravel())
        me.update()
        for z, (midden, schaal) in zicht.items():
            cam.data.ortho_scale = schaal  # staand beeld: schaal is de hoogte
            cam.data.clip_end = hoogte * 40
            cam.location = Vector((midden + kijk * hoogte * 10).tolist())
            cam.rotation_euler = Vector((-kijk).tolist()).to_track_quat("-Z", "Y").to_euler()
            sc.render.filepath = os.path.join(map_, f"{z}-{naam}.png")
            bpy.ops.render.render(write_still=True)


# ------------------------------------------------------------------ hoofdgang
def draai():
    kop, start = bron()
    pad = os.path.join(M27, "meting.py")
    ns, vang, standen = {"__name__": "m27_meting", "__file__": pad}, {}, {}
    exec(compile(kop, pad, "exec"), ns)
    opt = ns["OPT"]
    with open(opt["oud"], encoding="utf-8") as f:
        stuur = json.load(f)["routes"].get("click_bind", {}).get("hulpbotten") or []
    maat, meet0, houding0 = ns["maat"], ns["maat"].meet, ns["maat"].houding

    def meet(P, randen, W_maker, W, M, hoogte):
        vang.setdefault("P", P), vang.setdefault("W0", W_maker), vang.setdefault("M", M), vang.setdefault("hoogte", hoogte)
        return meet0(P, randen, W_maker, W, M, hoogte)

    def houding(k, s, o, fig):
        vang["houding"] = (k, s, o, fig)
        return houding0(k, s, o, fig)
    maat.meet, maat.houding = meet, houding

    def onthoud(naam, doe):
        def f(arm, objs, kolom, n, P):
            vang["kolom"] = kolom
            W, sec, info = doe(arm, objs, kolom, n, P)
            if naam != "automatisch":
                standen[naam] = W
            return W, sec, info
        return naam, f

    def routes():
        r = [("automatisch", ns["automatisch"]), ("samenvoegen", gratis(ns, False)), ("gratis_eerlijk", gratis(ns, True))]
        if stuur:
            r.append(("gratis_stap4", gratis(ns, True, stuur)))
        if opt.get("alles") == "ja":
            r = r[:1] + [("splitsen", ns["splitsen"])] + r[1:] + [("click_bind", ns["click_bind"])]
        return [onthoud(*x) for x in r]
    ns["ROUTES"] = routes
    return ns, compile(start, pad, "exec"), vang, standen


if __name__ == "__main__":
    ns_, start_, vang_, standen_ = draai()
    wacht = threading.Timer(float(ns_["OPT"].get("tijd", 900)) + 60, os._exit, [9])  # reserve als de starter zelf is weggevallen
    wacht.daemon = True
    wacht.start()
    exec(start_, ns_)
    try:
        beelden(ns_, vang_, standen_, os.path.splitext(ns_["UIT"])[0] + "-panelen")
    except Exception as x:  # noqa: BLE001  zonder beeld telt de meting gewoon
        ns_["UITSLAG"]["beeld_fout"] = f"{type(x).__name__}: {x}"[:300]
        print("E12 beeld mislukt:", x, flush=True)
    ns_["bewaar"]()
    wacht.cancel()
