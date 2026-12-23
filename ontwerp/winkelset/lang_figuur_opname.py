"""Lange film A "How to Make an Articulated Action Figure in Blender for 3D Printing": echte schermopnames, liggend 1920x1080, zonder stem.
Starten met lang_figuur.sh, niet los. Vijf losse opnames, zodat een fout niet alles overdoet:
  start   leeg profiel: Edit-menu, Get Extensions, gratis 0.1.14, toets N, Check mesh, Make watertight, Convert to mm, Dimensions, File-menu
  bal     gratis 0.1.14: Shift + rechtsklik, Place joint (rekent ongeveer een minuut), Good fit, Exploded view, Bend tot rood, volgend deel
  proin   leeg profiel met de gratis versie: menu Install from Disk, Pro 1.2.30, twee fit tests, Export STL, fit tests verbergen met het oog
  buig    al gesneden robot (figuren/robot.blend): 9 gewrichten, kogels en scharnieren dichtbij, Bend tot voorbij de stop, Export STL
  los     hele robot met rig: aanklikken, naar Figure from rig, en een los gewricht met Shift + rechtsklik en Knee, Elbow of Shoulder
De klik op Figure from rig zelf (600 s rekenen) komt uit de bestaande opname renders/6-ruw-vol. Knippen en teksten: lang_figuur_knippen.json.
Elke scene heeft een controle (eis): is de uitkomst anders dan de tekst zegt, dan stopt de opname.
Echt: knoppen, klikken, Shift + rechtsklik, toets N, menu's, sneden, metingen en STL's. Door het script gezet: camera, het tabblad na N, de zoektekst,
het installeren zelf (uit de zip, NIET van extensions.blender.org: Blender draait met --offline-mode), de testkopieen (gat, 1,7 m) en Bend bij Pro.
Lukt een klik niet, dan doet het script de stap en komt hij in `nood`; de montage weigert dan tot iemand het beeld bekeek (NOOD_OK=1).
Leest opname_blender, opname_vloeiend, short_a, bind_opname en lang_bind_opname in en verandert daar niets aan.
Omgeving: BEELDEN=30 (6 = proef)  UI  GRATIS_ZIP"""
import importlib
import json
import math
import os
import shutil
import sys
import time
_HF = os.path.dirname(os.path.abspath(__file__))
_RUN = sys.argv[sys.argv.index("--") + 1]
for _k, _w in (("VENSTER", "1920x1080"), ("KNIP", "1920"), ("UI", "1.25" if _RUN in ("start", "proin") else "1.5"), ("BEELDEN", "30"),
               ("THEMA", "donker"), ("KLEUR", "MATERIAL"), ("BOGEN", "1")):
    os.environ.setdefault(_k, _w)
_L = open(os.path.join(_HF, "lang_bind_opname.py"), encoding="utf-8").read()
_MK = ("\n_TP = os.path.join(", "\nINFO.update(nood=[]", "\n# ====================================================================== de testfiguren")
for _m in _MK:
    assert _L.count(_m) == 1, f"lang_bind_opname.py is veranderd: {_m!r} niet precies een keer gevonden"
_i = [_L.index(_m) for _m in _MK]
exec(compile(_L[:_i[0]] + _L[_i[1]:_i[2]], "lang_bind_opname.py (kop)", "exec"), globals())
_A = open(os.path.join(_HF, "short_a_opname.py"), encoding="utf-8").read()                     # gewricht(), zet_bend() en buig() voor scharnieren
for _m in ("\ndef gewricht(o):", "\ndef klik_deel(o):"):
    assert _A.count(_m) == 1, f"short_a_opname.py is veranderd: {_m!r} niet precies een keer gevonden"
exec(compile(_A[_A.index("\ndef gewricht(o):"):_A.index("\ndef klik_deel(o):")], "short_a_opname.py (buig)", "exec"), globals())
from mathutils import Matrix                                                       # noqa: E402

INFO.update(product="Click Joints", film="lang-figuur")
GRATIS, PRO = "0.1.14", "1.2.30"
AZF = 20.0                                          # de robot kijkt naar -y; zelfde stand als het hoofdbeeld en renders/6
ROMP, KNOP, TAB = [None], [None], ["Click Joints"]
HEL[0] = 87.2


# ====================================================================== add-on

def pakket(repo):
    """Versie die in dit profiel in die bibliotheek staat, of None."""
    import tomllib
    pad = os.path.join(bpy.utils.user_resource("EXTENSIONS"), repo, "click_joints", "blender_manifest.toml")
    if not os.path.exists(pad):
        return None
    with open(pad, "rb") as f:
        return tomllib.load(f)["version"]


def actieve():
    return [a.module for a in bpy.context.preferences.addons if a.module.endswith(".click_joints")]


def cj(naam):
    """Module van de add-on die nu aan staat, bijvoorbeeld cj("gesloten")."""
    m = actieve()
    if len(m) != 1:
        raise RuntimeError(f"verwacht precies een Click Joints, gevonden {m}")
    return importlib.import_module(f"{m[0]}.{naam}")


def is_pro():
    return "figuur_uit_rig" in dir(bpy.ops.click_joints)


def installeer(zip_, repo):
    bpy.ops.extensions.package_install_files(filepath=zip_, repo=repo, enable_on_install=True)
    log(f"geinstalleerd in {repo}: {pakket(repo)}, aan: {actieve()}")


def zonder_internet():
    """Vooraf, voor er iets in staat: de bibliotheek extensions.blender.org als gewone map. Anders toont Blender zonder internet een waarschuwing
    en verzwijgt hij in Get Extensions wat er al geinstalleerd is."""
    for q in bpy.context.preferences.extensions.repos:
        if q.use_remote_url:
            probeer(q, "use_remote_url", False)
            log(f"bibliotheek {q.module}: internetadres {'nog aan' if q.use_remote_url else 'uit'}")


def vast_profiel(versie_):
    """bal, buig en los: een profiel dat blijft staan, met precies deze versie."""
    if pakket("user_default") == versie_:
        bpy.ops.preferences.addon_enable(module="bl_ext.user_default.click_joints")
    else:
        installeer(ZIP, "user_default")
    if pakket("user_default") != versie_ or is_pro() != (versie_ == PRO):
        raise RuntimeError(f"niet versie {versie_}: {pakket('user_default')}, Pro-knop {is_pro()}")


# ====================================================================== scherm

def in_venster():
    a = gebied()
    return bpy.context.temp_override(window=venster(), area=a, region=next(r for r in a.regions if r.type == "WINDOW"))


def weergave():
    """Die van opname_blender.py (donker, rustig), in een venstercontext: show_region_hud zonder venster laat Blender 5.3 crashen."""
    with in_venster():
        _weergave0()
    vs = bpy.context.scene.view_settings
    for n, w in (("view_transform", "Standard"), ("look", "None"), ("exposure", 0.0), ("gamma", 1.0)):
        probeer(vs, n, w)
    INFO["kleur"] = vs.view_transform


def paneel(aan):                                    # als in short_a, maar ook in een venstercontext
    with in_venster():
        gebied().spaces.active.show_region_ui = aan
    yield 0.4
    if aan:
        yield from tabblad()
        yield 0.3


def kijk(az, afstand, doel):                        # als in opname_gratis.py: de camera loopt mee met de romp, zodat je de arm ziet bewegen
    bpy.context.view_layer.update()
    d = ROMP[0].matrix_world.copy() if ROMP[0] else Matrix.Identity(4)
    r3 = gebied().spaces.active.region_3d
    r3.view_perspective = "PERSP"
    r3.view_rotation = d.to_quaternion() @ Euler((math.radians(HEL[0]), 0, math.radians(az))).to_quaternion()
    r3.view_distance, r3.view_location = afstand, d @ doel
    r3.update()
    return r3


def tabblad():                                      # vervangt tabblad() uit bind_opname.py
    for _ in range(12):
        ui = regio("UI")
        try:
            if ui.active_panel_category == TAB[0]:
                return
            ui.active_panel_category = TAB[0]
        except (TypeError, AttributeError) as e:
            log(f"tabblad nog niet klaar: {e}")
        ui.tag_redraw()
        yield 0.4
    raise RuntimeError(f"Tabblad {TAB[0]} niet gevonden")


def open_focus():
    """Zelfde beeld als renders/6-ruw-vol: alleen het 3D-venster en het paneel."""
    w = venster()
    for _ in range(12):
        if (w.width, w.height) == VENSTER:
            break
        yield 0.4
    if (w.width, w.height) != VENSTER:
        raise RuntimeError(f"venster is {w.width}x{w.height}, verwacht {VENSTER}")
    with bpy.context.temp_override(window=w, area=gebied(), region=regio()):
        bpy.ops.screen.screen_full_area(use_hide_panels=True)
    yield 0.6
    weergave()
    yield 0.8
    yield from tabblad()
    yield 0.6


_vakken0 = vakken


def vakken():                                       # vervangt vakken(): ook als het 3D-venster even Preferences is, en met de laatst gezochte knop
    d = _vakken0() if soort_gebied("VIEW_3D") else {}
    p = soort_gebied("PREFERENCES")
    if p:
        r = rechthoek(p)
        d["voorkeuren"] = [r[0], r[1], r[2] * 0.6, min(r[3], 380)]
    if KNOP[0]:
        x, y, b, h = KNOP[0]
        d["knop"] = [max(0, min(VENSTER[0] - b, x)), max(0, min(VENSTER[1] - h, y)), b, h]
    return d


def voorkeuren(aan):
    """Preferences in het grote vak in plaats van in een los venster: een schermafdruk toont maar een venster."""
    a = soort_gebied("VIEW_3D" if aan else "PREFERENCES")
    with bpy.context.temp_override(window=venster(), area=a):
        a.type = "PREFERENCES" if aan else "VIEW_3D"
    KNOP[0] = None
    if aan:
        p, wm = bpy.context.preferences, bpy.context.window_manager
        p.active_section = "EXTENSIONS"
        probeer(p.extensions, "use_online_access_handled", True)
        probeer(wm, "extension_show_panel_available", False)
    yield 0.8


def typ(tekst):
    wm = bpy.context.window_manager
    for i in range(1, len(tekst) + 1):
        wm.extension_search = tekst[:i]
        soort_gebied("PREFERENCES").tag_redraw()
        yield 0.02
        for _ in range(max(1, round(0.08 * BEELDEN))):
            neem(True)


def stil_menu(naam, menu, x, y, soort="VIEW_3D", tonen=2.0):
    """Echt menu van Blender op (x, y), tonen en met Escape weer dicht. De montage zoekt het menu tussen <naam>_voor en <naam>_menu."""
    KNOP[0] = None
    MUIS[:] = [x, y]
    stuur("MOUSEMOVE")
    yield 0.2
    scene(naam + "_voor")
    neem(False)
    a = soort_gebied(soort)
    with bpy.context.temp_override(window=venster(), area=a, region=next(r for r in a.regions if r.type == "WINDOW")):
        bpy.ops.wm.call_menu(name=menu)
    yield 0.45
    scene(naam + "_menu", False)
    yield from rust(tonen)
    tt("ESC")
    yield 0.4


# ====================================================================== knoppen

GEZIEN = set()


def scan(goed, kolom=0.42):
    """Als zoek() uit opname_blender.py, maar met een eigen toets op de tekst van de knop. Een bladzijde, geeft (x, y) of None."""
    ui = regio("UI")
    x, boven, onder = ui.x + ui.width * kolom, VENSTER[1] - (ui.y + ui.height), VENSTER[1] - ui.y
    raak, y = [], boven + 6
    while y < onder - 6:
        yield from wijs(x, y)
        t = onder_muis()
        GEZIEN.add(t[:90])
        if goed(t):
            raak.append(y)
        elif raak:
            break
        y += 7
    return (x, sum(raak) / len(raak)) if raak and raak[-1] < onder - 14 else None


def wiel(n):
    for _ in range(abs(n)):
        stuur("WHEELDOWNMOUSE" if n > 0 else "WHEELUPMOUSE", "PRESS")
        yield 0.04


def vind_knop(woord, ook="", niet="\0", laagste=0.62, boven=130, onder=130, half=270, kolom=0.42):
    """Buiten beeld: knop zoeken en het paneel zo ver scrollen dat hij niet achter de tekst onderin zit. Zet het inzoomvak `knop`."""
    terug, ui, vorig, k = list(MUIS), regio("UI"), None, None
    GEZIEN.clear()
    yield from wijs(ui.x + ui.width * 0.42, VENSTER[1] * 0.5)
    yield from wiel(-60)
    yield 0.3
    for _ in range(14):
        k = yield from scan(lambda t: woord in t and ook in t and niet not in t, kolom)
        if k and (k[1] <= laagste * VENSTER[1] or vorig == round(k[1])):
            break
        vorig = round(k[1]) if k else None
        yield from wiel(2 if k else 4)
        yield 0.35
    if not k:
        log(f"wel gezien: {sorted(GEZIEN)}")
        raise RuntimeError(f"Knop {woord} {ook} niet gevonden in het paneel")
    yield from wijs(*terug)
    MUIS[:] = terug
    KNOP[0] = [k[0] - half, k[1] - boven, 2 * half, boven + onder]
    log(f"{woord} {ook}: {k[0]:.0f}, {k[1]:.0f}")
    return k


def wacht_tot(klaar, zin, maximum=1200):
    """De eerste yield komt pas terug als Blender klaar is met rekenen; er komen dus geen beelden bij."""
    t0 = time.time()
    for _ in range(maximum):
        yield 0.25
        if klaar():
            return round(time.time() - t0, 1)
    raise RuntimeError(zin)


def actief_naam():
    with hier():
        o = bpy.context.view_layer.objects.active
    return o.name if o and o.select_get() else None


def goed_punt(naam, punten):
    """Buiten beeld: het eerste punt waar een klik echt dit object kiest (een bot kan ervoor zitten). De keuze gaat daarna terug."""
    keus, oud = gekozen(), list(MUIS)
    raak = None
    for p in punten:
        kz([], None)
        MUIS[:] = op_scherm(p)
        stuur("MOUSEMOVE")
        yield 0.1
        yield from klik_op(film=False)
        if actief_naam() == naam:
            raak = p
            break
    kz([bpy.data.objects[n] for n in keus[0]], bpy.data.objects.get(keus[1] or ""))
    MUIS[:] = oud
    stuur("MOUSEMOVE")
    yield 0.5
    return raak or punten[0]


def klik_ding(naam, punt, wat):
    """Echte klik op een object in het 3D-venster."""
    yield from naar(*op_scherm(punt))
    yield from klik_op()
    if actief_naam() != naam:
        nood(f"{wat}: de klik pakte {actief_naam()} in plaats van {naam}")
        kz([bpy.data.objects[naam]], bpy.data.objects[naam])
    yield 0.2


def cursor_klik(punt, naam):
    """Echte Shift + rechtsklik, zoals het paneel zelf uitlegt."""
    yield from naar(*op_scherm(punt))
    for w in ("PRESS", "RELEASE"):
        venster().event_simulate(type="RIGHTMOUSE", value=w, x=int(round(MUIS[0])), y=int(round(VENSTER[1] - 1 - MUIS[1])), shift=True)
        yield 0.15
    mis = round((bpy.context.scene.cursor.location - punt).length, 2)
    eis(naam + "_cursor_mis_mm", mis, mis <= 1.5, "de klik hoort de 3D-cursor op het gekozen punt te zetten")


def sleep_schuif(lees, schrijf, doelen, bereik, naam):
    """Schuif echt slepen, met bijsturen op de echte waarde. Werkt slepen niet, dan zet het script hem (noodgreep)."""
    vb, x0, echt = regio("UI").width * 0.6, MUIS[0], True
    stuur("LEFTMOUSE", "PRESS")
    yield 0.06
    for doel_, sec in doelen:
        van, n = lees(), max(3, round(sec * BEELDEN))
        for i in range(1, n + 1):
            wil = van + (doel_ - van) * hand(i / n)
            if echt:
                for _ in range(8):
                    MUIS[0] = min(VENSTER[0] - 12, MUIS[0] + max(-60, min(60, (wil - lees()) / bereik * vb)))
                    stuur("MOUSEMOVE")
                    yield 0.03
                    if abs(wil - lees()) < 0.6:
                        break
            else:
                schrijf(wil)
                MUIS[0] = min(VENSTER[0] - 12, x0 + wil / bereik * vb)
            camera()
            neem(True)
            yield 0.0
        if echt and abs(lees() - doel_) > 1.5:
            nood(f"slepen aan {naam}: stond op {lees():.1f} in plaats van {doel_}")
            stuur("LEFTMOUSE", "RELEASE")
            yield 0.1
            echt = False
            schrijf(doel_)
        yield from rust(0.25)
    if echt:
        stuur("LEFTMOUSE", "RELEASE")
        yield 0.1


# ====================================================================== meten

def gewrichtsdelen():
    return [o for o in bpy.context.view_layer.objects if o is not None and o.get("cj_deel") in ("A", "B") and o.visible_get()]


def hoeken_van(obs):
    bpy.context.view_layer.update()
    return [o.matrix_world @ Vector(c) for o in obs for c in o.bound_box]


def stl_hoog(map_):
    """Hoogte (z) van alle bestanden in de map samen, in de eenheid van het bestand (mm). Leeg bestand = fout."""
    import numpy as np
    soort = np.dtype([("n", "<f4", 3), ("v", "<f4", (3, 3)), ("a", "<u2")])
    lo, hi = [], []
    for f in sorted(os.listdir(map_)):
        if f.endswith(".stl"):
            z = np.fromfile(os.path.join(map_, f), dtype=soort, offset=84)["v"][:, :, 2]
            if not z.size:
                raise RuntimeError(f"{f} is leeg")
            lo.append(float(z.min()))
            hi.append(float(z.max()))
    return round(max(hi) - min(lo), 1)


def eigen_bestand():
    """Het bestand in de werkmap opslaan, dan is de exportmap in beeld `//STL/` en geen pad van deze computer."""
    with hier():
        bpy.ops.wm.save_as_mainfile(filepath=os.path.join(ARG[3], "figure.blend"), check_existing=False)


def exporteer_klik(naam, map_, aantal):
    """Export STL met de echte knop, naar een lege map. In beeld staat een neutrale map: `//map/` kleurt Blender 5.3 rood, ook als hij bestaat, en de
    werkmap heeft de naam van de eigenaar in het pad. Na afloop gaan de bestanden naar de werkmap en verdwijnt de neutrale map."""
    sc, bewaard, vol = bpy.context.scene, os.path.join(ARG[3], map_), os.path.join("C:\\Users\\Public", map_)
    if os.path.isdir(vol) and os.listdir(vol):      # over van een afgebroken opname
        shutil.move(vol, bewaard + "-rest")
    sc.click_joints.exportmap, sc.click_joints.formaat = vol + os.sep, "STL"
    sc.pop("cj_laatste_export", None)
    os.makedirs(vol, exist_ok=True)
    leeg_ = not os.listdir(vol)
    eis(naam + "_map_leeg", leeg_, leeg_, "de map hoort leeg te zijn")
    knop = yield from vind_knop("click_joints.exporteer", boven=230, onder=100)
    MUIS[:] = in_vak(0.70, 0.55)
    stuur("MOUSEMOVE")
    camera()
    yield 0.4
    scene(naam + "_naar")
    yield from rust(0.6)
    yield from naar(*knop)
    yield from rust(0.4)
    yield from druk_op("click_joints.exporteer", naam + "_klik")
    yield from wacht_tot(lambda: bpy.context.scene.get("cj_laatste_export"), "Export STL schreef niets", 240)
    n = len([f for f in os.listdir(vol) if f.endswith(".stl")])
    eis(naam + "_stl", n, n == aantal, f"de tekst rekent op {aantal} bestanden")
    yield from rust(1.2)
    shutil.copytree(vol, bewaard)
    shutil.rmtree(vol)
    return bewaard


# ====================================================================== camera

def staan(az=AZF, hoogte=0.80, breedte=0.86, hel=87.2, punten=None, muis=(0.72, 0.62)):
    HEL[0] = hel
    r, ROMP[0] = ROMP[0], None
    punten = punten or hoeken()
    if r:                                           # de camera zit vast aan de romp: reken in het assenstelsel van de romp
        weg = r.matrix_world.inverted()
        punten = [weg @ p for p in punten]
    a, d = pas(punten, az, hoogte, breedte)
    ROMP[0] = r
    camera(az, a, d)
    if muis:
        MUIS[:] = in_vak(*muis)
        stuur("MOUSEMOVE")


def vlak(p, r, az, hel=80.0, hoogte=0.62):
    """Camerastand voor een bol van straal r rond p (bij een meelopende camera: in het assenstelsel van de romp)."""
    HEL[0] = hel
    m, ROMP[0] = ROMP[0], None
    uit = kader(rond(p, r), az, hoogte, 0.92)
    ROMP[0] = m
    return uit


def dichtbij(p, r, az, naam, sec=1.0, draai=90):
    """Knip naar een gewricht, zacht inrijden en een beetje draaien."""
    a, d = vlak(p, r, az)
    camera(az, a * 1.35, d)
    MUIS[:] = in_vak(0.24, 0.62)
    yield 0.3
    scene(naam)
    yield from rijd(a, d, sec)
    yield from sleep(draai, 0, 1.6)
    yield from rust(0.6)


def robot():
    o = bpy.data.objects["Robot"]
    kz([o], o)
    return o


def huid(o, x, z):
    """Punt op de voorkant van het object bij deze x en z."""
    raak, p, _n, _i = o.ray_cast(o.matrix_world.inverted() @ Vector((x, -500, z)), Vector((0, 1, 0)))
    if not raak:
        raise RuntimeError(f"geen huid gevonden op x {x}, z {z}")
    return o.matrix_world @ p


# ====================================================================== start: gratis versie en het model nakijken

def start_verloop():
    if actieve() or pakket("user_default") or pakket("blender_org"):
        raise RuntimeError("het profiel is niet leeg")
    zonder_internet()
    yield from open_vast()
    fig = robot()
    fig.pop("cj_gesloten", None)
    yield from paneel(False)
    staan()
    yield 0.4
    scene("heel")
    yield from rust(0.3)
    yield from sleep(-150, 0, 1.4)
    yield from sleep(150, 0, 1.4)
    yield from stil_menu("edit", "TOPBAR_MT_edit", 96.0, 40.0)

    yield from voorkeuren(True)
    r = rechthoek(soort_gebied("PREFERENCES"))
    MUIS[:] = [r[0] + r[2] * 0.36, r[1] + 78]
    stuur("MOUSEMOVE")
    yield 0.3
    scene("zoek")
    yield from rust(0.5)
    yield from typ("Click Joints")
    yield from rust(0.4)
    with bpy.context.temp_override(window=venster()):
        installeer(os.environ["GRATIS_ZIP"], "blender_org")         # daar staat hij ook bij wie hem via Get Extensions haalt
    eis("gratis", pakket("blender_org"), pakket("blender_org") == GRATIS and len(actieve()) == 1, "de gratis versie hoort aan te staan")
    eis("gratis_heeft_pro_knop", is_pro(), not is_pro(), "dit is niet de gratis versie")
    yield 0.8
    scene("staat_erin")
    yield from rust(2.6)
    yield from voorkeuren(False)
    weergave()

    # toets N
    yield from paneel(False)
    staan()
    yield 0.4
    scene("n_voor")
    yield from rust(0.8)
    tt("N")
    yield 0.6
    if not gebied().spaces.active.show_region_ui:
        nood("toets N opende het zijpaneel niet")
        yield from paneel(True)
    scene("n_open", False)
    yield from rust(0.5)
    yield from tabblad()
    yield 0.4
    cat_ = regio("UI").active_panel_category
    eis("tabblad", cat_, cat_ == "Click Joints", "het tabblad Click Joints hoort open te staan")
    camera()
    yield from rust(2.0)

    # Check mesh: dicht
    k = yield from vind_knop("click_joints.controleer")
    staan()
    scene("check_naar")
    yield from rust(0.3)
    yield from naar(*k)
    yield from druk_op("click_joints.controleer", "check_klik")
    yield 0.3
    eis("robot_dicht", bool(fig.get("cj_gesloten")), bool(fig.get("cj_gesloten")), "onze robot hoort dicht te zijn")
    yield from rust(1.4)

    # een kopie met een gat: Make watertight
    gat = fig.copy()
    gat.data = fig.data.copy()
    gat.name = "Robot with a hole"
    for s in ("cj_gesloten", "cj_voxel"):
        gat.pop(s, None)
    bpy.context.scene.collection.objects.link(gat)
    bm = bmesh.new()
    bm.from_mesh(gat.data)
    p = huid(fig, 0.0, 165.0)
    bmesh.ops.delete(bm, geom=[f for f in bm.faces if (f.calc_center_median() - p).length < 7], context="FACES")
    bm.to_mesh(gat.data)
    bm.free()
    fig.hide_set(True)
    kz([gat], gat)
    k = yield from vind_knop("click_joints.controleer")
    staan(punten=rond(p, 45))
    scene("gat")
    yield from naar(*k)
    yield from druk_op("click_joints.controleer", "gat_klik")
    yield 0.3
    eis("gat_gezien", gat.get("cj_gesloten") is not None and not gat["cj_gesloten"], "cj_gesloten" in gat and not gat["cj_gesloten"],
        "Check mesh hoort het gat te melden")
    yield from rust(0.8)
    k = yield from vind_knop("maak_gesloten")
    camera()
    scene("dicht_naar")
    yield from naar(*k)
    yield from druk_op("maak_gesloten", "dicht_klik")
    yield from wacht_tot(lambda: bpy.context.view_layer.objects.active not in (None, gat), "Make watertight gaf geen kopie", 400)
    nieuw = bpy.context.view_layer.objects.active
    ok = bool(cj("gesloten").is_gesloten(nieuw)[0])
    eis("gat_dicht", ok, ok, "de kopie hoort dicht te zijn")
    camera()
    scene("dicht_klaar", False)
    yield from rust(1.4)
    for o in (gat, nieuw):
        bpy.data.objects.remove(o)
    fig.hide_set(False)

    # verkeerde maat: 1,7 m
    us, sp, h = bpy.context.scene.unit_settings, gebied().spaces.active, fig.dimensions.z
    oud = us.scale_length, us.length_unit, sp.clip_start
    fig.scale = (1.7 / h,) * 3
    us.scale_length, us.length_unit, sp.clip_start = 1.0, "METERS", 0.01
    robot()
    yield 0.4

    def maat():
        return round(cj("schaal").maat_mm(bpy.data.objects["Robot"], bpy.context.scene), 1)
    eis("maat_fout", maat(), 1690 <= maat() <= 1710 and cj("schaal").buiten_bereik(fig, bpy.context.scene), "het model hoort 1,7 m te zijn")
    k = yield from vind_knop("zet_om_mm", boven=190)
    staan()
    scene("mm_naar")
    yield from rust(3.0)
    yield from naar(*k)
    yield from druk_op("zet_om_mm", "mm_klik")
    yield 0.4
    eis("maat_goed", maat(), 5 <= maat() <= 500, "na Convert to mm hoort de maat binnen 5 en 500 mm te vallen")
    yield from rust(1.6)
    fig.scale = (1, 1, 1)
    us.scale_length, us.length_unit, sp.clip_start = oud

    # Dimensions
    robot()
    TAB[0] = "Item"
    yield from tabblad()
    yield 0.4
    staan()
    z = round(fig.dimensions.z, 1)
    eis("hoogte_mm", z, 215 <= z <= 224.9 and abs(us.scale_length - 0.001) < 1e-9, "de tekst zegt 22 cm")
    # Dimensions zijn tijdelijke velden: Blender geeft er geen naam van. Ze staan altijd vlak onder Scale, met dezelfde rijhoogte.
    y0 = (yield from vind_knop("scale[0]", laagste=0.9))[1]
    x2, y2 = yield from vind_knop("scale[2]", laagste=0.9)
    rij_, ui = (y2 - y0) / 2, regio("UI")
    past = 8 < rij_ < 60 and y2 + 4.9 * rij_ < VENSTER[1] - ui.y
    eis("dimensions_in_beeld", past, past, "Dimensions hoort onder Scale in het paneel te staan")
    KNOP[0] = [x2 - 270, y2 + 0.4 * rij_, 540, 4.5 * rij_]
    camera()
    yield 0.2
    scene("maat")
    yield from rust(0.6)
    yield from naar(ui.x + ui.width * 0.62, y2 + 4.6 * rij_)        # onder de Z, zodat het getal leesbaar blijft
    yield from sleep(-160, 0, 3.6)
    yield from sleep(160, 0, 3.6)
    yield from rust(0.6)
    TAB[0] = "Click Joints"
    yield from tabblad()
    staan()
    yield from stil_menu("bewaar", "TOPBAR_MT_file", 46.0, 40.0)


# ====================================================================== bal: gratis kogelgewricht

def bal_verloop():
    yield from open_focus()
    sc, inst, fig = bpy.context.scene, bpy.context.scene.click_joints, robot()
    probeer(gebied().spaces.active.overlay, "show_cursor", True)
    probeer(bpy.context.preferences.inputs, "use_mouse_continuous", False)
    punt = Vector(json.loads(sc["f3"])["plek"])     # punt op de bovenarm dat opname_gratis.py bouw heeft nagerekend
    sc.cursor.location = (0, -5000, 0)
    inst.uit_elkaar, inst.toon_bereik, inst.speling_mm = True, True, 0.2
    eis("ball_en_auto", [inst.soort, inst.kogel_auto], inst.soort == "KOGEL" and inst.kogel_auto, "Ball en Auto horen aan te staan")
    heel = round(fig.dimensions.z, 1)
    k = yield from vind_knop("click_joints.plaats", boven=300, onder=110)
    staan()                                         # HEL 87.2 en AZF 20: precies de kijkrichting waarmee de plek is nagerekend
    yield 0.4
    scene("arm")
    yield from rust(0.6)
    yield from cursor_klik(punt, "arm")
    yield from rust(1.0)
    scene("plaats_naar", False)
    yield from naar(*k)
    yield from rust(1.8)
    yield from druk_op("click_joints.plaats", "plaats_klik")
    INFO["rekentijd_s"] = yield from wacht_tot(lambda: any(o.get("cj_deel") for o in sc.objects), "Place joint gaf geen delen")
    ab = gewrichtsdelen()
    eis("delen", len(ab), len(ab) == 2, "Place joint hoort twee delen te geven")
    romp = max(ab, key=lambda o: max(c[2] for c in o.bound_box))
    arm_ = next(o for o in ab if o != romp)
    eis("passing", arm_["cj_passing"], arm_["cj_passing"] == "groen", "de tekst laat Good fit zien")
    s = arm_["cj_duur_s"]                           # hangt af van hoe druk de computer is (12,6 tot 54 s gezien): de montage kiest de tekst erbij
    eis("duur_s", s, s <= 100, "voor meer dan 100 s is geen tekst")
    INFO["meting"]["duur"] = "seconden" if s <= 40 else "minuut"
    ROMP[0] = romp
    probeer(gebied().spaces.active.overlay, "show_cursor", False)
    rich = cj("uit_elkaar").richtingen(Vector(arm_["cj_as"]).normalized())
    inst.pose_richting = str(max(range(8), key=lambda i: rich[i].dot(Vector((-1, 0, 0)))))      # de arm van het lijf af
    yield from dichtbij(Vector(arm_["cj_centrum"]), 30, AZF, "kogel", 1.4)

    # de export houdt de delen op hun plek: naschrijven buiten beeld, met Exploded view aan
    with hier():
        inst.exportmap = os.path.join(ARG[3], "plek") + os.sep
        bpy.ops.click_joints.exporteer()
        inst.exportmap = ""
    h = stl_hoog(os.path.join(ARG[3], "plek"))
    eis("export_hoogte_mm", h, inst.uit_elkaar and abs(h - heel) <= 0.6, f"de export hoort de delen op hun plek te laten ({heel} mm)")

    yield from vind_knop("pose_graden", laagste=0.55, boven=300, onder=90)
    staan()
    yield 0.3
    scene("passing")
    yield from rust(7.0)
    k = yield from vind_knop("uit_elkaar")
    MUIS[:] = in_vak(0.72, 0.60)
    camera()
    scene("exploded")
    yield from naar(*k)
    for wil, naam in ((False, "exploded_uit"), (True, "exploded_aan"), (False, "exploded_dicht")):
        yield from druk_op("uit_elkaar", naam)
        eis(naam, inst.uit_elkaar, inst.uit_elkaar is wil, "de klik hoort Exploded view om te zetten")
        camera()
        yield from rust(1.3)

    k = yield from vind_knop("pose_graden")
    ui = regio("UI")
    staan()
    scene("bend_naar")
    yield from naar(ui.x + ui.width * 0.13, k[1])       # links op de schuif beginnen, dan past de hele beweging in beeld
    if "pose_graden" not in onder_muis():
        raise RuntimeError("De muis staat niet op Bend")
    grens = min(arm_["cj_buig_graden"])
    scene("bend", False)
    yield from sleep_schuif(lambda: inst.pose_graden, lambda w: setattr(inst, "pose_graden", w),
                            ((math.floor(grens) - 1, 1.2), (3, 0.8), (min(44, math.ceil(grens) + 14), 1.4)), 45, "Bend")
    n = len(next(o for o in ab if o["cj_deel"] == "A").get("cj_rood_vlakken", [])) // 2
    eis("rood", n, n > 0, "voorbij de grens hoort rood te verschijnen")
    scene("rood", False)
    yield from rust(1.4)
    inst.pose_graden = 0.0
    yield 0.3

    # het volgende deel aanklikken en opnieuw beginnen
    ROMP[0] = None
    probeer(gebied().spaces.active.overlay, "show_cursor", True)
    staan()
    yield 0.3
    scene("volgende")
    yield from rust(0.5)
    yield from klik_ding(romp.name, huid(romp, 0.0, 165.0), "volgende deel")
    eis("volgende_is_romp", actief_naam() == romp.name, actief_naam() == romp.name, "de romp hoort gekozen te zijn")
    yield from rust(0.8)
    yield from cursor_klik(huid(romp, -punt.x, punt.z), "volgende")
    yield from rust(1.6)


# ====================================================================== proin: Pro installeren en de fit test

def fit_delen():
    return [o for o in gewrichtsdelen() if o.name.startswith("Fit ")]


def leer_ogen(namen):
    """Buiten beeld: rij en oogje van deze collecties in de Outliner. Klikken en kijken wat er verandert; alles gaat daarna terug."""
    a, oud = soort_gebied("OUTLINER"), list(MUIS)
    r = next(r for r in a.regions if r.type == "WINDOW")
    (x0, y0, b, h), ui, vl = rechthoek(r), bpy.context.preferences.system.ui_scale, venster().view_layer
    rijen, y = {}, y0 + 5
    while y < y0 + h - 4:
        vl.active_layer_collection = vl.layer_collection
        MUIS[:] = [x0 + b * 0.30, y]
        stuur("MOUSEMOVE")
        yield 0.05
        yield from klik_op(film=False)
        n = vl.active_layer_collection.name
        if n in namen:
            rijen.setdefault(n, []).append(y)
        elif all(q in rijen for q in namen):
            break
        y += max(6, 8 * ui)
    mis = [n for n in namen if n not in rijen]
    if mis:
        raise RuntimeError(f"Outliner: rij niet gevonden voor {mis}")
    yr, raak, x = sum(rijen[namen[0]]) / len(rijen[namen[0]]), [], x0 + b - 6
    while x > x0 + b * 0.6:                         # van rechts: eerst de camera (render), dan het oog; het vinkje daarnaast raken we niet
        MUIS[:] = [x, yr]
        stuur("MOUSEMOVE")
        yield 0.05
        yield from klik_op(film=False)
        lc = vl.layer_collection.children[namen[0]]
        dicht = lc.hide_viewport
        lc.hide_viewport, lc.exclude, lc.collection.hide_render = False, False, False
        yield 0.05
        if dicht:
            raak.append(x)
        elif raak:
            break
        x -= max(4, 5 * ui)
    if not raak:
        raise RuntimeError("Outliner: het oogje is niet gevonden")
    MUIS[:] = oud
    stuur("MOUSEMOVE")
    yield 0.2
    return {n: (sum(raak) / len(raak), sum(v) / len(v)) for n, v in rijen.items()}


def proin_verloop():
    if actieve():
        raise RuntimeError("het profiel is niet leeg")
    zonder_internet()
    with bpy.context.temp_override(window=venster()):
        installeer(os.environ["GRATIS_ZIP"], "blender_org")
    yield from open_vast()
    ol = soort_gebied("OUTLINER").spaces.active     # alleen collecties: daar zitten de fit tests in
    for n, w in (("use_filter_children", True), ("use_filter_collection", True), ("use_filter_object", False)):
        probeer(ol, n, w)
    robot()
    yield from paneel(False)

    yield from voorkeuren(True)
    r = rechthoek(soort_gebied("PREFERENCES"))
    yield from stil_menu("disk", "USERPREF_MT_extensions_settings", r[0] + r[2] - 60.0, r[1] + 80.0, "PREFERENCES", 2.6)
    with bpy.context.temp_override(window=venster()):
        installeer(ZIP, "user_default")
    eis("pro", pakket("user_default"), pakket("user_default") == PRO and is_pro(), "Pro 1.2.30 hoort aan te staan")
    n = actieve()
    eis("gratis_uit", n, len(n) == 1 and ".user_default." in n[0] and bool(cj("betaald").GRATIS_UIT), "Pro hoort de gratis versie uit te zetten")
    bpy.context.window_manager.extension_search = "Click Joints"
    yield 0.8
    KNOP[0] = [MUIS[0] - 470, MUIS[1] - 75, 620, 150]       # het venstertje van Pro komt bij de muis
    scene("pro_staat_erin")
    yield from rust(2.2)
    for _ in range(2):                              # Pro meldt in een venstertje dat gratis uit is; dat vangt muis en wiel af tot het dicht is
        tt("ESC")
        yield 0.4
    yield from voorkeuren(False)
    weergave()
    yield from paneel(True)
    robot()
    staan()
    yield 0.4
    scene("pro_regel")
    yield from rust(3.0)
    yield from paneel(False)
    staan(az=AZF - 12)
    yield 0.3
    scene("rig")
    yield from rust(0.4)
    yield from sleep(-150, 0, 2.6)
    yield from sleep(110, 0, 2.6)

    # twee fit tests
    yield from paneel(True)
    fig, inst = robot(), bpy.context.scene.click_joints
    inst.soort, inst.toon_bereik = "KOGEL", False   # de bogen staan anders over de getallen op de staafjes
    rig = next(o for o in bpy.context.scene.objects if o.type == "ARMATURE")
    for soort_, naam, aantal, cijfers in (("OPENING", "opening", 6, 3), ("KOGEL", "ball", 10, 5)):
        rig.hide_set(False)
        fig.hide_set(False)
        kz([fig], fig)
        voor = {o.name for o in fit_delen()}
        k = yield from vind_knop("testkaart", ook=soort_, kolom=0.28)
        if voor:
            staan(az=8, hel=52, punten=hoeken_van(fit_delen()), hoogte=0.62)
        else:
            staan()
        scene(f"fit_{naam}_naar")
        yield from rust(0.3)
        yield from naar(*k)
        yield from druk_op("testkaart", f"fit_{naam}_klik")
        yield from wacht_tot(lambda: len(fit_delen()) - len(voor) >= aantal, f"Fit test {naam} is niet compleet", 480)
        nieuw = [o for o in fit_delen() if o.name not in voor]
        eis(f"fit_{naam}", len(nieuw), len(nieuw) == aantal, f"de fit test hoort {aantal} delen te hebben")
        g = sorted(str(o["cj_kaart_getal"]) for o in nieuw if "cj_kaart_getal" in o)
        eis(f"fit_{naam}_getallen", g, len(g) == cijfers, "elk staafje hoort zijn getal te hebben")
        rig.hide_set(True)                          # de robot staat ervoor
        fig.hide_set(True)
        p = hoeken_van(nieuw)
        top = max(q.z for q in p)
        HEL[0] = 42
        a, m = pas([q if q.z > top - 1 else Vector((q.x, q.y, top - 6)) for q in p], 6, 0.60, 0.86)       # alleen de bovenkanten, met de getallen
        staan(az=6, hel=42, punten=p, hoogte=0.70)
        yield 0.3
        scene(f"fit_{naam}")
        yield from rust(0.4)
        yield from rijd(a, m, 1.0)
        yield from rust(1.4)
    eigen_bestand()
    staan(az=8, hel=52, punten=hoeken_van(fit_delen()), hoogte=0.66)
    yield from exporteer_klik("fit", "Fit test STL", 16)
    k = yield from vind_knop("speling_mm", boven=90, onder=170)
    camera()
    scene("instellen")
    yield from naar(*k)
    yield from rust(1.0)
    ui, y = bpy.context.preferences.system.ui_scale, k[1]
    for _ in range(8):                              # Opening staat vlak onder Clearance, zonder scrollen te vinden
        y += 6 * ui
        yield from wijs(k[0], y)
        if onder_muis().endswith("opening"):
            break
    else:
        log("LET OP: Opening niet onder Clearance gevonden, de muis blijft daar staan")
        yield from wijs(*k)
    yield from rust(1.6)

    # verbergen met het oogje
    rig.hide_set(False)
    fig.hide_set(False)
    namen = sorted(c.name for c in venster().view_layer.layer_collection.children if c.name.startswith("Fit test"))
    eis("fit_collecties", len(namen), len(namen) == 2, "er horen twee collecties Fit test te zijn")
    ogen = yield from leer_ogen(namen)
    KNOP[0] = None
    kz([fig], fig)
    staan(hel=70, muis=(0.80, 0.40))
    yield 0.3
    for i, n in enumerate(namen, 1):
        scene(f"oog{i}", i == 1)
        yield from naar(*ogen[n])
        yield from klik_op()
        lc = venster().view_layer.layer_collection.children[n]
        if not lc.hide_viewport:
            nood(f"het oogje van {n} ging niet dicht")
            lc.hide_viewport = True
        yield from rust(0.8)
    n = len(gewrichtsdelen())
    eis("fit_zichtbaar", n, n == 0, "na het verbergen mag er geen fit test meer in de export komen")
    yield from rust(0.8)


# ====================================================================== buig: de gesneden robot

HINGES = ("left forearm", "right forearm", "left shin", "right shin")
KOGELS = ("head", "left upper arm", "right upper arm", "left thigh", "right thigh")


def buig_verloop():
    yield from open_focus()
    sc, wm = bpy.context.scene, bpy.context.window_manager
    inst = sc.click_joints
    for m in bpy.data.materials:                    # zelfde rood als robot-rig en robot-f3; in dit bestand is het nog oranje
        if m.name.startswith("toy_oranje"):
            m.diffuse_color = (*(v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in hexk("#EF4B45")), 1)
    for o in list(sc.objects):
        if o.get("cj_figuur") and o.get("cj_deel"):
            o.name = o.name.replace("Figuur", "Robot")
        else:
            o.hide_set(True)
    inst.uit_elkaar, inst.toon_bereik, wm.cj_scharnier_boog = False, False, True
    st, sb = gewrichtsdelen(), cj("betaald.scharnier_beweeg")
    lijst = cj("betaald.figuur").figuur_gewrichten(sc.objects, st[0]["cj_figuur"])
    eis("onderdelen", len(st), len(st) == 10, "de tekst zegt 10 delen")
    eis("gewrichten", len(lijst), len(lijst) == 9, "de tekst zegt 9 gewrichten")
    sch = sorted(q["preset"] for q in lijst if q["soort"] == "HINGE")
    kog = sorted(q["preset"] for q in lijst if q["soort"] != "HINGE")
    eis("scharnieren", sch, sch == ["ELBOW", "ELBOW", "KNEE", "KNEE"], "scharnieren horen op ellebogen en knieen te zitten")
    eis("kogels", kog, kog == ["HIP", "HIP", "NECK", "SHOULDER", "SHOULDER"], "kogels horen op nek, schouders en heupen te zitten")
    b = {e: next(o for o in st if o.name.lower().endswith(e)) for e in HINGES + KOGELS + ("body",)}
    stops = [round(float(b[e]["cj_bereik_graden"]), 1) for e in HINGES]
    eis("eindstops", stops, not any(sb.geen_stop(s) for s in stops), "elk scharnier hoort een eindstop te hebben")
    body = b["body"]
    kz([body], body)
    staan()
    MUIS[:] = in_vak(0.80, 0.30)
    yield 0.4
    scene("wijs")
    for e in ("left upper arm", "left thigh", "head", "left forearm", "left shin"):
        yield from naar(*op_scherm(gewricht(b[e])))
        yield from rust(0.8)

    k = yield from vind_knop("cj_labels", laagste=0.35, boven=70, onder=430, half=300)
    staan()
    MUIS[:] = [k[0], k[1] + 40]
    yield 0.4
    scene("lijst")
    yield from rust(0.6)
    yield from ga(k[0], min(VENSTER[1] * 0.80, k[1] + 340), 3.4, 0.02)
    yield from rust(0.6)
    staan(az=AZF - 14)
    yield 0.3
    scene("rondom")
    yield from sleep(-200, 0, 2.4)
    yield from sleep(200, 0, 2.4)

    inst.uit_elkaar = True
    yield 0.3
    for e, r, az, naam in (("left upper arm", 27, 40, "schouder"), ("left thigh", 29, 30, "heup"), ("left forearm", 25, 52, "elleboog"),
                           ("left shin", 29, 62, "knie")):
        yield from dichtbij(gewricht(b[e]), r, az, naam)
    inst.uit_elkaar = False

    # Bend: de schuif van een scharnier. Zelfde manier als in short_a: het script zet de instelling, gelijk op met de muis
    for e, naam, az, r in (("left forearm", "bend_arm", 46, 48), ("left shin", "bend_knie", 62, 60)):
        d, top = b[e], float(b[e]["cj_bereik_graden"])
        kz([d], d)
        zet_bend(d, 0.0)
        kz([body], body)
        a, m = vlak(gewricht(d), r, az, hoogte=0.66)
        camera(az, a, m)
        mid = sum(hoeken_van([d]), Vector()) / 8
        p = yield from goed_punt(d.name, [mid, gewricht(d).lerp(mid, 0.6), gewricht(d).lerp(mid, 1.3)])
        MUIS[:] = in_vak(0.25, 0.35)
        yield 0.3
        scene(naam)
        yield from klik_ding(d.name, p, "deel kiezen")
        yield from rust(0.4)
        k = yield from vind_knop("cj_scharnier_pose", laagste=0.55, boven=190, onder=80)   # pas nu: bij een ander deel is het paneel langer
        MUIS[:] = in_vak(0.70, 0.45)
        camera()
        yield 0.3
        scene(naam + "_schuif")
        ui = regio("UI")
        yield from naar(ui.x + ui.width * 0.10, k[1])
        yield from buig(d, k, ((top * 0.72, 1.4, 0.3), (top * 0.30, 0.8, 0.2), (top - 2, 1.2, 0.5)))
        g = round(float(d["cj_pose_graden"]), 1)
        eis(naam + "_graden", g, abs(g - (top - 2)) < 1 and not len(d.get("cj_rood_vlakken", [])), "binnen het bereik hoort niets rood te zijn")
        zet_bend(d, 0.0)

    e = min(HINGES, key=lambda q: float(b[q]["cj_bereik_graden"]))
    d, top = b[e], float(b[e]["cj_bereik_graden"])
    if top > 143:
        raise RuntimeError(f"het kleinste bereik is {top} graden: de schuif stopt bij 150, rood komt dan niet in beeld")
    kz([d], d)
    zet_bend(d, top - 12)
    k = yield from vind_knop("cj_scharnier_pose", laagste=0.55, boven=190, onder=80)
    az, ui = 52 if "left" in e else -30, regio("UI")
    a, m = vlak(gewricht(d), 42, az, hoogte=0.70)
    camera(az, a, m)
    MUIS[:] = [ui.x + ui.width * (0.07 + 0.80 * (top - 12) / 150), k[1]]
    yield 0.3
    scene("stop_rood")
    yield from rust(0.4)
    yield from buig(d, k, ((min(150, top + 7), 2.0, 0.8),))
    n = len(d.get("cj_rood_vlakken", []))           # alleen dit deel telt: het andere deel van het paar staat soms verborgen
    eis("rood", n, n > 0, "voorbij de stop hoort rood te verschijnen")
    scene("rood_rond", False)
    yield from rust(0.6)
    MUIS[:] = in_vak(0.45, 0.55)
    yield from sleep(150, 0, 2.2)
    yield from sleep(-150, 0, 2.2)
    zet_bend(d, 0.0)

    # elk gewricht even dichtbij
    kz([], None)
    yield from paneel(False)
    for i, e in enumerate(("head", "right upper arm", "left upper arm", "right forearm", "left forearm", "right thigh", "left thigh", "right shin",
                           "left shin")):
        az = AZF if e == "head" else 34 if "left" in e else -18
        a, m = vlak(gewricht(b[e]), 27, az, 82.0)
        camera(az, a, m)
        MUIS[:] = in_vak(0.22, 0.70)
        yield 0.25
        scene(f"na{i}")
        yield from sleep(60, 0, 1.2)

    # export
    yield from paneel(True)
    kz([body], body)
    staan()
    eigen_bestand()
    vol = yield from exporteer_klik("export", "Robot STL", 10)
    h = stl_hoog(vol)
    eis("export_mm", h, 215 <= h <= 224.9, "de bestanden horen samen 22 cm hoog te zijn, in millimeters")
    inst.uit_elkaar = True
    yield from paneel(False)
    staan(az=AZF - 12, hoogte=0.78)
    yield 0.3
    scene("tien_delen")
    yield from rust(0.3)
    yield from sleep(-170, 0, 2.4)
    yield from sleep(170, 0, 2.4)


# ====================================================================== los: aanklikken, en een gewricht zonder rig

def terugdraaien(voor):
    for o in [o for o in bpy.data.objects if o.name not in voor]:
        bpy.data.objects.remove(o, do_unlink=True)
    o = bpy.data.objects["Robot"]
    o.hide_set(False)
    for s in ("cj_figuur", "cj_weigering", "cj_te_dicht_mm"):
        o.pop(s, None)
    return robot()


def los_verloop():
    yield from open_focus()
    sc, inst, fig = bpy.context.scene, bpy.context.scene.click_joints, robot()
    rig = next(o for o in sc.objects if o.type == "ARMATURE")
    inst.uit_elkaar = False
    k = yield from vind_knop("figuur_uit_rig", niet="meer=True", boven=110, onder=150)
    kz([], None)
    staan()
    p = yield from goed_punt("Robot", [huid(fig, x, z) for x, z in ((14.0, 150.0), (-14.0, 150.0), (0.0, 205.0), (12.0, 165.0), (26.0, 90.0))])
    yield 0.4
    scene("kies_figuur")
    yield from rust(0.4)
    yield from klik_ding("Robot", p, "figuur kiezen")
    yield from rust(0.6)
    scene("naar_rig", False)
    yield from naar(*k)
    if "figuur_uit_rig" not in onder_muis():
        raise RuntimeError("De muis staat niet op Figure from rig")
    yield from rust(0.6)                            # de klik zelf zit in renders/6-ruw-vol

    # eerst buiten beeld: waar lukt een los gewricht? Dan pas filmen
    rig.hide_set(True)
    probeer(gebied().spaces.active.overlay, "show_cursor", True)
    keus, voor = None, {o.name for o in bpy.data.objects}
    for preset, x, z, hoort in (("KNEE", 18.5, 57.0, "SCHARNIER"), ("ELBOW", 50.0, 132.0, "SCHARNIER"), ("SHOULDER", 36.0, 158.0, "KOGEL")):
        p, az = huid(robot(), x, z), 14
        a, m = vlak(p, 48, az, 87.2, 0.70)
        camera(az, a, m)
        sc.cursor.location = p
        yield 0.3
        t0 = time.time()
        try:
            with hier():
                bpy.ops.click_joints.plaats_preset(deel=preset)
        except RuntimeError as e:
            log(f"los {preset}: {str(e).strip()[:160]}")
        nieuw = [o for o in bpy.data.objects if o.name not in voor and o.get("cj_deel") in ("A", "B")]
        goed = len(nieuw) == 2 and all(o.get("cj_soort", "KOGEL") == hoort and o.get("cj_passing") == "groen" for o in nieuw)
        log(f"los {preset}: {'lukt' if goed else 'lukt niet'}, {time.time() - t0:.0f} s, {[o.name for o in nieuw]}")
        terugdraaien(voor)
        yield 0.3
        if goed:
            keus = preset, p, az, a, m, hoort
            break
    if not keus:
        raise RuntimeError("Knee, Elbow en Shoulder lukken geen van drie als los gewricht: de tekst op 3:38 klopt dan niet voor deze robot")
    preset, p, az, a, m, hoort = keus
    INFO["meting"]["los_preset"] = preset
    robot()
    sc.cursor.location = (0, -5000, 0)
    k = yield from vind_knop("plaats_preset", ook=preset, laagste=0.55, boven=170, onder=170,
                             kolom=0.28 if preset in ("SHOULDER", "HIP", "ANKLE") else 0.72)       # twee kolommen
    HEL[0] = 87.2
    camera(az, a, m)
    MUIS[:] = in_vak(0.75, 0.75)
    yield 0.4
    scene("los_cursor")
    yield from rust(0.8)
    yield from cursor_klik(p, "los")
    yield from rust(1.6)
    scene("los_naar", False)
    yield from naar(*k)
    yield from rust(1.0)
    yield from druk_op("plaats_preset", "los_klik")
    yield from wacht_tot(lambda: any(o.name not in voor and o.get("cj_deel") for o in bpy.data.objects), f"{preset} gaf geen gewricht")
    nieuw = [o for o in bpy.data.objects if o.name not in voor and o.get("cj_deel") in ("A", "B")]
    s = sorted({o.get("cj_soort", "KOGEL") for o in nieuw})
    eis("los_gewricht", s, len(nieuw) == 2 and s == [hoort], "de knop hoort een los gewricht te plaatsen")
    probeer(gebied().spaces.active.overlay, "show_cursor", False)
    inst.uit_elkaar = True
    HEL[0] = 82.0
    camera(az, a * 1.1, m)
    MUIS[:] = in_vak(0.25, 0.65)
    yield 0.4
    scene("los_klaar")
    yield from rust(0.6)
    yield from sleep(150, 0, 2.6)
    yield from sleep(-110, 0, 2.4)
    yield from rust(0.8)


# ====================================================================== starten

RUNS_ = {"start": start_verloop, "bal": bal_verloop, "proin": proin_verloop, "buig": buig_verloop, "los": los_verloop}


def einde(goed):
    INFO.update(klaar=goed, blender=bpy.app.version_string, addons=actieve(), versies={r: pakket(r) for r in ("user_default", "blender_org")})
    with open(os.path.join(ARG[3], "opname.json"), "w", encoding="utf-8") as f:
        json.dump(INFO, f, indent=1, default=str)
    log(f"{'KLAAR' if goed else 'MISLUKT'}: {MODUS}, {len(INFO['beelden'])} beelden, {len(INFO['beelden']) / BEELDEN:.1f} s, {len(INFO['nood'])} noodgrepen")
    bpy.context.window_manager.clipboard = KLADBLOK
    bpy.ops.wm.quit_blender()


def stille_balk():
    """Onderin geen meldingen: na Export STL staat daar een pad van deze computer."""
    bpy.types.STATUSBAR_HT_header.draw = lambda self, _context: self.layout.separator_spacer()


if MODUS not in RUNS_ or "--enable-event-simulate" not in sys.argv or not os.environ.get("BLENDER_USER_RESOURCES"):
    log("STOP: gebruik lang_figuur.sh")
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
    if MODUS in ("bal", "buig", "los"):
        vast_profiel(GRATIS if MODUS == "bal" else PRO)
    bpy.ops.wm.open_mainfile(filepath=BLEND, load_ui=False)
    thema()
    stille_balk()
except Exception:       # noqa: BLE001
    import traceback
    traceback.print_exc()
    os._exit(1)
KLADBLOK = bpy.context.window_manager.clipboard
GANG = RUNS_[MODUS]()
bpy.app.timers.register(tik, first_interval=2.0, persistent=True)
