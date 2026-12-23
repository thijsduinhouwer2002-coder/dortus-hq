"""Short C (de hond, "cute or creepy?"): echte schermopnames in Blender 5.3 met Click Joints Pro 1.2.30. Starten met short_c.sh, niet los.
  begin    de hond staat er vanaf het eerste beeld, draaien, snuit, oren, staart, Check mesh, muis naar Figure from rig
  knop     de echte klik op Figure from rig (rekentijd geeft geen beelden), kleurringen, heup en nek dichtbij
  buigen   voor- en achterpoten buigen, kop kantelt, Exploded view, losse kop kijkt je aan
Leest short_a_opname.py in en vervangt alleen wat voor de hond anders is; aan proef A verandert niets. Verandert short_a_opname.py zo dat een kop
hieronder ontbreekt, dan stopt dit script meteen.
Eerlijk: paneel, klikken en uitkomst zijn echt. Camera, Bend-schuif en het kantelen van de kop zet het script, met de functies van Pro zelf en
binnen het gemeten bereik. Alleen voor de weergave: vlakken zonder materiaal krijgen de bruine kleur van de hond.
Omgeving: BEELDEN=60 (10 = proef)  ECHT=1|0 (Material Preview of de vlakke weergave)  BOGEN=1|0  UI=1.5"""
import os
_HC = os.path.dirname(os.path.abspath(__file__))
_A = open(os.path.join(_HC, "short_a_opname.py"), encoding="utf-8").read()
for _m in ("\ndef verloop():", "\ndef heel(", "\ndef deel_met_naam(", "\ndef zet_bend(", "\ndef buig(", "\ndef klik_deel(", "\ndef vind(", "\ndef kader("):
    assert _A.count(_m) == 1, f"short_a_opname.py is veranderd: {_m!r} niet precies een keer gevonden"
exec(compile(_A[:_A.index("\ndef verloop():")], "short_a_opname.py", "exec"), globals())

VOORAAN = 0.0                                       # de hond kijkt naar -y; links is +x (figuur_hond.py)
HOOGTE = 172.5                                      # mm tot de oortoppen (hond.log); lengte 189, breedte 51,5
KOP, OREN, STAART = (0, -76, 156), (0, -62, 160), (0, 72, 138)      # middens uit figuur_hond.bouw_vormen; short_c_controle.py kijkt ze na
ECHT = os.environ.get("ECHT", "1") == "1"
_weergave_a = weergave


def weergave():
    _weergave_a()
    sh = gebied().spaces.active.shading
    sh.color_type = "MATERIAL"
    if ECHT:
        probeer(bpy.context.scene.view_settings, "view_transform", "Standard")      # anders maakt AgX het bruin flets
        sh.type = "MATERIAL"


def grijs():                                        # vervangt grijs() van proef A: de hond houdt zijn eigen bruin
    """Dezelfde kleur in beide weergaven, en geen grijze vlakken waar een materiaalvak leeg is."""
    vacht = bpy.data.materials.get("cj_hond")
    if vacht is None:
        raise RuntimeError("Materiaal cj_hond ontbreekt: draai eerst short_c.sh controle")
    p = vacht.node_tree.nodes.get("Principled BSDF") if vacht.node_tree else None
    if p:
        p.inputs["Base Color"].default_value = tuple(vacht.diffuse_color)
        p.inputs["Roughness"].default_value = 0.55
    for o in delen():
        for i, m in enumerate(o.data.materials):
            if m is None:
                o.data.materials[i] = vacht


def bogen(aan):
    """De groene bereikbogen van Pro. In de beelden zonder paneel uit: daar bleef in proef A een los label hangen."""
    aan = aan and os.environ["BOGEN"] == "1"
    bpy.context.scene.click_joints.toon_bereik = aan
    probeer(bpy.context.window_manager, "cj_scharnier_boog", aan)


def heel(hoogte=0.62, breedte=1.0, az=None, omhoog=0.05):
    return kader(hoeken(), CAM["az"] if az is None else az, hoogte, breedte, omhoog)


def hond_in_beeld():
    """Beide fouten van proef A in een toets: staat het figuur er al, en is het bruin? Pas daarna begint de opname."""
    import numpy as np
    pad, deel_ = os.path.join(ARG[3], "toets.png"), 0.0
    for _ in range(24):
        with bpy.context.temp_override(window=venster()):
            bpy.ops.wm.redraw_timer(type="DRAW_WIN_SWAP", iterations=1)
            bpy.ops.screen.screenshot(filepath=pad, check_existing=False)
        im = bpy.data.images.load(pad)
        p = np.array(im.pixels[:], dtype=np.float32).reshape(im.size[1], im.size[0], -1)
        bpy.data.images.remove(im)
        os.remove(pad)
        rw = regio()
        q = p[rw.y + rw.height // 4:rw.y + rw.height * 3 // 4, rw.x:rw.x + rw.width]
        deel_ = float(((q[..., 0] > q[..., 2] * 1.25) & (q[..., 0] > 0.15)).mean())
        if deel_ > 0.08:
            log(f"hond in beeld en bruin: {deel_:.0%} van het midden")
            INFO["bruin"] = round(deel_, 3)
            return
        yield 0.5
    raise RuntimeError(f"Geen bruine hond in het eerste beeld ({deel_:.0%} van het midden): probeer ECHT=0 of kijk naar de camera")


def zoek_terug(woord, niet=None):
    """Knop zoeken buiten beeld en de camera daarna precies terugzetten."""
    k = yield from vind(woord, niet)
    if not k:
        raise RuntimeError(f"{woord} niet gevonden in het paneel")
    camera()
    return k


def start_stand(az, hel, muis, **maat):
    HEL[0] = hel
    a, d = heel(az=az, **maat)
    MUIS[:] = list(muis)
    camera(az, a, d)


def begin():
    fig = next((o for o in delen() if o.get("cj_voxel")), None)
    if fig is None or any(o.get("cj_figuur") for o in delen()):
        raise RuntimeError("begin vraagt de ongesneden hond (figuren/hond-rig.blend)")
    instellingen()
    grijs()
    kies([fig], fig)
    yield from paneel(False)
    start_stand(50, 80.0, (720.0, 1120.0), hoogte=0.80, breedte=1.40)
    yield 1.5
    yield from hond_in_beeld()
    camera()
    scene("start")                                  # geen leeg venster en geen rust vooraf: het eerste beeld is de hond, en hij draait
    yield from sleep(150, 6, 1.2)
    yield from stil()
    yield from sleep(-260, -8, 1.3)
    yield from stil()
    ka, kd = kader(rond(KOP, 25), 20, 0.50, 0.95)
    scene("gezicht")
    yield from rijd(ka, kd, 0.9, az=16)
    yield from stil()
    yield from sleep(90, 5, 0.8)
    yield from stil()
    HEL[0] = 74.0
    ka, kd = kader(rond(OREN, 22), 62, 0.45, 0.95)
    MUIS[:] = [640.0, 1080.0]
    camera(62, ka, kd)
    yield 0.4
    scene("oren")
    yield from sleep(170, 6, 1.1)
    yield from stil()
    HEL[0] = 72.0
    ka, kd = kader(rond(STAART, 34), 140, 0.50, 0.95)
    MUIS[:] = [420.0, 1080.0]
    camera(140, ka, kd)
    yield 0.4
    scene("staart")
    yield from sleep(230, 8, 1.2)
    yield from stil()
    yield from paneel(True)                         # met paneel blijft de helft over: hond smaller in beeld, dus meer van voren
    start_stand(16, 82.0, (330.0, 1050.0), hoogte=0.62, breedte=1.25)
    if "cj_gesloten" in fig:                        # Make watertight schreef de uitslag al; weg ermee, dan zie je of de klik echt telt
        del fig["cj_gesloten"]
    k = yield from zoek_terug("controleer")
    yield 0.4
    scene("paneel")
    yield from rust(0.25)
    yield from naar(*k)
    yield from druk_op("controleer", "klik_check")
    for _ in range(80):
        if "cj_gesloten" in fig:
            break
        yield 0.25
    log(f"Check mesh: watertight={fig.get('cj_gesloten')}")
    if not fig.get("cj_gesloten"):
        raise RuntimeError("Check mesh gaf geen dichte hond of de klik kwam niet aan")
    scene("na_check", False)
    yield from rust(0.5)
    hier_ = list(MUIS)
    k = yield from zoek_terug("figuur_uit_rig", "meer=True")
    MUIS[:] = hier_
    yield 0.4
    scene("naar_knop")
    yield from rust(0.15)
    yield from naar(*k)
    yield from rust(0.4)


def knop():
    sc = bpy.context.scene
    fig = next((o for o in delen() if o.get("cj_voxel")), None)
    if fig is None or any(o.get("cj_figuur") for o in delen()):
        raise RuntimeError("knop vraagt de ongesneden hond (figuren/hond-rig.blend)")
    instellingen()
    grijs()
    kies([fig], fig)
    yield from paneel(True)
    start_stand(16, 82.0, (330.0, 1050.0), hoogte=0.62, breedte=1.25)
    yield 1.5
    yield from hond_in_beeld()
    k = yield from zoek_terug("figuur_uit_rig", "meer=True")
    yield 0.4
    scene("voor_klik")
    yield from rust(0.25)
    yield from naar(*k)
    yield from rust(0.5)
    t0 = time.time()
    yield from druk_op("figuur_uit_rig", "klik_rig")
    for _ in range(80):
        if any(o.get("cj_deel") for o in sc.objects):
            break
        yield 0.25
    INFO["rekentijd_s"] = round(time.time() - t0, 1)
    st = [o for o in delen() if o.get("cj_figuur")]
    INFO["onderdelen"] = sorted(o.name for o in st)
    INFO["overgeslagen"] = next((o.get("cj_rig_overgeslagen") for o in st if o.get("cj_rig_overgeslagen")), "")
    log(f"Figure from rig klaar na {INFO['rekentijd_s']} s: {len(st)} delen; overgeslagen: {INFO['overgeslagen'] or 'niets'}")
    if len(st) < 2:
        raise RuntimeError("Figure from rig gaf geen losse delen")
    if len(st) != 10:
        log(f"LET OP: {len(st)} delen in plaats van 10; de beschrijving van de Short noemt 10 delen")
    bewaar("na-knop.blend")
    grijs()
    bogen(True)
    camera()
    yield 0.6
    scene("resultaat")
    yield from rust(0.2)
    yield from sleep(110, 6, 1.1)
    yield from stil()
    yield from sleep(-90, -4, 0.7)
    yield from paneel(False)
    bogen(False)
    start_stand(38, 80.0, (720.0, 1080.0), hoogte=0.80, breedte=1.25)
    yield 0.5
    scene("groot")
    yield from sleep(-230, 6, 1.2)
    yield from stil()
    for eind, naam, az, r in (("left thigh", "dichtbij", 62, 27), ("head", "dichtbij2", 14, 27)):
        HEL[0] = 80.0
        a, d = kader(rond(gewricht(deel_met_naam(eind)), r), az, 0.45, 0.95)
        MUIS[:] = [620.0, 1130.0]
        camera(az, a * 1.45, d)
        yield 0.4
        scene(naam)
        yield from rijd(a, d, 0.7)
        yield from sleep(130, 6, 1.0)
        yield from stil()


def kop_stand(kop, graden):
    """Kogelpose van Pro zelf (uit_elkaar.zet): plus kantelt naar links (+x), min naar rechts, nooit voorbij het gemeten bereik."""
    import importlib
    U = importlib.import_module("bl_ext.user_default.click_joints.uit_elkaar")
    r = U.richtingen(Vector(kop["cj_as"]).normalized())
    k = max(range(len(r)), key=lambda i: r[i].x * (1 if graden >= 0 else -1))
    gemeten = list(kop.get("cj_buig_graden", []))
    top = min([float(kop.get("cj_hoek", 20)), float(kop.get("cj_grens_graden", 90))] + ([float(gemeten[k])] if k < len(gemeten) else [])) - 1.0
    kop["cj_pose_richting"], kop["cj_pose_graden"] = k, max(0.0, min(abs(graden), top))
    U.zet(kop, bpy.context.scene.click_joints.uit_elkaar)
    return kop["cj_pose_graden"]


def kantel(kop, reeks):
    g0 = 0.0
    for g1, sec, wacht in reeks:
        n, x0 = max(1, round(sec * BEELDEN)), MUIS[0]
        for i in range(1, n + 1):
            e = hand(i / n)
            kop_stand(kop, g0 + (g1 - g0) * e)
            MUIS[0] = x0 + (g1 - g0) * 7 * e
            neem(0.1 < i / n < 0.9)
            yield 0.0
        g0 = g1
        yield from rust(wacht)


def buigen():
    sc = bpy.context.scene
    inst = instellingen()
    for o in list(bpy.context.view_layer.objects):  # figuren/hond.blend bevat ook de ongesneden hond en de rig
        if o is not None and not o.get("cj_figuur"):
            o.hide_set(True)
    grijs()
    kop, romp = deel_met_naam("head"), deel_met_naam("body")       # de romp heet hier body, bij VRoid torso
    if not romp.name.startswith("Dog"):
        log(f"LET OP: de delen heten {romp.name}; voor de echte film eerst short_c.sh knop, dan staat er Dog in het paneel")
    bogen(True)
    yield from paneel(True)
    eerste = True
    # (deel, naam, kijkrichting, (graden, seconden, wachten), eerst aanklikken). Ruim kader: het snijvlak in de elleboog niet van dichtbij.
    ruim = (("left forearm", "arm", 48, ((92, 1.0, 0.12), (40, 0.6, 0.10), (74, 0.45, 0.2)), True),
            ("left shin", "knie", 74, ((88, 1.0, 0.12), (36, 0.6, 0.10), (64, 0.45, 0.2)), True),
            ("right forearm", "arm2", -48, ((84, 0.8, 0.15), (40, 0.5, 0.2)), False),
            ("right shin", "knie2", -74, ((78, 0.8, 0.15), (34, 0.5, 0.2)), False))
    for eind, naam, az, reeks, met_klik in ruim:
        b = deel_met_naam(eind)
        kies([b], b)
        zet_bend(b, 0.0)
        HEL[0] = 78.0
        a, d = kader(rond(gewricht(b), 41), az, 0.60, 0.98)
        camera(az, a, d)
        yield 0.3
        schuif = yield from vind("cj_scharnier_pose")
        if not schuif:
            log("LET OP: schuif Bend niet gevonden; de muis blijft in het venster en alleen het deel beweegt")
        bpy.context.view_layer.update()
        q = op_scherm(b.matrix_world @ (sum((Vector(c) for c in b.bound_box), Vector()) / 8)) or (300.0, 1000.0)
        if met_klik:
            kies([romp], romp)
            MUIS[:] = [q[0] + 90, q[1] + 260]
        else:
            MUIS[:] = [schuif[0] - 90, schuif[1] + 130] if schuif else [300.0, 1200.0]
        camera()
        yield 0.4
        if eerste:
            yield 1.1
            yield from hond_in_beeld()
            eerste = False
        scene(naam)
        if met_klik:
            yield from rust(0.12)
            yield from naar(*q)
            yield from klik_deel(b)
            yield from rust(0.18)
        ui = regio("UI")
        if schuif:
            yield from naar(ui.x + ui.width * 0.09, schuif[1])
        scene(naam + "_buigt", False)
        yield from buig(b, schuif, reeks)
    # zonder paneel: rechterpoten terug, linkervoorpoot blijft opgetild
    yield from paneel(False)
    for eind, g in (("right forearm", 0.0), ("right shin", 0.0), ("left shin", 0.0), ("left forearm", 62.0)):
        b = deel_met_naam(eind)
        kies([b], b)
        zet_bend(b, g)
    bogen(False)
    kies([kop], kop)
    HEL[0] = 80.0
    a, d = kader(rond(Vector(KOP) + Vector((0, 8, -4)), 32), 6, 0.52, 0.95)
    MUIS[:] = [560.0, 1240.0]
    camera(6, a, d)
    yield 0.4
    top = kop_stand(kop, 40.0)
    kop_stand(kop, 0.0)
    log(f"kop kantelt tot {top:.0f} graden (richting {kop['cj_pose_richting']})")
    if top < 8:
        log("LET OP: de kop kantelt minder dan 8 graden, dat zie je nauwelijks; gebruik dan tel 24 uit `geheel`")
    scene("nek")                                    # het grappige moment: kop scheef, blijven kijken, andere kant
    yield from kantel(kop, ((top, 0.42, 0.40), (-top, 0.55, 0.45), (top * 0.8, 0.5, 0.3)))
    start_stand(34, 80.0, (700.0, 1120.0))
    yield 0.4
    scene("geheel")
    yield from sleep(170, 6, 1.2)
    yield from stil()
    kop_stand(kop, 0.0)
    b = deel_met_naam("left forearm")
    kies([b], b)
    zet_bend(b, 0.0)
    kies([romp], romp)
    # Exploded view: camera eerst ver genoeg, dan hoeft er in beeld niet gezoomd te worden
    yield from paneel(True)
    HEL[0] = 82.0
    inst.uit_elkaar = True
    a, d = kader(hoeken(), 18, 0.66, 0.96)
    inst.uit_elkaar = False
    camera(18, a, d)
    k = yield from zoek_terug("uit_elkaar")
    MUIS[:] = [340.0, 1120.0]
    yield 0.4
    scene("naar_los")
    yield from rust(0.2)
    yield from naar(*k)
    yield from rust(0.5)
    yield from druk_op("uit_elkaar", "klik_los")
    if not inst.uit_elkaar:
        raise RuntimeError("De klik op Exploded view deed niets")
    scene("los")
    yield from rust(0.5)
    yield from paneel(False)
    a, d = kader(hoeken(), 40, 0.72, 0.92)
    MUIS[:] = [700.0, 1160.0]
    camera(40, a, d)
    yield 0.4
    scene("los_draai")
    yield from sleep(-280, 8, 1.6)
    yield from stil()
    yield from sleep(240, -8, 1.2)
    bpy.context.view_layer.update()
    m = sum((kop.matrix_world @ Vector(c) for c in kop.bound_box), Vector()) / 8
    HEL[0] = 84.0
    a, d = kader(rond(m, 24), 0, 0.50, 0.90)
    MUIS[:] = [860.0, 1420.0]
    camera(14, a, d)
    yield 0.4
    scene("losse_kop")                              # eindigt stil en recht van voren: de losse kop kijkt je aan
    yield from rijd(a * 0.94, d, 0.6, az=0, dy=-40)
    yield from rust(1.0)


def verloop():
    yield from open_scherm()
    yield from {"begin": begin, "knop": knop, "buigen": buigen}[MODUS]()


if MODUS not in ("begin", "knop", "buigen") or "--enable-event-simulate" not in sys.argv:
    log("STOP: gebruik short_c.sh begin, knop of buigen")
    os._exit(2)
os.makedirs(ARG[3], exist_ok=True)
if os.listdir(ARG[3]):
    log(f"STOP: {ARG[3]} is niet leeg")
    os._exit(2)
try:
    try:
        import ctypes
        ctypes.windll.user32.DisableProcessWindowsGhosting()
    except (AttributeError, OSError):
        pass
    pro_aan()
    bpy.ops.wm.open_mainfile(filepath=BLEND, load_ui=False)     # ook bij begin: de hond is er al voor het eerste beeld
    thema()
except Exception:       # noqa: BLE001
    import traceback
    traceback.print_exc()
    os._exit(1)
KLADBLOK = bpy.context.window_manager.clipboard
GANG = verloop()
bpy.app.timers.register(tik, first_interval=2.0, persistent=True)
