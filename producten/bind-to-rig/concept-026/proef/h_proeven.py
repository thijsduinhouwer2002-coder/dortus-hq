"""E47: proeven van "Try three ways" in Blender zelf, naast f1 tot en met f8 en g1, g2 van F1. Gestart door draai_026.py:
  <blender> -b --factory-startup --python-exit-code 1 -P h_proeven.py -- <map met click_bind> <h1 .. h9>
Laatste regel: E34 <versie> <proef> OK, FOUT of NIET GETEST. Test wat een gebruiker kan verliezen: zijn gewichten, meshes en modifiers."""
import os
import sys

sys.dont_write_bytecode = True
HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HIER)
import f_proeven as f  # noqa: E402  zet ook basis (b) en click_bind klaar
import bpy  # noqa: E402
import numpy as np  # noqa: E402
from click_bind import drie, kern  # noqa: E402

b = f.b


def staat(o, arm):
    """Alles wat van de gebruiker is: gewichten, modifiers, ouder, plaats, Deform, en welke objecten en meshes er zijn."""
    return (f.alles(o), [(m.name, m.type, m.object) for m in o.modifiers], o.parent, o.parent_type, [round(x, 6) for r in o.matrix_world for x in r],
            [(v.co[:]) for v in o.data.vertices], [x.use_deform for x in arm.data.bones], sorted(x.name for x in bpy.data.objects),
            sorted(x.name for x in bpy.data.meshes), dict(o.data.items()))


def vervang(**k):
    """Vervang tijdelijk functies of getallen in drie.py. Geeft een functie die alles terugzet."""
    oud = {n: getattr(drie, n) for n in k}
    for n, w in k.items():
        setattr(drie, n, w)
    return lambda: [setattr(drie, n, w) for n, w in oud.items()]


def h1():
    """Alle drie de manieren werken echt, en wat ze maken is daarna weg. Zelfde gewichten bij een tweede keer."""
    f.leeg()
    o, arm = b.mesh("Lijf", b.LIJF), b.rig("Rig", b.MENS)  # alleen het lijf: elk stuk heeft een eigen bot
    voor = sorted(x.name for x in bpy.data.objects), sorted(x.name for x in bpy.data.meshes)
    r = kern.bind([o], arm, manier="THREE", alles=True)
    d = r["drie"]
    na = sorted(x.name for x in bpy.data.objects), sorted(x.name for x in bpy.data.meshes)
    W1 = f.alles(o)
    kern.bind([o], arm, manier="THREE")
    som = {n: float(abs(w.sum(1) - 1).max()) for n, w in d.get("W", {}).items()}
    goed = set(d["rek"]) == {"own", "copy", "parts"} and not d["afgevallen"] and "fout" not in d and voor == na and f.alles(o) == W1 and max(som.values()) < 1e-3
    return goed, f"gekozen {d['gekozen']}, rek {d['rek']}, afgevallen {d['afgevallen']}, tijd {d['sec']}, houdingen {d.get('houdingen')}, fout {d.get('fout')}, opgeruimd {voor == na}"


def h2():
    """Alleen Click Bind: precies de eigen gewichten, en de drie manieren beginnen ook met precies die gewichten."""
    o, arm = f.figuur(False)
    b.kies(arm, o)
    bpy.ops.object.click_bind(way="OWN")
    eigen, tekst = f.alles(o), str(bpy.context.window_manager.get("click_bind_last", ""))
    o, arm = f.figuur(False)
    r = kern.bind([o], arm, manier="THREE", alles=True)
    namen = [x.name for x in arm.data.bones if x.use_deform and x.name not in r["hulpbotten"]]
    W = r["drie"]["W"]["own"]
    zelfde = all({i: round(float(w), 3) for i, w in enumerate(W[:, j]) if w > 0} == eigen.get(n, {}) for j, n in enumerate(namen))
    return zelfde and "ways" not in tekst, f"eigen gewichten gelijk {zelfde}; {tekst[:200]}"


def _breek(fout):
    """De voxelkopie is al gemaakt en gewogen, dan gaat het mis. Aan de gebruiker mag niets te zien zijn."""
    o, arm = f.figuur(True)
    voor, echt = staat(o, arm), drie._heat

    def stuk(objs, a, botten):
        echt(objs, a, botten)
        raise fout("proef")
    terug = vervang(_heat=stuk)
    return o, arm, voor, terug


def h3():
    """Fout halverwege allebei de andere manieren: de knop lukt, met precies de eigen gewichten, en niets blijft achter."""
    o, arm = f.figuur(True)
    b.kies(arm, o)
    bpy.ops.object.click_bind(way="OWN")
    eigen = f.alles(o)
    o, arm, voor, terug = _breek(RuntimeError)
    try:
        ok, tekst = b.knop()
    finally:
        terug()
    over = [x.name for x in list(bpy.data.objects) + list(bpy.data.meshes) if x.name.startswith("cb_")]
    kopie = "Lijf before Click Bind" in bpy.data.meshes and f.los("Lijf before Click Bind") == voor[0]
    return ok and f.alles(o) == eigen and not over and kopie, f"zelfde als alleen Click Bind {f.alles(o) == eigen}, over {over}, oud werk bewaard {kopie}; {tekst[:200]}"


def h4():
    """Afbreken (Ctrl+C) midden in de tweede manier: het bestand is precies zoals het was, ook Deform en de oude gewichten."""
    o, arm, voor, terug = _breek(KeyboardInterrupt)
    try:
        kern.bind([o], arm, manier="THREE")
        return False, "niet afgebroken"
    except KeyboardInterrupt:
        pass
    finally:
        terug()
    na = staat(o, arm)
    anders = [i for i, (x, y) in enumerate(zip(voor, na)) if x != y]
    return not anders, f"verschil in onderdelen {anders} (leeg is goed); meshes {na[8]}"


def h5():
    """Een andere manier wint: die gewichten staan er echt, oud werk is bewaard, het zwaard blijft op zijn socket, en Ctrl+Z zet alles terug."""
    o, arm = f.figuur(True)
    oud = f.alles(o)
    echt = kern._oppervlak.langs_oppervlak

    def slecht(objs, a, botten, Ws, hoogte):  # maak de eigen manier slecht: een punt op de arm hangt aan de voet
        uit, n = echt(objs, a, botten, Ws, hoogte)
        uit[0][f.BUIS + 100] = 0
        uit[0][f.BUIS + 100, botten.index("Voet.R")] = 1
        return uit, n
    kern._oppervlak.langs_oppervlak = slecht
    bpy.ops.ed.undo_push(message="voor")
    try:
        ok, tekst = b.knop()
    finally:
        kern._oppervlak.langs_oppervlak = echt
    na = f.alles(o)
    slecht_punt = (na.get("Voet.R") or {}).get(f.BUIS + 100, 0)
    zwaard = na.get("weapon_socket.R") == dict.fromkeys(range(5 * f.BUIS, 6 * f.BUIS), .995)
    kopie = "Lijf before Click Bind" in bpy.data.meshes and f.los("Lijf before Click Bind") == oud
    bpy.ops.ed.undo_push(message="gebonden")
    bpy.ops.ed.undo()
    o = bpy.data.objects["Lijf"]
    terug = f.alles(o) == oud and len(bpy.data.meshes) == 1 and not o.modifiers and len(bpy.data.objects) == 2
    return ok and "Used the weights" in tekst and slecht_punt < .1 and zwaard and kopie and terug, \
        f"fout punt nog {slecht_punt}, zwaard {zwaard}, kopie {kopie}, een keer Ctrl+Z {terug}; {tekst[:300]}"


def h6():
    """Te lang: allebei vallen stil af, geen waarschuwing daarover, eigen gewichten."""
    o, arm = f.figuur(False)
    b.kies(arm, o)
    bpy.ops.object.click_bind(way="OWN")
    eigen = f.alles(o)
    o, arm = f.figuur(False)
    terug = vervang(MAX_SEC=-1.0)
    try:
        ok, tekst = b.knop()
    finally:
        terug()
    return ok and f.alles(o) == eigen and "Kept Click Bind's own way. The other two ways did not work" in tekst and "slow" not in tekst, tekst[:300]


def h7():
    """Heel hard model: elk vlak los (zoals uit een .glb). Eerst lassen, en alle punten op dezelfde plek krijgen hetzelfde gewicht."""
    o, arm = f.figuur(False)
    P = np.array([v.co[:] for v in o.data.vertices])
    F = [list(p.vertices) for p in o.data.polygons]
    me = bpy.data.meshes.new("Hard")
    me.from_pydata([P[i].tolist() for v in F for i in v], [], [[3 * k, 3 * k + 1, 3 * k + 2] for k in range(len(F))])
    h = bpy.data.objects.new("Hard", me)
    bpy.context.scene.collection.objects.link(h)
    bpy.data.objects.remove(o)
    terug = vervang(MAX_STUKKEN=100)
    try:
        r = kern.bind([h], arm, manier="THREE", alles=True)
    finally:
        terug()
    W = r["drie"].get("W", {}).get("parts")
    if W is None:
        return False, f"afgevallen {r['drie']['afgevallen']}"
    plek = np.array([i for v in F for i in v])
    eerste = {}
    fout = max(float(abs(W[k] - W[eerste.setdefault(int(p), k)]).max()) for k, p in enumerate(plek))
    return fout < 1e-6 and "parts" in r["drie"]["rek"], f"{len(F)} losse vlakken, grootste verschil op een plek {fout:.2g}, tijd {r['drie']['sec']}"


def h8():
    """Een echt Rigify-skelet, door Blender zelf gemaakt: elleboog, knie en hand kloppen, vingers bewegen mee, en binden lukt."""
    from click_bind import hulp, posecontrole, skelet
    f.leeg()
    bpy.ops.preferences.addon_enable(module="rigify")
    bpy.ops.object.armature_human_metarig_add()
    meta = bpy.context.active_object
    bpy.ops.pose.rigify_generate()
    arm = next(o for o in bpy.data.objects if o.type == "ARMATURE" and o != meta)
    botten = [x.name for x in arm.data.bones if x.use_deform and x.name not in hulp.standaard(arm)]
    v = skelet.beweegt_als(arm)
    led = posecontrole.ledematen(v, botten, 1.9, gedeeld=True)
    na = {k: sorted([x.name for x in kt] for _s, kt in w) for k, w in led.items()}
    hoort = {"arm": [[f"DEF-{x}.{s}" for x in ("upper_arm", "forearm", "hand")] for s in "LR"], "been": [[f"DEF-{x}.{s}" for x in ("thigh", "shin", "foot")] for s in "LR"]}
    if na != hoort:
        return False, f"gewrichten {na}"
    buizen = []  # een los stuk om elk lang vervormbot van romp, armen en benen
    for x in arm.data.bones:
        if x.name in botten and any(w in x.name for w in ("spine", "upper_arm", "forearm", "hand", "thigh", "shin", "foot")):
            buizen.append((x.head_local[:], x.tail_local[:], .05))
    o = b.mesh("Lijf", buizen)
    b.kies(arm, o)
    ok, tekst = b.knop()
    return ok, f"gewrichten goed, {len(botten)} vervormbotten; {tekst[:400]}"


def h9():
    """Instellingen doen nooit stil niets, en na een fout is de selectie terug."""
    uit = []
    for k, woord in (({"smooth": 5}, "Smooth was changed: only"), ({"protect_parts": "ON"}, "Separate parts is not on Auto: only"), ({"protect_parts": "OFF"}, "Separate parts is not on Auto: only")):
        o, arm = f.figuur(False)
        b.kies(arm, o)
        bpy.ops.object.click_bind(**k)
        drie_ = f.alles(o), str(bpy.context.window_manager.get("click_bind_last", ""))
        o, arm = f.figuur(False)
        b.kies(arm, o)
        bpy.ops.object.click_bind(way="OWN", **k)
        uit.append(drie_[0] == f.alles(o) and woord in drie_[1])
    o, arm = f.figuur(True)
    b.kies(arm, o)
    echt, kern._heat = kern._heat, lambda *a: 1 / 0
    try:
        ok, tekst = b.knop()
    finally:
        kern._heat = echt
    terug = not ok and set(bpy.context.selected_objects) == {arm, o} and bpy.context.view_layer.objects.active == arm
    return all(uit) and terug, f"Smooth, On, Off {uit}, selectie terug na een fout {terug}; {tekst[:200]}"


if __name__ == "__main__":
    b.draai(b.REST[1], globals()[b.REST[1]])
