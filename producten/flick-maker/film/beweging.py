"""Beweging en camera van de zwaardfilms. Alleen rekenwerk (numpy), geen Blender: flick_film.py en controle.py gebruiken allebei precies deze standen.
Maten in mm. Wereld: x naar rechts, z omhoog, y van de camera af; de camera staat op min y en kijkt recht vooruit.
Handstand van een zwaard: z langs de kling, naam aan de kant van min y. theta 90 = zwaard ligt met de punt naar rechts, dan is de naam gewoon leesbaar. theta 0 = rechtop."""
import json, math, os
import numpy as np
HIER = os.path.dirname(os.path.abspath(__file__))
FPS, BR, HO, LENS, SENSOR = 30, 1080, 1920, 85.0, 36.0
TAFEL = -150.0                                            # hoogte van het tafelblad
VAK = (0.10, 0.90, 0.235, 0.80)                           # links, rechts, boven, onder: hier past het zwaard; daarboven staat de tekst, daaronder de knoppen van de app
LIJST = json.load(open(os.path.join(HIER, "films.json"), encoding="utf-8"))

# ---------- kleine rekenhulpjes
def klem(x, a=0.0, b=1.0): return max(a, min(b, x))
def zacht(x): x = klem(x); return x * x * (3 - 2 * x)
def in_(x): return klem(x) ** 2.2                         # versnelt, stopt hard: de polszwiep
def uit_(x): return 1 - (1 - klem(x)) ** 3
VORM = {"z": zacht, "i": in_, "u": uit_, "l": klem}
def pad(t, punten):
    """punten: (tijd, waarde, soort); soort zegt hoe je er vanaf het vorige punt heen gaat."""
    if t <= punten[0][0]: return punten[0][1]
    for (a, va, *_), (b, vb, soort) in zip(punten, punten[1:]):
        if t <= b: return va + (vb - va) * VORM[soort]((t - a) / (b - a))
    return punten[-1][1]
def natril(t, sterk, freq, demping): return sterk * math.exp(-t / demping) * math.sin(2 * math.pi * freq * t) if t > 0 else 0.0
def T(x, y, z): m = np.eye(4); m[:3, 3] = (x, y, z); return m
def Ry(g): c, s = math.cos(math.radians(g)), math.sin(math.radians(g)); m = np.eye(4); m[0, 0], m[0, 2], m[2, 0], m[2, 2] = c, s, -s, c; return m
def Rz(g): c, s = math.cos(math.radians(g)), math.sin(math.radians(g)); m = np.eye(4); m[0, 0], m[0, 1], m[1, 0], m[1, 1] = c, -s, s, c; return m

class Zwaard:
    """Een model uit delen.mjs. standen() geeft voor elk deel een 4x4 matrix."""
    def __init__(s, werk, id):
        s.id, s.map = id, os.path.join(werk, "delen", id); s.m = json.load(open(os.path.join(s.map, "model.json"), encoding="utf-8")); s.kleuren = LIJST["modellen"][id]
        s.kader = {d["naam"]: d["kader"] for d in s.m["delen"]}; s.n, s.slag, s.midden = s.m["aantal"], s.m["slag"], s.m["midden"]
        k = s.m["knop"]
        if k: o = np.array(k["omtrek"]); s.kader["knop"] = [o[:, 0].min(), o[:, 0].max(), -k["dikte"] / 2, k["dikte"] / 2, o[:, 1].min() + k["op"], o[:, 1].max() + k["op"]]
    def standen(s, x=0.0, z=0.0, theta=90.0, yaw=0.0, uit=None, buig=None, groot=1.0):
        """uit: per koker 1..n-1 hoe ver hij uit de vorige steekt, 0 tot 1 keer de slag. buig: een halve graad speling per naad bij het natrillen."""
        g = np.diag([groot, groot, groot, 1.0]); M = T(x, 0, z) @ Ry(theta) @ Rz(yaw) @ g @ T(0, 0, -s.midden); r = {n: M for n in s.kader if not n.startswith("koker")}; r["koker0"] = M
        for k in range(1, s.n):
            top = s.kader[f"koker{k - 1}"][5]; M = M @ T(0, 0, top) @ Ry(buig[k - 1] if buig else 0.0) @ T(0, 0, -top + s.slag * (uit[k - 1] if uit else 0.0)); r[f"koker{k}"] = M
        return r
    def hoeken(s, standen):
        p = []
        for n, M in standen.items(): a = s.kader[n]; h = np.array([[a[i], a[2 + j], a[4 + l], 1] for i in (0, 1) for j in (0, 1) for l in (0, 1)]); p.append((h @ M.T)[:, :3])
        return np.vstack(p)
    def punt(s, standen): return (standen[f"koker{s.n - 1}"] @ np.array([0, 0, s.kader[f"koker{s.n - 1}"][5], 1]))[:3]
    def naad(s, standen, k): return (standen[f"koker{k - 1}"] @ np.array([0, 0, s.kader[f"koker{k - 1}"][5], 1]))[:3]      # waar koker k uit de vorige komt

def pas(punten, vak=VAK, minst=0.0):
    """Kleinste beeld (cx, cz, breedte in mm) waarin alle punten binnen het vak vallen."""
    a, b = punten.min(0), punten.max(0); l, r, t, o = vak; w = max((b[0] - a[0]) / (r - l), (b[2] - a[2]) / ((o - t) * HO / BR), minst)
    return np.array([(a[0] + b[0]) / 2 - ((l + r) / 2 - 0.5) * w, (a[2] + b[2]) / 2 + ((t + o) / 2 - 0.5) * w * HO / BR, w])
def afstand(cam): return cam[2] * LENS / SENSOR
def projectie(punten, cam):
    """Wereldpunten naar beeldpunten op 1080 x 1920, met echt perspectief."""
    d = afstand(cam); p = np.atleast_2d(punten); f = BR / cam[2] * d / np.maximum(p[:, 1] + d, 1.0)
    return np.stack([BR / 2 + (p[:, 0] - cam[0]) * f, HO / 2 - (p[:, 2] - cam[1]) * f], 1)
def tussen(a, b, x): return np.array([*(a[:2] + (b[:2] - a[:2]) * x), math.exp(math.log(a[2]) + (math.log(b[2]) - math.log(a[2])) * x)])      # zoom telt per verhouding, anders lijkt hij te schokken

DUUR_KOKER, NA = 0.133, 0.030                              # een koker is in 4 beelden buiten, de volgende begint 1 beeld later
def schiet(t, n, begin=0.0):
    """Per koker de uitschuiving op tijd t na het loslaten: snel weg, hard stoppen, heel even terugveren. Nooit verder dan de vaste stop."""
    r = []
    for k in range(n - 1):
        x = (t - k * NA) / DUUR_KOKER; r.append(begin + (1 - begin) * in_(x) if x < 1 else 1 - 0.018 * abs(math.sin((x - 1) * 5.0)) * math.exp(-(x - 1) * 1.3))
    return r
def vast(n): return DUUR_KOKER + (n - 2) * NA              # zo lang duurt het tot de laatste koker vastzit
def nabuig(t, n): return [natril(t - 0.012 * k, 0.45, 5.2, 0.28) for k in range(n - 1)]
def schok(t): return np.array([natril(t, 3.5, 11, 0.07), natril(t, -5.0, 9, 0.08), 0.0])         # camera krijgt een klein tikje

def stof(plekken, t, zaad):
    """Klein stofje bij het vastlopen: (x, y, z, straal, dekking). plekken = waar de naden zitten op dat moment."""
    if not 0 <= t < 0.55: return []
    rng = np.random.default_rng(zaad); r = []
    for i, p in enumerate(plekken):
        for _ in range(5):
            h, v, y = rng.uniform(0, 2 * math.pi), rng.uniform(35, 95), rng.uniform(-0.8, 0.5); q = (t - 0.012 * i) / rng.uniform(0.30, 0.52)
            if not 0 <= q < 1: continue
            weg = v * (1 - (1 - q) ** 2.5) * 0.55; r.append((p[0] + 7 * math.cos(h) + weg * math.cos(h), -9 + y * weg * 0.6, p[2] + 7 * math.sin(h) + weg * math.sin(h) + 10 * q, 2.5 + 8.5 * uit_(q), 0.55 * (1 - q) ** 1.5))
    return r

# ---------- de films. Elke regie geeft een lijst zwaarden, de camera, het stof en de zichtbaarheid van de letters.
class Film:
    def __init__(s, nr, werk):
        s.nr, s.f = str(nr), LIJST["films"][str(nr)]; s.N = round(s.f["seconden"] * FPS); s.z = [Zwaard(werk, i) for i in s.f["modellen"]]; s.regie = getattr(s, "regie_" + s.f["regie"]); s.voor = getattr(s, "voor_" + s.f["regie"]); s.voor()
    def stuk(s, n): return s.deel(n) if hasattr(s, "deel") and s.f["regie"] != "naam" else 0   # beelden met een ander nummer liggen aan de andere kant van een knip
    def staat(s, n, basis=None):
        """Alles wat op beeld n te zien is. basis: reken door in het stuk van dat beeld, zodat bewegingsvaagheid nooit over een knip heen veegt."""
        return s.regie(n, s.stuk(n if basis is None else basis))
    def snel(s, n):
        """Grootste verplaatsing in beeldpunten rond beeld n; boven 16 zet Blender bewegingsvaagheid aan."""
        a, b = s.staat(n - 1, n), s.staat(n + 1, n); r = 0.0
        for (i, sa), (_, sb) in zip(a["zwaarden"], b["zwaarden"]):
            for f in (lambda q: s.z[i].punt(q), lambda q: (q["koker0"] @ np.array([0, 0, s.z[i].midden, 1]))[:3]): r = max(r, float(np.linalg.norm(projectie(f(sa), a["cam"]) - projectie(f(sb), b["cam"]))) / 2)
        return r

    # 1: naam letter voor letter, dan de zwiep; het einde sluit aan op het begin
    def voor_naam(s):
        z = s.z[0]; s.DICHT = np.array([0.0, 0.0, 215.0]); nl = len(z.m["naam"]["tekst"]); s.LET = [0.15 + 0.95 * i / max(1, nl - 1) for i in range(nl)]; s.LOS = 2.62; s.VAST = s.LOS + vast(z.n); s.RUST = 9.0
        s.WIJD = pas(np.vstack([z.hoeken(z.standen(theta=h, uit=[1] * (z.n - 1))) for h in (-8, 3, 14)])); s.tekst_vrij = (s.VAST + 0.2, 6.2); s.naam_beeld = [round(1.6 * FPS), round(8.0 * FPS)]; s.wijd_beeld = [round(4.0 * FPS)]
    def regie_naam(s, n, _):
        z, t, eind = s.z[0], n / FPS, s.f["seconden"]; T0 = s.VAST
        th = pad(t, [(0, 90, "l"), (1.6, 88, "z"), (2.20, 89, "z"), (2.48, 113, "z"), (2.74, 3, "i"), (3.1, 9, "z"), (4.75, 9, "z"), (4.95, 12, "z"), (5.12, -8, "i"), (5.6, 5, "z"), (6.15, 7, "z"), (7.25, 90, "z"), (eind, 90, "l")]) + natril(t - T0, 4.5, 4.3, 0.26) + natril(t - 5.12, 3.5, 4.3, 0.24)
        yaw = pad(t, [(0, 0, "l"), (0.9, 7, "z"), (1.9, -7, "z"), (2.5, 0, "z"), (3.0, -10, "z"), (4.7, 14, "z"), (6.2, -8, "z"), (7.2, 6, "z"), (eind, 0, "z")])
        x = pad(t, [(2.36, 0, "l"), (2.84, 1, "z"), (6.10, 1, "z"), (7.20, 0, "z")]); cam = tussen(s.DICHT, s.WIJD, x); cam[2] *= 1 - 0.035 * zacht((t - 3) / 3) * x; cam = cam + schok(t - T0)
        e = eind - 0.10; zicht = []
        for i, a in enumerate(s.LET):                       # letter komt op met een klein bultje; de laatste halve seconde gaan ze weer weg, van achter naar voor
            q = (t - a) / 0.20; op = 0.0 if q <= 0 else min(1.0, q * 1.8) + 0.35 * math.sin(math.pi * klem(q)) * (q < 1); weg = e - 0.10 * (i + 0); zicht.append(op * klem((weg - t) / 0.07) if t > weg - 0.07 else op)
        p = z.standen(theta=th, yaw=yaw, uit=schiet(t - s.LOS, z.n), buig=nabuig(t - T0, z.n))
        plek = z.standen(theta=8, uit=[1] * (z.n - 1)); return {"zwaarden": [(0, p)], "cam": cam, "letters": zicht, "stof": stof([z.naad(plek, k) for k in range(1, z.n)], t - T0, 11)}

    # 2: acht grepen, telkens dezelfde beweging van 38 beelden, daarna alle acht bij elkaar
    BEURT = 38
    def deel(s, n): return min(len(s.z), max(0, n) // s.BEURT) if s.f["regie"] == "acht" else (0 if n < s.WISSEL else 1)
    def voor_acht(s):
        s.WIJD = pas(np.vstack([z.hoeken(z.standen(theta=h, uit=[1] * (z.n - 1))) for z in s.z for h in (0, 14)])); s.DICHT = np.array([8.0, 0.0, 255.0]); s.naam_beeld = [i * s.BEURT + 5 for i in range(len(s.z))]; s.wijd_beeld = [i * s.BEURT + 33 for i in range(len(s.z))]
        s.ROOSTER = [((i % 4 - 1.5) * 168.0, 0.0 if i < 4 else -352.0) for i in range(len(s.z))]; s.RUST = pas(np.vstack([z.hoeken(z.standen(x=x, z=h, theta=0)) for z, (x, h) in zip(s.z, s.ROOSTER)]), (0.05, 0.95, 0.24, 0.80))
    def regie_acht(s, n, b):
        if b == len(s.z):                                    # alle acht rechtop, een voor een met een sprongetje
            u = n - b * s.BEURT; r = []
            for i, (z, (x, h)) in enumerate(zip(s.z, s.ROOSTER)):
                q = (u - 1.6 * i + 5) / 6; g = 0.55 + 0.45 * uit_(q) + 0.10 * math.sin(math.pi * klem(q)); hop = 14 * math.sin(math.pi * klem((u - 24 - 2.2 * i) / 8)); r.append((i, z.standen(x=x, z=h + hop, theta=natril((u - 1.6 * i) / FPS, 5, 3.5, 0.2), groot=g)))
            return {"zwaarden": r, "cam": s.RUST, "letters": None, "stof": [], "nummers": [(i + 1, x, h) for i, (x, h) in enumerate(s.ROOSTER)] if u >= 0 else []}
        z, t = s.z[b], (n - b * s.BEURT) / FPS; los, T0 = 0.57, 0.57 + vast(s.z[b].n)
        th = pad(t, [(0, 80, "l"), (0.30, 86, "l"), (0.44, 108, "z"), (0.66, 2, "i"), (0.95, 8, "z"), (1.3, 6, "l")]) + natril(t - T0, 4.0, 4.6, 0.20)
        cam = tussen(s.DICHT, s.WIJD, pad(t, [(0.32, 0, "l"), (0.66, 1, "z")])) + schok(t - T0); p = z.standen(theta=th, yaw=pad(t, [(0, 5, "l"), (0.4, -4, "z"), (1.3, 10, "z")]), uit=schiet(t - los, z.n), buig=nabuig(t - T0, z.n)); plek = z.standen(theta=8, uit=[1] * (z.n - 1))
        return {"zwaarden": [(b, p)], "cam": cam, "letters": None, "stof": stof([z.naad(plek, k) for k in range(1, z.n)], t - T0, 20 + b)}

    # 3: een gewoon ding ligt op tafel, springt op en schiet uit; het vliegt weg en valt weer dicht op tafel, zodat de film rond is
    BEGIN = 22.0                                             # zoveel mm steekt elke koker in rust uit de vorige: daardoor loopt een wortel taps toe
    def ligt(s): z = s.z[0]; p = z.standen(theta=94, uit=s.b0); return TAFEL - z.hoeken(p)[:, 2].min()
    def voor_ding(s):
        z = s.z[0]; s.begin = s.BEGIN / z.slag; s.b0 = [s.begin] * (z.n - 1); s.LAAG = s.ligt(); s.WISSEL = round(7.30 * FPS); s.LOS = 1.50; s.T0 = s.LOS + vast(z.n); s.naam_beeld = []; s.wijd_beeld = [round(3.3 * FPS), round(5.9 * FPS)]
        s.DICHT = pas(z.hoeken(z.standen(z=s.LAAG, theta=94, uit=s.b0)), (0.09, 0.91, 0.30, 0.86)); s.WIJD = pas(np.vstack([z.hoeken(z.standen(theta=h, uit=[1] * (z.n - 1))) for h in (-8, 3, 14)]), (0.10, 0.90, 0.285, 0.81))
    def regie_ding(s, n, b):
        z, t = s.z[0], n / FPS
        if b:                                                # valt terug op tafel
            u = t - 7.32; h = pad(u, [(0, 620, "l"), (0.28, 0, "i"), (0.37, 13, "u"), (0.46, 0, "i"), (0.55, 0, "l")]); p = z.standen(z=s.LAAG + h, theta=94 + pad(u, [(0, 30, "l"), (0.28, 0, "z")]), uit=s.b0)
            return {"zwaarden": [(0, p)], "cam": s.DICHT, "letters": None, "stof": stof([(-60, 0, TAFEL + 6), (30, 0, TAFEL + 6), (120, 0, TAFEL + 6)], u - 0.28, 5)}
        rilt = natril(t - 0.30, 5.0, 7, 0.16); wip = 9 * abs(math.sin(math.pi * klem((t - 0.30) / 0.36) * 2)) * (1 - klem((t - 0.30) / 0.36))
        th = 94 + rilt if t < 0.90 else pad(t, [(0.90, 94, "l"), (1.32, 118, "z"), (1.62, 3, "i"), (2.0, 9, "z"), (3.9, 7, "z"), (4.12, 12, "z"), (4.30, -8, "i"), (4.8, 6, "z"), (6.95, 6, "l")]) + natril(t - s.T0, 4.5, 4.2, 0.26) + natril(t - 4.30, 3.5, 4.2, 0.24)
        h = pad(t, [(0.90, s.LAAG, "l"), (1.36, 10, "z"), (1.62, 0, "z"), (6.90, 0, "l"), (7.00, -26, "z"), (7.30, 1350, "i")]) + wip
        yaw = pad(t, [(1.6, 0, "l"), (3.6, 16, "z"), (4.9, 0, "z"), (6.3, 360, "z")]); cam = tussen(s.DICHT, s.WIJD, pad(t, [(1.02, 0, "l"), (1.58, 1, "z")])) + schok(t - s.T0)
        p = z.standen(z=h, theta=th, yaw=yaw, uit=schiet(t - s.LOS, z.n, s.begin), buig=nabuig(t - s.T0, z.n)); plek = z.standen(theta=8, uit=[1] * (z.n - 1))
        return {"zwaarden": [(0, p)], "cam": cam, "letters": None, "stof": stof([z.naad(plek, k) for k in range(1, z.n)], t - s.T0, 31)}

def proefbeelden(film):
    """Tien beelden die samen laten zien of de film klopt: begin, naam, zwiep, uitschieten, stof, stilstand, einde."""
    N, f = film.N, film.f["regie"]
    if f == "naam": return [0, 12, 48, 76, 80, 83, 87, 120, 190, 240]
    if f == "acht": return [0, 5, 15, 18, 21, 25, 33, 3 * film.BEURT + 5, 6 * film.BEURT + 33, N - 3]
    return [0, 11, 36, 44, 47, 50, 54, 99, 165, N - 1]
