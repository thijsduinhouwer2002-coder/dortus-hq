"""Short A, stap 1 tot 4: echte schermopnames van VRoid G (AvatarSample_G, CC0) in Blender 5.3 met Click Joints Pro 1.2.30.
Starten met short_a.sh (niet los): bash ontwerp/winkelset/short_a.sh buigen | begin | knop | alles. Uitleg en tijden staan daar.
  begin    leeg venster, figuur komt binnen, draaien, gezicht, Check mesh, Make watertight, muis naar Figure from rig
  knop     de echte klik op Figure from rig (rekent minuten, zonder beelden), gewrichten in beeld, draaien, dichtbij
  buigen   ellebogen en knieen buigen, de nek nakijken, Exploded view, draaien
Eerlijk: wat je ziet is Blender zelf met het echte paneel en de echte uitkomst van Pro. De klikken gaan echt door Blender. Camera en Bend-schuif zet
het script, gelijk op met de muis, op dezelfde instelling die de schuif gebruikt. Rekentijd levert geen beelden op: zet in de beschrijving dat de
wachttijd eruit is. Importeren, op 300 mm zetten en Ctrl+J doet het script tussen twee beelden in. Bij G slaat Pro de nek over: het hoofd kantelt dus niet.
Hergebruikt opname_vloeiend.py en opname_blender.py; aan het product verandert niets. Schrijft opname.json met `delen` (beginbeeld per scene) en
`sprongen` (beeld waar camera of paneel verspringt: daar hoort een knip). short_a_montage.sh leest die namen.
Omgeving: UI=1.5  BEELDEN=60 (10 = snelle proef)  THEMA=blender|donker  BOGEN=1|0 (groene bereikboog)  VENSTER=1080x1920"""
import math, os, random, sys
os.environ.setdefault("VENSTER", "1080x1920"); os.environ.setdefault("UI", "1.5"); os.environ.setdefault("BOGEN", "1")
_H = os.path.dirname(os.path.abspath(__file__))
_V = open(os.path.join(_H, "opname_vloeiend.py"), encoding="utf-8").read()
for _m in ("\ndef verloop():", "\ndef einde(goed):", "\nif MODUS not in"):
    assert _V.count(_m) == 1, f"opname_vloeiend.py is veranderd: {_m!r} niet precies een keer gevonden"
_K1 = _V[:_V.index("\ndef verloop():")]; _K2 = _V[_V.index("\ndef einde(goed):"):_V.index("\nif MODUS not in")]
exec(compile(_K1, "opname_vloeiend.py (deel 1)", "exec"), globals())
exec(compile(_K2, "opname_vloeiend.py (deel 2)", "exec"), globals())

BEELDEN = int(os.environ.get("BEELDEN", "60"))
INFO["fps"], INFO["sprongen"] = BEELDEN, []
GLB = os.environ.get("GLB", "")
VOORAAN = 180.0                                     # G kijkt naar +y, de camera staat dus aan die kant
RNG = random.Random(22)
HOOGTE = 300.0

# ---------- uiterlijk: gewone Blender in plaats van het donkere winkelthema

_thema0, _weergave0 = thema, weergave


def thema():
    g = bpy.context.preferences.themes[0].view_3d.space.gradients
    oud = (g.background_type, tuple(g.high_gradient))
    _thema0()
    if os.environ.get("THEMA", "blender") == "blender":
        g.background_type, g.high_gradient = oud


def weergave():
    _weergave0()
    sp = gebied().spaces.active
    for n in ("show_floor", "show_axis_x", "show_axis_y", "show_outline_selected"):
        probeer(sp.overlay, n, True)
    sp.overlay.show_bones = False                   # VRoid heeft tientallen botjes in haar en rok, die maken het beeld onrustig
    probeer(sp, "show_region_header", True)
    probeer(sp, "show_gizmo", True)
    probeer(sp, "show_gizmo_navigate", True)
    for n in ("show_gizmo_tool", "show_gizmo_context"):
        probeer(sp, n, False)
    sp.lens = 70


def paneel(aan):
    """Zijpaneel open of dicht, zoals met de toets N."""
    gebied().spaces.active.show_region_ui = aan
    yield 0.4
    if aan:
        yield from tabblad()
        yield 0.3


# ---------- een hand die niet mechanisch is

def hand(t):                                        # vervangt hand() uit opname_vloeiend.py: sneller op gang dan tot stilstand
    t = max(0.0, min(1.0, t)) ** 0.82
    return t * t * t * (10 - 15 * t + 6 * t * t)


def stil(van=0.08, tot=0.28):
    yield from rust(RNG.uniform(van, tot))


def naar(x, y, sec=None):
    """Naar een punt: tijd hoort bij de afstand, een klein stukje te ver, corrigeren, en even niets."""
    d = math.dist(MUIS, (x, y))
    sec = sec or max(0.30, min(1.0, 0.24 + 0.15 * math.log2(1 + d / 60)))
    if d > 150:
        u = RNG.uniform(0.012, 0.03)
        yield from ga(x + (x - MUIS[0]) * u, y + (y - MUIS[1]) * u, sec, RNG.uniform(-0.07, 0.07))
        yield from rust(0.03)
        yield from ga(x, y, 0.16, 0.0)
    else:
        yield from ga(x, y, sec, RNG.uniform(-0.05, 0.05))
    yield from stil(0.06, 0.18)


def rijd(afstand, doel, sec, az=None, dy=-150):
    """In- of uitzoomen zoals met Ctrl en de middelste knop: de muis gaat op en neer mee."""
    y0, d0, p0, a0, n = MUIS[1], CAM["afstand"], CAM["doel"].copy(), CAM["az"], max(1, round(sec * BEELDEN))
    for i in range(1, n + 1):
        e = hand(i / n)
        MUIS[1] = y0 + dy * e
        camera(a0 + ((az - a0) * e if az is not None else 0), d0 * (afstand / d0) ** e, p0.lerp(doel, e))
        neem(0.1 < i / n < 0.9)
        yield 0.0


def scene(naam, sprong=True):
    if sprong:
        INFO["sprongen"].append(len(INFO["beelden"]))
    deel(naam)


def druk_op(woord, naam):
    """Echte klik; stopt als de muis niet op die knop staat. Wat er na de klik verandert, is een sprong."""
    if woord not in onder_muis():
        raise RuntimeError(f"De muis staat niet op {woord}")
    scene(naam, False)
    yield from klik(max(1, round(BEELDEN / 10)))
    INFO["sprongen"].append(len(INFO["beelden"]))
    yield 0.4


def vind(woord, niet=None):
    """Knop zoeken buiten beeld. Eerst het paneel helemaal omhoog, daarna muis terug. Geeft (x, y) of None."""
    hier, ui = list(MUIS), regio("UI")
    yield from wijs(ui.x + ui.width * 0.42, VENSTER[1] - ui.y - ui.height * 0.5)
    for _ in range(32):
        stuur("WHEELUPMOUSE", "PRESS")
        yield 0.03
    yield 0.2
    k = yield from zoek(woord, niet, scrol=6)
    yield from wijs(*hier)
    MUIS[:] = hier
    log(f"{woord}: {'niet gevonden' if not k else [round(v) for v in k]}")
    return k[:2] if k else None


# ---------- figuur en camera

def doos(x, y, z0, z1, mid=(0.0, 0.0)):
    return [Vector((mid[0] + a, mid[1] + b, c)) for a in (-x, x) for b in (-y, y) for c in (z0, z1)]


def rond(p, r):
    return [Vector((p[0] + a, p[1] + b, p[2] + c)) for a in (-r, r) for b in (-r, r) for c in (-r, r)]


def kader(punten, az, hoogte, breedte, omhoog=0.05):
    """Als pas(), en daarna het figuur iets hoger in beeld: onderin een Short staan titel en knoppen."""
    afstand, doel = pas(punten, az, hoogte, breedte)
    r3, rw = kijk(az, afstand, doel), regio()
    a, b = (location_3d_to_region_2d(rw, r3, doel + r3.view_rotation @ Vector(v)) for v in ((0, 0, 0), (0, 1, 0)))
    ppe = max(1e-6, (b - a).length)
    return afstand, doel - r3.view_rotation @ Vector((0, omhoog * rw.height / ppe, 0))


def op_scherm(punt):
    rw = regio()
    q = location_3d_to_region_2d(rw, gebied().spaces.active.region_3d, punt)
    if q is None:
        return None
    return rw.x + max(20, min(rw.width - 20, q.x)), VENSTER[1] - (rw.y + max(20, min(rw.height - 20, q.y)))


def kies(obs, actief):
    bpy.context.view_layer.update()
    for o in bpy.context.view_layer.objects:
        if o is not None:
            o.select_set(False)
    for o in obs:
        o.select_set(True)
    bpy.context.view_layer.objects.active = actief


def hier():
    return bpy.context.temp_override(window=venster(), area=gebied(), region=regio())


def haal_binnen():
    """Zelfde stappen als bouw_vroid.py: TEMPERANCE, 300 mm op het lichaam, alles een mesh (Ctrl+J). Geeft het figuur."""
    sc = bpy.context.scene
    us = sc.unit_settings
    us.system, us.scale_length, us.length_unit = "METRIC", 0.001, "MILLIMETERS"
    with hier():
        bpy.ops.import_scene.gltf(filepath=GLB, bone_heuristic="TEMPERANCE")
        for o in list(sc.objects):
            if o.name.startswith("Icosphere"):
                bpy.data.objects.remove(o)
        rig = next(o for o in sc.objects if o.type == "ARMATURE")
        meshes = [o for o in sc.objects if o.type == "MESH"]
        body = bpy.data.objects.get("Body") or max(meshes, key=lambda o: len(o.data.polygons))
        bpy.context.view_layer.update()
        rig.scale = rig.scale * (HOOGTE / body.dimensions.z)
        kies(list(sc.objects), rig)
        bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
        kies(meshes, body)
        bpy.ops.object.join()
    body = bpy.context.view_layer.objects.active
    for m in body.data.materials:                   # de vlakke weergave toont de actieve textuur; kies de kleur, zoals kleur_vroid._beeld
        if m is None or not m.use_nodes:
            continue
        n = [q for q in m.node_tree.nodes if q.type == "TEX_IMAGE" and q.image and q.image.size[0] > 0]
        n = next((q for q in n if "Shader_None" not in q.image.name and "Matcap" not in q.image.name), n[0] if n else None)
        if n:
            m.node_tree.nodes.active = n
    log(f"binnen: {body.name}, {body.dimensions.z:.0f} mm, {len(body.data.polygons)} vlakken")
    return body


def grijs():
    """Na Make watertight heeft het figuur geen textuur meer: gewone kleur per materiaal. Alleen de weergave."""
    gebied().spaces.active.shading.type = "SOLID"
    gebied().spaces.active.shading.color_type = "MATERIAL"
    for m in bpy.data.materials:
        if not m.name.startswith("Click Joints"):
            m.diffuse_color = (0.80, 0.78, 0.76, 1.0)


def instellingen():
    i = bpy.context.scene.click_joints
    i.speling_mm, i.as_bron, i.uit_elkaar, i.kogel_auto = 0.2, "CURSOR", False, True
    return i


def bewaar(naam):
    pad = os.path.join(ARG[3], naam)
    bpy.ops.wm.save_as_mainfile(filepath=pad, copy=True, compress=True)
    log(f"bewaard: {pad}")


AZ, RAND = VOORAAN + 22, dict(x=70, y=30)           # armen mogen buiten beeld vallen: G staat met de armen wijd


def heel(hoogte=0.60, breedte=1.05, az=None):
    return kader(doos(RAND["x"], RAND["y"], 0, HOOGTE), CAM["az"] if az is None else az, hoogte, breedte)


# ---------- de drie opnames

def begin():
    sc = bpy.context.scene
    yield from paneel(False)
    HEL[0] = 80.0
    a, d = heel(az=AZ)
    gebied().spaces.active.shading.color_type = "TEXTURE"
    if os.environ.get("ECHT", "1") == "1":          # vlakke weergave toont de oogglans van VRoid als zwarte ogen
        gebied().spaces.active.shading.type = "MATERIAL"
    MUIS[:] = [760.0, 1180.0]
    camera(AZ, a, d)
    yield 0.5
    scene("leeg")
    yield from rust(0.35)
    yield from naar(600, 960, 0.5)
    body = haal_binnen()
    instellingen()
    kies([body], body)
    yield 0.8
    scene("binnen")
    yield from rust(0.30)
    yield from sleep(-230, 10, 1.1)
    yield from stil()
    yield from sleep(170, -14, 0.9)
    yield from stil()
    ka, kd = kader(doos(32, 28, HOOGTE * 0.80, HOOGTE * 1.0), VOORAAN + 8, 0.40, 0.95)
    scene("gezicht")
    yield from rijd(ka, kd, 0.95, az=VOORAAN + 14)
    yield from stil()
    yield from sleep(80, 6, 0.8)
    yield from stil(0.15, 0.25)
    yield from sleep(-60, -5, 0.7)
    yield from rust(0.2)
    # paneel erbij
    yield from paneel(True)
    HEL[0] = 82.0
    a, d = heel(0.52, 1.35, AZ)
    MUIS[:] = [330.0, 1000.0]
    camera(AZ, a, d)
    k = yield from vind("controleer")
    if not k:
        raise RuntimeError("Check mesh niet gevonden")
    camera()
    yield 0.4
    scene("paneel")
    yield from rust(0.30)
    yield from naar(*k)
    yield from druk_op("controleer", "klik_check")
    for _ in range(80):
        if "cj_gesloten" in body:
            break
        yield 0.25
    log(f"Check mesh: watertight={body.get('cj_gesloten')}")
    if body.get("cj_gesloten", 1):
        raise RuntimeError("Check mesh gaf geen open randen: de knop Make watertight komt dan niet")
    scene("na_check", False)
    yield from rust(0.35)
    terug = list(MUIS)
    k = yield from vind("maak_gesloten")
    if not k:
        raise RuntimeError("Make watertight niet gevonden")
    MUIS[:] = terug
    yield 0.2
    scene("naar_dicht")
    yield from naar(*k)
    yield from druk_op("maak_gesloten", "klik_dicht")
    t0 = time.time()
    for _ in range(80):
        nu = bpy.context.view_layer.objects.active
        if nu is not None and nu is not body and nu.get("cj_voxel"):
            break
        yield 0.25
    else:
        raise RuntimeError("Make watertight gaf geen dichte kopie")
    INFO["dicht_s"] = round(time.time() - t0, 1)
    log(f"dicht: {nu.name}, {len(nu.data.polygons)} vlakken")
    grijs()
    bewaar("voor-knop.blend")
    terug = list(MUIS)
    k = yield from vind("figuur_uit_rig", niet="meer=True")
    if not k:
        raise RuntimeError("Figure from rig niet gevonden")
    MUIS[:] = terug
    camera()
    yield 0.4
    scene("dicht")
    yield from rust(0.30)
    yield from ga(330, 1050, 0.7)
    yield from sleep(110, 6, 0.8)
    scene("naar_knop", False)
    yield from naar(*k)
    yield from rust(0.35)


def knop():
    sc = bpy.context.scene
    fig = next(o for o in delen() if o.get("cj_voxel"))
    instellingen()
    grijs()
    kies([fig], fig)
    yield from paneel(True)
    HEL[0] = 82.0
    MUIS[:] = [330.0, 1050.0]
    a, d = heel(0.52, 1.35, AZ)
    camera(AZ, a, d)
    k = yield from vind("figuur_uit_rig", niet="meer=True")
    if not k:
        raise RuntimeError("Figure from rig niet gevonden")
    camera()
    yield 0.4
    scene("voor_klik")
    yield from rust(0.25)
    yield from naar(*k)
    yield from rust(0.40)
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
    bewaar("na-knop.blend")
    sc.click_joints.toon_bereik = os.environ["BOGEN"] == "1"
    camera()
    yield 0.5
    scene("resultaat")
    yield from rust(0.45)
    yield from ga(340, 1080, 0.7)
    yield from sleep(150, 6, 1.0)
    yield from stil()
    yield from paneel(False)
    a, d = heel(0.62, 1.10, AZ)
    MUIS[:] = [640.0, 1080.0]
    camera(AZ, a, d)
    yield 0.4
    scene("groot")
    yield from rust(0.15)
    yield from sleep(-260, 8, 1.2)
    yield from stil()
    yield from sleep(190, -10, 0.9)
    yield from stil()
    for eind, naam in (("left upper arm", "dichtbij"), ("left shin", "dichtbij2")):
        p = gewricht(deel_met_naam(eind))
        az = VOORAAN + 30
        a, d = kader(rond(p, 24), az, 0.40, 0.95)
        MUIS[:] = [620.0, 1130.0]
        camera(az, a * 1.5, d)
        yield 0.3
        scene(naam)
        yield from rijd(a, d, 0.8)
        yield from sleep(110, 6, 0.9)
        yield from stil()


def deel_met_naam(eind):
    for o in delen():
        if o.get("cj_figuur") and o.name.lower().split(".")[0].endswith(eind):
            return o
    raise RuntimeError(f"Deel {eind} niet gevonden bij {sorted(o.name for o in delen())}")


def gewricht(o):
    return Vector(o["cj_scharnier_punt"] if o.get("cj_soort") == "SCHARNIER" else o["cj_centrum"])


def zet_bend(b, graden):
    """Zelfde instelling als de schuif Bend in het paneel (scharnier_boog.py). Het actieve deel moet b zijn."""
    bpy.context.window_manager.cj_scharnier_pose = graden
    if abs(float(b.get("cj_pose_graden", 0.0)) - graden) > 0.5:      # paar niet gevonden: zelfde functie van Pro, rechtstreeks op dit deel
        import importlib
        b["cj_pose_graden"] = float(graden)
        importlib.import_module("bl_ext.user_default.click_joints.uit_elkaar").zet(b, False)
        if not INFO.get("bend_rechtstreeks"):
            INFO["bend_rechtstreeks"] = b.name
            log(f"LET OP: de schuif Bend pakte {b.name} niet; gedraaid via uit_elkaar.zet, de schuif in beeld staat dan stil")


def buig(b, schuif, reeks):
    """reeks: (graden, seconden, wachten). De muis loopt mee over de schuif (0 tot 150 graden over de breedte)."""
    ui = regio("UI")
    x = lambda g: ui.x + ui.width * (0.07 + 0.80 * g / 150.0)
    g0 = float(b.get("cj_pose_graden", 0.0))
    for g1, sec, wacht in reeks:
        n, m0 = max(1, round(sec * BEELDEN)), list(MUIS)
        for i in range(1, n + 1):
            e = hand(i / n)
            g = g0 + (g1 - g0) * e
            zet_bend(b, g)
            if schuif:
                MUIS[0], MUIS[1] = m0[0] + (x(g1) - m0[0]) * e, m0[1] + (schuif[1] - m0[1]) * e
                stuur("MOUSEMOVE")
                yield 0.01
            neem(0.1 < i / n < 0.9)
            yield 0.0
        g0 = g1
        yield from rust(wacht)


def klik_deel(o):
    """Het deel echt aanklikken in het 3D-venster; pakt Blender een ander deel, dan kiest het script het goede."""
    yield from klik(max(1, round(BEELDEN / 15)))
    yield 0.2
    if bpy.context.view_layer.objects.active is not o:
        log(f"klik pakte {getattr(bpy.context.view_layer.objects.active, 'name', None)}, script kiest {o.name}")
        kies([o], o)


def buigen():
    sc = bpy.context.scene
    inst = instellingen()
    for o in list(bpy.context.view_layer.objects):  # figuren/vroid-g.blend bevat ook de avatar zelf, voor de winkelkleuren
        if o is not None and not o.get("cj_figuur"):
            o.hide_set(True)
    grijs()
    inst.toon_bereik = os.environ["BOGEN"] == "1"
    probeer(bpy.context.window_manager, "cj_scharnier_boog", os.environ["BOGEN"] == "1")
    HEL[0] = 74.0
    yield from paneel(True)
    ruim = (("left forearm", "arm", VOORAAN + 42, ((98, 1.0, 0.12), (52, 0.6, 0.10), (84, 0.45, 0.2)), True),
            ("left shin", "knie", VOORAAN + 58, ((92, 1.0, 0.12), (46, 0.6, 0.10), (70, 0.45, 0.2)), True),
            ("right forearm", "arm2", VOORAAN - 40, ((66, 0.8, 0.15), (40, 0.5, 0.2)), False),
            ("right shin", "knie2", VOORAAN - 56, ((34, 0.8, 0.15), (18, 0.5, 0.2)), False))
    for eind, naam, az, reeks, met_klik in ruim:
        b = deel_met_naam(eind)
        kies([b], b)
        zet_bend(b, 0.0)
        p, r = gewricht(b), 46 if "arm" in eind else 58
        a, d = kader(rond(p, r), az, 0.60, 0.98)
        camera(az, a, d)
        yield 0.3
        schuif = yield from vind("cj_scharnier_pose")
        if not schuif:
            log("LET OP: schuif Bend niet gevonden; de muis blijft in het venster en alleen het deel beweegt")
        bpy.context.view_layer.update()
        q = op_scherm(b.matrix_world @ (sum((Vector(c) for c in b.bound_box), Vector()) / 8)) or (300.0, 1000.0)
        if met_klik:
            torso = deel_met_naam("torso")
            kies([torso], torso)
            MUIS[:] = [q[0] + 90, q[1] + 260]
        else:
            MUIS[:] = [schuif[0] - 90, schuif[1] + 130] if schuif else [300.0, 1200.0]
        camera()
        yield 0.4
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
    # Exploded view: camera eerst ver genoeg, dan hoeft er in beeld niet gezoomd te worden
    HEL[0] = 82.0
    inst.uit_elkaar = True
    az = VOORAAN + 24
    a, d = kader(hoeken(), az, 0.72, 1.25)
    inst.uit_elkaar = False
    k = yield from vind("uit_elkaar")
    if not k:
        raise RuntimeError("Exploded view niet gevonden")
    MUIS[:] = [340.0, 1120.0]
    camera(az, a, d)
    yield 0.4
    scene("naar_los")
    yield from rust(0.2)
    yield from naar(*k)
    yield from rust(0.35)
    yield from druk_op("uit_elkaar", "klik_los")
    if not inst.uit_elkaar:
        raise RuntimeError("De klik op Exploded view deed niets")
    scene("los")
    yield from rust(0.5)
    # vanaf hier zonder paneel: eerst de losse delen, daarna terug voor de nek en het hele figuur
    yield from paneel(False)
    a, d = kader(hoeken(), az, 0.74, 1.12)
    MUIS[:] = [700.0, 1160.0]
    camera(az, a, d)
    yield 0.4
    scene("los_draai")
    yield from rust(0.12)
    yield from sleep(-300, 8, 1.7)
    yield from stil()
    yield from sleep(210, -14, 1.2)
    yield from stil(0.1, 0.2)
    inst.uit_elkaar = False
    a, d = heel(0.62, 1.20, VOORAAN + 30)
    MUIS[:] = [680.0, 1120.0]
    camera(VOORAAN + 30, a, d)
    yield 0.4
    scene("geheel")
    yield from rust(0.12)
    yield from sleep(-240, 6, 1.2)
    yield from stil()
    yield from sleep(150, -8, 0.8)
    rig = next((o for o in sc.objects if o.type == "ARMATURE"), None)
    bot = next((q for q in rig.pose.bones if "neck" in q.name.lower()), None) if rig else None
    nek = rig.matrix_world @ bot.head if bot else Vector((0, 0, HOOGTE * 0.84))
    a, d = kader(rond(nek, 26), VOORAAN + 16, 0.42, 0.95)
    MUIS[:] = [760.0, 1060.0]
    camera(VOORAAN + 16, a, d)
    yield 0.4
    q = op_scherm(nek) or (540.0, 900.0)
    scene("nek")
    yield from naar(q[0] + 40, q[1] + 10, 0.5)
    yield from ga(q[0] - 60, q[1] + 26, 0.45, 0.25)
    yield from sleep(-120, 8, 0.9)
    yield from stil(0.2, 0.3)


def verloop():
    yield from open_scherm()
    yield from {"begin": begin, "knop": knop, "buigen": buigen}[MODUS]()


if MODUS not in ("begin", "knop", "buigen") or "--enable-event-simulate" not in sys.argv:
    log("STOP: gebruik short_a.sh begin, knop of buigen")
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
    if MODUS == "begin":
        for _o in list(bpy.data.objects):
            bpy.data.objects.remove(_o)
    else:
        bpy.ops.wm.open_mainfile(filepath=BLEND, load_ui=False)
    thema()
except Exception:       # noqa: BLE001
    import traceback
    traceback.print_exc()
    os._exit(1)
KLADBLOK = bpy.context.window_manager.clipboard
GANG = verloop()
bpy.app.timers.register(tik, first_interval=2.0, persistent=True)
