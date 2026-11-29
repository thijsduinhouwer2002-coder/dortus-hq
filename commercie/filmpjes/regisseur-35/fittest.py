"""Short Click Cuts "Fit test" zonder stem (issue #457, Regisseur 29 nov 2026). Motor van regisseur-33/cuts9.py:
echt Blender 5.3 met interface onder Xvfb 1080x1920, beeld voor beeld op een klok van 1/30 s, echte X-muis, toetsen en
kliks (XTest), scherm met mss. In beeld: paard te groot voor de A1, Split to fit, More settings, Make fit test, naar
achteren draaien, blok en pennen klikken, lokale weergave, rond naar de getallen, Export fit test.
    blender --gpu-backend opengl -p 0 0 1080 1920 start.blend --python fittest.py -- <map> <click_cuts.zip> <modelmap>"""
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
MAP, ZIP, MODEL = a[0], a[1], a[2]
os.makedirs(MAP, exist_ok=True)
HOOGTE = 520.0
UI = float(os.environ.get("CC_UI", "1.8"))
PANEEL = int(os.environ.get("CC_PANEEL", "470"))
FPS = 30
film = {"fps": FPS, "delen": {}, "kliks": [], "metingen": {}, "vangnet": [], "echt": True}
D = xdisplay.Display()
MUIS = {"x": 300, "y": 1100}
K = {"n": 0, "rec": False, "haken": [], "ff": None, "sct": None, "muis": None}


def log(t):
    print(f"[fittest] {t}", flush=True)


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
    with open("/tmp/cc35_ocr_v.pgm", "wb") as f_:
        f_.write(f"P5 {pgm.shape[1]} {pgm.shape[0]} 255\n".encode() + pgm.tobytes())
    r = subprocess.run(["tesseract", "/tmp/cc35_ocr_v.pgm", "stdout", "--psm", "11", "tsv"], capture_output=True,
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


def kijk():
    venster, gebied = gebied_3d()
    with bpy.context.temp_override(window=venster, area=gebied):
        bpy.ops.screen.screen_full_area()
    venster, gebied = gebied_3d()
    sp = gebied.spaces.active
    sp.shading.type, sp.shading.light, sp.shading.color_type = "SOLID", "STUDIO", "OBJECT"
    sp.shading.show_cavity = True
    sp.shading.cavity_type = "BOTH"   # r2 (Daan #469 M1): gegraveerde getallen leesbaar, proef sch2 in de LEESMIJ
    sp.shading.cavity_valley_factor = 2.5
    sp.shading.curvature_valley_factor = 2.0
    bpy.context.scene.display.matcap_ssao_distance = 1.0
    sp.shading.show_shadows = False
    sp.shading.wireframe_color_type = "OBJECT"
    sp.clip_start, sp.clip_end = 0.5, 100000
    ov = sp.overlay
    ov.show_floor, ov.show_axis_x, ov.show_axis_y, ov.show_cursor = True, False, False, False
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
    pr.inputs.use_zoom_to_mouse = True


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
    if ui.active_panel_category == "Click Cuts":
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


def kader_alles(duur=0.45):
    """Alle zichtbare stukken in beeld, zoals een gebruiker met het wiel uitzoomt (de weergave schuift in 0,4 s, het script zet hem)."""
    _, gebied = gebied_3d()
    rv = gebied.spaces.active.region_3d
    pts = [o.matrix_world @ Vector(c) for o in bpy.context.scene.objects
           if o.type == "MESH" and o.visible_get() and (o.get("sj_stuk") or o.get("sj_pennen")) for c in o.bound_box]
    if not pts:
        return 0.05
    mn = Vector([min(p[i] for p in pts) for i in range(3)])
    mx = Vector([max(p[i] for p in pts) for i in range(3)])
    mid = (mn + mx) / 2
    breed = math.hypot(mx.x - mn.x, mx.y - mn.y)
    doel_d = max(0.95 * (mx.z - mn.z), 1.75 * breed)
    film["metingen"].setdefault("kader", []).append([round(v, 1) for v in (*mid, doel_d)])
    van_loc, van_d = rv.view_location.copy(), rv.view_distance
    tik = {"k": 0}

    def f(e):
        rv.view_location = van_loc.lerp(mid, e)
        rv.view_distance = van_d + (doel_d - van_d) * e
    return anim(duur, f)



# ---------------------------------------------------------------- Draw cut (nieuw in regisseur-33, uit cuts_lang.py)
def stukken():
    return [o for o in bpy.context.scene.objects if o.get("sj_stuk") and o.visible_get()]


def kader(objs, duur=0.6, factor=1.0, rot=None, hoger=0.0):
    """Weergave schuift naar deze objecten (zoals numpad . of het wiel). hoger: het midden schuift omlaag in de wereld,
    zodat de objecten hoger in beeld staan (onderin staat de tekst)."""
    _, gebied = gebied_3d()
    rv = gebied.spaces.active.region_3d
    pts = [o.matrix_world @ Vector(c) for o in objs for c in o.bound_box]
    if not pts:
        return 0.05
    mn = Vector([min(p[i] for p in pts) for i in range(3)])
    mx = Vector([max(p[i] for p in pts) for i in range(3)])
    doel_d = max((mx - mn).length * 1.25 * factor, 40.0)
    van_loc, van_d, van_rot = rv.view_location.copy(), rv.view_distance, rv.view_rotation.copy()
    naar_rot = rot if rot is not None else van_rot
    omhoog = naar_rot @ Vector((0, 1, 0))
    mid = (mn + mx) / 2 - omhoog * (hoger * doel_d)

    def f(e):
        rv.view_location = van_loc.lerp(mid, e)
        rv.view_distance = van_d + (doel_d - van_d) * e
        if rot is not None:
            rv.view_rotation = van_rot.slerp(rot, e)
    if duur <= 0:
        f(1.0)
        return 0.0
    return anim(duur, f)


def kies(ob, dx=0, dy=0):
    """Echte klik op het object; vangnet als de klik mist."""
    mw = ob.matrix_world
    vs = list(ob.data.vertices)[::max(1, len(ob.data.vertices) // 400)]
    co = [mw @ v.co for v in vs]
    mid = sum(co, Vector()) / len(co)
    beste = min(co, key=lambda p: (p - mid).length)
    q = scherm_punt(tuple(beste))
    if q:
        yield from naar(q[0] + dx, q[1] + dy)
        yield 0.08
        klik()
        yield 0.12
    if not ob.select_get() or bpy.context.view_layer.objects.active is not ob:
        film["vangnet"].append(f"kies {ob.name}")
        for o in bpy.context.selected_objects:
            o.select_set(False)
        ob.select_set(True)
        bpy.context.view_layer.objects.active = ob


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


# ---------------------------------------------------------------- nieuw in regisseur-35: Fit test (#457)
def shift_klik():
    """Shift vast, een tik wachten (anders ziet Blender de klik zonder Shift en valt het blok uit de keuze), klik, los."""
    code = D.keysym_to_keycode(XK.string_to_keysym("Shift_L"))
    xtest.fake_input(D, X.KeyPress, code)
    D.sync()
    yield 2.0 / FPS
    klik()
    yield 2.0 / FPS
    xtest.fake_input(D, X.KeyRelease, code)
    D.sync()


def punt_op(ob, frac_z=0.75):
    """Een schermpunt op het object (een hoekpunt bij het midden, iets naar boven)."""
    mw = ob.matrix_world
    co = [mw @ v.co for v in list(ob.data.vertices)[::max(1, len(ob.data.vertices) // 400)]]
    mn = Vector([min(p[i] for p in co) for i in range(3)])
    mx = Vector([max(p[i] for p in co) for i in range(3)])
    doel = Vector(((mn.x + mx.x) / 2, (mn.y + mx.y) / 2, mn.z + (mx.z - mn.z) * frac_z))
    beste = min(co, key=lambda p: (p - doel).length)
    return scherm_punt(tuple(beste))


def opzet35():
    """Niet opgenomen: add-on erin, paard laden, zijbalk klaar, printer A1 (de vorige Shorts laten het kiezen al zien)."""
    log(f"Blender {bpy.app.version_string}")
    bpy.ops.extensions.package_install_files(filepath=ZIP, repo="user_default", enable_on_install=True)
    yield 0.5
    paard, bed = laad_paard()
    kijk()
    yield 0.8
    for _ in range(14):
        if tabblad():
            break
        yield 0.4
    yield 0.4
    yield from sleep_zijbalk(PANEEL)
    bpy.context.scene.split_joints.printer = "A1"
    film["metingen"]["paneel"] = rect("UI")
    log(f"KORT paneel {rect('UI')} weergave {rect('WINDOW')}")
    return paard, bed


def verloop():
    paard, bed = yield from opzet35()
    inst = bpy.context.scene.split_joints
    w = rect("WINDOW")
    midden_x = w[0] + w[2] // 2
    rot0 = Quaternion((0, 0, 1), math.radians(float(os.environ.get("CC_Z0", "-8")))) @ \
        Quaternion((1, 0, 0), math.radians(78))
    zet_weergave(rot0, Vector((0, 0, float(os.environ.get("CC_MID0", "230")))), float(os.environ.get("CC_AFSTAND", "900")))
    xzet(midden_x - 120, w[1] + int(w[3] * 0.62))
    yield 0.6
    teken()
    K["sct"] = mss.mss()
    knop_split = ocr("Split to fit")
    K["sct"] = None
    begin_opname()
    deel("start")
    # 1. het paard steekt ver boven het gele kader van de A1 uit; de gebruiker draait er even omheen
    yield from sleep_middel(200, -10, 1.2)
    deel("heel")
    p = punt_op(paard, 0.45) or (midden_x, 1000)
    yield from naar(p[0], p[1])
    yield 0.08
    klik()
    deel("kies")
    yield 0.2
    if not paard.select_get():
        film["vangnet"].append("paard")
        paard.select_set(True)
        bpy.context.view_layer.objects.active = paard
    # 2. Split to fit
    teken()
    knop_split = ocr("Split to fit") or knop_split
    if knop_split:
        yield from naar(*knop_split)
    yield 0.1
    klik()
    deel("knop Split to fit")
    yield 1.0 / FPS
    st = stukken()
    if not st:
        film["vangnet"].append("split")
        bpy.context.view_layer.objects.active = paard
        paard.select_set(True)
        bpy.ops.split_joints.split_to_fit()
        st = stukken()
    bed.hide_set(True)
    film["metingen"]["stukken"] = len(st)
    film["metingen"]["groen"] = sum(1 for o in st if o.get("sj_status") == "groen")
    film["metingen"]["uitslag"] = inst.uitslag
    deel("gesplitst")
    yield from naar(knop_split[0] - 40 if knop_split else 800, (knop_split[1] + 95) if knop_split else 1000, 0.3)
    yield 0.35
    yield from naar(midden_x - 60, w[1] + int(w[3] * 0.55), 0.25)
    yield kader_alles(0.4)
    yield from sleep_middel(-220, 20, 1.2)
    # 3. More settings open, dan Make fit test
    teken()
    q = ocr("More settings", laatste=True)
    if q:
        yield from naar(q[0], q[1])
        yield 0.08
        klik()
    yield 0.2
    if not inst.meer:
        film["vangnet"].append("meer")
        inst.meer = True
    deel("meer")
    yield 0.25
    q = yield from druk("Make fit test")
    yield 1.0 / FPS
    proef = [o for o in bpy.context.scene.objects if o.get("sj_passing")]
    if not proef:
        film["vangnet"].append("fit test")
        bpy.ops.split_joints.passing_maak()
        proef = [o for o in bpy.context.scene.objects if o.get("sj_passing")]
    blok = next(o for o in proef if o["sj_passing"] == "blok")
    pennen = next(o for o in proef if o["sj_passing"] == "pennen")
    film["metingen"]["blok_mm"] = [round(v, 1) for v in blok.dimensions]
    film["metingen"]["spelingen"] = list(blok.get("sj_spelingen", []))
    deel("blok gemaakt")
    yield 0.2
    # 4. het blok staat achter het paard op de vloer: de gebruiker draait naar boven (dan ligt het naast de stukken),
    #    klikt blok en pennen. Sneller dan r1 (Daan #469 M3: na de klik meteen naar het grote blok).
    _, gebied = gebied_3d()
    rv = gebied.spaces.active.region_3d
    yield from naar(midden_x - 100, w[1] + int(w[3] * 0.6), 0.22)
    yield from sleep_middel(60, 300, 0.6)   # echte draai met de middelste knop: Blender kantelt naar boven
    yield kader([blok, pennen], 0.35, factor=float(os.environ.get("CC_BOVEN_F", "4.5")))
    yield 0.05
    film["metingen"]["boven_blok"] = [punt_op(blok, 0.9), punt_op(pennen, 0.9)]
    bb = [blok.matrix_world @ Vector(c) for c in blok.bound_box]
    bmn = Vector([min(p[i] for p in bb) for i in range(3)])
    bmx = Vector([max(p[i] for p in bb) for i in range(3)])
    q = scherm_punt(((bmn.x + bmx.x) / 2, (bmn.y + bmx.y) / 2, bmx.z))   # bovenvlak tussen gat 2 en 3: altijd dicht
    if q:
        yield from naar(*q, 0.3)
        yield 0.05
        klik()
        yield 0.08
    q = punt_op(pennen, 0.9)
    if q:
        yield from naar(*q, 0.22)
        yield 0.04
        yield from shift_klik()
        yield 0.12
    blok, pennen = bpy.data.objects.get(blok.name, blok), bpy.data.objects.get(pennen.name, pennen)
    film["metingen"]["gekozen"] = [o.name for o in bpy.context.selected_objects]
    if not (blok.select_get() and pennen.select_get()):
        film["vangnet"].append("blok kiezen")
        for o in bpy.context.selected_objects:
            o.select_set(False)
        blok.select_set(True)
        pennen.select_set(True)
        bpy.context.view_layer.objects.active = blok
    deel("blok gekozen")
    yield from naar(midden_x, w[1] + int(w[3] * 0.5), 0.2)
    # 5. zijbalk weg met de echte N-toets (Daan #469 M1: het blok moet de hele breedte krijgen), lokale weergave
    #    (numpad /), vooraanzicht (numpad 1), een paar stappen naar boven kantelen (numpad 8) zodat de gegraveerde
    #    getallen leesbaar zijn, en numpad . zodat blok en pennen het venster vullen
    xtoets("n")
    yield 0.15
    if bpy.context.screen and gebied_3d()[1].spaces.active.show_region_ui:
        film["vangnet"].append("zijbalk weg")
        gebied_3d()[1].spaces.active.show_region_ui = False
    deel("zijbalk weg")
    xtoets("KP_Divide")
    yield 0.22
    deel("lokaal")
    _, gebied = gebied_3d()
    rv = gebied.spaces.active.region_3d   # opnieuw ophalen: na numpad / houdt de oude verwijzing de weergave niet vast
    film["metingen"]["lokaal_rv"] = [list(rv.view_rotation), rv.view_distance, rv.is_perspective]
    xtoets("KP_1")
    yield 0.2
    for _ in range(int(os.environ.get("CC_KANTEL", "4"))):
        xtoets(os.environ.get("CC_KANTEL_TOETS", "KP_8"))
        yield 0.1
    xtoets("KP_Decimal")
    yield 0.2
    _, gebied = gebied_3d()
    rv = gebied.spaces.active.region_3d
    # muis op het punt waar twee wieltikken (zoom naar de muis, samen ±1,44 keer, GEZIEN 141 naar 98) het blok
    # midden in het venster laten uitkomen; anders plakt het blok tegen de linkerrand
    bs = [scherm_punt(tuple(blok.matrix_world @ Vector(c))) for c in blok.bound_box]
    bs = [b for b in bs if b]
    if bs:
        L, R = min(b[0] for b in bs), max(b[0] for b in bs)
        my = (min(b[1] for b in bs) + max(b[1] for b in bs)) // 2
        f_ = 1.44
        mx_ = (f_ * (L + R) - 1080) / (2 * (f_ - 1))
        yield from naar(max(40, min(1040, mx_)), my, 0.25)
    yield from wiel(True, int(os.environ.get("CC_WIEL", "2")))
    deel("voorkant")
    film["metingen"]["voor_rv"] = [list(rv.view_rotation), list(rv.view_location), rv.view_distance, rv.is_perspective]
    film["metingen"]["blok_scherm"] = [scherm_punt(tuple(blok.matrix_world @ Vector(c))) for c in blok.bound_box]
    yield 0.25
    # muis wijst de vier getallen langs
    import json as _j
    nums = []
    for g in _j.loads(blok.get("sj_gaten", "[]")):
        p = Vector(g["p"]) * eenheid() + Vector((0, -6.0 * eenheid(), 0))
        nums.append(scherm_punt(tuple(blok.matrix_world @ p)))
    nums = [n for n in nums if n]
    film["metingen"]["getallen_scherm"] = nums
    for n in nums:
        yield from naar(n[0], n[1] + 40, 0.32, boog=0.3)
        yield 0.35
    deel("getallen")
    # 6. zijbalk terug (N) en Export fit test
    yield from naar(midden_x, w[1] + int(w[3] * 0.4), 0.2)
    xtoets("n")
    yield 0.25
    if not gebied_3d()[1].spaces.active.show_region_ui:
        film["vangnet"].append("zijbalk terug")
        gebied_3d()[1].spaces.active.show_region_ui = True
    deel("zijbalk terug")
    teken()
    yield from druk("Export fit test")
    yield 0.2
    deel("export")
    yield 0.6
    yield from naar(midden_x - 40, w[1] + int(w[3] * 0.5), 0.3)
    yield from sleep_middel(-120, 0, 1.6)
    yield 0.2
    yield from sleep_middel(-90, 0, 1.6)
    yield 0.2
    deel("eind")
    einde_opname()
    film["metingen"]["bestanden"] = [o.get("sj_bestand", "") for o in proef]
    film["metingen"]["pennen_stukken"] = sum(int(o["sj_pennen"]) for o in bpy.context.scene.objects if o.get("sj_pennen"))
    with open(os.path.join(MAP, "film.json"), "w") as f:
        json.dump(film, f, indent=1)
    log(f"KORT klaar {json.dumps(film['metingen'])} vangnet {film['vangnet']}")
    bpy.ops.wm.quit_blender()
    yield None


def eenheid():
    return 1.0 / bpy.context.scene.unit_settings.scale_length / 1000.0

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
