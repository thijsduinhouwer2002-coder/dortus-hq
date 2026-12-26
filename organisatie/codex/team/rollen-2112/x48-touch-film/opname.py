"""Kopie voor de film Click Together (X48, 25 dec 2026) van x31-film/opname.py. Nieuw: "indeling" staat uit (vensters zoals in touch-lang),
{"py": ...} mag ook als 3D-doel, en de stap `reken`.
Opnamestraat touch-lang (24 dec 2026): echte Blender met venster, echte X-muis en toetsen, vaste beeldklok.
Draait binnen Blender, start via neem_op.sh. Leest een stappenlijst (json) en schrijft beelden/000000.jpg enz. plus film.json.

Klok: elk beeld is precies 1/30 s filmtijd. Per beeld: invoer sturen, Blender laten verwerken en tekenen, scherm vangen.
Zoeken naar knoppen (OCR), laden en rekenen kosten dus geen filmtijd; de echte seconden staan per stap in film.json.

Stappenlijst: {"instel": {...}, "stappen": [{"doe": "...", ...}]}. Elke stap mag "label" hebben.
DOEL (waar de muis heen gaat):
  [x, y]                                   schermpunt
  {"tekst": "Import", "vak": "nieuw"}      knop of tekst via OCR; ook "dx", "dy" (verschuiving), "welke" (0 = bovenste, -1 = onderste)
      vak: scherm (standaard), boven, paneel (N-balk), beeld (3D), outliner, eigenschappen, nieuw (wat na de vorige klik verscheen), [x,y,b,h]
  {"tab": "Click Together"}                staand tabblad in de N-balk
  {"bot": "Mia/J_Bip_L_Hand", "deel": 0.5} punt op een bot (0 = begin, 1 = eind)
  {"punt3d": [x, y, z]}  of  {"object": "Mia"}
STAPPEN ("sec" en "duur" zijn seconden filmtijd):
  wacht      sec
  muis       naar DOEL, duur
  klik       op DOEL (mag weg), knop 1/2/3, dubbel true, met "shift"
  toets      toets "n", "ctrl+Tab", "Return", "Escape", "KP_1"
  typ        tekst, per_teken (sec)
  sleep      van DOEL, naar DOEL, knop, duur            knop ingedrukt houden en slepen
  wiel       tikken (plus = omhoog), op DOEL
  beeld      kijk "voor/achter/links/rechts/boven" of [azimut, hoogte], of draai [azimut, hoogte] erbij; midden (3D-DOEL of lijst
             daarvan), afstand (m) of zoom (2 = twee keer zo dichtbij), duur; "ortho" true/false
  bot        bot "Mia/J_...", draai [x, y, z] graden om wereldassen, of lokaal true; schuif [x,y,z] m; duur. Mag ook "botten": [{...}]
  richt      bot, punt (3D-DOEL, bv. de hand), doel (3D-DOEL), deel 0-1, duur: arm draait tot de hand naar het doel wijst
  bot_echt   bot, graden (in beeld, plus = tegen de klok; getal of naam uit een python-stap): echte klik op het bot, R, muis in een boog, klik
  wacht_tot  waar "python-uitdrukking", max (sec echte tijd), film (sec die er hooguit van in beeld komen)
  zeker      als klik, met waar en nog: kwam de klik niet aan, dan buiten beeld opnieuw
  reken      klaar "python-uitdrukking", om (sec), max, stil true: wachten op de add-on met af en toe een beeld
  python     code; valt buiten de film (geen beelden). Klaar: bpy, Vector, math, film, bot_van("Mia/J_.."), v3d(), stokjes()
             (alleen lijfbotten, dun) en belicht() (VRoid-materiaal met schaduw, nodig om vingers te zien)
  merk       naam: tijdstip in film.json onder "merken"
  opname     aan true/false: stil doorwerken zonder beelden
X31 erbij: DOEL {"py": "uitdrukking"} geeft (x, y); {"rel": [dx, dy]} vanaf de muis; {"tab_eig": "SCENE"} pictogram in Properties;
  bij tekst ook "vakx" (0-1, plek in het vak), "kies": "rechts", en tekst "=uitdrukking".
  eis        waar, wat, nood: klopt `waar` niet, dan Escape en `nood` (python) en een regel in "vangnet"; helpt dat niet, dan stoppen
  rij        naam (of "=uitdrukking"), met: klik op een regel in de Outliner, met controle van de keuze
  klik_tot   op, zie, max: klik tot een andere tekst in beeld komt
  leer_tabs  buiten beeld: waar zitten de pictogrammen in Properties?
  meet       naam, waarde (uitdrukking): getal in film.json onder "metingen"
  schuif     objecten {naam: [x, y, z]}, duur: voorwerpen verplaatsen in beeld
Een klik op tekst die niet gevonden wordt stopt de opname niet, maar komt in "vangnet"; de eis erna herstelt het.
"""
import json
import math
import os
import re
import subprocess
import sys
import time
import traceback

import bpy
import numpy as np
from mathutils import Quaternion, Vector

sys.path.insert(0, os.environ.get("CJ_PYLIB", "/tmp/pylib"))
import mss  # noqa: E402
from Xlib import X, XK  # noqa: E402
from Xlib import display as xdisplay  # noqa: E402
from Xlib.ext import xtest  # noqa: E402

LIJST, MAP = sys.argv[sys.argv.index("--") + 1:][:2]
PLAN = json.load(open(LIJST))
INSTEL = {"ui_scale": 1.4, "licht": "MATERIAL", "tijdlijn": False, "lussen": 3, "kwaliteit": 2, "indeling": False,
          **PLAN.get("instel", {})}
FPS = 30
BR, HO = 1920, 1080
os.makedirs(f"{MAP}/beelden", exist_ok=True)
X_ = xdisplay.Display()
X_.xfixes_query_version()
K = {"n": 0, "b": 0, "snel": 3, "over": 0, "lus": 0, "stil": 0.0, "haken": [], "aan": True, "voor": None, "ff": None, "t0": None}
MUIS = [900, 600]
film = {"fps": FPS, "maat": [BR, HO], "stappen": [], "kliks": [], "toetsen": [], "merken": {}, "vangnet": [], "muis": [], "metingen": {}}
SCT = getattr(mss, "MSS", None) or mss.mss; SCT = SCT()


def log(*t):
    print("[opname]", *t, flush=True)


def tijd():
    return round(K["n"] / FPS, 3)


class Stil(float):
    """yield Stil(s): zoveel echte seconden wachten zonder beelden."""


# ------------------------------------------------------------ X-invoer
def xzet(x, y):
    MUIS[:] = [max(0, min(BR - 1, int(round(x)))), max(0, min(HO - 1, int(round(y))))]
    xtest.fake_input(X_, X.MotionNotify, x=MUIS[0], y=MUIS[1])
    X_.sync()


def xknop(k, neer):
    xtest.fake_input(X_, X.ButtonPress if neer else X.ButtonRelease, k)
    X_.sync()


def xcode(code, neer):
    xtest.fake_input(X_, X.KeyPress if neer else X.KeyRelease, code)
    X_.sync()


MODS = {"ctrl": "Control_L", "shift": "Shift_L", "alt": "Alt_L"}
TEKENS = {" ": "space", ".": "period", "-": "minus", ",": "comma", "/": "slash", "_": "underscore", ":": "colon"}


def modcode(m):
    return X_.keysym_to_keycode(XK.string_to_keysym(MODS[m]))


def xtoets(combi):
    *mods, naam = combi.split("+")
    sym = XK.string_to_keysym(TEKENS.get(naam, naam))
    code = X_.keysym_to_keycode(sym)
    if not code:
        raise ValueError(f"onbekende toets {combi!r}")
    if X_.keycode_to_keysym(code, 0) != sym and X_.keycode_to_keysym(code, 1) == sym and "shift" not in mods \
            and not naam.startswith("KP_"):
        mods.append("shift")
    for m in mods:
        xcode(modcode(m), True)
    xcode(code, True)
    xcode(code, False)
    for m in reversed(mods):
        xcode(modcode(m), False)


# ------------------------------------------------------------ vangen
def grijp():
    g = SCT.grab({"left": 0, "top": 0, "width": BR, "height": HO})
    return np.frombuffer(g.raw, np.uint8).reshape(HO, BR, 4).copy()


def met_muis(a):
    """De echte aanwijzer van X (vorm en plek) in het beeld zetten; mss vangt hem zelf niet."""
    c = X_.xfixes_get_cursor_image(X_.screen().root)
    b, h = c.width, c.height
    if b < 2 or h < 2:
        return a
    p = np.array(c.cursor_image, np.uint32).reshape(h, b)
    x, y = c.x - c.xhot, c.y - c.yhot
    x0, y0, x1, y1 = max(0, x), max(0, y), min(BR, x + b), min(HO, y + h)
    if x1 <= x0 or y1 <= y0:
        return a
    p = p[y0 - y:y1 - y, x0 - x:x1 - x]
    alfa = ((p >> 24) & 255)[..., None].astype(np.float32) / 255
    kl = np.stack([p & 255, (p >> 8) & 255, (p >> 16) & 255], -1).astype(np.float32)   # al vermenigvuldigd met alfa
    v = a[y0:y1, x0:x1, :3]
    v[:] = np.clip(kl + v * (1 - alfa), 0, 255).astype(np.uint8)
    return a


def vang():
    if K["ff"] is None:
        K["ff"] = subprocess.Popen(
            ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr0", "-s", f"{BR}x{HO}", "-r", str(FPS), "-i", "-",
             "-threads", "2", "-pix_fmt", "yuvj444p", "-q:v", str(INSTEL["kwaliteit"]), "-start_number", "0",
             f"{MAP}/beelden/%06d.jpg"], stdin=subprocess.PIPE)
        K["t0"] = time.time()
    a = grijp()
    film["muis"].append([K["n"], *MUIS])
    K["ff"].stdin.write(met_muis(a).tobytes())


# ------------------------------------------------------------ vakken en doelen
def v3d():
    w = bpy.context.window_manager.windows[0]
    a = next((a for a in w.screen.areas if a.type == "VIEW_3D"), None)
    if a is None:
        raise RuntimeError("geen 3D-venster in beeld")
    return w, a


def regio(soort):
    return next(r for r in v3d()[1].regions if r.type == soort)


def rechthoek(r):
    h = bpy.context.window_manager.windows[0].height
    return [r.x, h - r.y - r.height, r.width, r.height]


def vak(v):
    if isinstance(v, (list, tuple)):
        return list(v)
    if v == "boven":
        return [0, 0, BR, 80]
    if v == "paneel":
        return rechthoek(regio("UI"))
    if v == "beeld":
        return rechthoek(regio("WINDOW"))
    if v in ("outliner", "eigenschappen"):
        t = {"outliner": "OUTLINER", "eigenschappen": "PROPERTIES"}[v]
        return rechthoek(next(a for a in v3d()[0].screen.areas if a.type == t))
    if v == "nieuw" and K["voor"] is not None:
        d = np.abs(grijp()[..., :3].astype(np.int16) - K["voor"][..., :3]).max(-1) > 12
        # alleen stevige veranderingen (menu, venster), geen losse pixels
        rij, kol = np.where(d.sum(1) > 40)[0], np.where(d.sum(0) > 20)[0]
        if len(rij) and len(kol):
            return [int(kol[0]), int(rij[0]), int(kol[-1] - kol[0] + 1), int(rij[-1] - rij[0] + 1)]
    return [0, 0, BR, HO]


def lees(beeld, schaal=2, grens=None):
    """OCR: lijst van regels, elke regel een lijst (woord, x, y, b, h) in beeldpunten van `beeld`.
    Met grens: alleen lichte letters (ook goed op blauwe knoppen); zonder: grijs (ook gedimde tekst)."""
    g = 255 - beeld[..., :3].mean(-1).astype(np.uint8)
    if grens:
        g = np.where(g < 255 - grens, 0, 255).astype(np.uint8)
    g = np.repeat(np.repeat(g, schaal, 0), schaal, 1)
    r = subprocess.run(["tesseract", "-", "stdout", "--psm", "11", "tsv"], capture_output=True, env={**os.environ, "OMP_THREAD_LIMIT": "2"},
                       input=f"P5 {g.shape[1]} {g.shape[0]} 255\n".encode() + g.tobytes())
    regels = {}
    for regel in r.stdout.decode(errors="ignore").splitlines()[1:]:
        d = regel.split("\t")
        if len(d) == 12 and d[11].strip():
            regels.setdefault(tuple(d[2:5]), []).append((d[11].strip(), *(int(q) // schaal for q in d[6:10])))
    return [sorted(r, key=lambda w: w[1]) for r in regels.values()]


def schoon(s):
    return re.sub(r"[^a-z0-9]", "", s.lower())


def vind(regels, tekst, vooraan=True):
    """vooraan: een regel die met de tekst begint gaat voor. "Vertices" is dan niet "Dissolve Vertices", ook niet als de eerste iets slechter leesbaar is."""
    from difflib import SequenceMatcher
    doel = [schoon(w) for w in tekst.split() if schoon(w)]
    uit = []
    for r in regels:
        r = [w for w in r if schoon(w[0])]
        for i in range(len(r) - len(doel) + 1):
            s = [SequenceMatcher(None, schoon(r[i + j][0]), d).ratio() if len(d) > 3 else float(schoon(r[i + j][0]) == d)
                 for j, d in enumerate(doel)]
            if min(s) >= 0.75:
                ws = r[i:i + len(doel)]
                x0, y0 = min(w[1] for w in ws), min(w[2] for w in ws)
                x1, y1 = max(w[1] + w[3] for w in ws), max(w[2] + w[4] for w in ws)
                extra = vooraan and any(len(re.sub("[^A-Za-z]", "", w[0])) > 2 for w in r[i + len(doel):])     # "Scale to Deltas" is niet "Scale"
                uit.append((round(sum(s) / len(s) - (0.3 if vooraan and i else 0.25 if extra else 0), 2), [x0, y0, x1 - x0, y1 - y0]))
    if not uit:
        return []
    best = max(u[0] for u in uit)
    return sorted([u[1] for u in uit if u[0] >= best - 0.02], key=lambda v: (v[1], v[0]))


def zoek_tekst(d):
    """Zoekt buiten de filmtijd; geeft het vak van de tekst op het scherm."""
    staand = "tab" in d
    for poging in range(8):
        yield Stil(0.15 + 0.15 * poging)
        if staand:
            z = vak("paneel")
            v = [z[0] + z[2] - int(26 * INSTEL["ui_scale"]), z[1], int(26 * INSTEL["ui_scale"]), z[3]]
        else:
            v = vak(d.get("vak", "scherm"))
        a = grijp()[v[1]:v[1] + v[3], v[0]:v[0] + v[2]]
        if staand:   # tekst loopt van boven naar onder: kwartslag linksom
            a = np.rot90(a, 1)
        regels = lees(a, *((2, 165), (2, None), (3, 150), (3, None))[poging % 4])
        q = vind(regels, d.get("tab") or d["tekst"], d.get("kies") != "rechts")
        if q:
            x, y, b, h = max(q, key=lambda r: r[0]) if d.get("kies") == "rechts" else q[min(d.get("welke", 0), len(q) - 1)]
            if staand:
                x, y, b, h = a.shape[0] - y - h, x, h, b
            return [v[0] + x, v[1] + y, b, h]
    raise RuntimeError(f"niet gevonden: {d}; gelezen: {[' '.join(w[0] for w in r) for r in regels][:60]}")


def bot_van(naam):
    fig, b = naam.split("/", 1)
    ob = bpy.data.objects.get(fig)
    if ob is None or ob.type != "ARMATURE":
        ob = next(o for o in bpy.data.objects if o.type == "ARMATURE" and (o.name.startswith(fig) or fig in [c.name for c in o.children]))
    return ob, ob.pose.bones[b]


def plek3d(d):
    if isinstance(d, list):
        if d and isinstance(d[0], (int, float)):
            return Vector(d)
        ps = [plek3d(q) for q in d]
        return sum(ps, Vector()) / len(ps)
    if "py" in d:
        return Vector(eval(d["py"], RUIMTE))
    if "bot" in d:
        ob, b = bot_van(d["bot"])
        return ob.matrix_world @ b.head.lerp(b.tail, d.get("deel", 0.5))
    if "object" in d:
        ob = bpy.data.objects[d["object"]]
        return ob.matrix_world @ (sum((Vector(c) for c in ob.bound_box), Vector()) / 8)
    return Vector(d["punt3d"])


def op_scherm(p):
    from bpy_extras.view3d_utils import location_3d_to_region_2d
    r = regio("WINDOW")
    q = location_3d_to_region_2d(r, v3d()[1].spaces.active.region_3d, p)
    if q is None:
        raise RuntimeError("punt ligt buiten beeld")
    return r.x + q.x, v3d()[0].height - (r.y + q.y)


def punt(d):
    if isinstance(d, (list, tuple)):
        return d[0], d[1], None
    if "py" in d:
        x, y = eval(d["py"], RUIMTE)
        return x, y, None
    if "rel" in d:
        return MUIS[0] + d["rel"][0], MUIS[1] + d["rel"][1], None
    if "tab_eig" in d:
        if d["tab_eig"] not in K.get("tabs", {}):
            raise RuntimeError(f"pictogram {d['tab_eig']} niet geleerd: {K.get('tabs')}")
        return *K["tabs"][d["tab_eig"]], None
    if "tekst" in d or "tab" in d:
        if d.get("tekst", "").startswith("="):
            d = {**d, "tekst": eval(d["tekst"][1:], RUIMTE)}
        v = yield from zoek_tekst(d)
        if "vakx" in d:
            z = vak(d["vak"])
            return z[0] + z[2] * d["vakx"], v[1] + v[3] / 2, v
        return v[0] + v[2] / 2 + d.get("dx", 0), v[1] + v[3] / 2 + d.get("dy", 0), v
    x, y = op_scherm(plek3d(d))
    return x + getal(d.get("dx", 0)), y + d.get("dy", 0), None


# ------------------------------------------------------------ bewegen
def zacht(t):
    return t * t * t * (t * (6 * t - 15) + 10)


def anim(duur, f, lussen=2):
    """f(e) per beeld, e loopt zacht van 0 naar 1. Wat python zelf verandert tekent Blender in dezelfde lus (1),
    echte muisinvoer pas in de volgende (2)."""
    n0, N = K["b"], max(1, round(duur * FPS))

    def haak():
        t = min(1.0, (K["b"] - n0 + 1) / N)
        f(zacht(t))
        K["snel"] = lussen
        return t < 1
    K["haken"].append(haak)
    return N / FPS


def glij(x, y, duur=None):
    x0, y0 = MUIS
    d = math.hypot(x - x0, y - y0)
    if d < 2:
        return 1 / FPS
    duur = duur or max(0.35, min(0.95, 0.3 + d / 1700))
    b = min(26, d * 0.05)
    nx, ny = -(y - y0) / d * b, (x - x0) / d * b
    return anim(duur, lambda e: xzet(x0 + (x - x0) * e + nx * math.sin(math.pi * e), y0 + (y - y0) * e + ny * math.sin(math.pi * e)))


def hertekenen():
    if not any(a.type == "VIEW_3D" for w in bpy.context.window_manager.windows for a in w.screen.areas):
        return   # importvenster over het hele scherm: niets te hertekenen
    for a in v3d()[0].screen.areas:
        if a.type == "VIEW_3D":
            a.tag_redraw()


def klik(k=1, label=None, doelvak=None):
    K["voor"] = grijp()
    xknop(k, True)
    film["kliks"].append({"t": tijd(), "beeld": K["n"], "x": MUIS[0], "y": MUIS[1], "knop": k, "label": label, "vak": doelvak})


# ------------------------------------------------------------ stappen
def netjes():
    """Schijven en mappen van deze computer horen niet in beeld: zijbalk van het bestandsvenster dicht."""
    iets = False
    for a in bpy.context.window_manager.windows[0].screen.areas:
        if a.type == "FILE_BROWSER" and a.spaces.active.show_region_toolbar:
            a.spaces.active.show_region_toolbar = False
            iets = True
    return iets


def s_wacht(s):
    yield s["sec"]


def s_muis(s):
    try:
        x, y, _ = yield from punt(s["naar"])
    except RuntimeError as e:
        film["vangnet"].append({"t": tijd(), "wat": f"muisdoel gemist: {str(e)[:300]}"})
        return
    yield glij(x, y, s.get("duur"))


def s_klik(s):
    v = None
    if "op" in s:
        try:
            x, y, v = yield from punt(s["op"])
        except RuntimeError as e:
            film["vangnet"].append({"t": tijd(), "wat": f"klik gemist: {str(e)[:300]}"})
            log("klik gemist", str(e)[:300])
            return
        yield glij(x, y, s.get("duur"))
        log("klik op", s.get("label") or s["op"], [round(x), round(y)], v)
        yield s.get("rust", 0.15)
    k = s.get("knop", 1)
    mods = s.get("met", "").split("+") if s.get("met") else []
    for m in mods:
        xcode(modcode(m), True)
    for i in range(2 if s.get("dubbel") else 1):
        klik(k, s.get("label") or (s.get("op") or {}).get("tekst") if isinstance(s.get("op"), dict) else s.get("label"), v)
        yield 2 / FPS
        xknop(k, False)
        yield 1 / FPS
    for m in mods:
        xcode(modcode(m), False)
    yield s.get("na", 0.3)


def s_toets(s):
    K["voor"] = grijp()
    film["toetsen"].append({"t": tijd(), "toets": s["toets"]})
    xtoets(s["toets"])
    yield s.get("na", 0.3)


def s_typ(s):
    film["toetsen"].append({"t": tijd(), "typ": s["tekst"]})
    for c in s["tekst"]:
        xtoets(c)
        yield s.get("per_teken", 0.1)


def s_sleep(s):
    if "van" in s:
        x, y, _ = yield from punt(s["van"])
        yield glij(x, y)
        yield 0.1
    k = s.get("knop", 1)
    x, y, _ = yield from punt(s["naar"])
    klik(k, s.get("label"))
    yield 2 / FPS
    yield glij(x, y, s.get("duur", 1.0))
    yield 2 / FPS
    xknop(k, False)
    yield 0.2


def s_wiel(s):
    if "op" in s:
        x, y, _ = yield from punt(s["op"])
        yield glij(x, y)
    for _ in range(abs(s["tikken"])):
        k = 4 if s["tikken"] > 0 else 5
        xknop(k, True)
        xknop(k, False)
        yield 2 / FPS


KIJK = {"voor": (0, 0), "rechts": (90, 0), "achter": (180, 0), "links": (-90, 0), "boven": (0, 89.9)}


def draai_van(az, ho):
    return Quaternion((0, 0, 1), math.radians(az)) @ Quaternion((1, 0, 0), math.radians(90 - ho))


def s_beeld(s):
    rv = v3d()[1].spaces.active.region_3d
    if "ortho" in s:
        rv.view_perspective = "ORTHO" if s["ortho"] else "PERSP"
    kijk = rv.view_rotation @ Vector((0, 0, 1))
    az0, ho0 = math.degrees(math.atan2(kijk.x, -kijk.y)), math.degrees(math.asin(max(-1, min(1, kijk.z))))
    if "az" in K and abs(((K["az"] - az0) + 180) % 360 - 180) < 0.5:
        az0 = K["az"]   # doorgetelde hoek onthouden, zodat draaien niet terugspringt
    az1, ho1 = az0, ho0
    if "kijk" in s:
        az1, ho1 = KIJK[s["kijk"]] if isinstance(s["kijk"], str) else s["kijk"]
        az1 = az0 + ((az1 - az0) + 180) % 360 - 180   # kortste weg
    if "draai" in s:
        az1, ho1 = az0 + s["draai"][0], ho0 + s["draai"][1]
    m0, d0 = rv.view_location.copy(), rv.view_distance
    m1 = plek3d(s["midden"]) if "midden" in s else m0
    d1 = s.get("afstand", d0 / s.get("zoom", 1.0))
    K["az"] = az1

    def f(e):
        rv.view_rotation = draai_van(az0 + (az1 - az0) * e, ho0 + (ho1 - ho0) * e)
        rv.view_distance = d0 * (d1 / d0) ** e
        rv.view_location = m0.lerp(m1, e)
        hertekenen()
    yield anim(s.get("duur", 1.5), f, 1)


def s_bot(s):
    klus = []
    for b in s.get("botten", [s]):
        ob, pb = bot_van(b["bot"])
        g = [math.radians(v) for v in b.get("draai", (0, 0, 0))]
        q = Quaternion((0, 0, 1), g[2]) @ Quaternion((0, 1, 0), g[1]) @ Quaternion((1, 0, 0), g[0])
        if not b.get("lokaal"):   # wereldassen omzetten naar de assen van het bot
            r = (ob.matrix_world.to_3x3() @ pb.matrix.to_3x3()).to_quaternion()
            q = r.inverted() @ q @ r
        if pb.rotation_mode != "QUATERNION":
            pb.rotation_mode = "QUATERNION"
        l0 = pb.location.copy()
        r0 = (ob.matrix_world.to_3x3() @ pb.bone.matrix_local.to_3x3()).inverted() if pb.parent is None else \
            (ob.matrix_world.to_3x3() @ (pb.matrix @ pb.matrix_basis.inverted()).to_3x3()).inverted()
        klus.append((pb, pb.rotation_quaternion.copy(), pb.rotation_quaternion @ q, l0, l0 + r0 @ Vector(b.get("schuif", (0, 0, 0)))))

    def f(e):
        for pb, q0, q1, l0, l1 in klus:
            pb.rotation_quaternion = q0.slerp(q1, e)
            pb.location = l0.lerp(l1, e)
        hertekenen()
    yield anim(s.get("duur", 1.5), f, 1)


def getal(v):
    """Een getal, of een naam/uitdrukking die een eerdere python-stap heeft klaargezet."""
    return float(eval(v, RUIMTE)) if isinstance(v, str) else v


def s_richt(s):
    """Draai het bot zo dat `punt` (bijvoorbeeld de hand) richting `doel` wijst, om het begin van het bot."""
    ob, pb = bot_van(s["bot"])
    p0 = ob.matrix_world @ pb.head
    a, b = plek3d(s["punt"]) - p0, plek3d(s["doel"]) - p0
    q = Quaternion().slerp(a.rotation_difference(b), s.get("deel", 1.0))
    e = q.to_euler()
    yield from s_bot({"bot": s["bot"], "draai": [math.degrees(v) for v in e], "duur": s.get("duur", 1.5)})


def s_bot_echt(s):
    ob, pb = bot_van(s["bot"])
    doel = {"bot": s["bot"], "deel": s.get("deel", 0.55)}
    yield from s_klik({"op": doel, "label": s.get("label"), "na": 0.25})
    if bpy.context.active_pose_bone != pb or [b.name for b in bpy.context.selected_pose_bones or []] != [pb.name]:
        film["vangnet"].append({"t": tijd(), "wat": f"bot {s['bot']} met klik niet geraakt, zelf gekozen"})
        for b in bpy.context.selected_pose_bones or []:
            b.select = False
        bpy.context.view_layer.objects.active = ob
        ob.data.bones.active = pb.bone
        pb.select = True
        yield 0.1
    px, py = op_scherm(ob.matrix_world @ pb.head)
    x0, y0 = MUIS
    if math.hypot(x0 - px, y0 - py) < 90:   # te dicht op het draaipunt: iets verder weg, dan loopt het rustig
        h = math.atan2(y0 - py, x0 - px)
        yield glij(px + 110 * math.cos(h), py + 110 * math.sin(h), 0.3)
        x0, y0 = MUIS
    straal, h0, dh = math.hypot(x0 - px, y0 - py), math.atan2(y0 - py, x0 - px), -math.radians(getal(s["graden"]))
    film["toetsen"].append({"t": tijd(), "toets": "r"})
    xtoets("r")
    yield 0.2
    yield anim(s.get("duur", 1.6), lambda e: xzet(px + straal * math.cos(h0 + dh * e), py + straal * math.sin(h0 + dh * e)))
    yield 0.15
    klik(1, "vastzetten")
    yield 2 / FPS
    xknop(1, False)
    yield s.get("na", 0.3)


def s_wacht_tot(s):
    t0, n0 = time.time(), K["b"]
    while not eval(s["waar"], RUIMTE):
        if s.get("mag") and time.time() - t0 > s.get("max", 120):
            return
        if time.time() - t0 > s.get("max", 120):
            raise RuntimeError(f"wacht_tot duurde te lang: {s['waar']}")
        if (K["b"] - n0) / FPS < s.get("film", 1e9):
            yield 1 / FPS
        else:
            yield Stil(0.05)


def s_zeker(s):
    """X48: klikken en nagaan of het aankwam. Zo niet, dan buiten beeld nog eens: "nog" is een lijst met "klik", "toets:Return" of python."""
    def klopt():
        try:
            return bool(eval(s["waar"], RUIMTE))
        except Exception as e:  # noqa: BLE001
            log("zeker", repr(e)[:200])
            return False
    yield from s_klik(s)
    for poging, middel in enumerate([None, *s["nog"]]):
        if middel:
            log("OPNIEUW", s.get("label"), poging, middel[:60])
            if middel == "klik":
                xzet(MUIS[0] - 60, MUIS[1] - 60)
                yield Stil(0.4)
                yield from s_klik({**s, "rust": 0.5, "duur": 0.4})
            elif middel.startswith("toets:"):
                xtoets(middel[6:])
            else:
                try:
                    exec(middel, RUIMTE)
                except Exception as e:  # noqa: BLE001
                    log("zeker", repr(e)[:200])
        for _ in range(s.get("geduld", 16)):
            if klopt():
                K["aan"] = film.pop("aan", K["aan"])
                hertekenen()
                yield Stil(0.4)
                return
            yield Stil(0.25)
        if not middel:
            film["vangnet"].append({"t": tijd(), "wat": f"klik '{s.get('label')}' op {MUIS} kwam niet aan, buiten beeld opnieuw"})
            SCT.shot(output=f"{MAP}/nood-{len(film['vangnet']):02d}.png")
            film["aan"], K["aan"] = K["aan"], False
    K["aan"] = film.pop("aan", K["aan"])


def s_reken(s):
    """X48: de add-on rekent; om de `om` echte seconden een beeld, zodat het filmen het rekenen niet ophoudt."""
    t0 = time.time()
    while not eval(s["klaar"], RUIMTE):
        if time.time() - t0 > s.get("max", 1500):
            raise RuntimeError("rekenen duurde te lang")
        if not s.get("stil"):
            yield 1 / FPS
        yield Stil(s.get("om", 0.5))
    log("gerekend", round(time.time() - t0, 1), "s")


def s_python(s):
    exec(s["code"], RUIMTE)
    yield Stil(0.3)


def s_merk(s):
    film["merken"][s["naam"]] = tijd()
    return
    yield


def s_opname(s):
    K["aan"] = s["aan"]
    hertekenen()                # anders staat in het eerste beeld nog het vorige scherm
    yield Stil(0.5)


# ------------------------------------------------------------ X31
def gebied(soort):
    return next(a for a in bpy.context.window_manager.windows[0].screen.areas if a.type == soort)


def hier():
    """Voor opdrachten vanuit python: alsof de muis in het 3D-venster staat."""
    w, a = v3d()
    return bpy.context.temp_override(window=w, screen=w.screen, area=a, region=next(r for r in a.regions if r.type == "WINDOW"))


def gekozen():
    return {o.name for o in bpy.context.view_layer.objects if o.select_get()}


def kies(*namen):
    """Precies deze voorwerpen kiezen; het laatste is actief."""
    for o in bpy.context.view_layer.objects:
        o.select_set(o.name in namen)
    bpy.context.view_layer.objects.active = bpy.data.objects[namen[-1]]


def meshes():
    return [o for o in bpy.context.view_layer.objects if o.type == "MESH" and o.visible_get()]


def maat(obs=None):
    c = [o.matrix_world @ Vector(b) for o in (obs or meshes()) for b in o.bound_box]
    return [max(v[i] for v in c) - min(v[i] for v in c) for i in range(3)]


def met_stof(deel, niet="Shoes"):
    """Naam van het grootste zichtbare deel met dit woord in de naam van het materiaal."""
    k = [o for o in meshes() if o.data.materials and o.data.materials[0] and deel in o.data.materials[0].name and niet not in o.data.materials[0].name]
    return max(k, key=lambda o: len(o.data.polygons)).name


def bestand_op():
    return next((a.spaces.active.active_operator for a in bpy.context.window_manager.windows[0].screen.areas if a.type == "FILE_BROWSER"), None)


def s_eis(s):
    def klopt():
        try:
            return bool(eval(s["waar"], RUIMTE))
        except Exception as e:  # noqa: BLE001
            log("eis", s["wat"], repr(e)[:200])
            return False
    for _ in range(s.get("geduld", 8)):
        if klopt():
            return
        yield Stil(0.25)
    film["vangnet"].append({"t": tijd(), "wat": f"eis '{s['wat']}' niet gehaald met de muis, zelf gedaan"})
    log("NOOD", s["wat"])
    SCT.shot(output=f"{MAP}/nood-{len(film['vangnet']):02d}.png")
    if s.get("esc", True):
        for _ in range(2):
            xtoets("Escape")
            yield Stil(0.3)
    if s.get("nood"):
        exec(s["nood"], RUIMTE)
    hertekenen()
    yield Stil(0.6)
    if not klopt():
        raise RuntimeError(f"eis niet gehaald: {s['wat']}")


def leer_rijen():
    """Waar staat elk voorwerp in de Outliner? Buiten beeld regel voor regel klikken en kijken wat er gekozen is.
    Nodig omdat OCR een gekozen regel (blauw vlak, oranje letters) niet leest. Alleen opnieuw als er voorwerpen bij of af zijn."""
    lijst = tuple(sorted(o.name for o in bpy.context.view_layer.objects))
    if K.get("rijen_van") == lijst:
        return
    vl, sp = bpy.context.view_layer, gebied("PROPERTIES").spaces.active
    was, actief, ctx, terug = gekozen(), vl.objects.active, sp.context, list(MUIS)
    x, y, b, h = rechthoek(next(r for r in gebied("OUTLINER").regions if r.type == "WINDOW"))
    T, leeg = {}, 0
    for yy in range(y + 8, y + h - 4, 14):
        for o in vl.objects:
            o.select_set(False)
        xzet(x + 142, yy)
        yield Stil(0.08)
        xknop(1, True)
        yield Stil(0.06)
        xknop(1, False)
        yield Stil(0.34)                  # rustig aan: twee snelle klikken op een regel is hernoemen
        g = gekozen()
        if len(g) == 1:
            T.setdefault(g.pop(), []).append(yy)
            leeg = 0
        elif T:
            leeg += 1
            if leeg > 5:
                break
    K["rijen"], K["rijen_van"] = {n: (x + 142, sum(v) / len(v)) for n, v in T.items()}, lijst
    log("rijen", K["rijen"])
    for o in vl.objects:
        o.select_set(o.name in was)
    vl.objects.active = actief
    try:
        sp.context = ctx
    except TypeError as e:
        log("tabblad terug", e)
    xzet(*terug)
    hertekenen()
    yield Stil(0.5)


def s_rij(s):
    yield from leer_rijen()
    naam = eval(s["naam"][1:], RUIMTE) if s["naam"].startswith("=") else s["naam"]
    wil = {naam} | (gekozen() if s.get("met") else set())
    yield from s_klik({"op": list(K["rijen"][naam]) if naam in K["rijen"] else {"tekst": naam, "vak": "outliner"}, "met": s.get("met", ""), "duur": s.get("duur"), "na": s.get("na", 0.2), "label": naam})
    for _ in range(8):
        a = bpy.context.view_layer.objects.active
        if gekozen() == wil and a and a.name == naam:
            return
        yield Stil(0.2)
    film["vangnet"].append({"t": tijd(), "wat": f"regel {naam} niet geraakt (gekozen: {sorted(gekozen())}), zelf gekozen"})
    kies(*(wil - {naam}), naam)
    yield Stil(0.3)


def s_klik_tot(s):
    for poging in range(s.get("max", 3) + 1):         # poging 0: eerst alleen kijken, het paneel staat vaak al open
        if poging:
            yield from s_klik({"op": s["op"], "na": 0.3})
        try:
            yield from zoek_tekst(s["zie"])
            return
        except RuntimeError:
            log("klik_tot", poging, "nog niet:", s["zie"])
    film["vangnet"].append({"t": tijd(), "wat": f"klik_tot: {s['zie']} kwam niet in beeld"})


def s_leer_tabs(s):
    """Klikt buiten beeld de balk met pictogrammen af en onthoudt waar elk tabblad begint."""
    a = gebied("PROPERTIES")
    sp, oud = a.spaces.active, a.spaces.active.context
    x, y, b, h = rechthoek(next(r for r in a.regions if r.type == "NAVIGATION_BAR"))
    terug, T = list(MUIS), {}
    for yy in range(y + 6, min(y + h, HO - 30), 11):
        sp.context = "RENDER"
        xzet(x + b / 2, yy)
        yield Stil(0.05)
        xknop(1, True)
        yield Stil(0.05)
        xknop(1, False)
        yield Stil(0.15)
        if sp.context != "RENDER":
            T.setdefault(sp.context, (x + b / 2, yy + 8))
    K["tabs"] = T
    log("tabs", T)
    sp.context = s.get("begin", oud)
    xzet(*terug)
    yield Stil(0.3)


def s_meet(s):
    film["metingen"][s["naam"]] = eval(s["waarde"], RUIMTE)
    log("meting", s["naam"], film["metingen"][s["naam"]])
    return
    yield


def s_schuif(s):
    k = [(bpy.data.objects[n], bpy.data.objects[n].location.copy(), Vector(v)) for n, v in s["objecten"].items()]

    def f(e):
        for o, p, v in k:
            o.location = p + v * e
        hertekenen()
    yield anim(s.get("duur", 1.2), f, 1)


def trek(x0, y0, x1, y1):
    xzet(x0, y0)
    yield Stil(0.4)
    xknop(1, True)
    yield Stil(0.2)
    for i in range(1, 13):
        xzet(x0 + (x1 - x0) * i / 12, y0 + (y1 - y0) * i / 12)
        yield Stil(0.05)
    xknop(1, False)
    yield Stil(0.6)


def indeling():
    """Properties breder en de Outliner hoger, door aan de randen te slepen. Lukt dat niet, dan de opdracht van Blender zelf."""
    bx, by = INSTEL.get("rand_x", 1400), INSTEL.get("rand_y", 470)
    for soort, as_, doel in (("PROPERTIES", 0, bx), ("PROPERTIES", 1, by)):
        for d in (0, -1, 1, -2, 2):
            r = rechthoek(gebied(soort))
            if abs(r[as_] - doel) < 25:
                break
            if as_ == 0:
                yield from trek(r[0] + d, 760, doel, 760)
            else:
                yield from trek(r[0] + r[2] / 2, r[1] + d, r[0] + r[2] / 2, doel)
        r = rechthoek(gebied(soort))
        if abs(r[as_] - doel) >= 25:
            w = v3d()[0]
            for d in (-1, 0, 1, -2):
                try:
                    with bpy.context.temp_override(window=w, screen=w.screen):
                        if as_ == 0:
                            bpy.ops.screen.area_move(x=r[0] + d, y=300, delta=int(doel - r[0]))
                        else:
                            bpy.ops.screen.area_move(x=int(r[0] + r[2] / 2), y=HO - r[1] + d, delta=int(r[1] - doel))
                except (RuntimeError, TypeError) as e:
                    log("area_move", e)
                yield Stil(0.4)
                if abs(rechthoek(gebied(soort))[as_] - doel) < 25:
                    break
        log("indeling", soort, "xy"[as_], rechthoek(gebied(soort))[as_], "doel", doel)
    ol = gebied("OUTLINER").spaces.active
    ol.use_filter_children = False            # platte lijst: elk deel een eigen regel
    ol.use_filter_object_content = False


def panelen():
    """Object Data: alles dicht, zodat Remesh zonder scrollen in beeld staat (zelfde als panelen() in winkelset/lang_bind_opname.py)."""
    import bl_ui.properties_data_mesh as pdm
    rij = [c for c in pdm.classes if issubclass(c, bpy.types.Panel)]
    for c in rij:
        bpy.utils.unregister_class(c)
    for c in rij:
        o = set(getattr(c, "bl_options", set()))
        if "HIDE_HEADER" not in o:
            o.add("DEFAULT_CLOSED")
        c.bl_options = o
        bpy.utils.register_class(c)


def stokjes(*namen, voor=True, alleen=("J_Bip", "mixamorig")):
    """Botten van haar en kleding (alles wat niet met `alleen` begint) verbergen. Botten als dunne stokjes in plaats van de grote bollen van de glTF-import (zelfde als Viewport Display > Stick)."""
    for ob in bpy.data.objects:
        if ob.type == "ARMATURE" and (not namen or ob.name in namen):
            ob.data.display_type, ob.data.show_bone_custom_shapes, ob.show_in_front = "STICK", False, voor
            if any(b.name.startswith(alleen) for b in ob.pose.bones):
                for b in ob.pose.bones:
                    b.hide = not b.name.startswith(alleen)


def belicht(eigen=0.0):
    """VRoid-materialen hebben geen licht (unlit): handen en vingers worden dan vlakke vlekken. Zet ze om naar gewone
    belichte materialen met dezelfde kleur en doorzichtigheid; `eigen` = hoeveel ze zelf nog licht geven."""
    for m in bpy.data.materials:
        if not m.node_tree:
            continue
        for em in [n for n in m.node_tree.nodes if n.type == "EMISSION"]:
            p = m.node_tree.nodes.new("ShaderNodeBsdfPrincipled")
            p.inputs["Roughness"].default_value = 0.85
            p.inputs["Specular IOR Level"].default_value = 0.2
            p.inputs["Emission Strength"].default_value = eigen
            kleur = em.inputs["Color"]
            for naam in ("Base Color", "Emission Color"):
                p.inputs[naam].default_value = kleur.default_value
                if kleur.is_linked:
                    m.node_tree.links.new(kleur.links[0].from_socket, p.inputs[naam])
            for li in list(em.outputs[0].links):
                m.node_tree.links.new(p.outputs[0], li.to_socket)
            m.node_tree.nodes.remove(em)


RUIMTE = {"bpy": bpy, "stokjes": stokjes, "belicht": belicht, "Vector": Vector, "math": math, "film": film, "bot_van": bot_van, "v3d": v3d, "op_scherm": op_scherm, "os": os, "gebied": gebied, "hier": hier,
          "gekozen": gekozen, "kies": kies, "meshes": meshes, "maat": maat, "met_stof": met_stof, "bestand_op": bestand_op, "plek3d": plek3d}


# ------------------------------------------------------------ klaarzetten en verloop
def klaarzetten():
    """Vóór de opname: gewone Blender-indeling, groter en rustig."""
    p = bpy.context.preferences
    p.view.ui_scale = INSTEL["ui_scale"]
    p.view.show_splash = False
    p.view.show_tooltips = False
    p.view.smooth_view = 0
    p.view.filebrowser_display_type = "SCREEN"      # los venster valt zonder vensterbeheer half buiten beeld
    p.inputs.use_mouse_continuous = False           # anders springt de muis terug bij slepen
    p.system.use_region_overlap = False
    p.system.viewport_aa = "FXAA"                 # 8 laat elk beeld meermaals tekenen, twee keer zo traag
    p.system.use_online_access = False
    p.use_preferences_save = False
    if INSTEL["indeling"]:
        panelen()
    yield Stil(0.5)
    w, a = v3d()
    if not INSTEL["tijdlijn"]:
        for t in [t for t in w.screen.areas if t.type == "DOPESHEET_EDITOR"]:
            with bpy.context.temp_override(window=w, area=t, region=t.regions[0]):
                bpy.ops.screen.area_close()
        yield Stil(0.3)
    if INSTEL["indeling"]:
        yield from indeling()
    if INSTEL.get("leeg", True):
        for o in list(bpy.data.objects):
            bpy.data.objects.remove(o)
    sp = v3d()[1].spaces.active
    sp.shading.type = INSTEL["licht"]
    if INSTEL["licht"] == "SOLID":
        sp.shading.color_type = INSTEL.get("kleur", "MATERIAL")
    sp.overlay.show_cursor = False
    sp.overlay.show_relationship_lines = False
    sp.clip_start, sp.clip_end = INSTEL.get("clip", (0.01, 1000))
    bpy.context.scene.eevee.taa_samples = INSTEL.get("samples", 1)
    bpy.context.scene.eevee.use_taa_reprojection = False   # 1x tekenen per beeld in plaats van 2x
    rv = sp.region_3d
    rv.view_perspective = "PERSP"
    az, ho, midden, afst = INSTEL.get("kijk", [180, 4, [0, 0, 0.88], 3.9])
    rv.view_rotation, rv.view_location, rv.view_distance = draai_van(az, ho), Vector(midden), afst
    K["az"] = az
    xzet(*INSTEL.get("muis_begin", (820, 620)))
    exec(INSTEL.get("python", ""), RUIMTE)
    yield Stil(1.0)


def gang():
    yield from klaarzetten()
    for i, s in enumerate(PLAN["stappen"]):
        t0, r0 = tijd(), time.time()
        info = {"nr": i, "doe": s["doe"], "label": s.get("label"), "begin": t0}
        film["stappen"].append(info)
        yield from globals()["s_" + s["doe"]](s)
        info.update(eind=tijd(), echte_sec=round(time.time() - r0, 2))
        log(f"{i:3d} {s['doe']:9s} {s.get('label') or ''} film {t0:.2f}-{info['eind']:.2f} echt {info['echte_sec']}")


G = gang()


def slot(fout=None):
    if K["ff"]:
        K["ff"].stdin.close()
        K["ff"].wait()
        film["echte_sec"] = round(time.time() - K["t0"], 1)
        film["beelden_per_sec"] = round(K["n"] / max(0.1, film["echte_sec"]), 2)
    film["duur"], film["beelden"], film["fout"] = tijd(), K["n"], fout
    json.dump(film, open(f"{MAP}/film.json", "w"), indent=1)
    log("FOUT" if fout else "KLAAR", fout or "", K["n"], "beelden", film.get("beelden_per_sec"), "per sec, vangnet:", film["vangnet"])
    if fout:
        SCT.shot(output=f"{MAP}/fout.png")
    os._exit(1 if fout else 0)


def tik():
    try:
        if K["stil"]:
            if time.time() < K["stil"]:
                return 0.01
            K["stil"] = 0.0
        if K["over"] > 0:
            if K["lus"] == 0:                       # begin van een beeld: beweging en invoer
                K["snel"] = INSTEL["lussen"]
                K["haken"] = [h for h in K["haken"] if h()]
            K["lus"] += 1
            if K["lus"] <= K["snel"]:        # Blender verwerkt en tekent
                return 0.0
            if netjes():                            # eerst opnieuw tekenen, dan pas vangen
                K["lus"] = 1
                return 0.0
            K["lus"] = 0
            if K["aan"]:
                vang()
                K["n"] += 1
            K["b"] += 1                             # telt ook buiten de opname, anders staat een beweging daar stil
            K["over"] -= 1
            if K["over"] > 0:
                return 0.0
        d = next(G)
        if isinstance(d, Stil):
            K["stil"] = time.time() + d
        else:
            K["over"] = max(1, round(d * FPS))
        return 0.0
    except StopIteration:
        slot()
    except Exception as e:  # noqa: BLE001
        traceback.print_exc()
        slot(repr(e))


bpy.app.timers.register(tik, first_interval=2.0, persistent=True)
