"""Winkelbeeld 6: echte opname in Blender 5.3. De robot met zijn rig, klik op Figure from rig, daarna Exploded view.

Alles in beeld is Blender zelf en het echte paneel van Click Joints Pro. Het script stuurt de muis van Blender
(--enable-event-simulate, zoals week-1218/B-werk/neem_b.py) en maakt per beeld een schermafdruk. Alleen de muispijl komt
er bij het monteren op, want die staat nooit op een schermafdruk. Hij staat precies waar de muis van Blender was.
Tijdens het rekenen maakt het script geen beelden: de wachttijd valt eruit. Daarom hoort het label "sped up" erbij.
De echte rekentijd staat in opname.json.

Drie stappen, zelfde bestand (W = .../dortus-uitgaven/winkelset-2212, opdrachtregels in het verslag van N4):
  1. bouw     blender -b --factory-startup --python opname_blender.py -- bouw <pro.zip> <robot-rig.blend>
  2. opname   blender --factory-startup --window-fullscreen --enable-event-simulate --python opname_blender.py -- <paneel|proef|vol> <pro.zip> <robot-rig.blend> <ruwmap>
              paneel = alleen het begin, zonder klik (een halve minuut) · proef = alles, 1 op de 6 beelden · vol = alles
  3. monteer  python opname_blender.py monteer <ruwmap> <renders/6>
              muispijl erop, uitsnede 1130 x 1080, plus 6.png (stil), 6-vol.png (heel venster) en 6.mp4 naast de map

Omgeving: UI=1.5 (schaal van het paneel, komt boven op de Windows-schaal) · KLEUR=MATERIAL|RANDOM (RANDOM is de gewone
Blender-weergave met een kleur per object) · BOGEN=1|0 (bereikbogen van Pro na de knop) · VENSTER=1920x1080 · KNIP=1130
"""
import json
import math
import os
import sys
import time

FPS = 20
KNIP = int(os.environ.get("KNIP", "1130"))      # breedte van de uitsnede, rechts uit het venster (paneelvak in opmaak.py)
VENSTER = tuple(int(v) for v in os.environ.get("VENSTER", "1920x1080").split("x"))
PRO_VERSIE = "1.2.30"


def log(t):
    print(f"[opname6] {t}", flush=True)


# ====================================================================== stap 3: monteren (gewone Python met Pillow)

def monteer(ruw, uit):
    import shutil
    import subprocess
    from PIL import Image, ImageDraw
    info = json.load(open(os.path.join(ruw, "opname.json"), encoding="utf-8"))
    if not info.get("klaar"):
        sys.exit("[opname6] opname.json zegt niet 'klaar': eerst een geslaagde opname maken")
    if info["modus"] != "vol":
        log(f"LET OP: dit is een {info['modus']}-opname, niet voor de winkel")
    os.makedirs(uit, exist_ok=True)
    oud = [f for f in os.listdir(uit) if f.endswith(".png")]
    kop = os.path.abspath(uit).rstrip("/\\")
    oud += [os.path.basename(kop) + e for e in (".png", "-vol.png", ".mp4") if os.path.exists(kop + e)]
    if oud:
        sys.exit(f"[opname6] er staat al uitvoer ({len(oud)} bestanden, o.a. {oud[0]}); verplaats die eerst, ik overschrijf niets")
    # Gewone pijl, groot genoeg voor een klein winkelbeeld. Getekend op 4x en verkleind voor gladde randen.
    vorm = [(0, 0), (0, 17), (4, 13.2), (6.8, 19.4), (9.6, 18.2), (6.9, 12.2), (12.4, 12.2)]
    k, s = 2.3, 4
    pijl = Image.new("RGBA", (int(18 * k * s), int(24 * k * s)), (0, 0, 0, 0))
    punten = [((x + 2) * k * s, (y + 2) * k * s) for x, y in vorm]
    d = ImageDraw.Draw(pijl)
    d.polygon(punten, fill=(255, 255, 255, 255))
    d.line(punten + punten[:2], fill=(14, 19, 27, 255), width=int(1.5 * k * s), joint="curve")
    pijl = pijl.resize((pijl.width // s, pijl.height // s), Image.LANCZOS)
    hoek = 2 * k
    b, h = info["venster"]
    x0 = max(0, b - KNIP)
    stil = info["delen"].get("stil")
    for n, r in enumerate(info["beelden"]):
        im = Image.open(os.path.join(ruw, r["png"])).convert("RGB")
        if im.size != (b, h):
            sys.exit(f"[opname6] {r['png']} is {im.size}, verwacht {(b, h)}")
        im.paste(pijl, (round(r["muis"][0] - hoek), round(r["muis"][1] - hoek)), pijl)
        im.crop((x0, 0, b, h)).save(os.path.join(uit, f"{n:04d}.png"))
        if n == stil:
            im.save(kop + "-vol.png")
            im.crop((x0, 0, b, h)).save(kop + ".png")
    log(f"{len(info['beelden'])} beelden in {uit}, rekentijd van de knop {info['rekentijd_s']} s (weggeknipt: label 'sped up')")
    if shutil.which("ffmpeg"):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(info["fps"]), "-i", os.path.join(uit, "%04d.png"),
                        "-c:v", "libx264", "-crf", "14", "-pix_fmt", "yuv420p", kop + ".mp4"], check=True)
        log(f"film {kop}.mp4")


if len(sys.argv) > 1 and sys.argv[1] == "monteer":
    monteer(sys.argv[2], sys.argv[3])
    sys.exit(0)

# ====================================================================== vanaf hier: in Blender

import bpy                                                       # noqa: E402
from bpy_extras.view3d_utils import location_3d_to_region_2d     # noqa: E402
from mathutils import Euler, Vector                              # noqa: E402

ARG = sys.argv[sys.argv.index("--") + 1:]
MODUS, ZIP, BLEND = ARG[0], ARG[1], ARG[2]
HIER = os.path.dirname(os.path.abspath(__file__))
STUDIO = os.path.join(HIER, "..", "..", "commercie", "filmpjes", "studio")


def pro_versie():
    """Versie uit het manifest van de geinstalleerde add-on (None = niet geinstalleerd)."""
    import tomllib
    pad = os.path.join(bpy.utils.user_resource("EXTENSIONS"), "user_default", "click_joints", "blender_manifest.toml")
    if not os.path.exists(pad):
        return None
    with open(pad, "rb") as f:
        return tomllib.load(f).get("version")


def pro_aan():
    """Zet Pro aan uit de gebruikersmap (BLENDER_USER_RESOURCES). Staat daar geen 1.2.30, dan eerst de zip installeren."""
    if pro_versie() == PRO_VERSIE:
        bpy.ops.preferences.addon_enable(module="bl_ext.user_default.click_joints")
    if "figuur_uit_rig" not in dir(bpy.ops.click_joints) or pro_versie() != PRO_VERSIE:
        bpy.ops.extensions.package_install_files(filepath=ZIP, repo="user_default", enable_on_install=True)
    v = pro_versie()
    log(f"Pro {v}, Figure from rig aanwezig: {'figuur_uit_rig' in dir(bpy.ops.click_joints)}")
    if v != PRO_VERSIE or "figuur_uit_rig" not in dir(bpy.ops.click_joints):
        raise RuntimeError(f"Pro {PRO_VERSIE} niet actief (gevonden: {v})")


# ---------------------------------------------------------------------- stap 1: robot met rig, nog niet gesneden

def bouw():
    """Zelfde robot als bouw_eigen.py (laad_robot 220 mm), maar zonder Figure from rig."""
    pro_aan()
    sys.path.insert(0, STUDIO)
    import figuur_laden as FL
    import figuur_robot as R
    rig, fig = R.laad_robot(220.0)[:2]
    fig.name = fig.data.name = "Robot"       # deze namen staan leesbaar in het paneel
    rig.name = rig.data.name = "Robot rig"
    inst = bpy.context.scene.click_joints
    inst.speling_mm, inst.uit_elkaar, inst.kogel_auto = 0.2, False, True
    FL.actief(fig)
    bpy.ops.wm.save_as_mainfile(filepath=BLEND, compress=True)
    log(f"KLAAR: {BLEND}, {len(fig.data.polygons)} vlakken, botten {len(rig.data.bones)}, gesneden delen "
        f"{sum(1 for o in bpy.context.scene.objects if o.get('cj_figuur'))} (moet 0 zijn)")


# ---------------------------------------------------------------------- stap 2: opname

INFO = {"fps": FPS, "modus": MODUS, "venster": list(VENSTER), "beelden": [], "delen": {}, "rekentijd_s": None, "klaar": False}
MUIS = [VENSTER[0] * 0.55, VENSTER[1] * 0.70]      # y van boven, zoals op de schermafdruk
TEL = {"beeld": 0}
STAP = 6 if MODUS == "proef" else 1


def ease(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


def hexk(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))      # themakleuren zijn gewoon sRGB


def venster():
    return bpy.context.window_manager.windows[0]


def gebied():
    return max((a for a in venster().screen.areas if a.type == "VIEW_3D"), key=lambda a: a.width * a.height)


def regio(soort="WINDOW"):
    return next(r for r in gebied().regions if r.type == soort)


def probeer(ob, naam, waarde):
    """Weergave-instelling zetten; bestaat hij niet in deze versie, dan melden en doorgaan."""
    try:
        setattr(ob, naam, waarde)
    except (AttributeError, TypeError, ValueError) as e:
        log(f"instelling {naam} overgeslagen: {e}")


def thema():
    """Donker en rustig, kleuren uit de stijlgids. Alleen het uiterlijk van Blender, niets aan het paneel van Pro."""
    p = bpy.context.preferences
    p.use_preferences_save = False
    p.view.ui_scale = float(os.environ.get("UI", "1.5"))
    p.view.show_splash = False
    p.view.show_tooltips = False
    probeer(p.view, "smooth_view", 0)
    p.system.use_region_overlap = False             # zijpaneel naast het 3D-venster, niet eroverheen
    probeer(p.system, "viewport_aa", "16")
    v3 = p.themes[0].view_3d
    try:
        v3.space.gradients.background_type = "SINGLE_COLOR"
        v3.space.gradients.high_gradient = hexk("#111924")
    except (AttributeError, TypeError) as e:
        log(f"achtergrond overgeslagen: {e}")
    probeer(v3, "bone_solid", hexk("#49EDCF"))
    probeer(v3, "wire", hexk("#49EDCF"))


def weergave():
    sp = gebied().spaces.active
    sh, ov = sp.shading, sp.overlay
    sh.type, sh.light, sh.color_type = "SOLID", "STUDIO", os.environ.get("KLEUR", "MATERIAL")
    sh.show_cavity, sh.show_shadows, sh.show_object_outline = True, False, False
    for n in ("show_floor", "show_axis_x", "show_axis_y", "show_axis_z", "show_ortho_grid", "show_cursor", "show_text",
              "show_stats", "show_outline_selected", "show_object_origins", "show_relationship_lines"):
        probeer(ov, n, False)
    ov.show_bones = True
    for n in ("show_region_header", "show_region_tool_header", "show_region_toolbar", "show_region_asset_shelf",
              "show_region_hud", "show_gizmo", "show_gizmo_navigate"):
        probeer(sp, n, False)
    sp.show_region_ui = True
    sp.lens = 98                                    # zoals het hoofdbeeld (atelier.py)
    sp.clip_start, sp.clip_end = 1.0, 20000.0
    for o in bpy.context.scene.objects:
        if o.type == "ARMATURE":
            o.show_in_front = True


# ---------- camera: kijkrichting van het hoofdbeeld (figuur 20 graden gedraaid, camera bijna op borsthoogte)

CAM = {"az": 20.0, "afstand": None, "doel": None}


def delen():
    return [o for o in bpy.context.scene.objects if o.type == "MESH" and o.visible_get()]


def hoeken():
    bpy.context.view_layer.update()
    return [o.matrix_world @ Vector(c) for o in delen() for c in o.bound_box]


def kijk(az, afstand, doel):
    r3 = gebied().spaces.active.region_3d
    r3.view_perspective = "PERSP"
    r3.view_rotation = Euler((math.radians(87.2), 0, math.radians(az))).to_quaternion()
    r3.view_distance, r3.view_location = afstand, doel
    r3.update()
    return r3


def pas(punten, az, hoogte=0.80, breedte=0.90):
    """Zoekt afstand en doel zodat het figuur in het zichtbare vak past: het 3D-venster binnen de uitsnede van KNIP breed.
    Zo klopt dezelfde opname voor het hele venster en voor het paneelvak van opmaak.py."""
    rw = regio()
    links = max(rw.x, VENSTER[0] - KNIP)
    vb, vh = rw.x + rw.width - links, rw.height
    if vb < 250:
        raise RuntimeError(f"Er blijft maar {vb} px over voor de robot naast het paneel: zet UI lager of KNIP hoger")
    mx, my = links + vb / 2 - rw.x, vh / 2
    lo = Vector([min(p[i] for p in punten) for i in range(3)])
    hi = Vector([max(p[i] for p in punten) for i in range(3)])
    doel, afstand = (lo + hi) / 2, (hi - lo).length * 4
    for _ in range(40):
        r3 = kijk(az, afstand, doel)
        q = [location_3d_to_region_2d(rw, r3, p) for p in punten]
        if any(p is None for p in q):
            afstand *= 1.5
            continue
        x0, x1, y0, y1 = min(p.x for p in q), max(p.x for p in q), min(p.y for p in q), max(p.y for p in q)
        fout = max((x1 - x0) / (breedte * vb), (y1 - y0) / (hoogte * vh))
        nul, rechts, op = (location_3d_to_region_2d(rw, r3, doel + r3.view_rotation @ Vector(v))
                           for v in ((0, 0, 0), (1, 0, 0), (0, 1, 0)))
        ppe = max(1e-6, (rechts - nul).length)      # pixels per Blender-eenheid op de afstand van het doel
        doel = doel + r3.view_rotation @ Vector((((x0 + x1) / 2 - mx) / ppe, ((y0 + y1) / 2 - my) / ppe, 0))
        if abs(fout - 1) < 0.004 and abs((x0 + x1) / 2 - mx) < 2 and abs((y0 + y1) / 2 - my) < 2:
            break
        afstand *= fout
    return afstand, doel


def camera(az=None, afstand=None, doel=None):
    if az is not None:
        CAM["az"] = az
    if afstand is not None:
        CAM["afstand"], CAM["doel"] = afstand, doel.copy()
    kijk(CAM["az"], CAM["afstand"], CAM["doel"])


# ---------- muis en schermafdruk

def stuur(soort, waarde="NOTHING"):
    venster().event_simulate(type=soort, value=waarde, x=int(round(MUIS[0])), y=int(round(VENSTER[1] - 1 - MUIS[1])))


def beeld():
    """Eén beeld: venster opnieuw tekenen en een schermafdruk. In de proef alleen 1 op de STAP."""
    n = TEL["beeld"]
    TEL["beeld"] += 1
    if n % STAP and MODUS == "proef":
        return
    w = venster()
    if (w.width, w.height) != VENSTER:
        raise RuntimeError(f"Venster is {w.width}x{w.height}, verwacht {VENSTER}: opname gestopt")
    naam = f"b{len(INFO['beelden']):04d}.png"
    with bpy.context.temp_override(window=w):
        bpy.ops.wm.redraw_timer(type="DRAW_WIN_SWAP", iterations=1)
        bpy.ops.screen.screenshot(filepath=os.path.join(ARG[3], naam), check_existing=False)
    INFO["beelden"].append({"png": naam, "muis": [round(MUIS[0], 1), round(MUIS[1], 1)]})


def deel(naam):
    INFO["delen"][naam] = len(INFO["beelden"])
    log(f"{naam}: vanaf beeld {len(INFO['beelden'])}")


def loop(n, draai=0.0, naar=None, afstand=None, doel=None):
    """n beelden: camera draait rustig door, muis gaat zacht naar `naar` (schermpixels), camera eventueel naar een nieuwe stand."""
    a0, m0, d0, p0 = CAM["az"], list(MUIS), CAM["afstand"], CAM["doel"].copy()
    for i in range(n):
        t = (i + 1) / n
        e = ease(t)
        if naar:
            MUIS[0], MUIS[1] = m0[0] + (naar[0] - m0[0]) * e, m0[1] + (naar[1] - m0[1]) * e
            stuur("MOUSEMOVE")
            yield 0.02                              # Blender verwerkt de beweging zelf (knop licht op)
        if afstand is not None:
            camera(a0 + draai * t, d0 + (afstand - d0) * e, p0.lerp(doel, e))
        else:
            camera(a0 + draai * t)
        beeld()
        yield 0.01


# ---------- knoppen vinden in het echte paneel

def onder_muis():
    """Wat zit er onder de muis? Blender zegt het zelf, via Copy Python Command en Copy Data Path van die knop."""
    wm = bpy.context.window_manager
    with bpy.context.temp_override(window=venster(), area=gebied(), region=regio("UI")):
        for f in (bpy.ops.ui.copy_python_command_button, bpy.ops.ui.copy_data_path_button):
            if f.poll():
                wm.clipboard = ""
                f()
                if wm.clipboard:
                    return wm.clipboard
    return ""


def wijs(x, y):
    MUIS[0], MUIS[1] = x, y
    for dx in (0, 1):                               # eerste beweging: regio actief, tweede: knop actief
        MUIS[0] = x + dx
        stuur("MOUSEMOVE")
        yield 0.03


def zoek(woord, niet=None, scrol=0):
    """Gaat met de muis van boven naar onder door het paneel tot de knop met `woord` gevonden is. Geeft (x, y, gescrold)."""
    for beurt in range(scrol + 1):
        ui = regio("UI")
        x = ui.x + ui.width * 0.42
        boven, onder = VENSTER[1] - (ui.y + ui.height), VENSTER[1] - ui.y
        raak, y = [], boven + 6
        while y < onder - 6:
            yield from wijs(x, y)
            t = onder_muis()
            if woord in t and not (niet and niet in t):
                raak.append(y)
            elif raak:
                break
            y += 7
        if raak and raak[-1] < onder - 14:
            return x, sum(raak) / len(raak), beurt
        if beurt < scrol:
            for _ in range(4):
                stuur("WHEELDOWNMOUSE", "PRESS")
                yield 0.05
            yield 0.4
    return None


def klik(vooraf=3):
    """Echte klik: knop indrukken (blijft even ingedrukt in beeld) en loslaten."""
    stuur("LEFTMOUSE", "PRESS")
    yield 0.06
    for _ in range(vooraf):
        beeld()
        yield 0.01
    stuur("LEFTMOUSE", "RELEASE")


def tabblad():
    """Tabblad Click Joints openen in het zijpaneel."""
    for _ in range(12):
        ui = regio("UI")
        try:
            if ui.active_panel_category == "Click Joints":
                return
            ui.active_panel_category = "Click Joints"
        except (TypeError, AttributeError) as e:    # vóór de eerste tekening kent Blender de tabbladen nog niet
            log(f"tabblad nog niet klaar: {e}")
        ui.tag_redraw()
        yield 0.4
    raise RuntimeError("Tabblad Click Joints niet gevonden")


# ---------- het verloop

def verloop():
    sc = bpy.context.scene
    w = venster()
    for _ in range(6):                              # --window-fullscreen heeft soms even nodig
        if (w.width, w.height) == VENSTER:
            break
        log(f"venster {w.width}x{w.height}, wacht op {VENSTER}")
        yield 0.7
    if (w.width, w.height) != VENSTER:
        raise RuntimeError(f"Venster {w.width}x{w.height} in plaats van {VENSTER}. Start met --window-fullscreen, of zet VENSTER=BxH")
    with bpy.context.temp_override(window=w, area=gebied(), region=regio()):
        bpy.ops.screen.screen_full_area(use_hide_panels=True)       # Focus Mode: geen menubalk, geen statusbalk
    yield 0.6
    weergave()
    yield 0.8
    yield from tabblad()
    yield 0.6

    fig = next(o for o in sc.objects if o.type == "MESH" and o.name == "Robot")
    if any(o.get("cj_figuur") for o in sc.objects):
        raise RuntimeError("De robot is al gesneden; draai stap 1 opnieuw")
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    fig.select_set(True)
    bpy.context.view_layer.objects.active = fig
    yield 0.4
    rw, ui = regio(), regio("UI")
    log(f"3D-venster {rw.width}x{rw.height}, paneel {ui.width} px breed, UI-schaal {bpy.context.preferences.system.ui_scale:.2f}")
    begin = list(MUIS)

    knop = yield from zoek("figuur_uit_rig", niet="meer=True")
    if not knop:
        raise RuntimeError("Knop Figure from rig niet gevonden in het paneel")
    log(f"knop Figure from rig op {knop[0]:.0f}, {knop[1]:.0f}")
    INFO["knop"] = [round(knop[0]), round(knop[1])]
    yield from wijs(*begin)
    afstand, doel = pas(hoeken(), 20.0)
    camera(17.0, afstand, doel)
    yield 0.4

    deel("begin")
    yield from loop(14, draai=1.5)                              # robot en rig, paneel ernaast
    yield from loop(16, draai=1.5, naar=knop[:2])               # muis naar de knop
    yield from loop(6, draai=0.5)
    if MODUS == "paneel":
        INFO["delen"]["stil"] = len(INFO["beelden"]) - 1
        return

    # Vangnet: vlak voor de klik nog eens vragen welke knop er onder de muis zit
    if "figuur_uit_rig" not in onder_muis():
        raise RuntimeError("De muis staat niet meer op Figure from rig")
    deel("klik")
    yield from klik()
    t0 = time.time()
    # Blender rekent nu. Er komt geen beeld bij: de volgende yield komt pas terug als de knop klaar is.
    for _ in range(40):
        yield 0.25
        if any(o.get("cj_deel") for o in sc.objects):
            break
    INFO["rekentijd_s"] = round(time.time() - t0, 1)
    stukken = [o for o in delen() if o.get("cj_figuur")]
    INFO["onderdelen"] = sorted(o.name for o in stukken)
    INFO["overgeslagen"] = next((o.get("cj_rig_overgeslagen") for o in stukken if o.get("cj_rig_overgeslagen")), "")
    log(f"knop klaar na {INFO['rekentijd_s']} s: {len(stukken)} delen; overgeslagen: {INFO['overgeslagen'] or 'niets'}")
    if len(stukken) < 2:
        raise RuntimeError("Figure from rig gaf geen losse delen")
    gebied().spaces.active.overlay.show_bones = False           # rig uit beeld, dezelfde knop als Overlays > Bones
    if os.environ.get("BOGEN", "1") == "0":
        sc.click_joints.toon_bereik = False
        if hasattr(bpy.context.window_manager, "cj_scharnier_boog"):
            bpy.context.window_manager.cj_scharnier_boog = False
    yield 0.5

    # Exploded view zoeken buiten beeld; stand van muis en paneel daarna terug
    hier = list(MUIS)
    vak = yield from zoek("uit_elkaar", scrol=5)
    if not vak:
        raise RuntimeError("Vinkje Exploded view niet gevonden in het paneel")
    log(f"Exploded view op {vak[0]:.0f}, {vak[1]:.0f}, {vak[2]} keer gescrold")
    for _ in range(vak[2] * 4 + 8):
        stuur("WHEELUPMOUSE", "PRESS")
        yield 0.04
    yield from wijs(*hier)
    # eindstand van de camera: past het figuur uit elkaar? Even aan, meten, en weer uit (geen beelden)
    sc.click_joints.uit_elkaar = True
    wijd, wdoel = pas(hoeken(), 26.0, hoogte=0.88, breedte=0.94)
    sc.click_joints.uit_elkaar = False
    if wijd < CAM["afstand"]:
        wijd, wdoel = CAM["afstand"], CAM["doel"].copy()
    camera()
    yield 0.4

    deel("resultaat")
    yield from loop(20, draai=2.0)                              # Exploded view uit: tien delen in elkaar
    for k in range(vak[2] * 4):                                 # paneel scrolt echt mee naar beneden
        stuur("WHEELDOWNMOUSE", "PRESS")
        yield 0.05
        if k % 2:
            yield from loop(1, draai=0.1)
    yield 0.4
    yield from loop(14, draai=1.5, naar=vak[:2])
    yield from loop(4, draai=0.4)
    if "uit_elkaar" not in onder_muis():
        raise RuntimeError("De muis staat niet op Exploded view")
    deel("klik_uit_elkaar")
    yield from klik(2)
    yield 0.5
    if not sc.click_joints.uit_elkaar:
        raise RuntimeError("De klik zette Exploded view niet aan")
    deel("uit_elkaar")
    yield from loop(10, draai=1.5, afstand=wijd, doel=wdoel)
    INFO["delen"]["stil"] = len(INFO["beelden"]) - 1            # stil beeld 6.png: delen los, vinkje aan
    yield from loop(24, draai=3.0)


def einde(goed):
    INFO["klaar"], INFO["blender"], INFO["pro"] = goed, bpy.app.version_string, pro_versie()
    with open(os.path.join(ARG[3], "opname.json"), "w", encoding="utf-8") as f:
        json.dump(INFO, f, indent=1)
    log(f"{'KLAAR' if goed else 'MISLUKT'}: {len(INFO['beelden'])} beelden in {ARG[3]}")
    bpy.context.window_manager.clipboard = KLADBLOK
    bpy.ops.wm.quit_blender()


def tik():
    """Timer: elke yield is het aantal seconden tot de volgende stap. Bij een fout altijd opruimen en afsluiten."""
    try:
        return next(GANG)
    except StopIteration:
        einde(True)
    except Exception:       # noqa: BLE001
        import traceback
        traceback.print_exc()
        einde(False)
    return None


if MODUS == "bouw":
    bouw()
elif MODUS in ("paneel", "proef", "vol"):
    os.makedirs(ARG[3], exist_ok=True)
    if any(f.endswith(".png") for f in os.listdir(ARG[3])):
        log(f"STOP: {ARG[3]} bevat al beelden, kies een lege map")
        os._exit(2)
    if "--enable-event-simulate" not in sys.argv:
        log("STOP: start Blender met --enable-event-simulate")
        os._exit(2)
    try:
        import ctypes
        ctypes.windll.user32.DisableProcessWindowsGhosting()    # Windows zet anders een wit 'reageert niet'-venster neer
    except (AttributeError, OSError):
        pass
    try:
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
else:
    log(f"onbekende stap {MODUS}")
    os._exit(2)
