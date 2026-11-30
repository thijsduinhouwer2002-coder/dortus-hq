"""Short gratis Click Cuts Lite, "Too big for your bed?" (issue #611, Regisseur 30 nov 2026).
Motor van regisseur-41/stl41.py (echt Blender 5.3 met interface onder Xvfb 1080x1920, klok 1/30 s, echte X-muis, toetsen en
kliks met XTest, scherm met mss); paard en rood kader van regisseur-39/split39.py.
De add-on staat er bij de start NIET in: de opname installeert Click Cuts Lite 1.0.0 echt, uit de gekeurde zip
(producten/blender-splitser/lite/uitgave/), via Edit > Preferences > Get Extensions > menu > Install from Disk, want Lite
staat nog niet op extensions.blender.org. Daarna: paard, Add cut, Cut with pins.
    blender --gpu-backend opengl -p 0 0 1080 1920 <werkmap>/start.blend --python cutslite42.py -- <map> - <modelmap>"""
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
import mss.tools  # noqa: E402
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
    print(f"[lite42] {t}", flush=True)


# ---------------------------------------------------------------- echte X-invoer
def xzet(x, y):
    xtest.fake_input(D, X.MotionNotify, x=int(round(x)), y=int(round(y)))
    D.sync()
    MUIS["x"], MUIS["y"] = int(round(x)), int(round(y))
    K["anker"] = None   # r42: de rustige hand drijft vanaf de nieuwe plek (opname 3: na een xzet sprong de muis 560 px)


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
    with open("/tmp/r42_ocr_v.pgm", "wb") as f_:
        f_.write(f"P5 {pgm.shape[1]} {pgm.shape[0]} 255\n".encode() + pgm.tobytes())
    r = subprocess.run(["tesseract", "/tmp/r42_ocr_v.pgm", "stdout", "--psm", "11", "tsv"], capture_output=True,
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

def tabblad():
    venster, gebied = gebied_3d()
    ui = next(r for r in gebied.regions if r.type == "UI")
    if ui.active_panel_category == "Cut":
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
        xtoets("space" if ch == " " else ch)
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



# ---------------------------------------------------------------- regisseur-42: Click Cuts Lite, paard in het rode kader
HOOGTE = float(os.environ.get("CC_HOOGTE", "360"))
PAARD_KLEUR = os.environ.get("CC_KLEUR", "E9DFCF")


def laad_paard():
    """Horse Statue 01 (Poly Haven, CC0) als een gebruiker die een model inlaadt, scène in millimeters, met het rode
    kader van het bed (256 mm, 12 buisjes van 3 mm: een object in de scène van de gebruiker, geen functie van Lite)."""
    s = bpy.context.scene
    for o in list(s.objects):
        bpy.data.objects.remove(o)
    s.unit_settings.system, s.unit_settings.scale_length, s.unit_settings.length_unit = "METRIC", 0.001, "MILLIMETERS"
    naam = os.path.basename(STL.rstrip("/"))
    bpy.ops.import_scene.gltf(filepath=os.path.join(STL, f"{naam}_1k.gltf"))
    ob = [o for o in s.objects if o.type == "MESH"][0]
    for o in list(s.objects):
        if o is not ob:
            bpy.data.objects.remove(o)
    ob.name = "Horse"
    ob.data.transform(ob.matrix_world)
    ob.matrix_world = Matrix.Identity(4)
    zs = [v.co.z for v in ob.data.vertices]
    ob.data.transform(Matrix.Scale(HOOGTE / (max(zs) - min(zs)), 4))
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=0.05)
    bm.to_mesh(ob.data)
    bm.free()
    ps = [v.co for v in ob.data.vertices]
    mn = Vector([min(p[i] for p in ps) for i in range(3)])
    mx = Vector([max(p[i] for p in ps) for i in range(3)])
    ob.data.transform(Matrix.Translation(Vector((-(mn.x + mx.x) / 2, -(mn.y + mx.y) / 2, -mn.z))))
    ob.data.materials.clear()
    ob.color = srgb(PAARD_KLEUR)
    film["metingen"]["paard_mm"] = [round(v, 1) for v in (mx - mn)]
    bm = bmesh.new()
    h_ = 128.0
    hoeken = [Vector((x, y, z)) for x in (-h_, h_) for y in (-h_, h_) for z in (0.0, 2 * h_)]
    for i_, p1 in enumerate(hoeken):
        for p2 in hoeken[i_ + 1:]:
            if sum(1 for k_ in range(3) if abs(p1[k_] - p2[k_]) > 1) != 1:
                continue
            r = bmesh.ops.create_cone(bm, cap_ends=True, segments=12, radius1=3.0, radius2=3.0, depth=(p2 - p1).length)
            rot_ = (p2 - p1).normalized().to_track_quat("Z", "Y").to_matrix().to_4x4()
            bmesh.ops.transform(bm, matrix=Matrix.Translation((p1 + p2) / 2) @ rot_, verts=r["verts"])
    me = bpy.data.meshes.new("Bed 256 mm")
    bm.to_mesh(me)
    bm.free()
    bed = bpy.data.objects.new("Bed 256 mm", me)
    s.collection.objects.link(bed)
    bed.color = srgb("FF3030")
    bed.hide_select = True
    for o in s.objects:
        o.select_set(False)
    s.view_layers[0].objects.active = None
    log(f"KORT paard {film['metingen']['paard_mm']} mm, {len(ob.data.polygons)} vlakken")
    return ob, bed


def kijk2():
    venster, gebied = gebied_3d()
    with bpy.context.temp_override(window=venster, area=gebied):
        bpy.ops.screen.screen_full_area()
    venster, gebied = gebied_3d()
    sp = gebied.spaces.active
    sp.shading.type, sp.shading.light, sp.shading.color_type = "SOLID", "STUDIO", "OBJECT"
    sp.shading.show_cavity = True
    sp.shading.cavity_type = "BOTH"
    sp.shading.cavity_valley_factor = 2.5
    sp.shading.curvature_valley_factor = 2.0
    sp.shading.show_shadows = False
    sp.clip_start, sp.clip_end = 0.5, 100000
    ov = sp.overlay
    ov.show_floor, ov.show_axis_x, ov.show_axis_y, ov.show_cursor = True, False, False, False
    ov.show_stats = False
    sp.show_region_header = True
    sp.show_region_tool_header = False
    sp.show_region_toolbar = False
    sp.show_region_ui = False
    pr = bpy.context.preferences
    pr.view.ui_scale = UI
    pr.system.use_region_overlap = False
    pr.view.show_tooltips = False
    pr.view.smooth_view = 0
    pr.inputs.use_zoom_to_mouse = False


def schot(naam):
    """Alleen met CC_PROEF: een PNG van het hele scherm, om plekken te vinden (niet in de film)."""
    if os.environ.get("CC_PROEF"):
        s = K["sct"] or mss.mss()
        g = s.grab(s.monitors[0])
        mss.tools.to_png(g.rgb, g.size, output=os.path.join(MAP, f"proef-{naam}.png"))


def vensters():
    root = D.screen().root
    uit = []
    for c in root.query_tree().children:
        try:
            naam = c.get_wm_name() or ""
            geo = c.get_geometry()
            uit.append((c, str(naam), geo.x, geo.y, geo.width, geo.height))
        except Exception:  # noqa: BLE001
            pass
    return uit


def bestand_venster():
    """Het venster van de bestandskiezer staat onder Xvfb ook zonder vensterbeheer: zelfde vaste plek als Preferences."""
    for c, naam, *_ in vensters():
        if naam and naam not in ("Preferences",) and ("File" in naam or "Install" in naam or "Disk" in naam):
            c.configure(x=0, y=PREF_Y, width=1080, height=PREF_H)
            D.sync()
            return naam
    return None


def ikoon_rechts(y, x_van=700, x_tot=1075):
    """Het menu-ikoon (pijltje) rechts op de rij van het zoekveld: de meest rechtse lichte vlek op die rij."""
    import numpy as np
    s = K["sct"] or mss.mss()
    g = s.grab(s.monitors[0])
    arr = np.frombuffer(g.raw, np.uint8).reshape(g.height, g.width, 4)[y - 14:y + 14, x_van:x_tot, :3].mean(axis=2)
    kol = np.where((arr > 150).sum(axis=0) >= 2)[0]
    if len(kol) == 0:
        return None
    rechts = kol.max()
    groep = kol[kol >= rechts - 30]
    return int(x_van + (groep.min() + groep.max()) // 2), y


def ocr_bevat(stuk, vak):
    """Plek van het eerste woord dat `stuk` bevat (bestandsnamen met _ en - komen als één woord uit tesseract)."""
    import numpy as np
    s = K["sct"] or mss.mss()
    g = s.grab(s.monitors[0])
    x0, y0, b, h = vak
    arr = np.frombuffer(g.raw, np.uint8).reshape(g.height, g.width, 4)[y0:y0 + h, x0:x0 + b, :3].mean(axis=2)
    pgm = np.where(arr > OCR["g"], 0, 255).astype(np.uint8)
    with open("/tmp/r42_ocr_b.pgm", "wb") as f_:
        f_.write(f"P5 {pgm.shape[1]} {pgm.shape[0]} 255\n".encode() + pgm.tobytes())
    r = subprocess.run(["tesseract", "/tmp/r42_ocr_b.pgm", "stdout", "--psm", "11", "tsv"], capture_output=True, text=True)
    alle = []
    for regel in r.stdout.splitlines()[1:]:
        d = regel.split("\t")
        if len(d) == 12 and d[11].strip():
            alle.append(d[11].strip())
            if stuk in d[11].lower():
                return x0 + int(d[6]) + int(d[8]) // 2, y0 + int(d[7]) + int(d[9]) // 2
    log(f"KORT ocr_bevat niet gevonden {stuk!r}: {' '.join(alle)[:300]}")
    return None


def opzet():
    log(f"Blender {bpy.app.version_string}")
    pr = bpy.context.preferences
    pr.system.use_online_access = True
    pr.inputs.use_mouse_continuous = False
    yield 0.5
    paard, bed = laad_paard()
    kijk2()
    yield 0.8
    return paard, bed


def stop(reden):
    film["metingen"]["fout"] = reden
    einde_opname()
    with open(os.path.join(MAP, "film.json"), "w") as f:
        json.dump(film, f, indent=1)
    bpy.ops.wm.quit_blender()


def verloop():
    paard, bed = yield from opzet()
    sc = bpy.context.scene
    w = rect("WINDOW")
    xzet(w[0] + int(w[2] * 0.6), 600)
    yield 0.8
    rot0 = Quaternion((0, 0, 1), math.radians(12)) @ Quaternion((1, 0, 0), math.radians(78))
    midden = Vector((0, 0, HOOGTE * 0.5))
    zet_weergave_q(rot0, midden.copy(), 900.0)
    _, gebied = gebied_3d()
    rv = gebied.spaces.active.region_3d
    for _ in range(4):   # paard in het bovenste deel, boven het venster Preferences (zoals regisseur-40)
        teken()
        q = scherm_punt(tuple(midden))
        m_ = maat_px(midden)
        if not q or m_ < 5:
            break
        rv.view_location = rv.view_location - (rv.view_rotation @ Vector((0, 1, 0))) * (q[1] - 420) * 30.0 / m_
        yield 0.1
    teken()
    begin_opname()
    # ---------------- A: Edit > Preferences > Get Extensions > menu > Install from Disk > zip > Install from Disk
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
    yield 1.4
    teken()
    schot("1-get")
    OCR["g"] = 110
    zq = ocr("Search Extensions", vak=pref_vak()) or (500, PREF_Y + 32)
    film["metingen"]["zoekveld"] = zq
    m = ikoon_rechts(zq[1])
    if os.environ.get("CC_MENU_X"):
        m = (int(os.environ["CC_MENU_X"]), zq[1])
    film["metingen"]["menu_ikoon"] = m
    log(f"KORT zoekveld {zq} menu {m} vensters {[(v[1], v[2], v[3], v[4], v[5]) for v in vensters()]}")
    if not m:
        film["vangnet"].append("menu-ikoon")
        stop("geen menu-ikoon")
        yield None
    yield from naar(*m, 0.4)
    yield 0.15
    klik()
    deel("A_menu")
    yield 0.5
    teken()
    schot("2-menu")
    OCR["g"] = 150
    q = ocr("Install from Disk", vak=[0, max(0, PREF_Y - 400), 1080, PREF_H + 400])
    if not q:
        OCR["g"] = 110
        q = ocr("Install from Disk", vak=[0, max(0, PREF_Y - 400), 1080, PREF_H + 400])
    if not q:
        film["vangnet"].append("Install from Disk")
        stop("geen Install from Disk")
        yield None
    yield from naar(*q, 0.35)
    yield 0.12
    klik()
    deel("A_disk")
    yield 3.0 / FPS
    for _ in range(15):
        nm = bestand_venster()
        if nm:
            film["metingen"]["bestand_venster"] = nm
            break
        yield 1.0 / FPS
    else:
        film["vangnet"].append("bestandsvenster")
    for v in bpy.context.window_manager.windows:   # zijbalk van de bestandskiezer dicht (zoals T), lijst breder
        for ar in v.screen.areas:
            if ar.type == "FILE_BROWSER":
                ar.spaces.active.show_region_toolbar = False
                film["metingen"]["bestand_zijbalk_dicht"] = True
    yield 0.6
    teken()
    schot("3-bestand")
    log(f"KORT vensters {[(v[1], v[2], v[3], v[4], v[5]) for v in vensters()]}")
    OCR["g"] = 150
    q = ocr_bevat("click_cu", [0, PREF_Y + 100, 1080, PREF_H - 300])
    if not q:
        OCR["g"] = 110
        q = ocr_bevat("click_cu", [0, PREF_Y + 100, 1080, PREF_H - 300])
    if not q:
        film["vangnet"].append("zip in de lijst")
        stop("geen zip")
        yield None
    yield from naar(q[0] - 60, q[1], 0.45)
    yield 0.12
    klik()
    deel("A_zip")
    yield 0.5
    teken()
    schot("4-zip")
    q = None
    for g_ in (150, 110, 190):
        OCR["g"] = g_
        q = ocr("Install from Disk", vak=[0, PREF_Y + PREF_H // 2, 1080, PREF_H // 2])
        if q:
            break
    if not q:
        film["vangnet"].append("knop Install from Disk")
        stop("geen knop Install from Disk")
        yield None
    yield from naar(*q, 0.4)
    yield 0.15
    klik()
    deel("A_install")
    for _ in range(int(15 * FPS)):
        if hasattr(sc, "click_cuts_lite"):
            break
        yield 1.0 / FPS
    if not hasattr(sc, "click_cuts_lite"):
        film["vangnet"].append("installatie")
        film["metingen"]["fout"] = "Lite niet geladen"
    import addon_utils
    film["metingen"]["versie"] = [m_.bl_info.get("version") for m_ in addon_utils.modules() if "click_cuts_lite" in m_.__name__]
    deel("A_klaar")
    yield 0.4
    teken()
    schot("5-klaar")
    OCR["g"] = 110
    q = ocr("Click Cuts Lite", vak=[300, PREF_Y + 60, 780, PREF_H - 60])
    film["metingen"]["rij_lite"] = q
    if q:
        yield from naar(q[0] + 30, q[1] + 6, 0.4)
    yield 1.6
    deel("A_eind")
    # ---------------- knip (valt weg in de montage): Preferences dicht, zijbalk open op het tabblad Cut
    for v in list(bpy.context.window_manager.windows)[1:]:
        with bpy.context.temp_override(window=v):
            bpy.ops.wm.window_close()
    yield 0.3
    OCR["g"] = 165
    sc.click_cuts_lite.materiaal = "PLA"
    _, gebied = gebied_3d()
    gebied.spaces.active.show_region_ui = True
    yield 0.3
    for _ in range(14):
        if tabblad():
            break
        yield 0.3
    yield 0.3
    yield from sleep_zijbalk(PANEEL)
    w = rect("WINDOW")
    midden_b = Vector((0, 0, float(os.environ.get("CC_MID_Z", "150"))))
    zet_weergave_q(rot0, midden_b.copy(), 900.0)
    _, gebied = gebied_3d()
    rv = gebied.spaces.active.region_3d
    doel_px = float(os.environ.get("CC_B_PX", "470"))     # 300 mm rond het midden zo breed op het scherm
    for _ in range(6):   # paard en kader groot en midden in de weergave (links van de zijbalk)
        teken()
        m_ = maat_px(midden_b, 300.0)
        if m_ > 5:
            rv.view_distance *= m_ / doel_px
        teken()
        q = scherm_punt(tuple(midden_b))
        m_ = maat_px(midden_b, 300.0)
        if not q or m_ < 5:
            break
        mm_px = 300.0 / m_
        rechts = rv.view_rotation @ Vector((1, 0, 0))
        op_ = rv.view_rotation @ Vector((0, 1, 0))
        rv.view_location = rv.view_location + rechts * (q[0] - (w[0] + w[2] // 2)) * mm_px \
            - op_ * (q[1] - int(os.environ.get("CC_B_Y", "1000"))) * mm_px
        yield 0.05
    film["metingen"]["b_weergave"] = [round(rv.view_distance), scherm_punt(tuple(midden_b)), round(maat_px(midden_b, 300.0))]
    midden_x = w[0] + w[2] // 2
    xzet(midden_x + 140, w[1] + int(w[3] * 0.80))
    yield 0.6
    teken()
    schot("6-b")
    # ---------------- B: paard steekt boven het rode kader uit, draai, klik, Add cut, Cut with pins
    deel("B_start")
    yield 0.6
    yield from sleep_middel(int(os.environ.get("CC_DRAAI", "70")), 0, 1.0)
    deel("B_draai")
    p = scherm_punt((0, 0, HOOGTE * 0.5)) or (midden_x, 1000)
    yield from naar(p[0] + 25, p[1] + 10)
    yield 0.08
    klik()
    deel("B_kies")
    yield 0.25
    if not paard.select_get():
        film["vangnet"].append("paard")
        paard.select_set(True)
        bpy.context.view_layer.objects.active = paard
    teken()
    yield 0.2
    yield from druk("Make watertight copy")
    yield 2.0 / FPS
    act = bpy.context.view_layer.objects.active
    film["metingen"]["dicht"] = act.name if act else None
    film["metingen"]["dicht_pogingen"] = sc.get("ccl_dicht_pogingen")
    if not (act and act.name.endswith("_watertight")):
        film["vangnet"].append("make watertight")
    deel("B_dicht")
    yield 0.9
    teken()
    yield from druk("Add cut")
    yield 0.3
    p_ = bpy.data.objects.get("Click Cuts Lite cut")
    film["metingen"]["plaat"] = bool(p_)
    if not p_:
        film["vangnet"].append("add cut")
    deel("B_plaat")
    yield 1.0
    teken()
    yield from druk("Cut with pins")
    yield 2.0 / FPS
    stukken = [o for o in sc.objects if o.get("ccl_deel")]
    film["metingen"]["delen"] = len(stukken)
    film["metingen"]["deel_mm"] = [[round(v, 1) for v in o.dimensions] for o in stukken]
    film["metingen"]["pennen"] = sum(int(o["ccl_pennen"]) for o in sc.objects if o.get("ccl_pennen"))
    film["metingen"]["pen_d"] = [o.get("ccl_pen_d") for o in sc.objects if o.get("ccl_pennen")]
    film["metingen"]["uitslag"] = sc.click_cuts_lite.uitslag
    film["metingen"]["speling"] = round(sc.click_cuts_lite.speling_mm, 2)
    if len(stukken) != 2:
        film["vangnet"].append("cut with pins")
    deel("B_uitslag")
    teken()
    q = ocr("pins of", laatste=True)
    if q:
        yield from naar(q[0] + 40, q[1] + 4, 0.4)
    yield 1.6
    # deel 2 (boven) echt verplaatsen zoals een gebruiker: klik erop, G X -290 Enter, G Z -<snedehoogte> Enter
    deel2 = next((o for o in sc.objects if o.get("ccl_deel") == 2), None)
    if deel2 is not None:
        hoeken = [deel2.matrix_world @ Vector(c) for c in deel2.bound_box]
        mid2 = sum(hoeken, Vector()) / 8
        laag2 = min(h.z for h in hoeken)
        teken()
        q = scherm_punt(tuple(mid2 + Vector((0, 0, 20))))
        if q:
            yield from naar(*q, 0.4)
            yield 0.1
            klik()
            yield 0.25
        act = bpy.context.view_layer.objects.active
        film["metingen"]["actief_deel2"] = act.name if act else None
        if act is not deel2 or not deel2.select_get():
            film["vangnet"].append("klik deel 2")
        deel("B_g")
        for toets, tekst in (("x", os.environ.get("CC_GX", "-240")), ("z", f"-{laag2:.0f}")):
            xtoets("g")
            yield 0.2
            xtoets(toets)
            yield 0.2
            for ch in tekst:
                xtoets({"-": "minus", ".": "period"}.get(ch, ch))
                yield 0.09
            yield 0.15
            xtoets("Return")
            yield 0.35
        film["metingen"]["deel2_plek"] = [round(v, 1) for v in deel2.location]
        film["metingen"]["deel2_laag"] = round(min((deel2.matrix_world @ Vector(c)).z for c in deel2.bound_box), 1)
        deel("B_verplaatst")
        gx = float(os.environ.get("CC_GX", "-240"))
        yield from naar(w[0] + int(w[2] * 0.5), w[1] + int(w[3] * 0.45), 0.3)
        yield from wiel(False, int(os.environ.get("CC_WIEL", "3")))
        yield 0.15
        yield from naar_midden(Vector((gx / 2 + 15, 0, 85)), 0.5)   # echte schuif: beide delen midden in beeld
        teken()
        film["metingen"]["na_schuif"] = [scherm_punt((gx / 2 + 15, 0, 85)), rect("WINDOW")]
        yield 0.5
    else:
        film["vangnet"].append("geen deel 2")
    deel("B_draai2")
    yield from naar(midden_x - 60, w[1] + int(w[3] * 0.55), 0.35)
    yield from sleep_middel(-int(os.environ.get("CC_DRAAI2", "130")), 0, 1.4)
    yield 0.8
    deel("eind")
    einde_opname()
    with open(os.path.join(MAP, "film.json"), "w") as f:
        json.dump(film, f, indent=1)
    log(f"KORT klaar {json.dumps(film['metingen'])[:900]} vangnet {film['vangnet']}")
    bpy.ops.wm.quit_blender()
    yield None


def zet_weergave_q(rot, midden, afstand):
    _, gebied = gebied_3d()
    rv = gebied.spaces.active.region_3d
    rv.view_perspective = "PERSP"
    rv.view_rotation = rot
    rv.view_location = midden
    rv.view_distance = afstand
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
