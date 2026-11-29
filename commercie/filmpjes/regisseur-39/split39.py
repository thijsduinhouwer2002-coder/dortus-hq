"""Short Click Cuts "Too big for your bed? Split it to fit" zonder stem (issue #571, Regisseur 29 nov 2026).
Motor van regisseur-31/cuts8.py (v8b): echt Blender 5.3 met interface onder Xvfb 1080x1920, beeld voor beeld op een
klok van 1/30 s, echte X-muis, kliks en toetsen (XTest), scherm met mss. Click Cuts 1.1.8 van main.
Nieuw: het kader van het bed is rood (een draadkubus in de scène van de gebruiker), de printer staat vooraf op A1
(het kiezen toont v8b al), en na het close-up van het snijvlak gaat de gebruiker terug naar alle genummerde stukken.
    blender --gpu-backend opengl -p 0 0 1080 1920 start.blend --python split39.py -- <map> <click_cuts.zip> <modelmap>"""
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
    print(f"[split39] {t}", flush=True)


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
    with open("/tmp/cc8_ocr_v.pgm", "wb") as f_:
        f_.write(f"P5 {pgm.shape[1]} {pgm.shape[0]} 255\n".encode() + pgm.tobytes())
    r = subprocess.run(["tesseract", "/tmp/cc8_ocr_v.pgm", "stdout", "--psm", "11", "tsv"], capture_output=True,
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
    # r3: het kader als 12 rode buisjes van 3 mm (een draadkubus was op telefoonformaat te dun om te zien)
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


def kijk():
    venster, gebied = gebied_3d()
    with bpy.context.temp_override(window=venster, area=gebied):
        bpy.ops.screen.screen_full_area()
    venster, gebied = gebied_3d()
    sp = gebied.spaces.active
    sp.shading.type, sp.shading.light, sp.shading.color_type = "SOLID", "STUDIO", "OBJECT"
    sp.shading.show_cavity = True
    sp.shading.cavity_type = "BOTH"   # zoals regisseur-35 r2: gegraveerde nummers leesbaar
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


# ---------------------------------------------------------------- verloop
def opzet():
    """Niet opgenomen: add-on erin, paard laden, weergave en zijbalk klaarzetten."""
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
    bpy.context.scene.split_joints.printer = "A1"   # vooraf: het kiezen van de printer toont v8b al
    film["metingen"]["paneel"] = rect("UI")
    film["metingen"]["weergave"] = rect("WINDOW")
    log(f"KORT paneel {rect('UI')} weergave {rect('WINDOW')}")
    return paard, bed


def verloop():
    paard, bed = yield from opzet()
    w = rect("WINDOW")
    midden_x = w[0] + w[2] // 2
    rot0 = Quaternion((0, 0, 1), math.radians(12)) @ Quaternion((1, 0, 0), math.radians(78))
    zet_weergave(rot0, Vector((0, 0, 255.0)), float(os.environ.get("CC_AFSTAND", "820")))
    xzet(midden_x - 120, w[1] + int(w[3] * 0.62))
    yield 0.6
    # knoppen opzoeken voor de opname begint (de opname zelf moet vlot lopen)
    teken()
    K["sct"] = mss.mss()
    knop_printer = None
    knop_split = ocr("Split to fit")
    K["sct"] = None
    film["metingen"]["ocr"] = {"printer": knop_printer, "split": knop_split}
    log(f"KORT ocr printer {knop_printer} split {knop_split}")

    begin_opname()
    deel("start")
    # 1. seconde 0: de gebruiker draait meteen om het paard, dat ver boven het gouden kader uitsteekt
    yield from sleep_middel(230, -10, 1.3)
    deel("heel2")
    # 2. klik het paard
    p = scherm_punt((0, 0, HOOGTE * 0.5)) or (midden_x, 1000)
    yield from naar(p[0] + 25, p[1] + 10)
    yield 0.08
    klik()
    deel("kies")
    yield 0.2
    if not paard.select_get():
        film["vangnet"].append("paard")
        paard.select_set(True)
        bpy.context.view_layer.objects.active = paard
    inst = bpy.context.scene.split_joints
    film["metingen"]["printer"] = inst.printer
    # 4. Split to fit
    knop_split = ocr("Split to fit") or knop_split
    if knop_split:
        yield from naar(*knop_split)
    yield 0.12
    deel("knop")
    klik()
    t0 = time.time()
    yield 1.0 / FPS
    stukken = [o for o in bpy.context.scene.objects if o.get("sj_stuk")]
    if not stukken:
        film["vangnet"].append("split")
        bpy.context.view_layer.objects.active = paard
        paard.select_set(True)
        bpy.ops.split_joints.split_to_fit()
        stukken = [o for o in bpy.context.scene.objects if o.get("sj_stuk")]
    film["metingen"]["split_echte_s"] = round(time.time() - t0, 1)
    bed.hide_set(True)
    deel("klaar")
    pennen = sum(int(o["sj_pennen"]) for o in bpy.context.scene.objects if o.get("sj_pennen"))
    film["metingen"]["stukken"] = len(stukken)
    film["metingen"]["groen"] = sum(1 for o in stukken if o.get("sj_status") == "groen")
    film["metingen"]["pennen"] = pennen
    log(f"KORT split {len(stukken)} stukken, {film['metingen']['groen']} groen, {pennen} pennen")
    # de uitslag in het paneel even laten lezen, de muis zakt naar de regel
    yield from naar(knop_split[0] - 40 if knop_split else 800, (knop_split[1] + 95) if knop_split else 1000, 0.35)
    yield 0.45
    # 5. draaien met de middelste muisknop om de stukken
    yield from naar(midden_x - 60, w[1] + int(w[3] * 0.55), 0.3)
    yield kader_alles(0.45)
    deel("draai")
    yield from sleep_middel(-260, 30, 1.5)
    # 5b. More settings open en in het paneel naar de lijst met groene delen (nummers met vinkje) scrollen
    q = ocr("More settings", laatste=True)
    if q:
        yield from naar(q[0], q[1])
        yield 0.08
        klik()
    yield 0.15
    if not inst.meer:
        film["vangnet"].append("meer")
        inst.meer = True
    deel("lijst")
    z = rect("UI")
    yield from naar(z[0] + z[2] // 2, z[1] + int(z[3] * 0.55), 0.25)
    for _ in range(int(os.environ.get("CC_SCROL", "14"))):
        yield from wiel(False, 1)
        yield 1.0 / FPS
    deel("lijst_onder")
    yield 0.6
    for _ in range(int(os.environ.get("CC_SCROL", "14"))):
        yield from wiel(True, 1)
    yield 0.05
    # 6. dichtbij: klik het hoofd, lokale weergave (numpad /), draai naar het snijvlak met pengaten en nummer
    # r2: kies het stuk en het snijvlak met de meeste pengaten EN een nummer (in r1 koos het script het hoogste stuk,
    # een smalle plak, en miste de klik); klik op een punt waarvan een straal uit de weergave echt dat stuk raakt
    import json as _j
    beste = None
    for o in stukken:
        mid = Vector(o.get("sj_midden_mm", (0, 0, 0)))
        tel = {}
        for g in _j.loads(o.get("sj_gaten", "[]")):
            pt = Vector(g["p"])
            tel.setdefault((g["as"], 1.0 if pt[g["as"]] > mid[g["as"]] else -1.0), [[], []])[0].append(pt)
        for lb in _j.loads(o.get("sj_labels", "[]")):
            pt = Vector(lb["p"])
            k_ = (lb["as"], 1.0 if pt[lb["as"]] > mid[lb["as"]] else -1.0)
            if k_ in tel:
                tel[k_][1].append((pt, lb.get("tekst", "")))
        for k_, (gt, lbs) in tel.items():
            if not lbs:
                continue
            sc = (len(gt), -abs(k_[0] - 2) * 0.1)
            if beste is None or sc > beste[0]:
                beste = (sc, o, k_, gt, lbs)
    if beste is None:
        kop = max(stukken, key=lambda o: len(_j.loads(o.get("sj_gaten", "[]"))))
        gaten = _j.loads(kop.get("sj_gaten", "[]"))
    else:
        _, kop, (asn_b, kant_b), gt_b, lbs_b = beste
        gaten = None
    film["metingen"]["gekozen_stuk"] = [kop.name, beste[2] if beste else None, len(beste[3]) if beste else 0,
                                        [t for _, t in beste[4]] if beste else []]
    q = None
    _, gebied = gebied_3d()
    regio = next(r for r in gebied.regions if r.type == "WINDOW")
    from bpy_extras.view3d_utils import region_2d_to_origin_3d, region_2d_to_vector_3d
    venster = bpy.context.window_manager.windows[0]
    dg = bpy.context.evaluated_depsgraph_get()
    mw = kop.matrix_world
    mid_k = mw @ Vector(kop.get("sj_midden_mm", (0, 0, 0)))
    kand = sorted([mw @ v.co for v in list(kop.data.vertices)[::max(1, len(kop.data.vertices) // 300)]],
                  key=lambda p_: (p_ - mid_k).length)
    for p_ in kand[:120]:
        sp_ = scherm_punt(tuple(p_))
        if not sp_:
            continue
        rx, ry = sp_[0] - venster.x - regio.x, venster.y + venster.height - sp_[1] - regio.y
        o3 = region_2d_to_origin_3d(regio, gebied.spaces.active.region_3d, (rx, ry))
        v3 = region_2d_to_vector_3d(regio, gebied.spaces.active.region_3d, (rx, ry))
        raak, _, _, _, ob_r, _ = bpy.context.scene.ray_cast(dg, o3, v3)
        if raak and ob_r is not None and ob_r.name == kop.name:
            q = sp_
            break
    film["metingen"]["klik_stuk"] = q
    if q:
        yield from naar(q[0], q[1])
        yield 0.08
        klik()
        yield 0.15
    if not kop.select_get():
        film["vangnet"].append("stuk " + kop.name)
        for o in bpy.context.selected_objects:
            o.select_set(False)
        kop.select_set(True)
        bpy.context.view_layer.objects.active = kop
    deel("zoom")
    xtoets("KP_Divide")
    yield 0.35
    if beste is not None or gaten:
        if beste is not None:
            asn, kant = asn_b, kant_b
            # r3: midden op het nummer plus de twee dichtste pengaten (r2: nummer en gaten half buiten beeld)
            lp = lbs_b[0][0]
            dichtst = sorted(gt_b, key=lambda g_: (g_ - lp).length)[:2]
            vlak = kop.matrix_world @ ((lp * 2 + sum(dichtst, Vector())) / (2 + len(dichtst)))
            punten = gt_b
        else:
            tel = {}
            mid = Vector(kop.get("sj_midden_mm", (0, 0, 0)))
            for g in gaten:
                pt = Vector(g["p"])
                kant = 1.0 if pt[g["as"]] > mid[g["as"]] else -1.0
                tel.setdefault((g["as"], kant), []).append(pt)
            (asn, kant), punten = max(tel.items(), key=lambda kv: len(kv[1]))
            vlak = kop.matrix_world @ (sum(punten, Vector()) / len(punten))
        n = Vector((0, 0, 0))
        n[asn] = kant
        film["metingen"]["close_up"] = [int(kop["sj_stuk"]), asn, kant, len(punten)]
        _, gebied = gebied_3d()
        rv = gebied.spaces.active.region_3d
        van_rot, van_loc, van_d = rv.view_rotation.copy(), rv.view_location.copy(), rv.view_distance
        schuin = Vector((0.15, -0.2, 0.0)) if asn == 2 else Vector((0, 0, 0.25))
        naar_rot = (n + schuin).normalized().to_track_quat("Z", "Y")
        dicht = float(os.environ.get("CC_DICHT", "300"))
        yield from naar(midden_x - 80, w[1] + int(w[3] * 0.62), 0.25)
        p0 = (MUIS["x"], MUIS["y"])   # r2: geen middelste knop vast tijdens de gezette draai (Blender overschrijft hem)

        def draai(e):
            rv.view_rotation = van_rot.slerp(naar_rot, e)
            rv.view_location = van_loc.lerp(vlak, e)
            rv.view_distance = van_d + (dicht - van_d) * e
            xzet(p0[0] + 170 * e, p0[1] - 240 * e)
        yield anim(1.3, draai)
        q = scherm_punt(vlak)
        if q:
            yield from naar(q[0], q[1], 0.3)   # r3: wiel precies op het nummer, dan blijft het midden in beeld
        yield from wiel(True, 2)
        deel("zoom_dicht")
        yield 0.6
    # 7. terug naar alle stukken: lokale weergave uit, en nog een draai
    xtoets("KP_Divide")
    yield 0.1
    _, gebied = gebied_3d()
    rv = gebied.spaces.active.region_3d
    deel("alles")
    yield from naar(midden_x + 60, w[1] + int(w[3] * 0.6), 0.25)
    yield kader_alles(0.4)
    yield from sleep_middel(-200, 0, 1.6)
    yield from sleep_middel(-160, 0, 1.6)
    deel("eind")
    einde_opname()
    with open(os.path.join(MAP, "film.json"), "w") as f:
        json.dump(film, f, indent=1)
    log(f"KORT klaar {json.dumps(film['metingen'])} vangnet {film['vangnet']}")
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
