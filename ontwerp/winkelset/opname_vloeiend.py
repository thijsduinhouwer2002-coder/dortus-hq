"""Vloeiende opname van Click Joints Pro in Blender: 10 seconden, 60 beelden per seconde, staand 1080 x 1920. Starten met opname_vloeiend.sh.

Elk beeld is een schermafdruk van de echte Blender met het echte paneel. De klok van de film loopt per beeld 1/60 seconde door, hoe lang Blender ook
over dat beeld doet. Daardoor hapert er niets en valt de rekentijd vanzelf weg. Venster, thema, knoppen zoeken en klikken komen uit opname_blender.py.
  glad   de al gesneden robot: draaien, Exploded view aan, draaien, Exploded view uit (geen rekentijd, eerst deze)
  knop   de hele robot met rig: klik op Figure from rig (die rekende op 22 dec 600 s), daarna Exploded view
  film   python opname_vloeiend.py film <ruwmap> <uit.mp4>
Eerlijk: de klikken gaan echt door Blender. Het draaien van de camera zet het script, gelijk op met de muis zoals bij slepen met de middelste knop. De muispijl
komt er bij de film op, want een schermafdruk heeft er geen. Bij `knop` hoort in beeld te staan dat de wachttijd eruit is.
Omgeving: VENSTER=1080x1920 (anders 1920x1080, dan volgt een staande uitsnede de muis), UI=1.3, KLEUR=MATERIAL|RANDOM, BOGEN=0|1."""
import json, math, os, sys
BEELDEN, SEC = 60, 10.0


def film(ruw, uit):
    import subprocess
    import numpy as np
    from PIL import Image, ImageDraw
    info = json.load(open(os.path.join(ruw, "opname.json"), encoding="utf-8"))
    if not info.get("klaar"):
        sys.exit("opname.json zegt niet 'klaar'")
    if os.path.exists(uit):
        sys.exit(f"{uit} bestaat al, ik overschrijf niets")
    (b, h), rij = info["venster"], info["beelden"]
    staand = h > b
    k, s = (2.3 if staand else 1.5), 8              # pijl op 8x tekenen en per beeld op een achtste pixel plaatsen: ook langzaam bewegen blijft vloeiend
    vorm = [(0, 0), (0, 17), (4, 13.2), (6.8, 19.4), (9.6, 18.2), (6.9, 12.2), (12.4, 12.2)]
    maat, klaar = int(24 * k), {}

    def pijl(fx, fy):
        if (fx, fy) not in klaar:
            im = Image.new("RGBA", (maat * s, maat * s), (14, 19, 27, 0))
            p = [((x + 2) * k * s + fx, (y + 2) * k * s + fy) for x, y in vorm]
            d = ImageDraw.Draw(im)
            d.polygon(p, fill=(255, 255, 255, 255))
            d.line(p + p[:2], fill=(14, 19, 27, 255), width=int(1.5 * k * s), joint="curve")
            klaar[fx, fy] = im.resize((maat, maat), Image.LANCZOS)
        return klaar[fx, fy]
    mx = np.array([r["muis"][0] for r in rij], float)
    vak = h * 9 / 16                                # liggend venster: staande uitsnede die de muis rustig volgt
    w = np.exp(-0.5 * (np.arange(-90, 91) / 30.0) ** 2)
    pan = np.clip(np.convolve(np.pad(mx, 90, mode="edge"), w / w.sum(), "valid") - vak / 2, 0, max(0, b - vak))
    cmd = ["ffmpeg", "-v", "error", "-n", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", str(info["fps"]), "-i", "-", "-vf",
           "scale=out_color_matrix=bt709:out_range=tv", "-c:v", "libx264", "-preset", "medium", "-crf", "14", "-pix_fmt", "yuv420p", "-colorspace", "bt709",
           "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv", "-movflags", "+faststart", uit]
    f, vorig, gelijk = subprocess.Popen(cmd, stdin=subprocess.PIPE), None, 0
    for n, r in enumerate(rij):
        im = Image.open(os.path.join(ruw, r["png"])).convert("RGB")
        if im.size != (b, h):
            sys.exit(f"{r['png']} is {im.size}, verwacht {(b, h)}")
        x, y = r["muis"][0] - 2 * k, r["muis"][1] - 2 * k
        ix, iy = math.floor(x), math.floor(y)
        q = pijl(int((x - ix) * s), int((y - iy) * s))
        im.paste(q, (ix, iy), q)
        if not staand:
            im = im.resize((1080, 1920), Image.LANCZOS, box=(pan[n], 0, pan[n] + vak, h))
        ruwb = im.tobytes()
        gelijk += ruwb == vorig and r.get("beweegt", False)
        vorig = ruwb
        f.stdin.write(ruwb)
    f.stdin.close()
    if f.wait():
        sys.exit("ffmpeg gaf een fout")
    stap = max(math.dist(p["muis"], q["muis"]) for p, q in zip(rij, rij[1:]))
    print(f"[vloeiend] {uit}: {len(rij)} beelden, {len(rij) / info['fps']:.1f} s; stilstaand terwijl er iets hoort te bewegen: {gelijk} (moet 0 zijn); grootste muisstap {stap:.0f} px")


if len(sys.argv) > 1 and sys.argv[1] == "film":
    film(sys.argv[2], sys.argv[3])
    sys.exit(0)

# ====================================================================== in Blender
os.environ.setdefault("VENSTER", "1080x1920"); os.environ.setdefault("UI", "1.3"); os.environ.setdefault("BOGEN", "0")
os.environ.setdefault("KNIP", "1080" if os.environ["VENSTER"] == "1080x1920" else "1130")
_BRON = os.path.join(os.path.dirname(os.path.abspath(__file__)), "opname_blender.py")
_S = open(_BRON, encoding="utf-8").read(); _GRENS = "# ---------- het verloop"
assert _S.count(_GRENS) == 1, "opname_blender.py is veranderd: kop 'het verloop' niet gevonden"
exec(compile(_S[:_S.index(_GRENS)], _BRON, "exec"), globals())
INFO["fps"] = BEELDEN
STAAND, HEL = VENSTER[1] > VENSTER[0], [87.2]


def kijk(az, afstand, doel):                        # vervangt kijk() uit opname_blender.py: nu ook een beetje op en neer
    r3 = gebied().spaces.active.region_3d
    r3.view_perspective = "PERSP"
    r3.view_rotation = Euler((math.radians(HEL[0]), 0, math.radians(az))).to_quaternion()
    r3.view_distance, r3.view_location = afstand, doel
    r3.update()
    return r3


def hoog_venster():
    """Randloos venster van 1080 x 1920, dus hoger dan het scherm. Zonder SWP_NOSENDCHANGING knipt Windows het af op de schermhoogte."""
    import ctypes
    from ctypes import wintypes as wt
    u, raak = ctypes.windll.user32, []
    soort = ctypes.WINFUNCTYPE(wt.BOOL, wt.HWND, wt.LPARAM)

    def kies(hw, _):
        pid, naam = wt.DWORD(), ctypes.create_unicode_buffer(64)
        u.GetWindowThreadProcessId(wt.HWND(hw), ctypes.byref(pid)); u.GetClassNameW(wt.HWND(hw), naam, 64)
        if pid.value == os.getpid() and u.IsWindowVisible(wt.HWND(hw)) and naam.value.startswith("GHOST"):
            raak.append(hw)
        return True
    u.EnumWindows(soort(kies), 0)
    if not raak:
        raise RuntimeError("HOOG MISLUKT: venster van Blender niet gevonden")
    u.GetWindowLongPtrW.restype, u.GetWindowLongPtrW.argtypes = ctypes.c_ssize_t, [wt.HWND, ctypes.c_int]
    u.SetWindowLongPtrW.restype, u.SetWindowLongPtrW.argtypes = ctypes.c_ssize_t, [wt.HWND, ctypes.c_int, ctypes.c_ssize_t]
    u.SetWindowPos.argtypes = [wt.HWND, wt.HWND] + [ctypes.c_int] * 4 + [wt.UINT]
    u.SetWindowLongPtrW(raak[0], -16, (u.GetWindowLongPtrW(raak[0], -16) & ~0x00CF0000) | 0x80000000)      # titelbalk en rand weg
    u.SetWindowPos(raak[0], None, 400, 0, VENSTER[0], VENSTER[1], 0x0004 | 0x0010 | 0x0020 | 0x0400)


def onderkant_getekend():
    """Staat er ook iets in het deel dat onder het scherm uitsteekt? Zwart betekent: deze route kan hier niet."""
    import numpy as np
    pad = os.path.join(ARG[3], "toets.png")
    with bpy.context.temp_override(window=venster()):
        bpy.ops.wm.redraw_timer(type="DRAW_WIN_SWAP", iterations=1)
        bpy.ops.screen.screenshot(filepath=pad, check_existing=False)
    im = bpy.data.images.load(pad)
    p = np.array(im.pixels[:], dtype=np.float32).reshape(im.size[1], im.size[0], -1)
    bpy.data.images.remove(im)
    if p.shape[:2] != (VENSTER[1], VENSTER[0]) or (p[:700, :, 2] < 0.03).mean() > 0.5:
        raise RuntimeError(f"HOOG MISLUKT: schermafdruk {p.shape[1]}x{p.shape[0]}, onderkant leeg")
    os.remove(pad)


# ---------- een rustige hand: zacht op gang, zacht tot stilstand, en nooit kaarsrecht

def hand(t):
    t = max(0.0, min(1.0, t))
    return t * t * t * (10 - 15 * t + 6 * t * t)


def neem(beweegt):
    n = len(INFO["beelden"])
    beeld()
    INFO["beelden"][n]["beweegt"], INFO["beelden"][n]["muis"] = beweegt, [round(MUIS[0], 3), round(MUIS[1], 3)]


def rust(sec):
    for _ in range(round(sec * BEELDEN)):
        neem(False)
        yield 0.0


def ga(x, y, sec, boog=0.05):
    x0, y0, n = MUIS[0], MUIS[1], round(sec * BEELDEN)
    for i in range(1, n + 1):
        e = hand(i / n)
        zij = boog * math.sin(math.pi * e)
        MUIS[0], MUIS[1] = x0 + (x - x0) * e - (y - y0) * zij, y0 + (y - y0) * e + (x - x0) * zij
        stuur("MOUSEMOVE")
        yield 0.01                                  # Blender verwerkt de beweging zelf: de knop licht op
        neem(0.1 < i / n < 0.9)
        yield 0.0


def sleep(dx, dy, sec):
    """Draaien zoals met de middelste muisknop: het model volgt de hand. Graden per pixel gelijk aan de standaard van Blender."""
    gr = 0.4 / bpy.context.preferences.system.ui_scale
    x0, y0, a0, h0, n = MUIS[0], MUIS[1], CAM["az"], HEL[0], round(sec * BEELDEN)
    for i in range(1, n + 1):
        e = hand(i / n)
        MUIS[0], MUIS[1] = x0 + dx * e, y0 + dy * e
        HEL[0] = h0 + dy * e * gr
        camera(a0 - dx * e * gr)
        neem(0.1 < i / n < 0.9)
        yield 0.0


def druk(woord):
    if woord not in onder_muis():
        raise RuntimeError(f"De muis staat niet op {woord}")
    deel(f"klik_{woord}_{len(INFO['delen'])}")
    yield from klik(6)


def open_scherm():
    w = venster()
    if STAAND:
        hoog_venster()
    for _ in range(12):
        if (w.width, w.height) == VENSTER:
            break
        yield 0.4
    if (w.width, w.height) != VENSTER:
        raise RuntimeError(f"{'HOOG MISLUKT: ' if STAAND else ''}venster is {w.width}x{w.height}, verwacht {VENSTER}")
    with bpy.context.temp_override(window=w, area=gebied(), region=regio()):
        bpy.ops.screen.screen_full_area(use_hide_panels=True)
    yield 0.6
    weergave()
    yield 0.8
    if STAAND:
        onderkant_getekend()
    yield from tabblad()
    yield 0.6


def plek():
    """Punt in het 3D-venster waar de hand gaat draaien, links onder het midden van het figuur."""
    rw = regio()
    links = max(rw.x, VENSTER[0] - KNIP)
    return links + (rw.x + rw.width - links) * 0.36, VENSTER[1] * 0.60


def verloop():
    sc = bpy.context.scene
    yield from open_scherm()
    inst, stukken = sc.click_joints, [o for o in delen() if o.get("cj_figuur")]
    if MODUS == "glad":
        if len(stukken) < 2:
            raise RuntimeError("Voor `glad` is een al gesneden robot nodig (figuren/robot.blend)")
        gebied().spaces.active.overlay.show_bones = False
        inst.toon_bereik, start = os.environ["BOGEN"] == "1", stukken[0]
    else:
        start = next(o for o in sc.objects if o.type == "MESH" and o.name == "Robot")
        if stukken:
            raise RuntimeError("De robot is al gesneden; gebruik figuren/robot-rig.blend")
    for o in bpy.context.view_layer.objects:
        o.select_set(False)
    start.select_set(True)
    bpy.context.view_layer.objects.active = start
    x, y = plek()
    if MODUS == "glad":
        inst.uit_elkaar = True                      # camera ver genoeg voor de delen uit elkaar, dan hoeft er in beeld niet gezoomd te worden
        afstand, doel = pas(hoeken(), 20.0, hoogte=0.86, breedte=0.90)
        inst.uit_elkaar = False
        knop = yield from zoek("uit_elkaar", scrol=7)
    else:
        afstand, doel = pas(hoeken(), 20.0, hoogte=0.66, breedte=0.70)
        knop = yield from zoek("figuur_uit_rig", niet="meer=True")
    if not knop:
        raise RuntimeError("Knop niet gevonden in het paneel")
    INFO["knop"] = [round(v) for v in knop]
    yield from wijs(x, y)
    MUIS[0], MUIS[1] = x, y
    camera(20.0, afstand, doel)
    yield 0.5

    deel("begin")
    yield from rust(0.4)
    yield from sleep(150, 14, 1.3)
    if MODUS == "glad":
        for aan, terug, draai, duur in ((True, 0.9, -260, 2.0), (False, 0.8, 140, None)):
            yield from ga(*knop[:2], 1.0)
            yield from rust(0.2)
            yield from druk("uit_elkaar")
            yield 0.4
            if inst.uit_elkaar != aan:
                raise RuntimeError("De klik op Exploded view deed niets")
            yield from rust(0.35)
            yield from ga(x + (100 if aan else -40), y, terug)
            rest = SEC - len(INFO["beelden"]) / BEELDEN
            yield from sleep(draai, -10, duur or max(0.5, rest))
        return
    yield from ga(*knop[:2], 1.0)
    yield from rust(0.2)
    yield from druk("figuur_uit_rig")
    t0 = time.time()
    for _ in range(40):                             # de volgende stap komt pas als Blender klaar is met rekenen: geen beelden, dus geen wachttijd in de film
        yield 0.25
        if any(o.get("cj_deel") for o in sc.objects):
            break
    INFO["rekentijd_s"] = round(time.time() - t0, 1)
    stukken = [o for o in delen() if o.get("cj_figuur")]
    log(f"Figure from rig klaar na {INFO['rekentijd_s']} s: {len(stukken)} delen")
    if len(stukken) < 2:
        raise RuntimeError("Figure from rig gaf geen losse delen")
    gebied().spaces.active.overlay.show_bones = False
    inst.toon_bereik = os.environ["BOGEN"] == "1"
    hier = list(MUIS)
    knop = yield from zoek("uit_elkaar", scrol=7)
    if not knop:
        raise RuntimeError("Exploded view niet gevonden")
    for _ in range(knop[2] * 4 + 8):
        stuur("WHEELUPMOUSE", "PRESS")
        yield 0.04
    yield from wijs(*hier)
    MUIS[0], MUIS[1] = hier
    camera()
    yield 0.4
    deel("resultaat")
    yield from rust(0.45)
    yield from ga(x, y, 1.05)
    yield from sleep(170, -8, 1.1)
    yield from ga(knop[0], VENSTER[1] * 0.45 if knop[2] else knop[1], 1.05)
    for _ in range(knop[2] * 4):                    # echt scrollen, een tik van het wiel per drie beelden
        stuur("WHEELDOWNMOUSE", "PRESS")
        yield 0.05
        yield from rust(0.05)
    if knop[2]:
        yield 0.3
        yield from ga(*knop[:2], 0.5)
    yield from rust(0.2)
    yield from druk("uit_elkaar")
    yield 0.4
    if not inst.uit_elkaar:
        raise RuntimeError("De klik op Exploded view deed niets")
    yield from rust(0.3)
    yield from ga(x + 100, y, 0.7)
    yield from sleep(-240, -8, max(0.8, SEC - len(INFO["beelden"]) / BEELDEN))


def einde(goed):
    INFO["klaar"], INFO["blender"], INFO["pro"] = goed, bpy.app.version_string, pro_versie()
    with open(os.path.join(ARG[3], "opname.json"), "w", encoding="utf-8") as f:
        json.dump(INFO, f, indent=1)
    log(f"{'KLAAR' if goed else 'MISLUKT'}: {len(INFO['beelden'])} beelden in {ARG[3]}")
    bpy.context.window_manager.clipboard = KLADBLOK
    bpy.ops.wm.quit_blender()


def tik():
    try:
        return next(GANG)
    except StopIteration:
        einde(True)
    except Exception as e:       # noqa: BLE001
        import traceback
        traceback.print_exc()
        log(f"FOUT {e}")
        einde(False)
    return None


if MODUS not in ("glad", "knop") or "--enable-event-simulate" not in sys.argv:
    log("STOP: gebruik opname_vloeiend.sh glad of knop")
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
