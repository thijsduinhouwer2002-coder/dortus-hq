"""Short gratis Click Joints (regisseur-51, 2 dec 2026): kopie van regisseur-50/stl50.py. Eerst de linkerschouder van de
tekenpop: echte klik op Place joint geeft rood (Too thin, rode draadbol, melding "Try a thicker spot"), echte Ctrl+Z,
knip (cursor naar de elleboog), dan de elleboog: Place joint groen, echte klik Direction 315°, Bend-schuif, Export STL.
Oud: Short gratis Click Joints (regisseur-50, 2 dec 2026): kopie van regisseur-49/stl49.py met een andere figuur (Daan kan #770):
de houten tekenpop van Dortus (prep50.py), in houtkleur, en de linkerknie (as van knie naar enkel, deel B is het onderbeen).
Echte klik op Direction 135° (proef: de voet gaat dan naar achteren, zoals een knie buigt); weergave schuin van opzij.
Oud (regisseur-49): kopie van regisseur-48/stl48.py, nu de heup (linkerbeen, as omlaag,
deel B is het hele been), echte klik op Direction 225° (been zijwaarts in het beeldvlak), korte draai.
Oud (regisseur-48): kopie van regisseur-47/stl47.py, nu de elleboog (l-elbow uit prep41,
as langs de onderarm), figuur al gekozen bij beeld 0 (Daan kan #766), deel A_naar_install voor de echte klik op Install,
geen stap Clearance. Oud (regisseur-47): kopie van regisseur-46/stl46.py. Nieuw: echte sleep aan de schuif
Clearance vóór Place joint, het onderbeen blijft ±19° op de kogel staan (Daan C2 #606/#763) en de weergave draait van opzij.
Oud (regisseur-46): kopie van regisseur-41/stl41.py met Daans C2 (#606) en een echte klik op Export STL aan het eind.
Kopie van regisseur-40/gratis40.py; anders: de figuur is een STL (prep41.py), geïmporteerd met File > Import > STL
(niet in beeld), in de vaste kleur van de weergave (Solid, Color: Single), zonder kleuren per vlak.
Motor van regisseur-34/pro_stl.py: echt Blender 5.3 met interface onder Xvfb 1080x1920, beeld voor beeld op een klok van
1/30 s, echte X-muis, toetsen en kliks (XTest), scherm met mss. De add-on staat er bij de start NIET in: de opname
installeert Click Joints echt via Edit > Preferences > Get Extensions (online, extensions.blender.org, versie 0.1.1).
    blender --gpu-backend opengl -p 0 0 1080 1920 start.blend --python gratis40.py -- <map> - <figure.stl>"""
import json
import math
import os
import subprocess
import sys
import time

import bmesh
import bpy
from mathutils import Matrix, Quaternion, Vector

sys.path.insert(0, os.environ.get("CJ_PYLIB", "/tmp/pylib"))
import mss  # noqa: E402
from Xlib import X, XK  # noqa: E402
from Xlib import display as xdisplay  # noqa: E402
from Xlib.ext import xtest  # noqa: E402

a = sys.argv[sys.argv.index("--") + 1:]
MAP, ZIP, STL = a[0], a[1], a[2]
os.makedirs(MAP, exist_ok=True)
UI = float(os.environ.get("CC_UI", "1.8"))
PANEEL = int(os.environ.get("CC_PANEEL", "470"))
FPS = 30
film = {"fps": FPS, "delen": {}, "kliks": [], "metingen": {}, "vangnet": [], "laat": [], "echt": True}
# stem eerst (zoals regisseur-32): met CJ_TIJDEN wacht elke echte klik op zijn zin uit tijden.json (tijden34.py)
TIJDEN = json.load(open(os.environ["CJ_TIJDEN"])) if os.environ.get("CJ_TIJDEN") else None
D = xdisplay.Display()
MUIS = {"x": 300, "y": 1100}
OCR = {"g": 165}
K = {"n": 0, "rec": False, "haken": [], "ff": None, "sct": None, "muis": None}


def log(t):
    print(f"[stl50] {t}", flush=True)


# ---------------------------------------------------------------- echte X-invoer
def xzet(x, y):
    xtest.fake_input(D, X.MotionNotify, x=int(round(x)), y=int(round(y)))
    D.sync()
    MUIS["x"], MUIS["y"] = int(round(x)), int(round(y))


def xknop(k, neer):
    xtest.fake_input(D, X.ButtonPress if neer else X.ButtonRelease, k)
    D.sync()


def xtoets(naam):
    code = D.keysym_to_keycode(XK.string_to_keysym(naam))
    xtest.fake_input(D, X.KeyPress, code)
    D.sync()
    xtest.fake_input(D, X.KeyRelease, code)
    D.sync()


# ---------------------------------------------------------------- klok, tekenen, vangen
def tijd():
    return K["n"] / FPS


def deel(naam):
    film["delen"][naam] = round(tijd(), 3)
    log(f"deel {naam} {tijd():.2f}")


def gebied_3d():
    for venster in bpy.context.window_manager.windows:
        for gebied in venster.screen.areas:
            if gebied.type == "VIEW_3D":
                return venster, gebied
    return None, None


def herteken():
    for w in bpy.context.window_manager.windows:
        for ar in w.screen.areas:
            ar.tag_redraw()


def teken():
    # nieuwe delen na een snede meteen in de kleur van de figuur (proef 28 nov 21:30: na Knee een paar beelden grijs)
    kl = srgb(KLEUR)
    for o in bpy.context.scene.objects:
        if o.type == "MESH" and o.get("cj_deel") in ("A", "B") and max(abs(a_ - b_) for a_, b_ in zip(o.color, kl)) > 1e-3:
            o.color = kl
    herteken()
    venster = bpy.context.window_manager.windows[0]
    try:
        with bpy.context.temp_override(window=venster, screen=venster.screen):
            bpy.ops.wm.redraw_timer(type="DRAW_WIN_SWAP", iterations=1)
    except Exception as f:  # noqa: BLE001
        log(f"KORT redraw {f}")


def begin_opname():
    K["sct"] = mss.mss()
    mon = K["sct"].monitors[0]
    K["mon"] = mon
    K["ff"] = subprocess.Popen(
        ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{mon['width']}x{mon['height']}",
         "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "ultrafast", "-crf", "12", "-pix_fmt", "yuv420p",
         "-f", "mpegts", os.path.join(MAP, "scherm-ruw.ts")], stdin=subprocess.PIPE)
    K["muis"] = open(os.path.join(MAP, "muis.txt"), "w", buffering=1)
    K["rec"] = True
    K["n"] = 0
    log(f"KORT opname begint, scherm {mon['width']}x{mon['height']}")


def vang():
    raw = K["sct"].grab(K["mon"]).raw
    K["ff"].stdin.write(raw)
    p = D.screen().root.query_pointer()
    K["muis"].write(f"{tijd():.4f} {p.root_x} {p.root_y}\n")


def einde_opname():
    if K["ff"] is not None and not K["ff"].stdin.closed:
        K["ff"].stdin.close()
        K["ff"].wait()
        log(f"KORT opname klaar: {K['n']} beelden")


# ---------------------------------------------------------------- bewegingen (per beeld)
def zacht5(t):
    return t * t * t * (t * (6 * t - 15) + 10)


def glij(x, y, duur=None, boog=1.0):
    """Muis glijdt zoals een hand: versnellen, afremmen, kleine boog. Haak per beeld; geeft de duur terug."""
    x0, y0 = MUIS["x"], MUIS["y"]
    d = math.hypot(x - x0, y - y0)
    if duur is None:
        duur = max(0.22, min(0.6, 0.18 + d / 2600.0))   # snel, zoals iemand die het programma kent
    nx, ny = ((-(y - y0) / d, (x - x0) / d) if d > 0 else (0.0, 0.0))
    b = min(30.0, d * 0.06) * boog * (1 if int(x0 + y) % 2 else -1)
    n0, N = K["n"], max(1, int(round(duur * FPS)))

    def haak():
        t = min(1.0, (K["n"] - n0 + 1) / N)
        e = zacht5(t)
        s = math.sin(math.pi * e) * b
        xzet(x0 + (x - x0) * e + nx * s, y0 + (y - y0) * e + ny * s)
        return t < 1.0
    K["haken"].append(haak)
    return duur


def anim(duur, f):
    """Eigen haak: f(e) per beeld, e loopt zacht van 0 naar 1."""
    n0, N = K["n"], max(1, int(round(duur * FPS)))

    def haak():
        t = min(1.0, (K["n"] - n0 + 1) / N)
        f(zacht5(t))
        return t < 1.0
    K["haken"].append(haak)
    return duur


def naar(x, y, duur=None, boog=1.0):
    yield glij(x, y, duur, boog)


def klik(k=1):
    xknop(k, True)
    xknop(k, False)
    film["kliks"].append(round(tijd(), 3))


def wiel(omhoog, keer):
    for _ in range(keer):
        klik(4 if omhoog else 5)
        film["kliks"].pop()
        yield 1.0 / FPS * 2


def sleep_middel(dx, dy, duur):
    """Weergave draaien zoals een gebruiker: middelste muisknop vast, muis opzij, los."""
    xknop(2, True)
    yield 1.0 / FPS
    yield glij(MUIS["x"] + dx, MUIS["y"] + dy, duur, boog=0.25)
    xknop(2, False)
    yield 1.0 / FPS


def sleep_pan(dx, dy, duur):
    """Weergave schuiven zoals een gebruiker: Shift vast, middelste muisknop vast, muis opzij, los."""
    code = D.keysym_to_keycode(XK.string_to_keysym("Shift_L"))
    xtest.fake_input(D, X.KeyPress, code)
    D.sync()
    yield 2.0 / FPS
    xknop(2, True)
    yield 1.0 / FPS
    yield glij(MUIS["x"] + dx, MUIS["y"] + dy, duur, boog=0.2)
    xknop(2, False)
    yield 1.0 / FPS
    xtest.fake_input(D, X.KeyRelease, code)
    D.sync()
    yield 1.0 / FPS


def wacht(doel, label=""):
    if tijd() > doel + 0.4:
        film["laat"].append([label, round(tijd() - doel, 2)])
    if tijd() < doel - 1.0 / FPS:
        yield doel - tijd()


def op(zin, na=0.0):
    """Wacht tot `na` s na het begin van zin `zin` (alleen met CJ_TIJDEN; zonder: korte vaste rust)."""
    if TIJDEN:
        yield from wacht(TIJDEN["zinnen"][zin - 1]["begin"] + na, f"zin {zin}{na:+.1f}")
    else:
        yield 0.3


def sync(naam, zin):
    """Hoe ver na het begin van zin `zin` een echte klik viel, voor de controle in de workflow."""
    if TIJDEN:
        z = TIJDEN["zinnen"][zin - 1]
        film.setdefault("kliksync", []).append({"knop": naam, "zin": zin, "na_begin": round(tijd() - z["begin"], 2),
                                                "zin_duur": round(z["eind"] - z["begin"], 2)})


# ---------------------------------------------------------------- scherm en scène
def rect(soort="UI"):
    venster, gebied = gebied_3d()
    r = next(r for r in gebied.regions if r.type == soort)
    return [venster.x + r.x, venster.y + venster.height - (r.y + r.height), r.width, r.height]


def scherm_punt(p):
    from bpy_extras.view3d_utils import location_3d_to_region_2d
    venster, gebied = gebied_3d()
    regio = next(r for r in gebied.regions if r.type == "WINDOW")
    q = location_3d_to_region_2d(regio, gebied.spaces.active.region_3d, Vector(p))
    if q is None:
        return None
    return int(venster.x + regio.x + q.x), int(venster.y + venster.height - (regio.y + q.y))


def ocr(tekst, vak=None, niet=None, laatste=False):
    """Plek (x, y) op het X-scherm van `tekst` volgens tesseract (zoals regisseur-27), of None."""
    import numpy as np
    s = K["sct"] or mss.mss()
    g = s.grab(s.monitors[0])
    vak = vak or rect("UI")
    x0, y0, b, h = vak
    arr = np.frombuffer(g.raw, np.uint8).reshape(g.height, g.width, 4)[y0:y0 + h, x0:x0 + b, :3].mean(axis=2)
    pgm = np.where(arr > OCR["g"], 0, 255).astype(np.uint8)
    with open("/tmp/r51/ocr_v.pgm", "wb") as f_:
        f_.write(f"P5 {pgm.shape[1]} {pgm.shape[0]} 255\n".encode() + pgm.tobytes())
    r = subprocess.run(["tesseract", "/tmp/r51/ocr_v.pgm", "stdout", "--psm", "11", "tsv"], capture_output=True,
                       text=True)
    regels = {}
    for regel in r.stdout.splitlines()[1:]:
        d = regel.split("\t")
        if len(d) == 12 and d[11].strip():
            woord = d[11].strip().lower().strip(".,:;(){}[]'\"")
            woord = {"al": "a1", "ai": "a1", "a]": "a1"}.get(woord, woord)
            regels.setdefault((d[2], d[3], d[4]), []).append((woord, int(d[6]), int(d[7]), int(d[8]), int(d[9])))
    doel = tekst.lower().split()
    if laatste:
        regels = dict(sorted(regels.items(), key=lambda kv: -min(w[2] for w in kv[1])))
    for ws in regels.values():
        ws.sort(key=lambda w: w[1])
        for i in range(len(ws) - len(doel) + 1):
            if all(ws[i + j][0] == doel[j] for j in range(len(doel))):
                if niet and i + len(doel) < len(ws) and ws[i + len(doel)][0] == niet:
                    continue
                s_ = ws[i:i + len(doel)]
                xa, xb = min(w[1] for w in s_), max(w[1] + w[3] for w in s_)
                ya, yb = min(w[2] for w in s_), max(w[2] + w[4] for w in s_)
                return x0 + (xa + xb) // 2, y0 + (ya + yb) // 2
    log(f"KORT ocr niet gevonden: {tekst!r} ({' '.join(w[0] for ws in regels.values() for w in ws)[:300]})")
    return None


def srgb(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple((x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4) for x in c) + (1.0,)




# ---------------------------------------------------------------- figuur, scherm, knoppen
KNIE = Vector((18.5, -1.0, 57.0))       # rechterbeen van de Knight (LowerLeg.L), proef 28 nov: Knee 0-123 graden
ELLEBOOG = Vector((float(os.environ.get("CJ_EL_X", "-57.6")), 0.0, 164.4))   # andere arm, 12 mm boven de elleboog
KLEUR = os.environ.get("CJ_KLEUR", "D9A066")   # regisseur-50: beukenhout (tekenpop)
# regisseur-48: de linkerelleboog van de robot (prep41.json l-elbow) en de richting elleboog naar hand (onderarm)
PUNT = Vector((27.5, 0.0, 175.0))   # regisseur-51: linkerschouder tekenpop (proef 0.1.4: rood, Too thin)
PUNT2 = Vector((45.5, 1.0, 131.0))   # regisseur-51: linkerelleboog (proef 0.1.4: groen, wand 1,61 mm, ±30°)
OUD_PUNT_50 = Vector((18.0, -1.0, 60.0))   # regisseur-50: linkerknie tekenpop (prep50.json l-knee), proef: groen, wand 2,31 mm, ±30° in elke richting
# oud r49: Vector((17.0, 0.0, 112.0))   # regisseur-49: linkerheup (prep41 l-upper-leg 17/0/116), proef: groen, wand 2,66 mm
AS = Vector((18.0, 1.0, -44.0)).normalized()   # regisseur-51: schouder naar elleboog
AS2 = Vector((10.0, -2.0, -31.0)).normalized()   # regisseur-51: elleboog naar hand
OUD_AS_50 = Vector((1.0, 2.0, -47.0)).normalized()   # regisseur-50: van knie (18/-1/60) naar enkel (19/1/13)
# oud r49: Vector((0.0, 0.0, -1.0))       # as omlaag: deel B is het hele been   # r2: van elleboog naar schouder, zodat deel B de onderarm is


def laad_figuur():
    """De actiefiguur-STL (prep41.py: de robot van Dortus als één gesloten mesh, zonder rig en zonder gewrichten),
    geïmporteerd zoals een gebruiker een STL van een modelsite inlaadt (wm.stl_import, scène in millimeters)."""
    s = bpy.context.scene
    for o in list(s.objects):
        bpy.data.objects.remove(o)
    s.unit_settings.system, s.unit_settings.scale_length, s.unit_settings.length_unit = "METRIC", 0.001, "MILLIMETERS"
    bpy.ops.wm.stl_import(filepath=STL)
    ob = bpy.context.view_layer.objects.active or next(o for o in s.objects if o.type == "MESH")
    for o in s.objects:
        o.select_set(False)
    s.view_layers[0].objects.active = None
    film["metingen"]["figuur_mm"] = [round(v, 1) for v in ob.dimensions]
    film["metingen"]["figuur_naam"] = ob.name
    log(f"KORT figuur {ob.name} {film['metingen']['figuur_mm']} mm, {len(ob.data.polygons)} vlakken")
    return ob


def kijk():
    venster, gebied = gebied_3d()
    with bpy.context.temp_override(window=venster, area=gebied):
        bpy.ops.screen.screen_full_area()
    venster, gebied = gebied_3d()
    sp = gebied.spaces.active
    sp.shading.type, sp.shading.light, sp.shading.color_type = "SOLID", "STUDIO", "MATERIAL"
    sp.shading.show_cavity = True
    sp.shading.cavity_type = "WORLD"
    sp.shading.show_shadows = False
    sp.clip_start, sp.clip_end = 0.5, 100000
    ov = sp.overlay
    ov.show_floor, ov.show_axis_x, ov.show_axis_y, ov.show_cursor = True, False, False, True
    ov.show_stats = False
    sp.show_region_header = True
    sp.show_region_tool_header = False
    sp.show_region_toolbar = False
    sp.show_region_ui = True
    pr = bpy.context.preferences
    pr.view.ui_scale = UI
    pr.system.use_region_overlap = False
    pr.view.show_tooltips = False
    pr.view.smooth_view = 0


def zet_weergave(draai, kantel, midden, afstand):
    _, gebied = gebied_3d()
    rv = gebied.spaces.active.region_3d
    rv.view_perspective = "PERSP"
    rv.view_rotation = Quaternion((0, 0, 1), math.radians(draai)) @ Quaternion((1, 0, 0), math.radians(kantel))
    rv.view_location = Vector(midden)
    rv.view_distance = afstand


def tabblad():
    venster, gebied = gebied_3d()
    ui = next(r for r in gebied.regions if r.type == "UI")
    if ui.active_panel_category == "Click Joints":
        return True
    xzet(venster.x + ui.x + ui.width - 8, venster.y + venster.height - (ui.y + ui.height // 2))
    code = D.keysym_to_keycode(XK.string_to_keysym("Control_L"))
    xtest.fake_input(D, X.KeyPress, code)
    D.sync()
    klik(5)
    film["kliks"].pop()
    xtest.fake_input(D, X.KeyRelease, code)
    D.sync()
    return False


def sleep_zijbalk(breed):
    for dx in (2, 5, 9, 14):
        z = rect("UI")
        if abs(z[2] - breed) < 25:
            break
        x, y = z[0] + dx, z[1] + 500
        xzet(x, y)
        yield 0.2
        xknop(1, True)
        yield 0.2
        doel = z[0] + z[2] - breed
        for i in range(1, 13):
            xzet(int(x + (doel - x) * i / 12), y)
            yield 0.05
        yield 0.2
        xknop(1, False)
        yield 0.3
    log(f"KORT zijbalk {rect('UI')}")


def delen():
    return [o for o in bpy.context.scene.objects
            if o.type == "MESH" and (o.get("cj_deel") in ("A", "B") or o.name.endswith(("_A", "_B"))) and o.visible_get()]


def maat_px(p, mm=30.0):
    """Hoe breed `mm` millimeter rond punt p nu op het scherm is (langs de schermhorizontaal), in pixels."""
    _, gebied = gebied_3d()
    rechts = gebied.spaces.active.region_3d.view_rotation @ Vector((1, 0, 0))
    a_ = scherm_punt(tuple(Vector(p) - rechts * mm / 2))
    b_ = scherm_punt(tuple(Vector(p) + rechts * mm / 2))
    return math.hypot(b_[0] - a_[0], b_[1] - a_[1]) if a_ and b_ else 0.0


RICHTING = {"zoom": 1}


def zoom_hand(p, doel_px, duur, mm=30.0):
    """Echt inzoomen zoals een gebruiker: Ctrl vast, middelste muisknop vast, muis omhoog of omlaag tot `mm` rond p
    `doel_px` breed is (Daan #486: het gewricht vult minstens een derde van de breedte).
    Blender (Dolly) schuift de afstand recht evenredig met de muis, dus 1/breedte loopt recht met y (proef 29 nov:
    per 40 px steeds ±0,0011). Eerst een klein proefstukje om die helling te meten, dan één zachte glijbeweging naar de
    berekende plek (geen sprong, geen schieten voorbij), en zo nodig één kleine bijsturing."""
    code = D.keysym_to_keycode(XK.string_to_keysym("Control_L"))
    xtest.fake_input(D, X.KeyPress, code)
    D.sync()
    yield 2.0 / FPS
    xknop(2, True)
    yield 1.0 / FPS
    spoor = []
    teken()
    y0, m0 = float(MUIS["y"]), maat_px(p, mm)
    richting = -1.0 if doel_px > m0 else 1.0      # omhoog = inzoomen
    yield glij(MUIS["x"], y0 + richting * 30, 6.0 / FPS, boog=0)
    yield 4.0 / FPS                                # Blender loopt een paar beelden achter
    teken()
    y1, m1 = float(MUIS["y"]), maat_px(p, mm)
    spoor += [[round(y0), round(m0)], [round(y1), round(m1)]]
    for ronde in range(2):
        if m1 <= 0 or abs(doel_px / m1 - 1) < 0.05:
            break
        helling = (1 / m1 - 1 / m0) / (y1 - y0) if abs(y1 - y0) > 0.5 and m0 > 0 else 0.0
        if abs(helling) < 1e-9:
            break
        deel_ = 0.8 if ronde == 0 else 1.0       # eerst 80 %: bij inzoomen ligt het gewricht zelf vlak achter het doel
        y_doel = max(130.0, min(1880.0, y1 + deel_ * (1 / doel_px - 1 / m1) / helling))
        yield glij(MUIS["x"] + (6 if ronde == 0 else -4), y_doel, duur if ronde == 0 else 0.3, boog=0.1)
        yield 4.0 / FPS
        teken()
        y0, m0 = y1, m1
        y1, m1 = float(MUIS["y"]), maat_px(p, mm)
        spoor.append([round(y1), round(m1)])
    xknop(2, False)
    yield 1.0 / FPS
    xtest.fake_input(D, X.KeyRelease, code)
    D.sync()
    yield 1.0 / FPS
    film["metingen"].setdefault("zoom", []).append([round(tijd(), 2), round(maat_px(p, mm)), doel_px])
    film.setdefault("zoomspoor", []).append(spoor)


def naar_midden(p, duur=0.45, fx=0.5):
    """Echte schuif (Shift + middelste knop) van punt p naar het midden van de weergave."""
    teken()
    q = scherm_punt(tuple(p))
    w = rect("WINDOW")
    if not q:
        return
    mx, my = w[0] + int(w[2] * fx), w[1] + int(w[3] * 0.5)
    yield from naar(*q, 0.3)
    yield from sleep_pan(mx - q[0], my - q[1], duur)


def shift_rechts(p):
    """Echte Shift + rechtsklik op scherm-punt p (de muis glijdt er eerst heen)."""
    yield from naar(*p)
    yield 0.12
    code = D.keysym_to_keycode(XK.string_to_keysym("Shift_L"))
    xtest.fake_input(D, X.KeyPress, code)
    D.sync()
    yield 2.0 / FPS
    xknop(3, True)
    yield 1.0 / FPS
    xknop(3, False)
    film["kliks"].append(round(tijd(), 3))
    yield 2.0 / FPS
    xtest.fake_input(D, X.KeyRelease, code)
    D.sync()
    yield 0.1
    c = bpy.context.scene.cursor
    return [round(v, 1) for v in c.location]


def druk(tekst, **kw):
    teken()
    q = ocr(tekst, **kw)
    if q:
        yield from naar(*q)
        yield 0.08
        klik()
        deel(f"knop {tekst}")
    else:
        film["vangnet"].append(f"knop {tekst}")
    return q


def klik_op(punt3d, naam):
    """Echte klik op een plek van de figuur (deel kiezen)."""
    q = scherm_punt(tuple(punt3d))
    if q:
        yield from naar(*q)
        yield 0.08
        klik()
        yield 0.12
    act = bpy.context.view_layer.objects.active
    film["metingen"][f"actief_{naam}"] = act.name if act else None
    return act




# ---------------------------------------------------------------- regisseur-40: gratis Click Joints via Get Extensions
def teken():
    herteken()
    for venster in list(bpy.context.window_manager.windows):
        try:
            with bpy.context.temp_override(window=venster, screen=venster.screen):
                bpy.ops.wm.redraw_timer(type="DRAW_WIN_SWAP", iterations=1)
        except Exception:  # noqa: BLE001
            pass   # tijdelijk venster (Preferences): Blender tekent het zelf in de lus


PREF_Y = int(os.environ.get("CJ_PREF_Y", "800"))
PREF_H = int(os.environ.get("CJ_PREF_H", "1060"))


def pref_venster():
    """Het venster Preferences heeft onder Xvfb geen vensterbeheer en valt half buiten beeld: zet het op een vaste plek,
    zoals een vensterbeheer op een echte pc doet (alleen plaats en maat, Blender tekent zelf de inhoud)."""
    root = D.screen().root
    for c in root.query_tree().children:
        try:
            naam = c.get_wm_name() or ""
        except Exception:  # noqa: BLE001
            naam = ""
        if naam == "Preferences":
            c.configure(x=0, y=PREF_Y, width=1080, height=PREF_H)
            D.sync()
            return True
    return False


def pref_vak():
    return [0, PREF_Y, 1080, PREF_H]


def typ(tekst):
    for ch in tekst:
        xtoets({" ": "space", ".": "period"}.get(ch, ch))
        yield 0.07 + (0.05 if ch == " " else 0.0) + (0.03 * ((ord(ch) * 7) % 3))


def druk_in(tekst, vak, **kw):
    teken()
    q = ocr(tekst, vak=vak, **kw)
    if q:
        yield from naar(*q)
        yield 0.1
        klik()
        deel(f"knop {tekst}")
    else:
        film["vangnet"].append(f"knop {tekst}")
    return q


def opzet():
    """Niet opgenomen: figuur laden en weergave klaarzetten. De add-on staat er nog NIET in: die installeert de opname."""
    log(f"Blender {bpy.app.version_string}")
    pr = bpy.context.preferences
    pr.system.use_online_access = True   # op een echte pc één keer "Allow Online Access"
    pr.inputs.use_mouse_continuous = False
    yield 0.5
    ob = laad_figuur()
    kijk()
    _, gebied = gebied_3d()
    sh = gebied.spaces.active.shading
    sh.color_type = "MATERIAL"                     # r2: standaard Solid (Material), zodat de passingkleur van de add-on te zien is
    mat = bpy.data.materials.new("Wood")           # de figuur kreeg vooraf één materiaal in houtkleur (zie LEESMIJ)
    mat.diffuse_color = srgb(KLEUR)
    ob.data.materials.append(mat)
    yield 0.8
    sc = bpy.context.scene
    sc.cursor.location = (0, 0, 0)
    return ob


def verloop():
    ob = yield from opzet()
    sc = bpy.context.scene
    bpy.context.preferences.inputs.use_zoom_to_mouse = False
    midden = Vector((0, 0, float(os.environ.get("CJ_MID_Z", "125"))))
    zet_weergave(-28, 80, midden, float(os.environ.get("CJ_AFSTAND", "520")))
    _, gebied = gebied_3d()
    gebied.spaces.active.show_region_ui = False     # zonder add-on: zijbalk dicht
    yield 0.3
    rv = gebied.spaces.active.region_3d
    for _ in range(4):   # figuur in het bovenste deel, boven het venster Preferences
        teken()
        q = scherm_punt(tuple(midden))
        if not q:
            break
        op_ = rv.view_rotation @ Vector((0, 1, 0))
        m_ = maat_px(midden)
        log(f"KORT plaats figuur q={q} maat={m_:.1f} loc={tuple(round(v) for v in rv.view_location)} d={rv.view_distance:.0f}")
        if m_ < 5:
            break
        mm_px = 30.0 / m_
        rv.view_location = rv.view_location - op_ * (q[1] - int(os.environ.get("CJ_A_Y", "430"))) * mm_px
        yield 0.1
    w = rect("WINDOW")
    xzet(w[0] + int(w[2] * 0.6), 600)
    yield 0.8
    teken()
    begin_opname()
    # ---------------- A: de echte weg. Edit > Preferences > Get Extensions, typ "click joints", Install
    deel("A_start")
    yield 0.5
    teken()
    OCR["g"] = 165
    q = ocr("Edit", vak=[0, 0, 600, 50])
    yield from naar(*(q or (140, 24)))
    yield 0.15
    klik()
    deel("A_edit")
    yield 0.45
    teken()
    q = ocr("Preferences", vak=[0, 40, 600, 560])
    if not q:
        film["vangnet"].append("menu Preferences")
        q = (230, 512)
    yield from naar(*q, 0.35)
    yield 0.12
    klik()
    deel("A_prefs")
    yield 2.0 / FPS
    for _ in range(10):
        if pref_venster():
            break
        yield 1.0 / FPS
    else:
        film["vangnet"].append("venster Preferences")
    yield 0.5
    yield from druk_in("Get Extensions", [0, PREF_Y, 330, PREF_H])
    yield 1.4   # Blender haalt de lijst van extensions.blender.org op
    teken()
    OCR["g"] = 110
    q = ocr("Search Extensions", vak=pref_vak())
    if not q:
        q = (500, PREF_Y + 32)   # plek van het zoekveld in dit venster (verkenning 30 nov)
    yield from naar(*q, 0.35)
    yield 0.1
    klik()
    deel("A_zoek")
    yield 0.25
    yield from typ("click joints")
    xtoets("Return")
    deel("A_getypt")
    yield 0.9
    teken()
    q = ocr("Click Joints", vak=[300, PREF_Y + 70, 780, PREF_H - 70])   # de rij in de lijst, niet het zoekveld
    film["metingen"]["rij_click_joints"] = q
    deel("A_naar_install")
    k = None
    if q:
        k = ocr("Install", vak=[q[0], q[1] - 22, 1080 - q[0], 44])   # alleen de knop op de rij van Click Joints
    if not k:
        film["vangnet"].append("knop Install")
        film["metingen"]["fout"] = "geen rij Click Joints"
        einde_opname()
        with open(os.path.join(MAP, "film.json"), "w") as f:
            json.dump(film, f, indent=1)
        bpy.ops.wm.quit_blender()
        yield None
    else:
        yield from naar(*k, 0.45)
        yield 0.2
        klik()
        deel("A_install")
    for _ in range(int(20 * FPS)):   # wachten tot de add-on echt geladen is (download van extensions.blender.org)
        if hasattr(sc, "click_joints"):
            break
        yield 1.0 / FPS
    film["metingen"]["geinstalleerd_na_s"] = round(tijd() - film["delen"].get("A_install", tijd()), 2)
    if not hasattr(sc, "click_joints"):
        film["vangnet"].append("installatie")
        film["metingen"]["fout"] = "add-on niet geladen"
    import addon_utils
    film["metingen"]["versie"] = [m.bl_info.get("version") for m in addon_utils.modules() if "click_joints" in m.__name__]
    deel("A_klaar")
    yield 0.3
    q = ocr("Click Joints", vak=[300, PREF_Y + 70, 780, PREF_H - 70])
    if q:
        yield from naar(q[0] + 30, q[1] + 6, 0.4)
    yield 1.6
    deel("A_eind")
    # ---------------- knip (valt weg in de montage): Preferences dicht, tabblad Click Joints, zijbalk breed
    for v in list(bpy.context.window_manager.windows)[1:]:
        with bpy.context.temp_override(window=v):
            bpy.ops.wm.window_close()
    yield 0.3
    OCR["g"] = 165
    sc.click_joints.uit_elkaar = True
    sc.click_joints.as_bron = "CURSOR"      # stand van de gebruiker: as langs de Z van de 3D-cursor (omhoog)
    sc.cursor.location = PUNT               # de 3D-cursor staat al midden in de elleboog, Z langs de onderarm (zie LEESMIJ)
    sc.cursor.rotation_mode = "QUATERNION"
    sc.cursor.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(AS)
    for o in sc.objects:                    # Daan kan #766: bij beeld 0 is de figuur al gekozen (geen "select a mesh")
        o.select_set(o is ob)
    bpy.context.view_layer.objects.active = ob
    _, gebied = gebied_3d()
    gebied.spaces.active.show_region_ui = True
    yield 0.3
    for _ in range(14):
        if tabblad():
            break
        yield 0.3
    yield 0.3
    yield from sleep_zijbalk(PANEEL)
    zet_weergave(float(os.environ.get("CJ_B_DRAAI", "-14")), 86, Vector((0, 0, float(os.environ.get("CJ_B_Z", "130")))), float(os.environ.get("CJ_B_AFSTAND", "250")))
    w = rect("WINDOW")
    xzet(w[0] + int(w[2] * 0.72), w[1] + int(w[3] * 0.80))
    yield 0.6
    xzet(w[0] + int(w[2] * 0.72) + 3, w[1] + int(w[3] * 0.80) + 2)
    yield 0.4
    # ---------------- B: de schouder (rood), echte Ctrl+Z, knip, dan de elleboog (groen)
    deel("B_start")
    GROOT = int(os.environ.get("CJ_GROOT", "150"))
    yield 0.9
    teken()
    act = yield from klik_op(PUNT + Vector((4, -7, -14)), "bovenarm")
    if act is None:
        film["vangnet"].append("figuur kiezen")
    deel("B_zoom")
    yield from naar_midden(PUNT + Vector((0, 0, -8)), 0.4)
    yield from zoom_hand(PUNT, GROOT, 0.7)
    yield from naar_midden(PUNT + Vector((0, 0, -8)), 0.25, 0.40)
    film["metingen"]["cursor_schouder"] = [round(v, 1) for v in sc.cursor.location]
    yield 0.6
    deel("B_place")
    teken()
    q = ocr("Place joint")
    if q:
        yield from naar(*q)
        yield 0.08
        klik()
    else:
        film["vangnet"].append("knop Place joint 1")
    film["delen"]["klik_place_1"] = round(tijd(), 3)
    deel("B_rood")
    # r3: Blender telt de tijd van de melding in echte seconden. Hier niet zelf hertekenen en elk beeld precies
    # 1/30 s echte tijd, zodat de melding zo lang in beeld staat als op een echte pc (Blender tekent zelf).
    K["echt"] = True
    yield float(os.environ.get("CJ_ROOD_S", "3.0"))
    K["echt"] = False
    rood = [o.name for o in sc.objects if o.name.endswith("_joint_too_thin")]
    film["metingen"]["schouder_rood"] = rood
    film["metingen"]["schouder_delen"] = len(delen())
    if not rood:
        film["vangnet"].append("schouder niet rood")
    yield 0.2
    deel("B_ongedaan")
    code = D.keysym_to_keycode(XK.string_to_keysym("Control_L"))
    xtest.fake_input(D, X.KeyPress, code)
    D.sync()
    yield 3.0 / FPS
    xtoets("z")
    yield 3.0 / FPS
    xtest.fake_input(D, X.KeyRelease, code)
    D.sync()
    yield 0.3
    sc = bpy.context.scene   # na Ctrl+Z de scène opnieuw ophalen
    film["metingen"]["na_ongedaan"] = [o.name for o in sc.objects]
    yield 0.6
    deel("B_knip")
    # ---------------- knip (valt weg in de montage): 3D-cursor naar de elleboog, Z langs de onderarm (zie LEESMIJ)
    ob = next(o for o in sc.objects if o.type == "MESH" and not o.name.endswith("_joint_too_thin"))
    sc.cursor.location = PUNT2
    sc.cursor.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(AS2)
    for o in sc.objects:
        o.select_set(o is ob)
    bpy.context.view_layer.objects.active = ob
    yield 0.2
    yield from naar_midden(PUNT2, 0.2, 0.40)
    yield 0.2
    w = rect("WINDOW")
    xzet(w[0] + int(w[2] * 0.62), w[1] + int(w[3] * 0.60))
    yield 0.4
    deel("B2_start")
    yield 0.7
    film["metingen"]["cursor_elleboog"] = [round(v, 1) for v in sc.cursor.location]
    film["metingen"]["speling"] = round(float(sc.click_joints.speling_mm), 2)
    deel("B2_place")
    yield from druk("Place joint")
    yield 0.2
    d = delen()
    film["metingen"]["delen"] = len(d)
    if len(d) != 2:
        film["vangnet"].append("place joint")
    gew = next((o for o in d if o.get("cj_passing")), d[0] if d else None)
    if gew is not None:
        film["metingen"]["passing"] = gew.get("cj_passing")
        film["metingen"]["kogel_r"] = gew.get("cj_kogel_r")
        film["metingen"]["grens"] = gew.get("cj_grens_graden")
        film["metingen"]["speling_gemeten"] = gew.get("cj_speling_gemeten_mm")
        film["metingen"]["wand"] = gew.get("cj_wand_mm")
        film["metingen"]["buig"] = list(gew.get("cj_buig_graden") or [])
        try:   # zelfde som als de regel "Bends ±N°" in het paneel (paneel.buig_graden van de add-on)
            film["metingen"]["bends"] = int(math.floor(min(float(gew["cj_hoek"]), float(gew["cj_grens_graden"]),
                                                           min(gew["cj_buig_graden"])) + 1e-6))
        except Exception:  # noqa: BLE001
            film["metingen"]["bends"] = None
    deel("B2_uitslag")
    teken()
    q = ocr("Bends") or ocr("fit", laatste=True)
    if q:
        yield from naar(q[0] + 40, q[1], 0.45)
    else:
        film["vangnet"].append("regel bends")
    yield 1.4
    # echte klik op Direction 315° (proef -b: de hand gaat dan naar voren)
    teken()
    q = None
    for t_ in ("315°", "315", "315%", "315o", "315*"):
        q = q or ocr(t_, vak=[555, 900, 525, 900])
    film["metingen"]["knop_315"] = q
    deel("B2_richting")
    if q:
        yield from naar(q[0] + 6, q[1], 0.45)
        yield 0.1
        klik()
        deel("knop 315")
        yield 0.35
    else:
        film["vangnet"].append("knop 315")
    film["metingen"]["richting"] = sc.click_joints.pose_richting
    teken()
    q = ocr("Bend", niet="range") or ocr("Bend")
    film["metingen"]["schuif"] = q
    deel("B2_buig")
    doel = max(8.0, float(film["metingen"].get("bends") or 20) - 1.0)
    film["metingen"]["pose_doel"] = doel
    if q:
        yield from naar(q[0], q[1], 0.35)
        yield 0.1
        xknop(1, True)
        yield 2.0 / FPS
        yield glij(q[0] + int(doel / 0.108), q[1], 1.3, boog=0)
        yield 0.15
        for _ in range(3):
            nu = abs(float(sc.click_joints.pose_graden))
            if nu >= doel - 1.5:
                break
            yield glij(MUIS["x"] + max(8, int((doel - nu) / 0.108)), q[1], 0.35, boog=0)
            yield 0.1
        yield 0.2
        xknop(1, False)
        film["metingen"]["pose_graden"] = round(sc.click_joints.pose_graden, 1)
        deel("B2_pose_klaar")
        yield 1.0
    else:
        film["vangnet"].append("schuif bend")
    deel("B_export")
    k = yield from druk("Export STL")
    yield 0.3
    exp = list(sc.get("cj_laatste_export") or [])
    film["metingen"]["export"] = [os.path.basename(p) for p in exp]
    film["metingen"]["export_bestaat"] = [os.path.exists(p) for p in exp]
    if not exp:
        film["vangnet"].append("export")
    yield 0.3
    teken()
    film["metingen"]["export_melding"] = ocr("STL files")
    deel("B_export_klaar")
    yield 2.0
    deel("eind")
    einde_opname()
    with open(os.path.join(MAP, "film.json"), "w") as f:
        json.dump(film, f, indent=1)
    log(f"KORT klaar {json.dumps(film['metingen'])[:800]} vangnet {film['vangnet']}")
    bpy.ops.wm.quit_blender()
    yield None


gang = verloop()
RUST = {"rest": 0}


def stap():
    """Eén tik. Tijdens de opname: elke tik precies 1/30 s filmtijd, met tekenen en vangen. Daarvoor: echte tijd."""
    try:
        if not K["rec"]:
            d = next(gang)
            if d is None:
                return None
            if K["rec"]:
                RUST["rest"] = max(1, int(round(float(d) * FPS)))
                return 0.0
            for h in list(K["haken"]):
                if not h():
                    K["haken"].remove(h)
            return float(d)
        if RUST["rest"] <= 0:
            d = next(gang)
            if d is None:
                return None
            RUST["rest"] = max(1, int(round(float(d) * FPS)))
        for h in list(K["haken"]):
            if not h():
                K["haken"].remove(h)
        t_echt = time.time()
        if K["haken"]:
            K["anker"] = None
        else:   # rust: de hand ligt nooit helemaal stil, de muis drijft een paar pixels (geen stilstaand beeld)
            if K.get("anker") is None:
                K["anker"] = (MUIS["x"], MUIS["y"], K["n"])
            ax, ay, n0 = K["anker"]
            u = (K["n"] - n0) / FPS
            xtest.fake_input(D, X.MotionNotify, x=int(round(ax + 7 * math.sin(5.0 * u))),
                             y=int(round(ay + 5 * math.sin(3.7 * u + 0.6) - 5 * math.sin(0.6))))
            D.sync()
        if K.get("echt") and not K["haken"]:
            if K.get("echt_t0") is None:
                K["echt_t0"], K["echt_n0"] = t_echt, K["n"]
            vang()
            K["n"] += 1
            RUST["rest"] -= 1
            film.setdefault("echt_ms", []).append(round(1000 * (t_echt - K["echt_t0"])))
            return max(0.001, K["echt_t0"] + (K["n"] - K["echt_n0"]) / FPS - time.time())
        K["echt_t0"] = None
        teken()
        vang()
        K["n"] += 1
        RUST["rest"] -= 1
        return 0.0
    except StopIteration:
        einde_opname()
        return None
    except Exception as e:  # noqa: BLE001
        import traceback
        traceback.print_exc()
        log(f"KORT FOUT {e!r}")
        einde_opname()
        with open(os.path.join(MAP, "film.json"), "w") as f:
            json.dump(film, f, indent=1)
        bpy.ops.wm.quit_blender()
        return None


bpy.app.timers.register(stap, first_interval=2.0)
