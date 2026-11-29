"""Short Click Joints Pro "Mixamo-rig naar printbare actiefiguur" (regisseur-38, issue #543, Regisseur 29 nov 2026),
zonder stem, tekst in beeld. Motor van regisseur-34/pro_stl.py: echte Blender 5.3 met interface onder Xvfb 1080x1920,
beeld voor beeld op een klok van 1/30 s, echte X-muis, toetsen en kliks (XTest), scherm met mss.
Figuur: de robot van Dortus (../studio/figuur_robot.py, eigen werk), rig met Mixamo-botnamen (mixamorig:Hips ...).
Vóór de opname schrijft dit script hem als FBX weg; in beeld: File > Import > FBX met de muis, dubbelklik op robot.fbx,
botnamen in beeld, klik op de figuur, Figure from rig, muis langs de lijst, Exploded view, inzoomen op de heup.
Mist iets: in film.json onder vangnet (dan niet aanbieden).
    blender --gpu-backend opengl -p 0 0 1080 1920 start.blend --python mixamo.py -- <map> <pro zip> <studio-map>"""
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
MAP, ZIP, STUDIO = a[0], a[1], a[2]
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
    print(f"[pro38] {t}", flush=True)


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
    # Proef 2 (29 nov): vóór de opname telt K["n"] niet door, dan bleef de haak van glij op 1/N van de weg hangen en
    # viel de klik op File naast het menu (vangnet "menu Import"). Zonder opname dus in kleine stapjes zelf schuiven.
    if not K["rec"]:
        x0, y0 = MUIS["x"], MUIS["y"]
        for i in range(1, 9):
            e = zacht5(i / 8)
            xzet(x0 + (x - x0) * e, y0 + (y - y0) * e)
            yield 0.03
        yield 0.15
        return
    yield glij(x, y, duur, boog)


def klik(k=1):
    xknop(k, True)
    xknop(k, False)
    film["kliks"].append(round(tijd(), 3))


def wiel(omhoog, keer, beelden=2):
    for _ in range(keer):
        klik(4 if omhoog else 5)
        film["kliks"].pop()
        yield 1.0 / FPS * beelden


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
    with open("/tmp/pro38_ocr_v.pgm", "wb") as f_:
        f_.write(f"P5 {pgm.shape[1]} {pgm.shape[0]} 255\n".encode() + pgm.tobytes())
    r = subprocess.run(["tesseract", "/tmp/pro38_ocr_v.pgm", "stdout", "--psm", "11", "tsv"], capture_output=True,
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
    sp.clip_start, sp.clip_end = 0.5 * EMM["u"], 100000 * EMM["u"]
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
    mm = mm * EMM["u"]   # millimeters naar Blender-eenheden (scène in meters na proef 3)
    a_ = scherm_punt(tuple(Vector(p) - rechts * mm / 2))
    b_ = scherm_punt(tuple(Vector(p) + rechts * mm / 2))
    return math.hypot(b_[0] - a_[0], b_[1] - a_[1]) if a_ and b_ else 0.0


RICHTING = {"zoom": 1}
EMM = {"u": 1.0}   # Blender-eenheden per millimeter in de scène waarin de koper importeert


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


# ---------------------------------------------------------------- regisseur-38: figuur met Mixamo-rig als FBX
FIGMAP = os.environ.get("CJ_FIGMAP", "/tmp/fig")
FBX = os.path.join(FIGMAP, "robot.fbx")
PUNTEN = {}


def teken():
    """Zonder de oranje objectkleur van regisseur-34: de robot houdt zijn eigen kleuren (materialen)."""
    herteken()
    venster = bpy.context.window_manager.windows[0]
    try:
        with bpy.context.temp_override(window=venster, screen=venster.screen):
            bpy.ops.wm.redraw_timer(type="DRAW_WIN_SWAP", iterations=1)
    except Exception as f:  # noqa: BLE001
        log(f"KORT redraw {f}")


def huid_gewichten(arm, fig):
    """Elk hoekpunt helemaal aan het dichtstbijzijnde bot (afstand tot het botstuk kop-staart), zoals een eenvoudige
    huid. Zonder gewichten schrijft de FBX geen huid weg en ziet de ingebouwde FBX-lezer geen band met de rig."""
    from mathutils.geometry import intersect_point_line
    mw = fig.matrix_world
    botten = [(b.name, arm.matrix_world @ b.head_local, arm.matrix_world @ b.tail_local) for b in arm.data.bones
              if b.use_deform]
    groepen = {g.name: g for g in fig.vertex_groups}
    per = {}
    for v in fig.data.vertices:
        p = mw @ v.co
        best, bd = None, 1e30
        for naam, kop, staart in botten:
            q, t = intersect_point_line(p, kop, staart)
            q = kop if t < 0 else staart if t > 1 else q
            d = (p - q).length_squared
            if d < bd:
                best, bd = naam, d
        per.setdefault(best, []).append(v.index)
    for naam, idx in per.items():
        if naam in groepen:
            groepen[naam].add(idx, 1.0, "REPLACE")


def maak_fbx():
    """Vóór de opname: de robot van de studio (figuur_robot.py, eigen werk, rig met Mixamo-namen mixamorig:...) als
    FBX wegschrijven, zoals een koper een figuur met Mixamo-rig als FBX heeft. Daarna de scène leeg."""
    sys.path.insert(0, STUDIO)
    import figuur_laden as FL  # noqa: F401
    import figuur_robot as R
    arm, fig, p = R.laad_robot(220.0)
    PUNTEN.update({k: [round(c, 2) for c in v] for k, v in p.items()})
    arm.name = "Armature"
    fig.name = "Robot"
    # Proef 3 (29 nov): een echte Mixamo-download is een huid met Armature-modifier en gewichten. Zonder huid laat de
    # ingebouwde FBX-lezer van 5.3 de band met de rig weg en ziet Pro geen rig. Dus koppelen zoals Blender dat doet
    # (Ctrl P > With Envelope Weights): modifier plus gewichten, de figuur blijft staan zoals hij staat.
    for o in bpy.context.view_layer.objects:
        o.select_set(o in (arm, fig))
    bpy.context.view_layer.objects.active = arm
    bpy.ops.object.parent_set(type="ARMATURE_NAME")   # Ctrl P > With Empty Groups: modifier plus een groep per bot
    huid_gewichten(arm, fig)
    film["metingen"]["huid"] = [m.type for m in fig.modifiers]
    namen = [b.name for b in arm.data.bones]
    film["metingen"]["botten"] = namen
    log(f"KORT rig {len(namen)} botten: {', '.join(namen)[:240]}")
    for o in bpy.context.view_layer.objects:
        o.select_set(o in (arm, fig))
    os.makedirs(FIGMAP, exist_ok=True)
    bpy.ops.export_scene.fbx(filepath=FBX, use_selection=True, add_leaf_bones=False, bake_anim=False,
                             object_types={"ARMATURE", "MESH"}, mesh_smooth_type="FACE")
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o)
    for m in list(bpy.data.meshes):
        if m.users == 0 and not m.use_fake_user:
            bpy.data.meshes.remove(m)
    for a_ in list(bpy.data.armatures):
        if a_.users == 0:
            bpy.data.armatures.remove(a_)
    for m in list(bpy.data.materials):   # de import maakt ze zelf weer uit de FBX
        bpy.data.materials.remove(m)
    film["metingen"]["fbx_kb"] = round(os.path.getsize(FBX) / 1024)
    # het bestand van de scène in dezelfde map: de bestandskiezer van File > Import opent daar
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(FIGMAP, "scene.blend"))
    log(f"KORT fbx {film['metingen']['fbx_kb']} kB in {FIGMAP}: {sorted(os.listdir(FIGMAP))}")


def na_import():
    """Wat er na de import in de scène staat; weergave van de materialen (Viewport Display) gelijk aan hun kleur."""
    bpy.context.view_layer.update()   # proef 3: de huid hangt onder de rig (schaal 0,001); matrix_world eerst bijwerken
    arm = next((o for o in bpy.context.scene.objects if o.type == "ARMATURE"), None)
    fig = next((o for o in bpy.context.scene.objects if o.type == "MESH"), None)
    for m in bpy.data.materials:
        if not m.node_tree:
            continue
        b = next((n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED"), None)
        if b is not None:
            m.diffuse_color = tuple(b.inputs["Base Color"].default_value)
    if arm is not None:
        arm.show_in_front = True
        arm.data.display_type = "STICK"
        arm.data.show_names = True
    return arm, fig


def kader(ob):
    pts = [ob.matrix_world @ Vector(c) for c in ob.bound_box]
    lo = Vector((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts)))
    hi = Vector((max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts)))
    return lo, hi


def opzet():
    log(f"Blender {bpy.app.version_string}")
    bpy.ops.extensions.package_install_files(filepath=ZIP, repo="user_default", enable_on_install=True)
    bpy.context.preferences.inputs.use_mouse_continuous = False
    bpy.context.preferences.view.filebrowser_display_type = "SCREEN"   # bestandskiezer in het venster zelf
    yield 0.5
    # Proef 3 (29 nov): eenheden vóór de export op millimeters, anders gaf de echte import via de bestandskiezer
    # (Apply Unit) de robot 1000 keer te klein (0,2 mm). Zo is de FBX in dezelfde eenheden als de scène waarin hij landt.
    s = bpy.context.scene
    s.unit_settings.system, s.unit_settings.scale_length, s.unit_settings.length_unit = "METRIC", 0.001, "MILLIMETERS"
    maak_fbx()
    # Daarna de scène terug op de gewone eenheden van Blender (meters), zoals bij een koper die een nieuwe scène opent:
    # File > Import > FBX gebruikt in 5.3 de ingebouwde FBX-lezer, die in meters inlaadt en de millimeterschaal van de
    # scène negeert (proef 3: robot 0,2 mm). In meters is de robot dan 0,22 m, voor Pro 220 mm.
    s.unit_settings.system, s.unit_settings.scale_length, s.unit_settings.length_unit = "METRIC", 1.0, "METERS"
    EMM["u"] = 1.0 / (s.unit_settings.scale_length * 1000.0)
    kijk()
    sp = gebied_3d()[1].spaces.active
    sp.shading.color_type = "MATERIAL"
    sp.overlay.show_text = True     # botnamen in beeld (zonder dit verbergt Blender ook die, regisseur-16)
    yield 0.8
    for _ in range(14):
        if tabblad():
            break
        yield 0.4
    yield 0.4
    yield from sleep_zijbalk(PANEEL)
    sc = bpy.context.scene
    sc.cursor.location = (0, 0, 0)
    sc.click_joints.uit_elkaar = False
    log(f"KORT paneel {rect('UI')} weergave {rect('WINDOW')}")


def importeer():
    """Echte import: File > Import > FBX (.fbx) met de muis, in de bestandskiezer dubbelklik op robot.fbx."""
    scherm = [0, 0, 1080, 1920]
    teken()
    q = ocr("File", vak=[0, 0, 1080, 80]) or ocr("fi", vak=[0, 0, 1080, 80])   # proef 1: tesseract leest "fi"
    if not q:
        film["vangnet"].append("menu File")
        return False
    yield from naar(*q, 0.45)
    yield 0.1
    klik()
    yield 0.35
    teken()
    q = ocr("Import", vak=scherm)
    if not q:
        film["vangnet"].append("menu Import")
        return False
    yield from naar(q[0], q[1], 0.35)
    yield 0.45
    teken()
    q = ocr("FBX", vak=scherm)
    if not q:
        film["vangnet"].append("menu FBX")
        return False
    yield from naar(q[0] - 30, MUIS["y"], 0.18, boog=0)   # eerst recht opzij, zoals in een submenu
    yield from naar(*q, 0.25)
    yield 0.1
    klik()
    yield 0.8
    teken()
    begin_opname()
    deel("start")
    q = ocr("robot.fbx", vak=scherm) or ocr("robot", vak=scherm)
    film["metingen"]["kiezer_bestand"] = q
    if not q:
        film["vangnet"].append("bestand robot.fbx")
        return False
    yield from op(1, 0.35)
    yield from naar(*q, 0.4)
    yield 0.12
    xknop(1, True)
    xknop(1, False)
    yield 3.0 / FPS
    xknop(1, True)
    xknop(1, False)
    film["kliks"].append(round(tijd(), 3))
    deel("dubbelklik")
    for _ in range(60):
        yield 1.0 / FPS
        if any(o.type == "ARMATURE" for o in bpy.context.scene.objects):
            break
    return any(o.type == "ARMATURE" for o in bpy.context.scene.objects)


def verloop():
    yield from opzet()
    sc = bpy.context.scene
    bpy.context.preferences.inputs.use_zoom_to_mouse = False
    w = rect("WINDOW")
    xzet(w[0] + int(w[2] * 0.62), w[1] + int(w[3] * 0.55))
    yield 0.6
    GROOT = int(os.environ.get("CJ_GROOT", "480"))   # ronde 2: 30 mm rond de heup (Daan #563 C4)
    ok = yield from importeer()
    if not K["rec"]:
        begin_opname()
        deel("start")
    if not ok:
        film["vangnet"].append("import")
        bpy.ops.import_scene.fbx(filepath=FBX)
    arm, fig = na_import()
    film["metingen"]["na_import"] = {o.name: [o.type, [round(v, 1) for v in o.dimensions], [round(v, 3) for v in o.scale]]
                                    for o in sc.objects}
    if fig is None or arm is None:
        film["vangnet"].append("geen figuur na import")
        raise RuntimeError("geen figuur na import")
    lo, hi = kader(fig)
    midden = (lo + hi) / 2
    hoogte = hi.z - lo.z
    film["metingen"]["figuur_mm"] = [round(v / EMM["u"], 1) for v in (hi - lo)]
    for o in sc.objects:
        o.select_set(False)
    sc.view_layers[0].objects.active = None
    # weergave: Blender zet na een import de weergave niet zelf; de hand draait meteen naar de figuur (schuin voor)
    zet_weergave(-24, 80, midden + Vector((0, 0, hoogte * 0.02)), hoogte * 1.45)   # proef 1: 2,15 was te klein
    yield 0.2
    yield from sleep_middel(-90, 0, 0.5)
    rv = gebied_3d()[1].spaces.active.region_3d
    van = rv.view_rotation.copy()
    doel = Quaternion((0, 0, 1), math.radians(-12)) @ Quaternion((1, 0, 0), math.radians(82))
    yield anim(0.35, lambda e: setattr(rv, "view_rotation", van.slerp(doel, e)))
    yield 0.4
    # stap 2: de botnamen: de muis wijst een paar namen aan (mixamorig:LeftArm, ...)
    yield from op(2, 0.1)
    sch = scherm_punt(tuple(Vector(PUNTEN.get("l-shoulder", (30, 0, 175))) * (hoogte / 220.0)
                           + Vector((0, 0, lo.z))))
    if sch:
        yield from naar(sch[0] + 30, sch[1] + 10, 0.5)
        yield 0.6
    kn = scherm_punt(tuple(Vector(PUNTEN.get("l-knee", (18.5, -1, 57))) * (hoogte / 220.0) + Vector((0, 0, lo.z))))
    if kn:
        yield from naar(kn[0] + 30, kn[1] + 10, 0.5)
    # stap 3: figuur aanklikken (borst), dan de knop Figure from rig
    yield from op(3, 0.2)
    borst = Vector((0, -14 * EMM["u"], lo.z + hoogte * 0.66))
    act = yield from klik_op(borst, "figuur")
    if act is None or act.type != "MESH":
        film["vangnet"].append("figuur kiezen")
    yield 0.35
    teken()
    arm.data.show_names = False
    q = yield from druk("Figure from rig")
    sync("Figure from rig", 3)
    t0 = time.time()
    while not any(o.get("cj_figuur") and o.get("cj_deel") for o in sc.objects) and time.time() - t0 < 90:
        yield 1.0 / FPS
    arm.hide_set(True)
    delen_fig = [o for o in sc.objects if o.get("cj_figuur") and o.type == "MESH"]
    film["metingen"]["delen"] = len(delen_fig)
    try:
        F = __import__("bl_ext.user_default.click_joints.betaald.figuur", fromlist=["figuur"])
        lijst = F.figuur_gewrichten(sc.objects, fig.name)
        film["metingen"]["gewrichten"] = len(lijst)
        film["metingen"]["regels"] = [F.regel(r) for r in lijst]
        film["metingen"]["samenvatting"] = F.samenvatting(lijst)
    except Exception as f:  # noqa: BLE001
        film["metingen"]["lijst_fout"] = repr(f)
        lijst = []
    log(f"KORT figure from rig: {len(delen_fig)} delen, {film['metingen'].get('regels')}")
    if len(delen_fig) < 6:
        film["vangnet"].append("figure from rig")
    # proef 3 (29 nov 19:30): het grootste deel kon een verborgen tussendeel zijn; dan was er geen actief object
    # ("Mesh: select a mesh") en geen lijst. Nu een zichtbaar deel, ook geselecteerd, zoals na een klik.
    zichtbaar = [o for o in delen_fig if o.visible_get()]
    if zichtbaar:
        for o in sc.objects:
            o.select_set(False)
        act = max(zichtbaar, key=lambda o: len(o.data.vertices))
        act.select_set(True)
        bpy.context.view_layer.objects.active = act
        film["metingen"]["actief_na_rig"] = act.name
    else:
        film["vangnet"].append("geen zichtbaar deel")
    teken()
    # stap 4 (ronde 2, Daan #563 C2): snel naar de lijst (1 tik per beeld), 1,1 s stil zodat de montage hem groot
    # kan uitsnijden (film["lijst_inzet"]), en snel weer terug naar boven (Exploded view).
    yield from op(4, 0.0)
    u = rect("UI")
    yield from naar(u[0] + int(u[2] * 0.55), u[1] + int(u[3] * 0.6), 0.25)
    gescrold = 0
    eerste = None
    for _ in range(8):
        yield from wiel(False, 4, 1)
        gescrold += 4
        teken()
        eerste = ocr(f"{len(lijst)} joints")
        if eerste and eerste[1] < u[1] + u[3] * 0.5:
            break
    film["metingen"]["lijst_ocr"] = eerste
    film["metingen"]["gescrold"] = gescrold
    if eerste:
        t_in = tijd()
        yield from naar(eerste[0] - 40, eerste[1] + 22 * max(1, len(lijst)), 0.4)
        yield 0.9
        film["lijst_inzet"] = [round(t_in, 3), round(tijd(), 3),
                               [u[0], max(0, eerste[1] - 36), u[2], 44 * max(1, len(lijst)) + 84]]
    else:
        film["vangnet"].append("lijst")
    yield from wiel(True, gescrold + 4, 1)
    teken()
    # stap 5 (Daan #563 C3 en C4): eerst de heup naar het midden en met het wiel dichtbij (30 mm op ±480 px), dan
    # Exploded view: dan zie je het been echt loskomen en de kogel in de kom. Pro schuift deel B langs de lidas
    # (3 x kogelstraal, bij de heup ±16 mm, GEZIEN lokaal 29 nov); over het hele figuur zag je dat niet (Daan A3).
    yield from op(5, 0.0)
    heup = Vector(PUNTEN.get("l-upper-leg", (17, 0, 116))) * (hoogte / 220.0) + Vector((0, 0, lo.z))
    film["metingen"]["heup"] = [round(v / EMM["u"], 1) for v in heup]
    doelpunt = heup - Vector((0, 0, 8 * EMM["u"]))
    w = rect("WINDOW")
    yield from naar_midden(doelpunt, 0.45)
    w = rect("WINDOW")
    yield from naar(w[0] + w[2] // 2 + 20, w[1] + int(w[3] * 0.55), 0.25)
    zoomspoor = []
    for _ in range(24):
        teken()
        m = maat_px(doelpunt, 30.0)
        zoomspoor.append(round(m))
        if m >= GROOT * 0.92:
            break
        klik(4)
        film["kliks"].pop()
        yield 3.0 / FPS
    film["metingen"]["wielzoom"] = zoomspoor
    yield 0.25
    teken()
    yield from druk("Exploded view")
    deel("uiteen")
    yield 0.3
    film["metingen"]["uit_elkaar"] = bool(sc.click_joints.uit_elkaar)
    if not sc.click_joints.uit_elkaar:
        film["vangnet"].append("exploded view")
    teken()
    q = scherm_punt(tuple(doelpunt))
    w = rect("WINDOW")
    yield from naar(w[0] + int(w[2] * 0.7), w[1] + int(w[3] * 0.62), 0.45)
    # stap 6 (Daan #563 C1): N verbergt de zijbalk, de weergave vult de hele breedte; de hand draait rustig om de heup
    yield from op(6, 0.0)
    xtoets("n")
    deel("vol")
    yield 0.35
    teken()
    film["metingen"]["breedte_na_n"] = rect("WINDOW")[2]
    film["metingen"]["heup_px_na_n"] = round(maat_px(doelpunt, 30.0))
    w = rect("WINDOW")
    yield from naar(w[0] + int(w[2] * 0.62), w[1] + int(w[3] * 0.6), 0.3)
    yield from sleep_middel(150, -10, 1.6)
    yield 0.3
    yield from sleep_middel(-90, 0, 1.2)
    alle = [o for o in sc.objects if o.get("cj_figuur") and o.type == "MESH" and o.visible_get()]
    pts = [o.matrix_world @ Vector(c) for o in alle for c in o.bound_box] or [midden]
    m2 = sum(pts, Vector()) / len(pts)
    film["metingen"]["m2"] = [round(v / EMM["u"], 1) for v in m2]
    if TIJDEN:
        yield from wacht(TIJDEN["lengte"] + 0.2, "eind")
    else:
        yield 2.5
    deel("eind")
    einde_opname()
    with open(os.path.join(MAP, "film.json"), "w") as f:
        json.dump(film, f, indent=1)
    log(f"KORT klaar {json.dumps(film['metingen'])[:900]} vangnet {film['vangnet']}")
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
