"""demo-pro (14 dec 2026): hoofd-demovideo van Click Joints Pro 1.2.25 als echte schermopname in Blender 5.3.0.
Opdracht Thijs 14 dec: geen renders, een demo hoe de extensie werkt (voorbeeld: Simple Deform Helper op
extensions.blender.org). Inhoud: AvatarSample_D (CC0) staat in Blender, klik op de figuur, Figure from rig, Exploded view
uit, aan en dicht, linkerknie buigen met de Bend-schuif tot de stop, Export STL, en de STL-bestanden in het venster.
Gebouwd op yt-lang/lang.py (zelfde klok, echte X-muis, OCR); alles boven verloop() is daar letterlijk uit overgenomen,
behalve: geen stem (geen CC_TIJDEN), interface groter (CC_UI 1.4), en het importeren en schalen gebeurt voor de opname.
    blender --gpu-backend opengl -p 0 0 1920 1080 avatar.blend --python demo.py -- <map> <pro.zip> <glb>
Uit: scherm-ruw.ts, muis.txt, film.json (delen, metingen, vangnet). Mist een klik, dan doet het script de stap zelf en
schrijft dat onder "vangnet"; de workflow faalt dan.
"""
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
MAP, ZIP, GLB = a[0], a[1], a[2]
GRATIS = ""
os.makedirs(MAP, exist_ok=True)
HOOGTE = 520.0
UI = float(os.environ.get("CC_UI", "1.4"))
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




# ================================================================ demo-pro: het verloop
VOOR = Quaternion((0, 0, 1), math.radians(200)) @ Quaternion((1, 0, 0), math.radians(78))   # bijna van voren
ZIJ = Quaternion((0, 0, 1), math.radians(290)) @ Quaternion((1, 0, 0), math.radians(80))    # van opzij: knie buigt naar voren
FRAC = float(os.environ.get("CJ_FRAC", "0.75"))   # figuur rechts van het midden: dicht bij het paneel (staande uitsnede)


def zicht_rechts(objs, factor=1.0, rot=None, frac=FRAC):
    """Doelzicht (plek, afstand, draaiing) waarin objs passen en hun midden op frac van de breedte van de weergave
    staat. Gemeten, niet geschat: even het doelzicht zetten, tekenen, de schermplek van het midden en van een stapje
    opzij lezen, en terugzetten."""
    _, gebied = gebied_3d()
    rv = gebied.spaces.active.region_3d
    pts = [o.matrix_world @ Vector(c) for o in objs for c in o.bound_box]
    mn = Vector([min(p[i] for p in pts) for i in range(3)])
    mx = Vector([max(p[i] for p in pts) for i in range(3)])
    mid = (mn + mx) / 2
    d = max((mx - mn).length * 1.25 * factor, 0.04)
    rot = rot if rot is not None else rv.view_rotation.copy()
    oud = (rv.view_location.copy(), rv.view_distance, rv.view_rotation.copy())
    rv.view_rotation, rv.view_distance, rv.view_location = rot, d, mid
    teken()
    rechts = rot @ Vector((1.0, 0.0, 0.0))
    p0 = scherm_punt(mid)
    p1 = scherm_punt(mid + rechts * 0.02)
    rv.view_location, rv.view_distance, rv.view_rotation = oud
    teken()
    if not p0 or not p1 or p1[0] == p0[0]:
        return mid, d, rot
    w = rect("WINDOW")
    px_per_m = (p1[0] - p0[0]) / 0.02
    schuif = (w[0] + frac * w[2] - p0[0]) / px_per_m
    return mid - rechts * schuif, d, rot


def kader_rechts(objs, duur=0.8, factor=1.0, rot=None, frac=FRAC):
    loc, d, r = zicht_rechts(objs, factor, rot, frac)
    _, gebied = gebied_3d()
    rv = gebied.spaces.active.region_3d
    van_loc, van_d, van_rot = rv.view_location.copy(), rv.view_distance, rv.view_rotation.copy()

    def f(e):
        rv.view_location = van_loc.lerp(loc, e)
        rv.view_distance = van_d + (d - van_d) * e
        rv.view_rotation = van_rot.slerp(r, e)
    return anim(duur, f)


def zichtbaar():
    return [o for o in bpy.context.scene.objects if o.type == "MESH" and o.visible_get()]


def verloop():
    yield from opzet()
    # ---------------------------------------------------------- voor de opname: avatar erin, schaal, paneel open
    t0 = time.time()
    bpy.ops.import_scene.gltf(filepath=GLB, bone_heuristic="TEMPERANCE")
    yield 0.3
    rig = next(o for o in bpy.context.scene.objects if o.type == "ARMATURE")
    for o in list(bpy.context.scene.objects):
        if o.name.startswith("Icosphere"):
            bpy.data.objects.remove(o)
    rig.scale = (0.2, 0.2, 0.2)   # zoals yt-lang: S 0.2 en Ctrl A, All Transforms (VRM komt binnen op 1,6 m)
    bpy.context.view_layer.update()
    for o in bpy.context.scene.objects:
        o.select_set(o is rig or o.parent is rig)
    bpy.context.view_layer.objects.active = rig
    bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
    for o in bpy.context.scene.objects:
        o.select_set(False)
    bpy.context.view_layer.objects.active = None
    film["metingen"]["body_m"] = round(bpy.data.objects["Body"].dimensions.z, 3)
    film["metingen"]["import_s"] = round(time.time() - t0, 1)
    yield 0.4
    w = rect("WINDOW")
    xzet(w[0] + w[2] // 2, w[1] + w[3] // 2)
    yield 0.3
    toets_combi("Control_L", "space")   # View > Area > Toggle Maximize Area: alleen de weergave, geen rommel
    yield 0.8
    teken()
    w = rect("WINDOW")
    xzet(w[0] + w[2] // 2, w[1] + w[3] // 2)
    yield 0.2
    xtoets("n")
    yield 0.6
    for _ in range(12):
        teken()
        if tabblad():
            break
        yield 0.3
    film["metingen"]["tab"] = tabblad()
    yield 0.4
    _, gebied = gebied_3d()
    rv = gebied.spaces.active.region_3d
    loc, d, r = zicht_rechts(zichtbaar(), 0.85, VOOR)
    rv.view_location, rv.view_distance, rv.view_rotation = loc, d, r
    yield 0.4
    film["metingen"]["ui"] = rect("UI")
    film["metingen"]["weergave"] = rect("WINDOW")
    w = rect("WINDOW")
    xzet(w[0] + int(w[2] * 0.30), w[1] + int(w[3] * 0.55))
    yield 0.5
    teken()
    # ---------------------------------------------------------- opname
    begin_opname()
    deel("start")
    yield 1.6
    body = bpy.data.objects["Body"]
    yield from kies(body)
    deel("body gekozen")
    yield 0.9
    t1 = time.time()
    voor = len(bpy.context.scene.objects)
    q = yield from druk("Figure from rig", vak=rect("UI"), scrol=10)
    film["metingen"]["figuur_s"] = round(time.time() - t1, 1)
    yield 1.0 / FPS
    lijst = figuur_lijst()
    if not lijst:
        film["vangnet"].append("figuur")
        bpy.ops.click_joints.figuur_uit_rig()
        lijst = figuur_lijst()
    film["metingen"]["gewrichten"] = lijst
    film["metingen"]["objecten_nieuw"] = len(bpy.context.scene.objects) - voor
    deel("figuur klaar")
    yield 0.8
    yield kader_rechts(stukken(), duur=0.9, factor=0.85)
    yield 1.6
    if klaar_bij("figuur"):
        return
    # ---------------------------------------------------------- Exploded view: dicht, open, dicht
    inst = bpy.context.scene.click_joints
    film["metingen"]["exploded_begin"] = bool(inst.uit_elkaar)
    for nr, stand in enumerate([False, True, False] if inst.uit_elkaar else [True, False]):
        yield from druk("Exploded view", vak=rect("UI"), scrol=10)
        yield 0.3
        if bool(inst.uit_elkaar) != stand:
            film["vangnet"].append(f"exploded {stand}")
            inst.uit_elkaar = stand
        deel(f"exploded {nr} {'open' if stand else 'dicht'}")
        yield kader_rechts(stukken(), duur=0.7, factor=0.85)
        yield 1.3
    if klaar_bij("exploded"):
        return
    # ---------------------------------------------------------- knie: van opzij, onderbeen klikken, Bend tot de stop
    wm = bpy.context.window_manager
    a, b = paar("Left knee")
    stop = float(a["cj_bereik_graden"]) if a is not None else 135.0
    film["metingen"]["knie_stop"] = stop
    gesleept = False
    if b is not None:
        _, dij = paar("Left hip")
        yield kader_rechts([o_ for o_ in (dij, b) if o_ is not None], duur=1.1, factor=1.6, rot=ZIJ)
        yield 0.3
        pt = raak_punt(b, boven=0.35)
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
        yield 0.5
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
        if schuif and schuif[1] > ui_[1] + ui_[3] - 90:
            yield from naar(ui_[0] + ui_[2] // 2, ui_[1] + ui_[3] // 2, 0.3)
            yield from wiel(False, 2)
            yield 0.3
            teken()
            schuif = bend_rij(rect("UI")) or schuif
        film["metingen"]["bend_ocr"] = schuif
        if schuif:
            sx = schuif[0] + 12
            yield from naar(sx, schuif[1], 0.4)
            yield 0.1
            xknop(1, True)
            film["kliks"].append(tijd())
            deel("bend begin")
            x, k = sx, 0
            while float(wm.cj_scharnier_pose) < stop - 0.5 and k < 300:
                st = 1 if float(wm.cj_scharnier_pose) > stop - 15.0 else 3   # vlak voor de stop langzaam
                x += st
                xzet(x, schuif[1])
                k += 1
                film["metingen"].setdefault("bend_spoor", []).append(round(float(wm.cj_scharnier_pose), 1))
                yield 1.0 / FPS
            xknop(1, False)
            film["metingen"]["knie_bij_stop"] = round(float(wm.cj_scharnier_pose), 1)
            gesleept = abs(float(wm.cj_scharnier_pose) - stop) < 3.0
            deel("knie bij stop")
            yield 1.8
    if not gesleept:
        film["vangnet"].append("knie")
    if klaar_bij("knie"):
        return
    # ---------------------------------------------------------- Export STL, dan de bestanden in het venster
    yield kader_rechts(stukken(), duur=0.9, factor=0.85, rot=VOOR)
    yield 0.3
    exportmap = os.path.join(os.path.dirname(bpy.data.filepath), "click_joints")
    t_klik = time.time()
    yield from druk(f"Export {inst.formaat}", vak=rect("UI"), scrol=-10)
    yield 0.2
    nieuw = sorted(n_ for n_ in os.listdir(exportmap) if os.path.getmtime(os.path.join(exportmap, n_)) >= t_klik - 1) \
        if os.path.isdir(exportmap) else []
    if not nieuw:
        film["vangnet"].append("export")
    film["metingen"]["export_nieuw"] = nieuw
    deel("export")
    yield 1.6
    # File > Import > STL: het bestandsvenster laat de map zien; dubbelklik op click_joints, de STL's per deel
    q = yield from klik_op("File", [0, 0, 400, 70], "menu File")
    q = yield from wacht_ocr("Import", [0, 30, 800, 1050], keer=20)
    gezien = False
    if q:
        yield from naar(q[0], q[1], 0.35)
        yield 0.35
        r = yield from wacht_ocr("STL", [q[0] + 60, max(0, q[1] - 400), 900, 900])
        if r:
            yield from naar(q[0] + 300, q[1], 0.25, boog=0.1)
            yield from naar(r[0], r[1], 0.35)
            yield 0.15
            klik()
            deel("venster open")
            yield 0.8
            m = yield from wacht_ocr("click joints", keer=12)   # opname 1: tesseract leest de _ als spatie
            if m is None:
                m = yield from wacht_ocr("click_joints", keer=3)
            if m:
                yield from naar(m[0], m[1], 0.5)
                yield 0.15
                klik()
                yield 0.08
                klik()
                yield 0.6
                teken()
                gezien = ocr("Body_torso.stl", vak=SCHERM) is not None or ocr("torso.stl", vak=SCHERM) is not None
                deel("bestanden")
                yield from naar(m[0] + 60, m[1] + 260, 1.2, boog=0.3)
                yield 1.8
    film["metingen"]["bestanden_in_venster"] = gezien
    if not gezien:
        film["vangnet"].append("bestandsvenster")
    xtoets("Escape")
    yield 0.6
    deel("eind")


# ================================================================ Quick Start: stilstaande beelden stap 1 tot 3 (CJ_STAPPEN=1)
def foto(naam):
    """Schermbeeld op ware grootte als PPM (Blender heeft geen PIL); de workflow maakt er jpg's van."""
    import numpy as np
    teken()
    s = K["sct"] or mss.mss()
    g = s.grab(s.monitors[0])
    arr = np.frombuffer(g.raw, np.uint8).reshape(g.height, g.width, 4)[:, :, 2::-1]
    with open(os.path.join(MAP, f"{naam}.ppm"), "wb") as f_:
        f_.write(f"P6 {g.width} {g.height} 255\n".encode() + np.ascontiguousarray(arr).tobytes())
    with open(os.path.join(MAP, "muis.txt"), "a") as f_:
        f_.write(f"{naam} {MUIS['x']} {MUIS['y']}\n")
    log(f"KORT foto {naam}")


def paneel_klaar():
    w = rect("WINDOW")
    xzet(w[0] + w[2] // 2, w[1] + w[3] // 2)
    yield 0.3
    toets_combi("Control_L", "space")
    yield 0.8
    teken()
    w = rect("WINDOW")
    xzet(w[0] + w[2] // 2, w[1] + w[3] // 2)
    yield 0.2
    xtoets("n")
    yield 0.6
    for _ in range(12):
        teken()
        if tabblad():
            break
        yield 0.3
    film["metingen"]["tab"] = tabblad()


def verloop_stappen():
    yield from opzet()
    venster = bpy.context.window_manager.windows[0]
    # ---- stap 1: Preferences > Get Extensions, menu met Install from Disk. Edit > Preferences opent onder Xvfb zonder
    # vensterbeheer een los venster half buiten beeld (yt-lang op3); daarom de Preferences-editor in het grote vak.
    _, gebied = gebied_3d()
    bpy.context.preferences.active_section = "EXTENSIONS"
    gebied.type = "PREFERENCES"
    yield 1.5
    teken()
    regio = next(r for r in gebied.regions if r.type == "WINDOW")
    x = venster.x + regio.x + regio.width - 70
    y = venster.y + venster.height - (regio.y + regio.height) + 40
    film["metingen"]["get_extensions"] = ocr("Get Extensions", vak=SCHERM)
    xzet(x, y)
    yield 0.4
    try:
        with bpy.context.temp_override(window=venster, area=gebied, region=regio):
            bpy.ops.wm.call_menu(name="USERPREF_MT_extensions_settings")
    except Exception as f_:  # noqa: BLE001
        film["vangnet"].append(f"menu {f_!r}")
    yield 0.8
    teken()
    q = ocr("Install from Disk", vak=SCHERM)
    film["metingen"]["install_from_disk"] = q
    if q:
        xzet(q[0] - 40, q[1])
        yield 0.5
    else:
        film["vangnet"].append("install from disk niet in beeld")
    foto("stap1-install")
    xtoets("Escape")
    yield 0.5
    gebied.type = "VIEW_3D"
    yield 0.8
    kijk()
    sp = gebied_3d()[1].spaces.active
    sp.shading.color_type = "TEXTURE"
    sp.overlay.show_bones = False
    yield 0.4
    # ---- stap 2: Fit test: ball, met de echte knop
    yield from paneel_klaar()
    yield 0.4
    voor = {o.name for o in bpy.context.scene.objects}
    q = yield from knop("Fit test: ball", vak=rect("UI"), scrol=10)
    if q:
        xzet(*q)
        yield 0.2
        klik()
        yield 1.0
    nieuw = [o for o in bpy.context.scene.objects if o.name not in voor]
    if not nieuw:
        film["vangnet"].append("fit test ball")
    film["metingen"]["fittest_nieuw"] = len(nieuw)
    _, gebied = gebied_3d()
    rv = gebied.spaces.active.region_3d
    if nieuw:
        loc, d, r = zicht_rechts(nieuw, 0.9, Quaternion((0, 0, 1), math.radians(20)) @ Quaternion((1, 0, 0), math.radians(60)))
        rv.view_location, rv.view_distance, rv.view_rotation = loc, d, r
    yield 0.6
    teken()
    q = ocr("Fit test: ball", vak=rect("UI"))
    if q:
        xzet(q[0] + 10, q[1] + 6)
    yield 0.5
    foto("stap2-fittest")
    lc = bpy.context.view_layer.layer_collection.children.get("Fit test")
    if lc is not None:
        lc.hide_viewport = True
    for o in nieuw:
        if o.name in bpy.data.objects:
            o.hide_set(True)
    # ---- stap 3: de VRoid-avatar net na de import (S 0.2, Ctrl A), Body gekozen: "Rig found" bovenaan het paneel
    bpy.ops.import_scene.gltf(filepath=GLB, bone_heuristic="TEMPERANCE")
    yield 0.3
    rig = next(o for o in bpy.context.scene.objects if o.type == "ARMATURE")
    for o in list(bpy.context.scene.objects):
        if o.name.startswith("Icosphere"):
            bpy.data.objects.remove(o)
    rig.scale = (0.2, 0.2, 0.2)
    bpy.context.view_layer.update()
    for o in bpy.context.scene.objects:
        o.select_set(o is rig or o.parent is rig)
    bpy.context.view_layer.objects.active = rig
    bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
    for o in bpy.context.scene.objects:
        o.select_set(False)
    body = bpy.data.objects["Body"]
    body.select_set(True)
    bpy.context.view_layer.objects.active = body
    yield 0.5
    loc, d, r = zicht_rechts(zichtbaar(), 0.85, VOOR)
    rv.view_location, rv.view_distance, rv.view_rotation = loc, d, r
    yield 0.5
    teken()
    film["metingen"]["rig_found"] = ocr("Rig found", vak=rect("UI"))
    q = ocr("Figure from rig", vak=rect("UI"))
    if q:
        xzet(q[0] + 10, q[1] + 6)
    yield 0.5
    foto("stap3-avatar")
    deel("eind")


gang = verloop_stappen() if os.environ.get("CJ_STAPPEN") else verloop()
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
