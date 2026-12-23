"""Filmfabriek, de schermopnames voor elk figuur: echte Blender 5.3 met Click Joints Pro 1.2.30. Starten met fabriek.sh, niet los.
  begin    het figuur staat er vanaf het eerste beeld, draaien, gezicht, romp, achterkant, Check mesh, muis naar Figure from rig
  knop     de echte klik op Figure from rig (rekentijd geeft geen beelden), kleurringen, twee gewrichten dichtbij, controle op scheve gewrichten
  buigen   elk elleboog- en kniegewricht dat Pro echt maakte, kop kantelt als er een nekkogel is, Exploded view, losse kop
Leest short_c_opname.py en short_a_opname.py in en verandert daar niets aan. Verandert iemand die bestanden zo dat een kop ontbreekt, dan stopt dit script.
Eerlijk: paneel, klik en uitkomst zijn echt. Camera, Bend-schuif en het kantelen van de kop zet het script, binnen het bereik dat Pro meet.
Omgeving: FAB_META=meta.json  BEELDEN=30 (10 = proef)  ECHT=1|0  BOGEN=1|0  UI=1.5"""
import json as _json, os, sys as _sys
_HF = os.path.dirname(os.path.abspath(__file__)); _sys.path.insert(0, _HF)
_C = open(os.path.join(_HF, "short_c_opname.py"), encoding="utf-8").read()
for _m in ("\ndef begin():", "\ndef knop():", "\ndef kop_stand(", "\ndef buigen():", "\ndef hond_in_beeld(", "\ndef start_stand(", "\ndef zoek_terug("):
    assert _C.count(_m) == 1, f"short_c_opname.py is veranderd: {_m!r} niet precies een keer gevonden"
exec(compile(_C[:_C.index("\ndef begin():")], "short_c_opname.py (deel 1)", "exec"), globals())
exec(compile(_C[_C.index("\ndef kop_stand("):_C.index("\ndef buigen():")], "short_c_opname.py (deel 2)", "exec"), globals())
import fabriek_kleur as FK          # noqa: E402

META = _json.load(open(os.environ["FAB_META"], encoding="utf-8"))
VOORAAN, HOOGTE, KOP, KOP_R = 0.0, META["hoogte"], tuple(META["kop"]), max(META["kop_r"], 0.07 * META["hoogte"])      # voorkant -y, links +x (fabriek_bouw.py)
R1 = 0.13 * HOOGTE                                      # halve kijkdoos rond een gewricht


def origineel():
    o = bpy.data.objects.get("ORIGINEEL")
    if o is None:
        raise RuntimeError("ORIGINEEL ontbreekt in het bestand: draai stap bouw opnieuw")
    return o


def grijs():                                            # vervangt grijs() van de hond: lege vakken krijgen de kleur van het model terug
    FK.huid_terug([o for o in delen() if o.get("cj_figuur")], origineel(), log)


def figuur_in_beeld():
    """Staat het figuur er al, groot genoeg en met kleur? Pas daarna begint de opname. Roze is de foutkleur van Blender."""
    import numpy as np
    pad, d, roze = os.path.join(ARG[3], "toets.png"), 0.0, 0.0
    for _ in range(40):
        with bpy.context.temp_override(window=venster()):
            bpy.ops.wm.redraw_timer(type="DRAW_WIN_SWAP", iterations=1)
            bpy.ops.screen.screenshot(filepath=pad, check_existing=False)
        im = bpy.data.images.load(pad)
        p = np.array(im.pixels[:], dtype=np.float32).reshape(im.size[1], im.size[0], -1)[..., :3]
        bpy.data.images.remove(im)
        os.remove(pad)
        rw = regio()
        q = p[rw.y + rw.height // 4:rw.y + rw.height * 3 // 4, rw.x:rw.x + rw.width]
        rand = p[rw.y + rw.height * 3 // 4:rw.y + rw.height * 9 // 10, rw.x + 4:rw.x + 60].reshape(-1, 3)
        d = float((np.abs(q - np.median(rand, axis=0)).max(-1) > 0.07).mean())
        roze = float(((q[..., 0] > 0.8) & (q[..., 2] > 0.8) & (q[..., 1] < 0.35)).mean())
        if d > 0.10 and roze < 0.01:
            log(f"figuur in beeld: {d:.0%} van het midden")
            INFO["gevuld"] = round(d, 3)
            return
        yield 0.5
    raise RuntimeError(f"Eerste beeld niet goed: figuur {d:.0%} van het midden, foutkleur roze {roze:.0%}")


def heeft(eind, soort_=None):
    o = next((o for o in delen() if o.get("cj_figuur") and o.name.lower().split(".")[0].endswith(eind)), None)
    return o if o is not None and (soort_ is None or o.get("cj_soort") == soort_) else None


def romp_deel():
    return heeft("torso") or heeft("body") or max((o for o in delen() if o.get("cj_figuur")), key=lambda o: len(o.data.vertices))


def ongesneden():
    fig = next((o for o in delen() if o.get("fab_figuur") and o.name != "ORIGINEEL"), None)
    if fig is None or any(o.get("cj_figuur") for o in delen()):
        raise RuntimeError("deze stap vraagt het ongesneden figuur (figuur.blend)")
    return fig


def midden_van(o):
    return sum((o.matrix_world @ Vector(c) for c in o.bound_box), Vector()) / 8


def scheef():
    """Lijst van wat er niet klopt aan de gewrichten: knie naar voren, elleboog naar achteren, punt ver buiten het deel, links en rechts ongelijk."""
    fout, let, plek = [], [], {}
    for o in delen():
        if not o.get("cj_figuur") or not ("cj_scharnier_punt" in o or "cj_centrum" in o):
            continue
        n, p = o.name.lower().split(".")[0], gewricht(o)
        if not n.endswith(("upper arm", "forearm", "thigh", "shin", "head")):      # de romp draagt ook gegevens van een gewricht (GEZIEN bij de robot)
            continue
        plek[next((e for e in ("upper arm", "forearm", "thigh", "shin", "head") if n.endswith(e)), n), "left" in n] = (p, o.get("cj_soort"))
        q = [o.matrix_world @ Vector(c) for c in o.bound_box]
        if any(not min(v[i] for v in q) - 0.08 * HOOGTE < p[i] < max(v[i] for v in q) + 0.08 * HOOGTE for i in range(3)):
            fout.append(f"{o.name}: gewricht ligt buiten het deel")
        if o.get("cj_soort") == "SCHARNIER" and "cj_buigkant" in o and n.endswith(("shin", "forearm")):
            a, b = Vector(o["cj_as"]).normalized(), Vector(o["cj_buigkant"]).normalized()
            weg = a.cross(b).normalized().cross((midden_van(o) - p).normalized())       # zo beweegt het deel als je buigt; -y is naar voren
            if n.endswith("shin") and weg.y < 0.35:
                fout.append(f"{o.name}: knie buigt niet naar achteren ({weg.y:.2f})")
            if n.endswith("forearm") and weg.y > 0.45:
                fout.append(f"{o.name}: elleboog buigt naar achteren ({weg.y:.2f})")
    for (n, links), (p, srt) in plek.items():
        if n == "head" or not links:
            continue
        r = plek.get((n, False))
        if r is None:
            let.append(f"{n}: alleen links een gewricht")
        elif abs(p.x + r[0].x) > 0.07 * HOOGTE or abs(p.z - r[0].z) > 0.06 * HOOGTE:
            let.append(f"{n}: links en rechts niet op dezelfde plek")
        elif srt != r[1]:
            let.append(f"{n}: links en rechts een ander soort gewricht")
    let += [f"{n}: alleen rechts een gewricht" for (n, links) in plek if n != "head" and not links and (n, True) not in plek]
    return fout, let


def begin():
    fig = ongesneden()
    instellingen()
    kies([fig], fig)
    yield from paneel(False)
    start_stand(34, 81.0, (720.0, 1120.0), hoogte=0.82, breedte=1.45)
    yield 1.5
    yield from figuur_in_beeld()
    camera()
    scene("start")                                      # geen leeg venster en geen rust vooraf: het eerste beeld is het figuur, en het draait
    yield from sleep(150, 6, 1.2)
    yield from stil()
    yield from sleep(-240, -8, 1.3)
    yield from stil()
    ka, kd = kader(rond(KOP, KOP_R), 16, 0.50, 0.95)
    scene("gezicht")
    yield from rijd(ka, kd, 0.9, az=12)
    yield from stil()
    yield from sleep(100, 5, 0.8)
    yield from stil()
    for naam, az, punt, r, dx in (("romp", 48, (0, 0, HOOGTE * 0.58), HOOGTE * 0.17, 170), ("achter", 150, (0, 0, HOOGTE * 0.72), HOOGTE * 0.24, 230)):
        HEL[0] = 76.0
        ka, kd = kader(rond(punt, r), az, 0.55, 0.98)
        MUIS[:] = [480.0, 1080.0]
        camera(az, ka, kd)
        yield 0.4
        scene(naam)
        yield from sleep(dx, 8, 1.15)
        yield from stil()
    yield from paneel(True)                             # met paneel blijft de helft van het venster over
    start_stand(14, 82.0, (330.0, 1050.0), hoogte=0.66, breedte=1.30)
    if "cj_gesloten" in fig:                            # Make watertight schreef de uitslag al; weg ermee, dan zie je of de klik echt telt
        del fig["cj_gesloten"]
    k = yield from zoek_terug("controleer")
    yield 0.4
    scene("paneel")
    yield from rust(0.25)
    yield from naar(*k)
    yield from druk_op("controleer", "klik_check")
    for _ in range(120):
        if "cj_gesloten" in fig:
            break
        yield 0.25
    if not fig.get("cj_gesloten"):
        raise RuntimeError("Check mesh gaf geen dicht figuur of de klik kwam niet aan")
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
    fig = ongesneden()
    instellingen()
    kies([fig], fig)
    yield from paneel(True)
    start_stand(14, 82.0, (330.0, 1050.0), hoogte=0.66, breedte=1.30)
    yield 1.5
    yield from figuur_in_beeld()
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
    if len(st) < 1 + int(os.environ.get("FAB_MIN", "4")):
        raise RuntimeError(f"VALT AF: {len(st)} delen, te weinig gewrichten voor een film")
    INFO["scharnieren"] = sum(o.get("cj_soort") == "SCHARNIER" and not o.name.lower().split(".")[0].endswith("body") for o in st)      # romp draagt ook gegevens van een gewricht, telt niet mee
    INFO["kogels"] = len(st) - 1 - INFO["scharnieren"]
    fout, INFO["let_op"] = scheef()
    bewaar("na-knop.blend")                             # eerst bewaren: het rekenwerk is het duurste van de nacht
    if fout:
        raise RuntimeError("VALT AF: scheef gewricht: " + "; ".join(fout))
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
    start_stand(32, 80.0, (720.0, 1080.0), hoogte=0.80, breedte=1.40)
    yield 0.5
    scene("groot")
    yield from sleep(-230, 6, 1.2)
    yield from stil()
    keus = [(e, az) for e, az in (("left upper arm", 38), ("left shin", 60), ("head", 14), ("left thigh", 50), ("left forearm", 40), ("right shin", -60), ("right forearm", -40)) if heeft(e)][:2]
    for (eind, az), naam in zip(keus, ("dichtbij", "dichtbij2")):
        HEL[0] = 80.0
        a, d = kader(rond(gewricht(heeft(eind)), R1), az, 0.45, 0.95)
        MUIS[:] = [620.0, 1130.0]
        camera(az, a * 1.45, d)
        yield 0.4
        scene(naam)
        yield from rijd(a, d, 0.7)
        yield from sleep(130, 6, 1.0)
        yield from stil()


def buigen():
    inst = instellingen()
    for o in list(bpy.context.view_layer.objects):
        if o is not None and not o.get("cj_figuur"):
            o.hide_set(True)
    grijs()
    romp, kop = romp_deel(), heeft("head")
    kop = kop if kop is not None and "cj_centrum" in kop and kop.get("cj_soort") != "SCHARNIER" else None
    bogen(True)
    yield from paneel(True)
    eerste = True
    # links buigt ver en wordt eerst aangeklikt, rechts korter. Wat Pro oversloeg, slaat de opname ook over; fabriek_regie.py kiest dan andere knippen.
    ruim = [(e, naam, az, deel_, met) for e, naam, az, deel_, met in (("left forearm", "arm", 48, 0.72, True), ("left shin", "knie", 74, 0.72, True),
            ("right forearm", "arm2", -48, 0.60, False), ("right shin", "knie2", -74, 0.55, False)) if heeft(e, "SCHARNIER")]
    if not ruim:
        raise RuntimeError("VALT AF: geen enkel elleboog- of kniescharnier om te laten zien")
    INFO["bochten"] = {}
    for eind, naam, az, deel_, met_klik in ruim:
        b = heeft(eind)
        top = min(100.0, (float(b.get("cj_bereik_graden", 90)) - 2) * deel_)
        INFO["bochten"][eind] = round(top)
        reeks = ((top, 1.0, 0.12), (top * 0.45, 0.6, 0.10), (top * 0.8, 0.45, 0.2)) if met_klik else ((top, 0.8, 0.15), (top * 0.45, 0.5, 0.2))
        kies([b], b)
        zet_bend(b, 0.0)
        HEL[0] = 78.0
        a, d = kader(rond(gewricht(b), 0.21 * HOOGTE), az, 0.60, 0.98)
        camera(az, a, d)
        yield 0.3
        schuif = yield from vind("cj_scharnier_pose")
        if not schuif:
            log("LET OP: schuif Bend niet gevonden; de muis blijft in het venster en alleen het deel beweegt")
        bpy.context.view_layer.update()
        q = op_scherm(midden_van(b)) or (300.0, 1000.0)
        if met_klik:
            kies([romp], romp)
            MUIS[:] = [q[0] + 90, q[1] + 260]
        else:
            MUIS[:] = [schuif[0] - 90, schuif[1] + 130] if schuif else [300.0, 1200.0]
        camera()
        yield 0.4
        if eerste:
            yield 1.1
            yield from figuur_in_beeld()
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
    yield from paneel(False)
    for eind, _n, _a, _d, _m in ruim:                   # alles terug, alleen de linkeronderarm blijft gebogen
        b = heeft(eind)
        kies([b], b)
        zet_bend(b, INFO["bochten"][eind] * 0.6 if eind == "left forearm" else 0.0)
    bogen(False)
    HEL[0] = 80.0
    if kop:
        kies([kop], kop)
        a, d = kader(rond(KOP, KOP_R * 1.25), 6, 0.52, 0.95)
        MUIS[:] = [560.0, 1240.0]
        camera(6, a, d)
        yield 0.4
        top = kop_stand(kop, 40.0)
        kop_stand(kop, 0.0)
        INFO["kop_graden"] = round(top)
        log(f"kop kantelt tot {top:.0f} graden")
        if top >= 8:                                    # minder zie je niet; dan geen scene en kiest de knippenlijst iets anders
            scene("nek")
            yield from kantel(kop, ((top, 0.42, 0.40), (-top, 0.55, 0.45), (top * 0.8, 0.5, 0.3)))
    start_stand(30, 80.0, (700.0, 1120.0), hoogte=0.76, breedte=1.40)
    yield 0.4
    scene("geheel")
    yield from sleep(170, 6, 1.2)
    yield from stil()
    yield from sleep(-150, -4, 0.9)
    if kop:
        kop_stand(kop, 0.0)
    b = heeft("left forearm", "SCHARNIER")
    if b:
        kies([b], b)
        zet_bend(b, 0.0)
    kies([romp], romp)
    # Exploded view: camera eerst ver genoeg, dan hoeft er in beeld niet gezoomd te worden
    yield from paneel(True)
    HEL[0] = 82.0
    inst.uit_elkaar = True
    a, d = kader(hoeken(), 18, 0.70, 1.20)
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
    a, d = kader(hoeken(), 34, 0.76, 1.05)
    MUIS[:] = [700.0, 1160.0]
    camera(34, a, d)
    yield 0.4
    scene("los_draai")
    yield from sleep(-280, 8, 1.6)
    yield from stil()
    yield from sleep(240, -8, 1.2)
    bpy.context.view_layer.update()
    laatste = kop or ruim and heeft(ruim[0][0])
    m, r = midden_van(laatste), max((max(v) for v in [laatste.dimensions]), default=R1) * 0.62
    HEL[0] = 84.0
    a, d = kader(rond(m, max(r, R1 * 0.8)), 0, 0.50, 0.90)
    MUIS[:] = [860.0, 1420.0]
    camera(14, a, d)
    yield 0.4
    scene("losse_kop")                                  # eindigt stil: de losse kop kijkt je aan, of de losse onderarm als de nek vast zit
    yield from rijd(a * 0.94, d, 0.6, az=0, dy=-40)
    yield from rust(1.0)


def sluitknop_uit(ook_onzichtbaar=False):
    """Kruisje en Alt+F4 uit: --enable-event-simulate houdt muis en toetsen tegen, maar niet het sluiten van het venster (kat-piloot, 23 dec 20:49)."""
    import ctypes
    from ctypes import wintypes as wt
    u, raak = ctypes.WinDLL("user32"), []
    soort = ctypes.WINFUNCTYPE(wt.BOOL, wt.HWND, wt.LPARAM)
    u.GetSystemMenu.restype, u.GetSystemMenu.argtypes = wt.HMENU, [wt.HWND, wt.BOOL]
    u.DeleteMenu.argtypes = [wt.HMENU, wt.UINT, wt.UINT]

    def kies_(hw, _):
        pid = wt.DWORD()
        u.GetWindowThreadProcessId(wt.HWND(hw), ctypes.byref(pid))
        if pid.value == os.getpid() and (ook_onzichtbaar or u.IsWindowVisible(wt.HWND(hw))):
            m = u.GetSystemMenu(hw, False)
            if m and u.DeleteMenu(m, 0xF060, 0):        # SC_CLOSE
                raak.append(hw)
        return True
    u.EnumWindows(soort(kies_), 0)
    return len(raak)


def verloop():
    yield from open_scherm()
    yield from {"begin": begin, "knop": knop, "buigen": buigen}[MODUS]()


if MODUS not in ("begin", "knop", "buigen") or "--enable-event-simulate" not in sys.argv:
    log("STOP: gebruik fabriek.sh")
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
    try:
        log(f"sluitknop uit op {sluitknop_uit()} venster(s)")
    except Exception as e:       # noqa: BLE001
        log(f"LET OP: sluitknop niet uitgezet: {e}")
    pro_aan()
    bpy.ops.wm.open_mainfile(filepath=BLEND, load_ui=False)
    thema()
except Exception:       # noqa: BLE001
    import traceback
    traceback.print_exc()
    os._exit(1)
KLADBLOK = bpy.context.window_manager.clipboard
GANG = verloop()
bpy.app.timers.register(tik, first_interval=2.0, persistent=True)
