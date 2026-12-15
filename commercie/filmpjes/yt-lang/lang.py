"""yt-lang (11 dec 2026): lange YouTube-tutorial, eerst de gratis Click Joints (zin 5 tot 12), dan Pro 1.2.21 op AvatarSample_D.
    blender ... --python lang.py -- <map> <pro.zip> <glb> <gratis.zip>
Oorspronkelijk: Lange YouTube-video 'VRoid avatar to poseable 3D print, step by step' (issue #1075, Regisseur 7 dec 2026).
Gebouwd op regisseur-32/cuts_lang.py (zelfde klok, echte X-muis, OCR). Click Joints Pro 1.2.16 op AvatarSample_D (CC0).
De VRM wordt echt ingeladen via File > Import > glTF 2.0 in het venster van Blender (Bone Dir: Temperance).
    blender --gpu-backend opengl -p 0 0 1920 1080 start.blend --python avatar_lang.py -- <map> <pro.zip> <glb>
Hieronder de oude kop van cuts_lang.py:

Echte Blender 5.3 met de gewone interface (bovenbalk, outliner, properties) onder Xvfb 1920x1080, Click Cuts 1.1.0
(main), het paard van het hoofdbeeld (Horse Statue 01, Poly Haven, CC0). Zelfde klok als cuts8.py (regisseur-31):
beeld voor beeld precies 1/30 s, echte X-muis en kliks (XTest), scherm met mss. Mist een klik, dan doet het script de
stap zelf en schrijft dat in film.json onder "vangnet". Uit: scherm-ruw.ts, muis.txt, film.json.
    blender --gpu-backend opengl -p 0 0 1920 1080 start.blend --python cuts_lang.py -- <map> <click_cuts.zip> <modelmap>"""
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
MAP, ZIP, GLB, GRATIS = a[0], a[1], a[2], a[3]   # ZIP = Pro, GRATIS = gratis Click Joints
os.makedirs(MAP, exist_ok=True)
HOOGTE = 520.0
UI = float(os.environ.get("CC_UI", "1.25"))
PANEEL = int(os.environ.get("CC_PANEEL", "440"))
FPS = 30
film = {"fps": FPS, "delen": {}, "kliks": [], "metingen": {}, "vangnet": [], "echt": True, "laat": []}
# Stem eerst (tijden_lang.py): elke stap wacht op zijn zin, zodat beeld en stem zonder knippen gelijk lopen.
TIJDEN = json.load(open(os.environ["CC_TIJDEN"])) if os.environ.get("CC_TIJDEN") else None
# yt-lang run 2: twee losse Blender-sessies (gratis, dan Pro) op één tijdlijn. Run 1 wisselde de extensie midden in de
# sessie en daarna vond de OCR geen enkele Pro-knop (vermoeden: paneel na de wissel kapot). Nu: CJ_DEEL=gratis neemt
# beeld 0 tot WISSEL_N op, CJ_DEEL=pro begint zijn klok op WISSEL_N; voeg.py plakt ze aan elkaar.
DEEL = os.environ.get("CJ_DEEL", "pro")
WISSEL_N = int(round((TIJDEN["zinnen"][11]["eind"] + 0.3) * 30)) if TIJDEN else 0
D = xdisplay.Display()
MUIS = {"x": 300, "y": 1100}
K = {"n": 0, "rec": False, "haken": [], "ff": None, "sct": None, "muis": None}


def log(t):
    print(f"[lang] {t}", flush=True)


# ---------------------------------------------------------------- echte X-invoer
def xzet(x, y):
    xtest.fake_input(D, X.MotionNotify, x=int(round(x)), y=int(round(y)))
    D.sync()
    MUIS["x"], MUIS["y"] = int(round(x)), int(round(y))
    K["anker"] = None   # op19: de rust-drift in stap() zette de muis elk beeld terug naar het oude anker, dus de Bend-sleep bewoog nooit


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
    K["n"] = WISSEL_N if DEEL == "pro" else 0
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


def wacht(doel, draai=False, label="", vaart=105):
    """Wacht tot filmtijd `doel`. Met draai: lange wachttijd vullen met rustig draaien (middelste knop, dan de hand
    terug zonder knop, zoals iemand die verder draait), alleen als de muis boven de weergave staat."""
    if tijd() > doel + 0.4:
        film["laat"].append([label, round(tijd() - doel, 2)])
    while tijd() < doel - 1.0 / FPS:
        rest = doel - tijd()
        if draai and rest > 1.7:
            w = rect("WINDOW")
            z = rect("UI")
            rechts = min(w[0] + w[2], z[0]) - 140
            if not (w[0] + 140 < MUIS["x"] < rechts - 220 and w[1] + 120 < MUIS["y"] < w[1] + w[3] - 120):
                yield from naar(w[0] + int(w[2] * 0.42), w[1] + int(w[3] * 0.55), 0.4)
                continue
            d = min(2.3, rest - 0.75)
            x0, y0 = MUIS["x"], MUIS["y"]
            yield from sleep_middel(int(vaart * d), int(6 * math.sin(tijd())), d)
            yield from naar(x0, y0, 0.35, boog=0.4)
            yield 0.12
        else:
            yield rest
            break


def op(zin, na=0.0, draai=False, vaart=105):
    """Wacht tot `na` s na het begin van zin `zin` (alleen met CC_TIJDEN)."""
    if TIJDEN:
        yield from wacht(TIJDEN["zinnen"][zin - 1]["begin"] + na, draai, f"zin {zin}+{na}", vaart)


def sync(naam, zin):
    """Noteer hoe ver na het begin van zin `zin` een echte klik viel (alleen met CC_TIJDEN), voor de controle."""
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


def raak_punt(ob, boven=0.0, n=300):
    """Schermpunt op ob waar een klik echt ob raakt: straal vanaf het oog door het punt, eerste object moet ob zijn.
    op15: het midden van het scheenbeen lag achter iets anders, de klik koos een ander object."""
    from bpy_extras.view3d_utils import location_3d_to_region_2d, region_2d_to_origin_3d, region_2d_to_vector_3d
    venster, gebied = gebied_3d()
    regio = next(r for r in gebied.regions if r.type == "WINDOW")
    rv = gebied.spaces.active.region_3d
    dg = bpy.context.evaluated_depsgraph_get()
    mw = ob.matrix_world
    vs = list(ob.data.vertices)
    ps = [mw @ v.co for v in vs[::max(1, len(vs) // n)]]
    if not ps:
        return None
    zmin = min(p.z for p in ps)
    zmax = max(p.z for p in ps)
    ps = [p for p in ps if p.z >= zmin + boven * (zmax - zmin)]
    mid = sum(ps, Vector()) / len(ps)
    ps.sort(key=lambda p: (p - mid).length)
    for p in ps:
        q = location_3d_to_region_2d(regio, rv, p)
        if q is None or not (5 < q.x < regio.width - 5 and 5 < q.y < regio.height - 5):
            continue
        o3 = region_2d_to_origin_3d(regio, rv, q)
        r3 = region_2d_to_vector_3d(regio, rv, q)
        hit, _, _, _, hob, _ = bpy.context.scene.ray_cast(dg, o3, r3)
        if hit and hob is not None and hob.name == ob.name:
            return int(venster.x + regio.x + q.x), int(venster.y + venster.height - (regio.y + q.y))
    return None


def lijkt(woord, doel):
    """OCR leest Blender-tekst soms net anders ("qitf" voor "gltf"): lange woorden mogen een beetje verschillen."""
    if woord == doel:
        return True
    if len(doel) < 4:
        return False
    import difflib
    return difflib.SequenceMatcher(None, woord, doel).ratio() >= 0.72


def ocr(tekst, vak=None, niet=None, laatste=False, groot=1):
    """Plek (x, y) op het X-scherm van `tekst` volgens tesseract (zoals regisseur-27), of None."""
    import numpy as np
    s = K["sct"] or mss.mss()
    g = s.grab(s.monitors[0])
    vak = vak or rect("UI")
    x0, y0, b, h = vak
    arr = np.frombuffer(g.raw, np.uint8).reshape(g.height, g.width, 4)[y0:y0 + h, x0:x0 + b, :3].mean(axis=2)
    if groot > 1:   # kleine tekst (outliner): eerst groter, dan leest tesseract "Fit" niet als "fiz" (op13)
        arr = np.repeat(np.repeat(arr, groot, axis=0), groot, axis=1)
    pgm = np.where(arr > 165, 0, 255).astype(np.uint8)
    with open(os.path.join(MAP, "ocr_v.pgm"), "wb") as f_:
        f_.write(f"P5 {pgm.shape[1]} {pgm.shape[0]} 255\n".encode() + pgm.tobytes())
    r = subprocess.run(["tesseract", os.path.join(MAP, "ocr_v.pgm"), "stdout", "--psm", "11", "tsv"], capture_output=True,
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
            if all(lijkt(ws[i + j][0], doel[j]) for j in range(len(doel))):
                if niet and i + len(doel) < len(ws) and ws[i + len(doel)][0] == niet:
                    continue
                s_ = ws[i:i + len(doel)]
                xa, xb = min(w[1] for w in s_), max(w[1] + w[3] for w in s_)
                ya, yb = min(w[2] for w in s_), max(w[2] + w[4] for w in s_)
                return x0 + (xa + xb) // 2 // groot, y0 + (ya + yb) // 2 // groot
    log(f"KORT ocr niet gevonden: {tekst!r} ({' '.join(w[0] for ws in regels.values() for w in ws)[:300]})")
    return None


def bend_rij(vak):
    """Plek van de schuif "Bend": precies het woord "bend", niet na "flip" (Flip bend), niet "bends", niet "bend up".
    op14 koos Flip bend, op15 "Bends 0° to 135°", op16 vond "Bend 0.00" niet als één regel."""
    import numpy as np
    s = K["sct"] or mss.mss()
    g = s.grab(s.monitors[0])
    x0, y0, b, h = vak
    arr = np.frombuffer(g.raw, np.uint8).reshape(g.height, g.width, 4)[y0:y0 + h, x0:x0 + b, :3].mean(axis=2)
    pgm = np.where(arr > 165, 0, 255).astype(np.uint8)
    with open(os.path.join(MAP, "ocr_v.pgm"), "wb") as f_:
        f_.write(f"P5 {pgm.shape[1]} {pgm.shape[0]} 255\n".encode() + pgm.tobytes())
    r = subprocess.run(["tesseract", os.path.join(MAP, "ocr_v.pgm"), "stdout", "--psm", "11", "tsv"], capture_output=True,
                       text=True)
    regels = {}
    for regel in r.stdout.splitlines()[1:]:
        d = regel.split("\t")
        if len(d) == 12 and d[11].strip():
            woord = d[11].strip().lower().strip(".,:;(){}[]'\"")
            regels.setdefault((d[2], d[3], d[4]), []).append((woord, int(d[6]), int(d[7]), int(d[8]), int(d[9])))
    kand = []
    for ws in regels.values():
        ws.sort(key=lambda w: w[1])
        for i, w in enumerate(ws):
            if w[0] != "bend":
                continue
            if i > 0 and ws[i - 1][0] == "flip":
                continue
            if i + 1 < len(ws) and ws[i + 1][0] in ("up", "to"):
                continue
            kand.append((x0 + w[1] + w[3] // 2, y0 + w[2] + w[4] // 2))
    film["metingen"]["bend_kandidaten"] = kand
    return max(kand, key=lambda p: p[1]) if kand else None


def srgb(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple((x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4) for x in c) + (1.0,)


def laad_paard():
    s = bpy.context.scene
    for o in list(s.objects):
        bpy.data.objects.remove(o)
    s.unit_settings.system, s.unit_settings.scale_length, s.unit_settings.length_unit = "METRIC", 0.001, "MILLIMETERS"
    naam = os.path.basename(MODEL.rstrip("/"))
    bpy.ops.import_scene.gltf(filepath=os.path.join(MODEL, f"{naam}_1k.gltf"))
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
    ob.color = srgb("E9DFCF")
    film["metingen"]["paard_mm"] = [round(v, 1) for v in (mx - mn)]
    # kader van het bed (256 mm, Bambu Lab A1): een draadkubus in de scène van de gebruiker, geen add-on-functie
    bpy.ops.mesh.primitive_cube_add(size=256.0, location=(0, 0, 128.0))
    bed = bpy.context.active_object
    bed.name = "A1 bed 256 mm"
    bed.display_type = "WIRE"
    bed.show_in_front = True
    bed.color = srgb("FFC94A")
    bed.hide_select = True
    for o in s.objects:
        o.select_set(False)
    s.view_layers[0].objects.active = None
    log(f"KORT paard {film['metingen']['paard_mm']} mm, {len(ob.data.polygons)} vlakken")
    return ob, bed


def zet_weergave(rot, midden, afstand):
    _, gebied = gebied_3d()
    rv = gebied.spaces.active.region_3d
    rv.view_perspective = "PERSP"
    rv.view_rotation = rot
    rv.view_location = midden
    rv.view_distance = afstand


def tabblad():
    venster, gebied = gebied_3d()
    ui = next(r for r in gebied.regions if r.type == "UI")
    if ui.active_panel_category == "Click Joints":
        return True
    x = venster.x + ui.x + ui.width - 8
    y = venster.y + venster.height - (ui.y + ui.height // 2)
    xzet(x, y)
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
        log(f"KORT zijbalk dx={dx}: {rect('UI')}")




def kijk():
    """Gewone Blender-indeling (bovenbalk, outliner, properties, tijdlijn): zoals iemands eigen pc."""
    venster, gebied = gebied_3d()
    sp = gebied.spaces.active
    sp.shading.type, sp.shading.light, sp.shading.color_type = "SOLID", "STUDIO", "OBJECT"
    sp.shading.show_cavity = True
    sp.shading.cavity_type = "WORLD"
    sp.shading.show_shadows = False
    sp.shading.wireframe_color_type = "OBJECT"
    sp.clip_start, sp.clip_end = 0.01, 1000   # Blender-standaard voor meter; 0,5 (uit de mm-scènes) knipte alles weg zodra we dichterbij dan 0,5 m kwamen (knie-kader op19 leeg)
    ov = sp.overlay
    ov.show_floor, ov.show_axis_x, ov.show_axis_y, ov.show_cursor = True, True, True, False
    ov.show_stats = False
    sp.show_region_header = True
    sp.show_region_tool_header = True
    sp.show_region_toolbar = True
    sp.show_region_ui = True
    pr = bpy.context.preferences
    pr.view.ui_scale = UI
    pr.system.use_region_overlap = False
    pr.view.show_tooltips = False
    pr.view.smooth_view = 0
    pr.inputs.use_zoom_to_mouse = True


def stukken():
    return [o for o in bpy.context.scene.objects if o.get("cj_deel") and o.visible_get()]


def kader(objs, duur=0.6, factor=1.0, rot=None):
    """Weergave schuift naar deze objecten, zoals een gebruiker met numpad . (View Selected) of het wiel."""
    _, gebied = gebied_3d()
    rv = gebied.spaces.active.region_3d
    pts = [o.matrix_world @ Vector(c) for o in objs for c in o.bound_box]
    if not pts:
        return 0.05
    mn = Vector([min(p[i] for p in pts) for i in range(3)])
    mx = Vector([max(p[i] for p in pts) for i in range(3)])
    mid = (mn + mx) / 2
    doel_d = max((mx - mn).length * 1.25 * factor, 0.04)   # deze scène is in meter (avatar 0,32 m); 40 gaf een leeg beeld (op14)
    van_loc, van_d, van_rot = rv.view_location.copy(), rv.view_distance, rv.view_rotation.copy()
    log(f"kader {[o.name for o in objs][:3]} van_d {van_d:.3f} doel_d {doel_d:.3f} mid {tuple(round(c, 3) for c in mid)} persp {rv.view_perspective}")

    def f(e):
        rv.view_location = van_loc.lerp(mid, e)
        rv.view_distance = van_d + (doel_d - van_d) * e
        if rot is not None:
            rv.view_rotation = van_rot.slerp(rot, e)
    return anim(duur, f)


def kies(ob, dx=0, dy=0):
    """Echte klik op het object; vangnet als de klik mist."""
    mw = ob.matrix_world
    import numpy as np
    co = np.array([tuple(mw @ v.co) for v in list(ob.data.vertices)[::max(1, len(ob.data.vertices) // 400)]])
    mid = co.mean(axis=0)
    beste = min(co, key=lambda p: (Vector(p) - Vector(mid)).length)
    q = raak_punt(ob) or scherm_punt(tuple(beste))
    film["metingen"].setdefault("kies_punt", {})[ob.name] = q
    if q:
        yield from naar(q[0] + dx, q[1] + dy)
        yield 0.1
        klik()
        yield 0.15
    if not ob.select_get() or bpy.context.view_layer.objects.active is not ob:
        film["vangnet"].append(f"kies {ob.name}")
        for o in bpy.context.selected_objects:
            o.select_set(False)
        ob.select_set(True)
        bpy.context.view_layer.objects.active = ob


def knop(tekst, vak=None, niet=None, laatste=False, scrol=0, stap=2):
    """Zoek de knop met OCR; scrol in het paneel als hij er (nog) niet staat (stap tikjes per keer). Geeft (x, y) of None."""
    teken()
    q = ocr(tekst, vak=vak, niet=niet, laatste=laatste)
    n = 0
    while q is None and n < abs(scrol):
        z = rect("UI")
        if abs(MUIS["x"] - (z[0] + z[2] // 2)) > 60 or not (z[1] < MUIS["y"] < z[1] + z[3]):
            yield from naar(z[0] + z[2] // 2, z[1] + int(z[3] * 0.5), 0.3)
        yield from wiel(scrol > 0, stap)
        yield 0.12 if stap <= 2 else 0.06
        teken()
        q = ocr(tekst, vak=vak, niet=niet, laatste=laatste)
        n += stap
    # gevonden maar tegen de onderrand (of bovenrand) van het paneel: nog wat verder scrollen, anders mist de klik
    # (r2 28 nov: Exploded view stond half onder de rand, klik viel ernaast)
    for _ in range(4):
        z = rect("UI")
        if q is None or not scrol or (z[1] + 60 < q[1] < z[1] + z[3] - 90):
            break
        if abs(MUIS["x"] - (z[0] + z[2] // 2)) > 60 or not (z[1] < MUIS["y"] < z[1] + z[3]):
            yield from naar(z[0] + z[2] // 2, z[1] + int(z[3] * 0.5), 0.3)
        yield from wiel(q[1] < z[1] + 60, 2)
        yield 0.15
        teken()
        q = ocr(tekst, vak=vak, niet=niet, laatste=laatste)
    return q


def druk(tekst, **kw):
    q = yield from knop(tekst, **kw)
    if q:
        yield from naar(*q)
        yield 0.1
        klik()
        deel(f"knop {tekst}")
    return q


def tab_click_cuts():
    """Plek van het verticale tabblad "Click Cuts" in de zijbalk: strook draaien en lezen met tesseract."""
    import numpy as np
    venster, gebied = gebied_3d()
    ui = next(r for r in gebied.regions if r.type == "UI")
    s = K["sct"] or mss.mss()
    g = s.grab(s.monitors[0])
    x0 = venster.x + ui.x + ui.width - 34
    y0 = venster.y + venster.height - (ui.y + ui.height)
    arr = np.frombuffer(g.raw, np.uint8).reshape(g.height, g.width, 4)[y0:y0 + ui.height, x0:x0 + 34, :3].mean(axis=2)
    rot = np.rot90(arr, k=1)
    rot = np.repeat(np.repeat(rot, 2, axis=0), 2, axis=1)
    pgm = np.where(rot > 125, 0, 255).astype(np.uint8)
    with open(os.path.join(MAP, "ocr_tab.pgm"), "wb") as f_:
        f_.write(f"P5 {pgm.shape[1]} {pgm.shape[0]} 255\n".encode() + pgm.tobytes())
    r = subprocess.run(["tesseract", os.path.join(MAP, "ocr_tab.pgm"), "stdout", "--psm", "11", "tsv"], capture_output=True, text=True)
    ws = []
    for regel in r.stdout.splitlines()[1:]:
        d = regel.split("\t")
        if len(d) == 12 and d[11].strip():
            ws.append((d[11].strip().lower(), int(d[6]) // 2, int(d[7]) // 2, int(d[8]) // 2, int(d[9]) // 2))
    for i, w_ in enumerate(ws):
        if w_[0].startswith("click"):
            xr = w_[1] + w_[3] // 2 + 20   # midden van "Click Cuts" ligt iets voorbij "Click"
            yr = w_[2] + w_[4] // 2
            return x0 + 33 - yr, y0 + xr
    log(f"KORT tab niet gevonden: {[w_[0] for w_ in ws]}")
    return None




# ================================================================ #1075: VRoid-avatar naar beweegbare print
SCHERM = [0, 0, 1920, 1080]
STOP = os.environ.get("CJ_STOP", "")   # proef: stop na dit deel


def klaar_bij(naam):
    if STOP and STOP == naam:
        deel("stop")
        return True
    return False


def wacht_ocr(tekst, vak=None, keer=12, niet=None, laatste=False, groot=1):
    """Wacht tot `tekst` getekend is (menu, venster), elke 0,1 s opnieuw kijken. Geeft (x, y) of None."""
    for _ in range(keer):
        teken()
        q = ocr(tekst, vak=vak or SCHERM, niet=niet, laatste=laatste, groot=groot)
        if q:
            return q
        yield 0.1
    return None


def klik_op(tekst, vak=None, naam=None, keer=12, dx=0, dy=0, niet=None, laatste=False, duur=None):
    q = yield from wacht_ocr(tekst, vak, keer, niet=niet, laatste=laatste)
    if not q:
        film["vangnet"].append(f"niet gevonden: {tekst}")
        return None
    yield from naar(q[0] + dx, q[1] + dy, duur)
    yield 0.12
    klik()
    deel(naam or f"klik {tekst}")
    return q


def toets_combi(mod, naam):
    m = D.keysym_to_keycode(XK.string_to_keysym(mod))
    xtest.fake_input(D, X.KeyPress, m)
    D.sync()
    xtoets(naam)
    xtest.fake_input(D, X.KeyRelease, m)
    D.sync()


def typ(tekst):
    for c in tekst:
        xtoets({".": "period", "-": "minus"}.get(c, c))
        yield 0.13


def outliner_rect():
    venster = bpy.context.window_manager.windows[0]
    for ar in venster.screen.areas:
        if ar.type == "OUTLINER":
            return [venster.x + ar.x, venster.y + venster.height - (ar.y + ar.height), ar.width, ar.height]
    return SCHERM


def opzet():
    """Niet opgenomen: Pro erin, lege scène zonder kubus, gewone indeling. De avatar komt pas in beeld via File > Import."""
    log(f"Blender {bpy.app.version_string}")
    # yt-lang: eerst de gratis Click Joints (deel 1); Pro komt pas bij zin 13 (wissel_naar_pro)
    bpy.ops.extensions.package_install_files(filepath=GRATIS if DEEL == "gratis" else ZIP, repo="user_default",
                                             enable_on_install=True)
    yield 0.5
    s = bpy.context.scene
    for o in list(s.objects):
        if o.type == "MESH":
            bpy.data.objects.remove(o)
    kijk()
    # Bestandsvenster in het grote vak (Preferences > Interface > Temporary Editors > File Browser: Maximized Area):
    # onder Xvfb zonder vensterbeheer viel een los venster half buiten beeld (proef op3).
    bpy.context.preferences.view.filebrowser_display_type = "SCREEN"
    # Preferences > Input > Continuous Grab uit: met grijpen zet Blender de muis bij een schuif steeds terug naar het
    # beginpunt, en onze vaste muisplekken telden dan als enorme stappen (Bend sprong in één beeld van 0 naar 150,
    # op17/op18). Getoetst 7 dec 21:40 met een losse schuif 0-150: uit = 1,26 graad per 2 px, gelijkmatig.
    bpy.context.preferences.inputs.use_mouse_continuous = False
    sp = gebied_3d()[1].spaces.active
    sp.shading.color_type = "TEXTURE"   # de echte kleuren van de avatar
    sp.shading.show_cavity = False
    # 8 dec (op23): de botten van de VRoid-rig staan als grote grijze wiggen en spijlen over de benen en de rok (het
    # wortelbot van de vloer tot de heup). Weergave > Overlays > Bones uit: alleen weergave, de rig blijft zoals hij is.
    sp.overlay.show_bones = False
    yield 0.8
    _, gebied = gebied_3d()
    gebied.spaces.active.show_region_ui = False   # de gebruiker drukt straks zelf op N
    zet_weergave(Quaternion((0, 0, 1), math.radians(200)) @ Quaternion((1, 0, 0), math.radians(78)),
                 Vector((0, 0, 0.8)), 4.2)
    yield 0.4
    film["metingen"]["weergave"] = rect("WINDOW")


def paar(naam):
    a = b = None
    for o in bpy.context.scene.objects:
        if o.get("cj_figuur") and o.get("cj_naam") == naam:
            if o.get("cj_deel") == "A":
                a = o
            elif o.get("cj_deel") == "B":
                b = o
    return a, b


def figuur_lijst():
    import importlib
    F = importlib.import_module("bl_ext.user_default.click_joints.betaald.figuur")
    s = bpy.context.scene
    figs = {o.get("cj_figuur") for o in s.objects if o.get("cj_figuur")}
    uit = []
    for fg in figs:
        uit += [F.regel(r) for r in F.figuur_gewrichten(list(s.objects), fg)]
    return uit


def shift_rechts():
    """Shift + rechtsklik (3D-cursor op het oppervlak), echte X-invoer, verdeeld over een paar beelden zoals een hand
    (run 1: alles in één tik, de cursor bewoog niet)."""
    m = D.keysym_to_keycode(XK.string_to_keysym("Shift_L"))
    xtest.fake_input(D, X.KeyPress, m)
    D.sync()
    yield 2.0 / FPS
    xknop(3, True)
    film["kliks"].append(round(tijd(), 3))
    yield 2.0 / FPS
    xknop(3, False)
    yield 2.0 / FPS
    xtest.fake_input(D, X.KeyRelease, m)
    D.sync()
    yield 1.0 / FPS


def voorbeeld_obj():
    return next((o for o in bpy.context.scene.objects if o.get("cj_voorbeeld") or o.name.startswith("Sample character")), None)


def gratis_deel(midden_x, w):
    """yt-lang, deel 1 (zin 5 tot 12): de gratis Click Joints (sinds 15 dec 0.1.14). Edit > Preferences laten zien (Get Extensions
    staat daar), N, tab Click Joints, Load sample character, Shift + rechtsklik op de knie, Place joint, groene pasband."""
    import importlib
    s = bpy.context.scene
    # zin 5: Edit-menu open, muis op Preferences (daar zit Get Extensions), dan Esc
    yield from op(5, 0.6)
    q = yield from klik_op("Edit", [0, 0, 500, 60], "menu Edit")
    r = yield from wacht_ocr("Preferences", [0, 30, 800, 1050], keer=15)
    if r:
        yield from naar(r[0], r[1], 0.5)
        yield 1.4
    else:
        film["vangnet"].append("edit preferences")
    xtoets("Escape")
    yield 0.4
    # zin 6: N en het tabblad Click Joints
    yield from op(6, 0.4)
    yield from naar(midden_x + 120, w[1] + int(w[3] * 0.5), 0.35)
    yield 0.15
    xtoets("n")
    yield 0.6
    teken()
    t = tab_click_cuts()
    if t:
        yield from naar(t[0], t[1], 0.45)
        yield 0.12
        klik()
        deel("gratis tab")
        yield 0.5
    for _ in range(4):
        teken()
        if tabblad():
            break
        film["vangnet"].append("gratis tabblad")
        yield 0.4
    # zin 7: Load sample character
    yield from op(7, 0.9)
    yield from druk("Load sample character", vak=rect("UI"), scrol=10)
    yield 0.4
    ob = voorbeeld_obj()
    if ob is None:
        film["vangnet"].append("sample")
        bpy.ops.click_joints.voorbeeld()
        ob = voorbeeld_obj()
    film["metingen"]["sample"] = ob.name if ob else None
    E = importlib.import_module("bl_ext.user_default.click_joints.eigenschappen")
    e = E.eenheid_per_mm(s)
    voor = Quaternion((1, 0, 0), math.radians(90))   # recht van voren (numpad 1): zo is Shift + rechtsklik getoetst
    yield kader([ob], duur=1.2, factor=0.65, rot=voor)
    yield 0.7   # opname 2: zin 8 kwam 1,56 s te laat; korter wachten en zin 7 iets langer (15 dec)
    # zin 8: Shift + rechtsklik op de voorkant van de rechterknie (x = -11 mm, z = 26 mm in voorbeeld.py)
    yield from op(8, 0.1)
    knie = ob.matrix_world @ (Vector((-11.0, 0.0, 26.0)) * e)
    pt = scherm_punt(tuple(knie))
    film["metingen"]["knie_punt"] = pt
    c0 = s.cursor.location.copy()
    if pt:
        yield from naar(pt[0], pt[1], 0.6)
        yield from op(8, 1.3)
        yield from shift_rechts()
        deel("cursor op knie")
    yield 0.5
    if (s.cursor.location - c0).length < 1e-6:
        film["vangnet"].append("cursor knie")
        s.cursor.location = knie + Vector((0, -7.0 * e, 0))
    film["metingen"]["cursor"] = tuple(round(c / e, 2) for c in s.cursor.location)
    # zin 9: Place joint
    yield from op(9, 0.3)
    voor_n = len([o for o in s.objects if o.get("cj_deel")])
    yield from druk("Place joint", vak=rect("UI"), scrol=-10, niet="below")   # run 1: +10 scrolde de verkeerde kant op   # niet de tip "then click Place joint below."
    yield 0.6
    delen = [o for o in s.objects if o.get("cj_deel")]
    if len(delen) <= voor_n:
        film["vangnet"].append("place joint")
        try:
            venster, gebied = gebied_3d()
            regio = next(r for r in gebied.regions if r.type == "WINDOW")
            with bpy.context.temp_override(window=venster, area=gebied, region=regio):
                bpy.ops.click_joints.plaats(kijk_richting=(0.0, 1.0, 0.0))
        except Exception as f_:  # noqa: BLE001
            log(f"KORT plaats {f_}")
        delen = [o for o in s.objects if o.get("cj_deel")]
    film["metingen"]["gratis_delen"] = [(o.name, o.get("cj_passing")) for o in delen]
    # zin 10 en 11: rustig om de knie draaien, de groene pasband in beeld
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    schuin = Quaternion((0, 0, 1), math.radians(-35)) @ Quaternion((1, 0, 0), math.radians(75))
    if delen:
        yield kader(delen, duur=1.4, factor=0.5, rot=schuin)
    yield 1.6
    we = rect("WINDOW")
    yield from naar(we[0] + int(we[2] * 0.42), we[1] + int(we[3] * 0.55), 0.5)
    if TIJDEN:
        yield from wacht(WISSEL_N / FPS - 0.5, True, "gratis eind", 55)
    while K["n"] < WISSEL_N:   # precies tot het wisselbeeld (voeg.py knipt of rekt hier)
        yield 1.0 / FPS
    deel("gratis klaar")


def wissel_naar_pro():
    """yt-lang, tussen zin 12 en 13: harde knip naar Pro. Scène leeg, gratis eruit en Click Joints Pro (sinds 15 dec 1.2.29) erin
    (zelfde id, Blender meldt Reinstalled; lokaal getoetst 11 dec), zijbalk dicht, weergave zoals regisseur-71."""
    s = bpy.context.scene
    for o in list(s.objects):
        if o.type == "MESH":
            bpy.data.objects.remove(o)
    s.cursor.location = (0, 0, 0)
    s.cursor.rotation_euler = (0, 0, 0)
    bpy.ops.extensions.package_install_files(filepath=ZIP, repo="user_default", enable_on_install=True)
    import importlib
    try:
        importlib.import_module("bl_ext.user_default.click_joints.betaald.figuur")
        film["metingen"]["pro_erin"] = True
    except Exception as f_:  # noqa: BLE001
        film["metingen"]["pro_erin"] = f"FOUT {f_}"
    _, gebied = gebied_3d()
    gebied.spaces.active.show_region_ui = False
    zet_weergave(Quaternion((0, 0, 1), math.radians(200)) @ Quaternion((1, 0, 0), math.radians(78)),
                 Vector((0, 0, 0.8)), 4.2)
    deel("pro")
    yield 0.2


def verloop():
    yield from opzet()
    w = rect("WINDOW")
    midden_x = w[0] + w[2] // 2
    xzet(midden_x + 120, w[1] + int(w[3] * 0.55))
    yield 0.6
    teken()
    begin_opname()
    deel("start" if DEEL == "gratis" else "pro")
    if DEEL == "gratis":
        yield from gratis_deel(midden_x, w)
        return
    # ---------------------------------------------------------- HOOFDSTUK import: File > Import > glTF 2.0
    yield from naar(midden_x + 120, w[1] + int(w[3] * 0.55), 0.4)
    yield from sleep_middel(-120, 0, 1.6)
    yield from op(16, -0.3)
    q = yield from klik_op("File", [0, 0, 400, 60], "menu File")
    q = yield from wacht_ocr("Import", [0, 30, 700, 1050], keer=20)
    if q:
        yield from naar(q[0], q[1], 0.35)
        yield 0.35
        r = yield from wacht_ocr("2.0", [q[0] + 60, max(0, q[1] - 300), 900, 900])
        if r:
            yield from naar(q[0] + 260, q[1], 0.25, boog=0.1)
            yield from naar(r[0], r[1], 0.35)
            yield 0.15
            klik()
            deel("klik glTF")
    if klaar_bij("menu"):
        return
    yield 1.0
    yield from op(17, 0.0)
    q = yield from klik_op("AvatarSample_D.glb", keer=25, naam="bestand gekozen")
    yield 0.5
    q = yield from wacht_ocr("Bones & Skin", keer=10)
    if q is None:
        q = yield from wacht_ocr("Bones", keer=5)
    if q:
        yield from naar(q[0], q[1], 0.4)
        for poging in range(3):
            yield 0.15
            if poging < 2:
                klik()
            else:
                xtoets("a")   # Blender: A opent of sluit het paneel onder de muis
            yield 0.5
            teken()
            if ocr("Bone Dir", vak=SCHERM):
                film["metingen"]["bones_poging"] = poging
                deel("bones open")
                break
            film["vangnet"].append(f"bones poging {poging}")
        yield 0.3
    q = yield from wacht_ocr("Bone Dir", keer=10)
    if q:
        film["metingen"]["bone_dir"] = q
        yield from naar(q[0] + 150, q[1], 0.4)
        yield 0.12
        klik()
        yield 0.5
        r = yield from wacht_ocr("Temperance", keer=10)
        if r:
            yield from naar(r[0], r[1], 0.35)
            yield 0.15
            klik()
            deel("temperance")
    if klaar_bij("bonedir"):
        return
    yield 0.8
    yield from op(19, 0.2)
    q = yield from klik_op("Import glTF 2.0", keer=10, naam="klik import")
    yield 1.0 / FPS
    rigs = [o for o in bpy.context.scene.objects if o.type == "ARMATURE"]
    if not rigs:
        film["vangnet"].append("import")
        bpy.ops.import_scene.gltf(filepath=GLB, bone_heuristic="TEMPERANCE")
    yield 0.5
    for o in list(bpy.context.scene.objects):
        if o.name.startswith("Icosphere"):
            film["metingen"]["icosphere_weg"] = True
    rig = next(o for o in bpy.context.scene.objects if o.type == "ARMATURE")
    film["metingen"]["bone_dir_rig"] = getattr(rig.data, "display_type", "")
    film["metingen"]["body_m"] = round(bpy.data.objects["Body"].dimensions.z, 3)
    deel("geimporteerd")
    yield from naar(midden_x, w[1] + int(w[3] * 0.55), 0.4)
    yield from sleep_middel(160, 0, 2.0)
    if klaar_bij("import"):
        return
    # ---------------------------------------------------------- HOOFDSTUK schaal: armature in de outliner, S 0.2
    yield from op(21, 0.3)
    # na de import is alles nog geselecteerd (Select Imported Objects): meteen schalen
    yield from naar(midden_x + 200, w[1] + int(w[3] * 0.45), 0.4)
    yield 0.2
    xtoets("s")
    yield 0.4
    yield from typ("0.2")
    yield 0.3
    xtoets("Return")
    deel("geschaald")
    yield 0.3
    if abs(rig.scale.x - 0.2) > 1e-3:
        film["vangnet"].append(f"schaal {tuple(rig.scale)}")
        rig.scale = (0.2, 0.2, 0.2)
    # Ctrl A, All Transforms (zoals in de proef: zonder toepassen gaf Pro 6 gewrichten, met 8)
    yield 0.4
    toets_combi("Control_L", "a")
    q = yield from wacht_ocr("All Transforms", [MUIS["x"] - 450, MUIS["y"] - 450, 900, 900], keer=10, niet="to")
    if q:
        yield from naar(q[0], q[1], 0.35)
        yield 0.12
        klik()
        deel("toegepast")
    yield 0.3
    if abs(rig.scale.x - 1.0) > 1e-3:
        film["vangnet"].append("toepassen")
        bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
    yield from naar(midden_x + 60, w[1] + int(w[3] * 0.5), 0.35)
    yield 0.15
    xtoets("KP_Decimal")   # View Selected (numpad .): Home nam camera en lamp mee, avatar werd een stipje (op8)
    deel("home")
    yield 0.8
    yield from wiel(True, 3)   # dichterbij: na numpad . stond ze nog klein in beeld (op12)
    yield 0.5
    if klaar_bij("schaal"):
        return
    # ---------------------------------------------------------- HOOFDSTUK fit test: N, tab Click Joints, Fit test: hinge
    yield from op(24, 0.2)
    yield from naar(midden_x + 120, w[1] + int(w[3] * 0.5), 0.35)
    yield 0.15
    xtoets("n")
    yield 0.6
    teken()
    # zijbalk breder slepen lukte nooit (bleef 362) en kostte ±9 s film: weg (op13)
    t = tab_click_cuts()
    if t:
        yield from naar(t[0], t[1], 0.45)
        yield 0.12
        klik()
        deel("tab Click Joints")
        yield 0.5
    for _ in range(4):
        teken()
        if tabblad():
            break
        film["vangnet"].append("tabblad")
        yield 0.4
    if klaar_bij("tab"):
        return
    yield from op(26, 0.0)
    voor = len(bpy.context.scene.objects)
    yield from druk("Fit test: hinge", vak=rect("UI"), scrol=10)
    yield 0.6
    if len(bpy.context.scene.objects) <= voor:
        film["vangnet"].append("fit test")
        bpy.ops.click_joints.testkaart(soort="SCHARNIER")
    film["metingen"]["fittest_nieuw"] = len(bpy.context.scene.objects) - voor
    yield 0.8
    # strook staat achter alles in +Y; wij kijken van voren, dus hij staat voor de benen: oogje uit in de outliner
    yield from op(28, 1.5)
    o_r = outliner_rect()
    q = yield from wacht_ocr("Fit test", o_r, keer=4, groot=2)
    for anders in ("ficces", "fittest", "fiz test", "fit tesr"):   # op16 (tesseract 5 hier): "Fit test" als "ficces"
        if q is None:
            q = ocr(anders, o_r, groot=2)
            if q:
                film["metingen"]["strook_via"] = anders
    if q is None:   # op13: tesseract las "Fit" als "fiz"; "Armature" leest hij wel, en de strook is de rij eronder (25 px)
        qa = ocr("Armature", o_r, groot=2)
        if qa:
            q = (qa[0], qa[1] + 25)
            film["metingen"]["strook_via"] = "Armature + 25"
    if q:
        yield from naar(o_r[0] + o_r[2] - 52, q[1], 0.5)
        yield 0.12
        klik()
        deel("strook verborgen")
    yield 0.4
    lc = bpy.context.view_layer.layer_collection.children.get("Fit test")
    strook = [o for o in (lc.collection.all_objects if lc else [])]
    film["metingen"]["strook_ocr"] = q
    film["metingen"]["strook_gekozen"] = sum(o.select_get() for o in strook)
    if lc is not None and not lc.hide_viewport and strook and all(o.select_get() for o in strook):
        yield from naar(midden_x + 140, w[1] + int(w[3] * 0.45), 0.4)
        yield 0.12
        xtoets("h")   # Hide Selected
        deel("strook H")
        yield 0.4
        if all(not o.visible_get() for o in strook):
            lc = None
    if lc is not None and not lc.hide_viewport:
        film["vangnet"].append("strook verbergen")
        lc.hide_viewport = True
    if klaar_bij("fittest"):
        return
    # ---------------------------------------------------------- HOOFDSTUK watertight: body klikken, Check mesh, Make watertight
    yield from op(29, 0.2)
    body = bpy.data.objects["Body"]
    yield from kies(body)
    deel("body gekozen")
    yield 0.8
    yield from op(31, 0.0)
    yield from druk("Check mesh", vak=rect("UI"), scrol=-10)
    yield 0.8
    voor = {o.name for o in bpy.context.scene.objects}
    yield from druk("Make watertight", vak=rect("UI"), scrol=-10)
    yield 0.6
    nieuw = [o.name for o in bpy.context.scene.objects if o.name not in voor]
    if not nieuw:
        film["vangnet"].append("watertight")
        bpy.ops.click_joints.maak_gesloten()
        nieuw = [o.name for o in bpy.context.scene.objects if o.name not in voor]
    film["metingen"]["gesloten"] = nieuw
    yield 0.8
    if klaar_bij("watertight"):
        return
    # ---------------------------------------------------------- HOOFDSTUK figuur: Figure from rig
    yield from op(34, 0.3)
    yield from druk("Figure from rig", vak=rect("UI"), scrol=10)
    yield 0.6
    lijst = figuur_lijst()
    if not lijst:
        film["vangnet"].append("figuur")
        bpy.ops.click_joints.figuur_uit_rig()
        lijst = figuur_lijst()
    film["metingen"]["gewrichten"] = lijst
    yield 1.0
    if klaar_bij("figuur"):
        return
    # 8 dec (#1075, Kokoro-proef 48088450701): zin 29 zegt "the list shows every joint", maar de lijst (vak Figure
    # joints, onder het hoofdpaneel) stond niet in beeld. Nu tijdens zin 29 en 30 omlaag tot de rij "Labels" in die
    # lijst staat, muis erbij, en daarna precies even ver terug, zodat de Bend-zoeker van zin 31 werkt zoals eerst.
    yield from op(38, 0.0)
    ui_ = rect("UI")
    yield from naar(ui_[0] + ui_[2] // 2, ui_[1] + int(ui_[3] * 0.5), 0.35)
    # Proef 48098402428: de grens (onderrand - 300) was nooit te halen, want onder 'Labels' staat alleen de lijst
    # van 8 rijen en daarna houdt het paneel op. Gevolg: 40 tikken met elk een tesseract-ronde (±0,9 s), het paneel
    # stond al lang stil, en terug 40 tikken maakte zin 31 2,08 s te laat. Nu: grens onderrand - 220, stoppen zodra
    # 'Labels' niet meer omhoog gaat (paneel op zijn eind), en alleen de tikken terug die echt iets deden.
    grens = ui_[1] + ui_[3] - 220
    tikken = 0
    teken()
    q_l = ocr("Labels", vak=rect("UI"))
    vorige = None
    while tikken < 36:
        if q_l is not None and q_l[1] <= grens:
            break
        if q_l is not None and vorige is not None and vorige[1] - q_l[1] < 6:
            tikken -= 3   # deze stap deed niets meer: het paneel staat op zijn eind
            break
        vorige = q_l
        yield from wiel(False, 3)
        tikken += 3
        yield 0.1
        teken()
        q_l = ocr("Labels", vak=rect("UI"))
    tikken = max(tikken, 0)
    film["metingen"]["lijst_tikken"] = tikken
    film["metingen"]["lijst_labels"] = q_l
    if q_l:
        yield from naar(q_l[0] - 40, q_l[1] + 60, 0.5)
    else:
        film["vangnet"].append("lijst niet in beeld")
    yield from op(40, -0.4 - 0.3 - tikken * 2.0 / FPS)   # terug klaar vlak voor zin 31 (2 beelden per tik)
    ui_ = rect("UI")
    yield from naar(ui_[0] + ui_[2] // 2, ui_[1] + int(ui_[3] * 0.5), 0.3)
    yield from wiel(True, tikken)
    # ---------------------------------------------------------- HOOFDSTUK buigen: linkerknie, Bend tot de stop en rood
    yield from op(40, 0.0)
    wm = bpy.context.window_manager
    a, b = paar("Left knee")
    stop = float(a["cj_bereik_graden"]) if a is not None else 135.0
    film["metingen"]["knie_stop"] = stop
    if b is not None:
        ps = [b.matrix_world @ v.co for v in b.data.vertices]
        zmin = min(q_.z for q_ in ps)   # eerst los uitrekenen: binnen de lijst was het n² (op11 hing hier)
        ps = [p_ for p_ in ps if p_.z > zmin + 0.35 * b.dimensions.z]   # boven de voet
        mid = Vector(tuple(sorted(p_[i] for p_ in ps)[len(ps) // 2] for i in range(3)))
        # knie buigt naar voren: van opzij kijken, anders zie je de buiging niet (op17: Bend 150 maar geen beweging te zien)
        zij = Quaternion((0, 0, 1), math.radians(290)) @ Quaternion((1, 0, 0), math.radians(80))
        _, dij = paar("Left hip")   # op20: knie tegen de bovenrand; nu dij plus onderbeen in beeld
        yield kader([o_ for o_ in (dij, b) if o_ is not None], duur=1.2, factor=1.7 if dij is not None else 2.2, rot=zij)   # op21: bij 1.15 zwaaide het onderbeen boven uit beeld   # op18: deel A is de hele romp (Body_gesloten_A_A_A), dus alleen het onderbeen   # zoals orbit en wiel naar het been toe
        yield 0.3
        pt = raak_punt(b, boven=0.35) or scherm_punt(tuple(mid))
        film["metingen"]["onderbeen_punt"] = pt
        if pt:
            yield from naar(pt[0], pt[1], 0.45)
            yield 0.12
            klik()
            deel("onderbeen")
        yield 0.3
        if bpy.context.view_layer.objects.active is not b:
            film["vangnet"].append("onderbeen")
            for o in bpy.context.selected_objects:
                o.select_set(False)
            b.select_set(True)
            bpy.context.view_layer.objects.active = b
        yield 0.6
        yield from op(41, 0.3)
        teken()
        schuif = bend_rij(rect("UI"))
        n_ = 0
        while schuif is None and n_ < 6:
            ui_ = rect("UI")
            yield from naar(ui_[0] + ui_[2] // 2, ui_[1] + ui_[3] // 2, 0.3)
            yield from wiel(False, 2)
            yield 0.3
            teken()
            schuif = bend_rij(rect("UI"))
            n_ += 1
        ui_ = rect("UI")
        if schuif and schuif[1] > ui_[1] + ui_[3] - 90:   # tegen de onderrand: nog wat omlaag scrollen
            yield from naar(ui_[0] + ui_[2] // 2, ui_[1] + ui_[3] // 2, 0.3)
            yield from wiel(False, 2)
            yield 0.3
            teken()
            schuif = bend_rij(rect("UI")) or schuif   # op14 "Flip bend", op15 "Bends 0° to": nu met de waarde erbij   # op14: "Flip bend" erboven werd geklikt
        film["metingen"]["bend_ocr"] = schuif
        gesleept = False
        if schuif:
            ui = rect("UI")
            sx = schuif[0] + 12   # op12: -28 viel naast de schuif, Bend bleef 0,0
            film["metingen"]["bend_ui"] = ui
            yield from naar(sx, schuif[1], 0.4)
            yield 0.1
            xknop(1, True)
            film["kliks"].append(tijd())
            x = sx
            for doel in (stop - 0.5, min(stop + 12.0, 149.0)):   # op20: max van de schuif is 150, stop+15 haalde hij nooit (7 s vast)
                k = 0
                while float(wm.cj_scharnier_pose) < doel and k < 240:
                    st = 1 if (doel < stop and float(wm.cj_scharnier_pose) > doel - 12.0) else 3   # vlak voor de stop langzaam
                    x = min(ui[0] + ui[2] + 400, x + st)
                    xzet(x, schuif[1])
                    k += 1
                    film["metingen"].setdefault("bend_spoor", []).append(round(float(wm.cj_scharnier_pose), 1))
                    yield 1.0 / FPS
                if doel < stop:
                    film["metingen"]["knie_bij_stop"] = round(float(wm.cj_scharnier_pose), 1)
                    yield from op(42, 0.0)
                    yield 0.6
            film["metingen"]["knie_rood"] = round(float(wm.cj_scharnier_pose), 1)
            deel("knie rood")
            yield 1.4
            k = 0
            while float(wm.cj_scharnier_pose) > 0.5 and k < 60:
                x -= 14
                xzet(x, schuif[1])
                k += 1
                yield 1.0 / FPS
            xknop(1, False)
            gesleept = film["metingen"]["knie_rood"] > stop
        if not gesleept:
            film["vangnet"].append("knie")
    yield 0.6
    if klaar_bij("knie"):
        return
    # ---------------------------------------------------------- Exploded view
    yield from op(45, 0.0)
    inst = bpy.context.scene.click_joints
    # Exploded view staat standaard aan (eigenschappen.py default=True): eerst uit (dicht), dan weer aan (uit elkaar)
    if inst.uit_elkaar:
        yield from druk("Exploded view", vak=rect("UI"), scrol=10)
        deel("exploded uit")
        yield 1.6
        film["metingen"]["exploded_uit_gelukt"] = not inst.uit_elkaar
    yield from druk("Exploded view", vak=rect("UI"), scrol=10)
    yield 0.6
    if not inst.uit_elkaar:
        film["vangnet"].append("exploded")
        inst.uit_elkaar = True
    yield kader(stukken(), duur=1.0, factor=0.75)   # op21: figuur klein, uit elkaar nauwelijks te zien
    yield from naar(midden_x + 200, w[1] + int(w[3] * 0.6), 0.5)
    yield from sleep_middel(220, 0, 2.4)
    yield 0.8
    if klaar_bij("exploded"):
        return
    # ---------------------------------------------------------- HOOFDSTUK export
    yield from op(46, 0.2)
    vroid = os.path.join(os.path.dirname(bpy.data.filepath), "click_joints")
    os.makedirs(vroid, exist_ok=True)
    t_klik = time.time()   # op17: bestanden van een vorige proef stonden er al, dus 'nieuw' was leeg; nu op tijd
    yield from druk(f"Export {inst.formaat}", vak=rect("UI"), scrol=-10)   # knop staat onderaan: omlaag scrollen (op14)
    yield 1.0
    nieuw = sorted(n_ for n_ in os.listdir(vroid) if os.path.getmtime(os.path.join(vroid, n_)) >= t_klik - 1)
    if not nieuw:
        film["vangnet"].append("export")
    film["metingen"]["export_nieuw"] = nieuw
    yield 1.5
    # 8 dec: met stem loopt de tekst na Export nog door (zin 38 tot 41, prijs en kitdienst). Niet op een stilstaand
    # laatste beeld eindigen: de figuur in delen rustig ronddraaien tot het eind van de stem.
    if TIJDEN:
        yield kader(stukken(), duur=1.0, factor=0.75)
        # keuring Lotte #1241 (C4): de muis bleef op het label "Left knee" staan; hand naar de lege hoek linksonder
        # in de weergave, daar draait hij verder zonder iets af te dekken
        we = rect("WINDOW")
        yield from naar(we[0] + 170, we[1] + we[3] - 145, 0.6)
        yield from wacht(TIJDEN["lengte"] - 0.2, True, "eind", 60)
    deel("eind")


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
        with open(os.path.join(MAP, "film.json"), "w") as f:
            json.dump(film, f, indent=1)
        log("KORT KLAAR")
        bpy.ops.wm.quit_blender()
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
