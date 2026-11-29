"""Short Click Joints Pro "STL zonder rig" (regisseur-34, Regisseur 28 nov 2026), voorleestekst versie 2 (knie en
elleboog). Motor van regisseur-33/cuts9.py: echte Blender 5.3 met interface onder Xvfb 1080x1920, beeld voor beeld op
een klok van 1/30 s, echte X-muis, toetsen en kliks (XTest), scherm met mss. Figuur: Knight van Quaternius (CC0), als
STL zonder rig (producten/blender-gewrichten/e2e/gids_stl_bron.py), geladen met de gewone STL-import.
In beeld: rondkijken, echte Shift + rechtsklik op de knie, Knee, muis naar de regel in de lijst, klik op de arm,
Shift + rechtsklik op de elleboog, Elbow, rondkijken. Mist iets: in film.json onder vangnet (dan niet aanbieden).
    blender --gpu-backend opengl -p 0 0 1080 1920 start.blend --python pro_stl.py -- <map> <pro zip> <figure.stl>"""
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
K = {"n": 0, "rec": False, "haken": [], "ff": None, "sct": None, "muis": None}


def log(t):
    print(f"[pro34] {t}", flush=True)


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
    pgm = np.where(arr > 165, 0, 255).astype(np.uint8)
    with open("/tmp/pro34_ocr_v.pgm", "wb") as f_:
        f_.write(f"P5 {pgm.shape[1]} {pgm.shape[0]} 255\n".encode() + pgm.tobytes())
    r = subprocess.run(["tesseract", "/tmp/pro34_ocr_v.pgm", "stdout", "--psm", "11", "tsv"], capture_output=True,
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
KNIE = Vector((23.6, -6.0, 45.8))       # rechterbeen van de Knight (LowerLeg.L), proef 28 nov: Knee 0-123 graden
ELLEBOOG = Vector((float(os.environ.get("CJ_EL_X", "-57.6")), 0.0, 164.4))   # andere arm, 12 mm boven de elleboog
KLEUR = os.environ.get("CJ_KLEUR", "E8743B")


def laad_figuur():
    s = bpy.context.scene
    for o in list(s.objects):
        bpy.data.objects.remove(o)
    s.unit_settings.system, s.unit_settings.scale_length, s.unit_settings.length_unit = "METRIC", 0.001, "MILLIMETERS"
    bpy.ops.wm.stl_import(filepath=STL)
    ob = bpy.context.active_object
    ob.name = "knight"
    ob.color = srgb(KLEUR)
    for o in s.objects:
        o.select_set(False)
    s.view_layers[0].objects.active = None
    film["metingen"]["figuur_mm"] = [round(v, 1) for v in ob.dimensions]
    log(f"KORT figuur {film['metingen']['figuur_mm']} mm, {len(ob.data.polygons)} vlakken")
    return ob


def kijk():
    venster, gebied = gebied_3d()
    with bpy.context.temp_override(window=venster, area=gebied):
        bpy.ops.screen.screen_full_area()
    venster, gebied = gebied_3d()
    sp = gebied.spaces.active
    sp.shading.type, sp.shading.light, sp.shading.color_type = "SOLID", "STUDIO", "OBJECT"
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
    return [o for o in bpy.context.scene.objects if o.get("cj_deel") in ("A", "B") and o.visible_get()]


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


def opzet():
    log(f"Blender {bpy.app.version_string}")
    bpy.ops.extensions.package_install_files(filepath=ZIP, repo="user_default", enable_on_install=True)
    # sleep op een getalschuif: zonder dit zet Blender de muis steeds terug (continuous grab), en dat haalt XTest
    # onder Xvfb niet bij; dan blijft de schuif op 0 (stille versie, proef 29 nov)
    bpy.context.preferences.inputs.use_mouse_continuous = False
    yield 0.5
    ob = laad_figuur()
    kijk()
    yield 0.8
    for _ in range(14):
        if tabblad():
            break
        yield 0.4
    yield 0.4
    yield from sleep_zijbalk(PANEEL)
    sc = bpy.context.scene
    sc.cursor.location = (0, 0, 0)
    sc.click_joints.uit_elkaar = False   # Exploded view uit: de delen blijven op hun plek (zoals regisseur-23)
    log(f"KORT paneel {rect('UI')} weergave {rect('WINDOW')} as_bron {sc.click_joints.as_bron}")
    return ob


def verloop():
    ob = yield from opzet()
    sc = bpy.context.scene
    bpy.context.preferences.inputs.use_zoom_to_mouse = False   # zoom naar het midden: eerst schuift de hand het doel daar
    midden = Vector((0, 0, float(os.environ.get("CJ_MID_Z", "125"))))
    afstand = float(os.environ.get("CJ_AFSTAND", "470"))
    zet_weergave(-28, 80, midden, afstand)
    w = rect("WINDOW")
    xzet(w[0] + int(w[2] * 0.7), w[1] + int(w[3] * 0.72))
    yield 0.6
    teken()
    begin_opname()
    deel("start")
    GROOT = int(os.environ.get("CJ_GROOT", "390"))   # 30 mm rond het gewricht in pixels (beeld is 1080 breed)
    # hook (r3, Daan #486 kan 2: korter): de hand draait de weergave snel naar voren
    yield from sleep_middel(150, -10, 0.6)
    _, gebied = gebied_3d()
    rv = gebied.spaces.active.region_3d
    van = rv.view_rotation.copy()
    naar_rot = Quaternion((0, 0, 1), math.radians(0)) @ Quaternion((1, 0, 0), math.radians(84))
    yield anim(0.4, lambda e: setattr(rv, "view_rotation", van.slerp(naar_rot, e)))
    yield 0.45
    # nog in de hook: figuur aanklikken, knie naar het midden schuiven en inzoomen (Daan #486 moet 1)
    teken()
    act = yield from klik_op(KNIE + Vector((0, 0, 14)), "been")
    if act is None:
        film["vangnet"].append("figuur kiezen")
    yield from naar_midden(KNIE, 0.4)          # zoomen gaat naar het midden van de weergave
    yield from zoom_hand(KNIE, GROOT, 0.7)
    yield from naar_midden(KNIE, 0.25, 0.36)   # dan iets naar links: het label "Knee 0-122°" komt rechts ervan
    # zin 3: "Shift and right click on the knee"
    yield from op(3, 0.45)
    deel("knie_cursor")
    teken()
    p = scherm_punt(tuple(KNIE))
    film["metingen"]["cursor_knie"] = yield from shift_rechts(p)
    sync("Shift+rechts knie", 3)
    if abs(sc.cursor.location.z - KNIE.z) > 12:
        film["vangnet"].append("cursor knie")
    film["metingen"]["knie_px"] = round(maat_px(KNIE))
    # zin 4: "Now click Knee"
    yield from op(4, 0.3)
    yield from druk("Knee")
    sync("Knee", 4)
    yield 0.25
    d = delen()
    film["metingen"]["knee_delen"] = len(d)
    film["metingen"]["knee_maten"] = {o.name: [round(v) for v in o.dimensions] for o in d}
    if len(d) != 2:
        film["vangnet"].append("knee")
    else:
        for o in d:
            o.color = srgb(KLEUR)
        film["metingen"]["knee_regel"] = d[0].get("cj_gewrichten")
    # zin 5: muis wijst in het paneel "Bends 0° to ..." aan
    yield from op(5, 0.0)
    teken()
    q = ocr("Bends") or ocr("Knee", laatste=True)
    if q:
        yield from naar(q[0] + 40, q[1], 0.45)
    else:
        film["vangnet"].append("regel bends")
    deel("lijst")
    yield 0.9
    # naar de elleboog: uitzoomen, elleboog naar het midden, weer inzoomen (zin 6 begint als hij groot staat)
    w = rect("WINDOW")
    yield from naar(w[0] + w[2] // 2, w[1] + w[3] // 2, 0.3)
    yield from zoom_hand(KNIE, int(GROOT * 0.35), 0.5)
    yield from naar_midden(ELLEBOOG, 0.4)
    yield from zoom_hand(ELLEBOOG, int(GROOT * 0.8), 0.6)
    # zin 6: "Elbow? Click the arm, then the same two steps."
    arm = ELLEBOOG + Vector((-18, -6, 2))
    yield from op(6, 0.3)
    act = yield from klik_op(arm, "arm")
    sync("klik arm", 6)
    if not act or act.get("cj_deel") is None:
        film["vangnet"].append("arm kiezen")
    yield 0.2
    teken()
    film["metingen"]["cursor_elleboog"] = yield from shift_rechts(scherm_punt(tuple(ELLEBOOG + Vector((0, -10, 0)))))
    sync("Shift+rechts elleboog", 6)
    film["metingen"]["elleboog_px"] = round(maat_px(ELLEBOOG))
    yield 0.15
    n_voor = len(delen())
    yield from druk("Elbow")
    sync("Elbow", 6)
    yield 0.25
    film["metingen"]["elbow_delen"] = [n_voor, len(delen())]
    if len(delen()) != n_voor + 1:
        film["vangnet"].append("elbow")
    for o in delen():
        o.color = srgb(KLEUR)
    deel("elbow")
    pe = scherm_punt(tuple(ELLEBOOG))
    w = rect("WINDOW")
    film["metingen"]["elleboog_scherm"] = [pe, w[0] + w[2]] if pe else None
    # zin 7: "Print the Fit test strip first": muis naar de knop Fit test: hinge in het paneel (niet klikken)
    yield from op(7, 0.2)
    teken()
    q = ocr("test hinge") or ocr("fit test", laatste=True)
    film["metingen"]["fit_test_knop"] = q
    if q:
        yield from naar(*q, 0.5)
        deel("fit test")
    # zin 8 (Daan #486 moet 2): uitzoomen, knie naar het midden, schuin van voren draaien, inzoomen, echte klik op
    # Exploded view en dan minstens 2,5 s stil op het losse onderbeen met het scharnier
    yield from op(8, -0.3)
    w = rect("WINDOW")
    yield from naar(w[0] + w[2] // 2, w[1] + w[3] // 2, 0.3)
    yield from zoom_hand(ELLEBOOG, int(GROOT * 0.3), 0.5)
    yield from naar_midden(KNIE, 0.4)
    rv = gebied_3d()[1].spaces.active.region_3d
    van = rv.view_rotation.copy()
    schuin = Quaternion((0, 0, 1), math.radians(float(os.environ.get("CJ_SCHUIN", "-32")))) @ \
        Quaternion((1, 0, 0), math.radians(74))
    yield from sleep_middel(-120, -40, 0.6)      # de hand draait; de eindstand ligt vast zodat de knie in beeld blijft
    van2 = rv.view_rotation.copy()
    yield anim(0.3, lambda e: setattr(rv, "view_rotation", van2.slerp(schuin, e)))
    yield 0.35
    yield from naar_midden(KNIE, 0.3)
    yield from zoom_hand(KNIE, int(GROOT * 0.85), 0.6)
    if os.environ.get("CJ_UITEEN") == "1":
        yield from op(8, float(os.environ.get("CJ_UITEEN_NA", "6.0")))
        yield from druk("Exploded view")
        yield 0.3
        film["metingen"]["uit_elkaar"] = bool(sc.click_joints.uit_elkaar)
        if not sc.click_joints.uit_elkaar:
            film["vangnet"].append("exploded view")
        deel("uiteen")
        # de hand schuift het losse onderbeen met het scharnier naar het midden, dan rust erop (geen draai meer)
        teken()
        onder = bpy.context.scene.objects.get("knight_A")
        if onder is not None:
            hoeken = [onder.matrix_world @ Vector(h) for h in onder.bound_box]
            top = max(h.z for h in hoeken)
            mid = sum(hoeken, Vector()) / 8
            doel = Vector((mid.x, mid.y, top - 12))
            film["metingen"]["onderbeen_na"] = [round(v, 1) for v in doel]
            yield from naar_midden(doel, 0.4, 0.42)
            q = scherm_punt(tuple(doel))
            if q:
                yield from naar(q[0] + 150, q[1] + 220, 0.35)
    if TIJDEN:
        yield from wacht(TIJDEN["lengte"] + 0.2, "eind")
    else:
        yield 2.5
    deel("eind")
    einde_opname()
    film["metingen"]["delen_na"] = len(delen())
    film["metingen"]["regels"] = sorted({r for o in delen() for r in [o.get("cj_gewrichten", "")]})
    with open(os.path.join(MAP, "film.json"), "w") as f:
        json.dump(film, f, indent=1)
    log(f"KORT klaar {json.dumps(film['metingen'])[:600]} vangnet {film['vangnet']}")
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
