"""Montage van de uitlegvideo uit een databestand (1920x1080, 30 fps).

  /tmp/venv/bin/python montage.py film.json uit.mp4            hele film + uit.srt + uit-hoofdstukken.txt
  ... montage.py film.json --proef 3,12.5,40 [blad.png]         contactblad: seconden, scene-id, id@2.5 of 'alles'
  ... montage.py film.json uit.mp4 --scenes voor,na             alleen deze scenes
  ... montage.py film.json --woorden                            tijden per woord, om shots op te leggen
  --concept   ontbrekend beeld wordt een kaartje, [haken] in de tekst mogen (gewone film weigert dat)
  --werk map  tussenwerk (anders /tmp/film/<naam van json>)

Tijden in film.json zijn seconden vanaf het begin van de scene, of een woord of woordgroep uit de stem:
"hands", "hands#2" (tweede keer), "hands+0.3", "@eind-0.5" (einde scene), "@stem" (stem klaar).
Uitsneden zijn [x, y, breedte] in 1920x1080, los van de echte grootte van het beeld."""
import argparse, bisect, glob, hashlib, json, multiprocessing, os, re, subprocess, sys, time
from functools import lru_cache
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HIER = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HIER)
FPS, B, H = 30, 1920, 1080
F = os.environ.get("INTER", "/usr/share/fonts/opentype/inter/")
STERKSTE_REK = .75               # "passend" maakt een opname hooguit zo veel trager; daarna blijft het laatste beeld staan (X31)
DONKER, CYAAN, WIT, GRIJS = (11, 14, 20), (62, 211, 232), (246, 248, 251), (190, 199, 211)
RAND = 64                       # vrije rand rondom
SCHUIF = .45                    # seconden in- en uitschuiven
SS = 3                          # vlakken groter tekenen voor gladde randen


def stop(*a): print("FOUT:", *a); sys.exit(1)
def let_op(*a):
    if a not in GEZEGD: GEZEGD.add(a); print("let op:", *a)
GEZEGD = set()
def klem(t): return max(0., min(1., t))
def ease(t): t = klem(t); return t * t * (3 - 2 * t)
def lijst(x): return [] if x is None else x if isinstance(x, list) else [x]


# ---------- tekst en vaste lagen (één keer getekend) ----------
@lru_cache(None)
def font(g, dik): return ImageFont.truetype(f"{F}Inter-{dik}.otf", g)

def breed(t, f): return f.getlength(t)

def regels(t, f, maxb):
    uit, r = [], ""
    for w in t.split():
        if r and breed(f"{r} {w}", f) > maxb: uit.append(r); r = w
        else: r = f"{r} {w}".strip()
    return uit + [r] if r else uit

def vlak(b, h, r, kleur, dek, rand=None):
    """Afgerond vlak met zachte schaduw. Geeft plaatje en marge rondom."""
    m = 28; im = Image.new("RGBA", (b + 2 * m, h + 2 * m))
    s = Image.new("L", im.size); ImageDraw.Draw(s).rounded_rectangle((m, m + 6, m + b, m + h + 6), r, fill=95)
    s = s.filter(ImageFilter.GaussianBlur(11)); im.putalpha(s)
    g = Image.new("L", (b * SS, h * SS)); ImageDraw.Draw(g).rounded_rectangle((0, 0, b * SS - 1, h * SS - 1), r * SS, fill=255)
    g = g.resize((b, h), Image.LANCZOS); vol = Image.new("L", im.size); vol.paste(g, (m, m))
    v = Image.new("RGBA", im.size, kleur + (0,)); v.putalpha(vol.point([round(i * dek) for i in range(256)]))
    leeg = Image.new("RGBA", im.size); im = Image.composite(leeg, im, vol); im = Image.alpha_composite(im, v)
    if rand:
        k = Image.new("L", (b * SS, h * SS)); ImageDraw.Draw(k).rounded_rectangle((1, 1, b * SS - 2, h * SS - 2), r * SS, outline=255, width=SS * 2)
        k = k.resize((b, h), Image.LANCZOS); kk = Image.new("L", im.size); kk.paste(k, (m, m))
        l = Image.new("RGBA", im.size, rand[:3] + (0,)); l.putalpha(kk.point([round(i * rand[3]) for i in range(256)])); im = Image.alpha_composite(im, l)
    return im, m

def bordje(nr, kop, regel, maxb):
    """Nummer in cyaan, wit kopje, één regel uitleg. Te lang: eerst kleiner, dan over twee regels."""
    for gk in (46, 42, 38):
        fk, fr, fn = font(gk, "Bold"), font(31, "Regular"), font(68, "Bold")
        nb = round(breed(nr, fn)) + 34 if nr else 0; ruim = maxb - 68 - nb
        k = regels(kop, fk, ruim) if kop else []
        if len(k) < 2: break
    r = regels(regel, fr, ruim) if regel else []; hk, hr = round(gk * 1.24), 42
    tb = max([breed(x, fk) for x in k] + [breed(x, fr) for x in r] + [0])
    b = round(34 + nb + tb + 38); h = 26 + hk * len(k) + (6 if k and r else 0) + hr * len(r) + 24
    if nr: h = max(h, 112)
    im, m = vlak(b, h, 18, DONKER, .88, (255, 255, 255, .09)); d = ImageDraw.Draw(im)
    th = hk * len(k) + (6 if k and r else 0) + hr * len(r); y = m + (h - th) / 2
    if nr: d.text((m + 32, m + h / 2 + 24), nr, font=fn, fill=CYAAN, anchor="ls")
    for x in k: d.text((m + 34 + nb, y + hk * .8), x, font=fk, fill=WIT, anchor="ls"); y += hk
    y += 6 if k and r else 0
    for x in r: d.text((m + 34 + nb, y + hr * .74), x, font=fr, fill=GRIJS, anchor="ls"); y += hr
    return im, m, b, h

def label(t, maxb=640, g=28, stip=True):
    f = font(g, "Medium")
    while breed(t, f) > maxb - 70 and g > 18: g -= 1; f = font(g, "Medium")
    if breed(t, f) > maxb - 70: stop("label te lang:", t)
    p = 24 if stip else 0; b, h = round(breed(t, f)) + 44 + p, 54
    im, m = vlak(b, h, 27, DONKER, .86, (255, 255, 255, .09)); d = ImageDraw.Draw(im)
    if stip:
        s = Image.new("L", (10 * 8, 10 * 8)); ImageDraw.Draw(s).ellipse((0, 0, 79, 79), fill=255); im.paste(CYAAN + (255,), (m + 22, m + 22), s.resize((10, 10), Image.LANCZOS))
    d.text((m + 22 + p, m + 27 + g * .36), t, font=f, fill=WIT, anchor="ls"); return im, m, b, h

def toets(t):
    g = 58 if len(t) <= 2 else 38; f = font(g, "SemiBold"); b, h = max(116, round(breed(t, f)) + 64), 116
    onder, m = vlak(b, h + 9, 20, (120, 130, 145), .95); boven, _ = vlak(b, h, 20, (236, 240, 245), 1., (255, 255, 255, 1.))
    boven2 = boven.crop((m, m, m + b, m + h)); onder.alpha_composite(boven2, (m, m))
    ImageDraw.Draw(onder).text((m + b / 2, m + h / 2 + g * .36), t, font=f, fill=(24, 30, 40), anchor="ms"); return onder, m, b, h + 9

def pijl():
    k = 2.1; s = 4; p = [(0, 0), (0, 17), (4, 13.4), (6.6, 19.2), (9.2, 18), (6.7, 12.4), (12, 12.2)]
    im = Image.new("RGBA", (56 * s, 64 * s)); d = ImageDraw.Draw(im); q = [((10 + x * k) * s, (10 + y * k) * s) for x, y in p]
    sch = Image.new("L", im.size); ImageDraw.Draw(sch).polygon([(x + 6, y + 12) for x, y in q], fill=130)
    im.putalpha(sch.filter(ImageFilter.GaussianBlur(9)))
    d.line(q + q[:2], fill=(15, 18, 24, 255), width=round(3.6 * s), joint="curve"); d.polygon(q, fill=(255, 255, 255, 255))
    return im.resize((56, 64), Image.LANCZOS), 10, 28, 40

@lru_cache(64)
def ring(q):                    # q 0..30: straal en doorzichtigheid
    u = q / 30; r = 14 + 46 * (1 - (1 - u) ** 2); a = (1 - u) ** 1.2; s = 3; n = 140 * s
    im = Image.new("L", (n, n)); d = ImageDraw.Draw(im); c = n / 2; R = r * s
    d.ellipse((c - R, c - R, c + R, c + R), fill=round(70 * a), outline=round(255 * a), width=6 * s)
    return im.resize((140, 140), Image.LANCZOS)


# ---------- bronnen ----------
def natuurlijk(p): return [int(x) if x.isdigit() else x for x in re.split(r"(\d+)", os.path.basename(p))]

def kaart_beeld(kop, regs, pad, klein=None):
    """Rustige tekstkaart (ook gebruikt voor beeld dat er nog niet is)."""
    y = np.linspace(0, 1, H)[:, None, None]; x = np.linspace(-1, 1, B)[None, :, None]
    g = np.array([16, 21, 30]) * (1 - .35 * y) + np.array([10, 20, 24]) * np.exp(-x ** 2 * 1.5) * (1 - y) * .6
    g = g + np.random.default_rng(0).uniform(-.8, .8, (H, B, 1)); im = Image.fromarray(np.clip(g, 0, 255).astype(np.uint8)).convert("RGB"); d = ImageDraw.Draw(im)
    fk = font(92, "Bold"); ks = regels(kop, fk, 1500)
    fr = font(42, "Regular"); rs = [q for r in regs for q in regels(r, fr, 1500)]
    h = 112 * len(ks) + 30 + 62 * len(rs); yy = (H - h) / 2
    for k in ks: d.text((B / 2, yy + 84), k, font=fk, fill=WIT, anchor="ms"); yy += 112
    yy += 30
    for r in rs: d.text((B / 2, yy + 40), r, font=fr, fill=GRIJS, anchor="ms"); yy += 62
    if klein: d.text((B / 2, 90), klein, font=font(28, "Medium"), fill=CYAAN, anchor="ms")
    im.save(pad)

class Film:
    def __init__(s, pad, werk, concept, alleen):
        s.pad, s.werk, s.concept = pad, werk, concept
        s.d = json.load(open(pad)); s.map = os.path.join(os.path.dirname(os.path.abspath(pad)), s.d.get("beeldmap", "."))
        ids = [x["id"] for x in s.d["scenes"]]
        if len(set(ids)) != len(ids): stop("dubbele scene-id")
        if alleen:
            fout = [x for x in alleen if x not in ids]
            if fout: stop("onbekende scenes", fout)
            s.d["scenes"] = [x for x in s.d["scenes"] if x["id"] in alleen]
        for x in s.d["scenes"]:
            if re.search(r"[\[\]]", x.get("tekst", "")):
                if not concept: stop(f"scene {x['id']}: nog [haken] in de tekst; vul in of gebruik --concept")
                let_op(f"scene {x['id']}: [haken] in de tekst, alleen goed voor een concept"); x["tekst"] = re.sub(r"[\[\]]", "", x["tekst"])
        import stem
        s.stem = stem.maak(s.d, f"{werk}/stem"); s.zin = stem.zinnen
        s.bouw()

    # --- tijden ---
    def tijd(s, sc, v, veld):
        if isinstance(v, (int, float)): return float(v)
        m = re.match(r"^(.+?)(?:#(\d+))?([+-]\d+(?:\.\d+)?)?$", v.strip()); woord, keer, plus = m[1].strip(), int(m[2] or 1), float(m[3] or 0)
        if woord == "@eind": return sc["_duur"] + plus
        if woord == "@stem": return sc["_voor"] + sc["_stem"] + plus
        from stem import kaal
        ws = s.stem.get(sc["id"], {}).get("woorden", []); zoek = [kaal(x) for x in woord.split() if kaal(x)]; kk = [kaal(w[0]) for w in ws]
        raak = [i for i in range(len(kk)) if kk[i:i + len(zoek)] == zoek]
        if not zoek or len(raak) < keer: stop(f"scene {sc['id']}, {veld}: '{v}' niet gevonden in de stemtekst: {sc.get('tekst', '')}")
        return max(0., sc["_voor"] + ws[raak[keer - 1]][1] + plus)

    # --- bron naar lijst beelden ---
    def bron(s, b, plek):
        if isinstance(b, dict):                       # {"kaart": "Titel", "regels": [...]}
            p = f"{s.werk}/kaart-{hashlib.sha1(json.dumps(b, sort_keys=True).encode()).hexdigest()[:10]}.png"
            if not os.path.exists(p): kaart_beeld(b["kaart"], lijst(b.get("regels")), p)
            return [p], FPS
        p = os.path.join(s.map, b)
        if os.path.isdir(p):
            fs = sorted([x for e in ("jpg", "jpeg", "png") for x in glob.glob(f"{glob.escape(p)}/*.{e}")], key=natuurlijk)
            if fs: return fs, FPS
        elif os.path.isfile(p):
            if not p.lower().endswith((".mp4", ".mov", ".mkv", ".webm")): return [p], FPS
            merk = hashlib.sha1(f"{p}{os.path.getmtime(p)}{os.path.getsize(p)}".encode()).hexdigest()[:10]; uit = f"{s.werk}/mp4-{merk}"
            r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=avg_frame_rate", "-of", "csv=p=0", p], capture_output=True, text=True).stdout.strip().strip(",")
            n, _, d = r.partition("/"); fps = min(60., float(n) / float(d or 1))
            if not os.path.exists(f"{uit}/klaar"):
                os.makedirs(uit, exist_ok=True)
                subprocess.run(["ffmpeg", "-y", "-v", "error", "-threads", "2", "-i", p, "-r", f"{fps}", "-q:v", "2", f"{uit}/%06d.jpg"], check=True); open(f"{uit}/klaar", "w").close()
            return sorted(glob.glob(f"{uit}/*.jpg")), fps
        if not s.concept: stop(f"{plek}: beeld ontbreekt: {p} (gebruik --concept voor een kaartje)")
        let_op(f"{plek}: beeld ontbreekt, kaartje geplaatst: {b}")
        q = f"{s.werk}/mist-{hashlib.sha1(b.encode()).hexdigest()[:10]}.png"
        if not os.path.exists(q): kaart_beeld(os.path.basename(b.rstrip("/")), [plek], q, "BEELD KOMT NOG")
        return [q], FPS

    def deelbeeld(s, sc, x, t0, t1, bb, plek):
        """Eén bron met uitsnede en tempo. t0, t1 binnen de scene; bb = breedte op het scherm (1920 of 960)."""
        fs, fps = s.bron(x["bron"], plek); fps = x.get("fps", fps); vol = (0, 0, 1920.) if bb == B else (480., 0, 960.)
        verh = H / bb
        def kader(k):
            a, b, c = map(float, k); c0 = min(c, 1920., 1080 / verh); q = (min(max(a, 0), 1920 - c0), min(max(b, 0), 1080 - c0 * verh), c0)
            if max(abs(q[0] - a), abs(q[1] - b), abs(c0 - c)) > .5: let_op(f"{plek}: uitsnede {k} valt buiten beeld, wordt {[round(v) for v in q]}")
            with Image.open(fs[0]) as im: pixels = c0 * im.width / 1920
            if pixels < bb / 2.2: let_op(f"{plek}: uitsnede {k} wordt {bb / pixels:.1f}x vergroot en dus zacht; neem groter op")
            return q
        if "kaders" in x: ks = [(s.tijd(sc, k[0], "kaders"), kader(k[1:])) for k in x["kaders"]]; lin = False
        else:
            van = kader(x.get("van", vol)); naar = kader(x.get("naar", x.get("van", vol))); bew = x.get("beweging"); lin = not bew
            a, b = (s.tijd(sc, v, "beweging") for v in bew) if bew else (t0, t1); ks = [(a, van), (max(b, a + .01), naar)]
        if any(q[0] < p[0] for p, q in zip(ks, ks[1:])): stop(f"{plek}: kaders niet op volgorde van tijd")
        vanaf = x.get("vanaf", 0) * fps; tot = min(len(fs) - 1, x["tot"] * fps if "tot" in x else len(fs) - 1); snel = x.get("snelheid", 1)
        if snel == "passend": snel = max(max(tot - vanaf, 0) / fps / max(t1 - t0, .1), STERKSTE_REK)
        return dict(fs=fs, stap=snel * fps, vanaf=vanaf, tot=tot, lus=x.get("eind") == "lus", ks=ks, lin=lin, t0=t0, bb=bb)

    # --- hele tijdlijn ---
    def bouw(s):
        s.shots, s.lagen, s.tikken, s.tegels, T = [], [], [], [], 0.
        ov0 = s.d.get("overgang", .35); s.scenes = s.d["scenes"]
        for n, sc in enumerate(s.scenes):
            sc["_stem"] = s.stem.get(sc["id"], {}).get("duur", 0.); sc["_voor"] = sc.get("voor", .6 if n == 0 else .35)
            laatst = n == len(s.scenes) - 1; na = sc.get("na", 2.5 if laatst else .45)
            d = max(sc["_voor"] + sc["_stem"] + na, sc.get("duur", 0)); sc["_duur"] = d = round(d * FPS) / FPS; sc["_t"] = T = round(T * FPS) / FPS
            sh = sc["shots"]
            if not sh: stop(f"scene {sc['id']} heeft geen shots")
            los = [x for x in sh[1:] if "start" not in x]
            if los and len(los) < len(sh) - 1: stop(f"scene {sc['id']}: geef elk shot na het eerste een start, of geen enkel (dan gelijk verdeeld)")
            st = [s.tijd(sc, x["start"], "start") if "start" in x else d * i / len(sh) for i, x in enumerate(sh)]; st[0] = 0.
            if st != sorted(st) or st[-1] >= d: stop(f"scene {sc['id']}: starttijden van shots niet op volgorde of na het einde: {[round(q, 2) for q in st]}, scene duurt {d:.2f}")
            for i, x in enumerate(sh):
                t0, t1 = st[i], st[i + 1] if i + 1 < len(sh) else d; plek = f"scene {sc['id']}, shot {i + 1}"
                ov = min(x.get("overgang", ov0), (t1 - t0) / 2) if s.shots else 0.
                sp = x.get("splitsing"); delen = [s.deelbeeld(sc, y, t0, t1, 960, plek) for y in sp] if sp else [s.deelbeeld(sc, x, t0, t1, B, plek)]
                m = x.get("muis"); muis = None
                if m:
                    pad = [(s.tijd(sc, p[0], "muis"), p[1], p[2]) for p in m.get("pad", [])]; kl = []
                    if any(q[0] < p[0] for p, q in zip(pad, pad[1:])): stop(f"{plek}: muispad niet op volgorde van tijd: {[round(p[0], 2) for p in pad]}")
                    for k in m.get("kliks", []):
                        kt = s.tijd(sc, k[0] if isinstance(k, list) else k, "kliks"); kl.append((kt, *(k[1:] if isinstance(k, list) else s.glij(pad, kt)))); s.tikken.append((T + kt, "klik"))
                    muis = dict(pad=pad, kliks=kl, toon=m.get("cursor", bool(pad)))
                s.shots.append(dict(T=T + t0, T1=T + t1, ov=ov, delen=delen, t=T, muis=muis))
                if sp:
                    for j, y in enumerate(sp):
                        if y.get("label"): s.laag("split", T + t0, T + t1, label(y["label"], 700), 960 * j + RAND, RAND, 0, -14)
                if x.get("label"): s.rechtsboven(x["label"], T + t0, T + t1)
            for y in lijst(sc.get("label")):
                y = y if isinstance(y, dict) else {"tekst": y}; s.rechtsboven(y["tekst"], *(T + q for q in s.van_tot(sc, y, 0.)), y.get("plek"))
            ts = [y if isinstance(y, dict) else {"toets": y} for y in lijst(sc.get("toets"))]; tg = [toets(y["toets"]) for y in ts]
            tt = [s.tijd(sc, y.get("start", y["toets"]), "toets") for y in ts]
            if tt != sorted(tt): stop(f"scene {sc['id']}: toetsen niet op volgorde")
            for i, (y, g) in enumerate(zip(ts, tg)):
                t0 = tt[i]; t1 = min(t0 + y.get("duur", 1.8), tt[i + 1] - .2 if i + 1 < len(tt) else 1e9); x0, y0 = y.get("plek", (B - RAND - g[2], H - RAND - g[3]))
                s.laag("toets", T + t0 - .15, T + min(t1, d), g, x0, y0, 0, 16); s.tikken.append((T + t0, "toets"))
            for y in lijst(sc.get("bordje")):
                g = bordje(y.get("nr", ""), y.get("kop", ""), y.get("regel", ""), min(y.get("breed", B), B - 2 * RAND - (max(q[2] for q in tg) + 40 if tg else 0)))
                bx, by = y.get("plek", (RAND, H - RAND - g[3]))      # X31: "breed" houdt hem naast de velden, "plek" zet hem ergens anders
                s.laag("bordje", *(T + q for q in s.van_tot(sc, y, .3)), g, bx, by, -44, 0, json.dumps([y.get(q) for q in ("nr", "kop", "regel")]))
            T += d
        s.duur = T; s.starts = [x["T"] for x in s.shots]
        # zelfde bordje of label in de volgende scene: gewoon laten staan
        s.lagen.sort(key=lambda l: (l["soort"], l["T0"])); uit = []
        for l in s.lagen:
            p = uit[-1] if uit else None
            if p and p["soort"] == l["soort"] and l["merk"] and p["merk"] == l["merk"] and l["T0"] - p["T1"] < 1.2: p["T1"] = l["T1"]
            else: uit.append(l)
        s.lagen = uit
        for i, a in enumerate(uit):
            for b in uit[i + 1:]:
                if min(a["T1"], b["T1"]) - max(a["T0"], b["T0"]) > .02 and a["x"] < b["x"] + b["b"] + 8 and b["x"] < a["x"] + a["b"] + 8 and a["y"] < b["y"] + b["h"] + 8 and b["y"] < a["y"] + a["h"] + 8:
                    (let_op if s.concept else stop)(f"tekst over elkaar rond {max(a['T0'], b['T0']):.1f} s: {a['soort']} en {b['soort']}")

    def van_tot(s, sc, y, begin):
        a = s.tijd(sc, y.get("start", begin), "start"); b = s.tijd(sc, y["eind"], "eind") if "eind" in y else a + y["duur"] if "duur" in y else sc["_duur"]
        if b - a < 1:                                        # X48: een kijkversie valt hier niet meer op om
            (let_op if s.concept or b - a >= .5 else stop)(f"scene {sc['id']}: bordje of label '{y.get('kop') or y.get('tekst')}' staat maar {b - a:.1f} s in beeld")
            b = max(b, a + .3)
        return a, min(b, sc["_duur"])

    def rechtsboven(s, t, T0, T1, plek=None):
        g = label(t); s.laag("label", T0, T1, g, *(plek or (B - RAND - g[2], RAND)), 0, -14, t)

    def laag(s, soort, T0, T1, g, x, y, dx, dy, merk=None):
        im, m, b, h = g
        if x < 0 or y < 0 or x + b > B or y + h > H: stop(f"{soort} past niet in beeld (rond {T0:.1f} s)")
        s.tegels.append((im.convert("RGB"), im.getchannel("A"))); s.lagen.append(dict(soort=soort, T0=T0, T1=T1, i=len(s.tegels) - 1, m=m, x=x, y=y, b=b, h=h, dx=dx, dy=dy, merk=merk))

    # --- wat staat er op tijdstip T ---
    @staticmethod
    def glij(pad, t):
        if t <= pad[0][0]: return pad[0][1:]
        for p, q in zip(pad, pad[1:]):
            if t < q[0]: u = ease((t - p[0]) / (q[0] - p[0])); return tuple(a + (b - a) * u for a, b in zip(p[1:], q[1:]))
        return pad[-1][1:]

    def kader(s, d, t):
        ks = d["ks"]
        if t <= ks[0][0]: return ks[0][1]
        for (a, p), (b, q) in zip(ks, ks[1:]):
            if t < b:
                u = (t - a) / (b - a)
                if d["lin"]: e = .12; u = (u * u / (2 * e) if u < e else u - e / 2 if u < 1 - e else 1 - e - (1 - u) ** 2 / (2 * e)) / (1 - e)   # bijna gelijkmatig, zachte rand
                else: u = ease(u)
                w = p[2] * (q[2] / p[2]) ** u; v = (w - p[2]) / (q[2] - p[2]) if abs(q[2] - p[2]) > .01 else u     # zoom voelt gelijkmatig
                return (p[0] + (q[0] - p[0]) * v, p[1] + (q[1] - p[1]) * v, w)
        return ks[-1][1]

    def plan_shot(s, sh, T):
        t = T - sh["t"]; ops = []
        for j, d in enumerate(sh["delen"]):
            i = d["vanaf"] + max(0, t - d["t0"]) * d["stap"]; n = d["tot"] - d["vanaf"] + 1
            i = d["vanaf"] + (i - d["vanaf"]) % n if d["lus"] else min(i, d["tot"])
            ops.append(("beeld", d["fs"][int(max(0, min(i + 1e-6, len(d["fs"]) - 1)))], tuple(round(v, 2) for v in s.kader(d, t)), 960 * j, d["bb"]))
        if len(ops) > 1: ops.append(("naad",))
        m = sh["muis"]
        if m:
            x0, y0, b = s.kader(sh["delen"][0], t); z = B / b
            for kt, x, y in m["kliks"]:
                if 0 <= t - kt < .55: ops.append(("ring", int((t - kt) / .55 * 30), round((x - x0) * z), round((y - y0) * z)))
            if m["toon"]: x, y = s.glij(m["pad"], t); ops.append(("pijl", round((x - x0) * z), round((y - y0) * z)))
        return tuple(ops)

    def plan(s, T):
        i = max(0, bisect.bisect_right(s.starts, T + 1e-6) - 1); sh = s.shots[i]; a = ease((T - sh["T"]) / sh["ov"]) if sh["ov"] > 0 else 1.; ops = []
        if a < 1: ops.append(("shot", s.plan_shot(s.shots[i - 1], T), 1.))
        ops.append(("shot", s.plan_shot(sh, T), round(a, 3)))
        for l in s.lagen:
            if l["T0"] <= T <= l["T1"]:
                kort = min(SCHUIF, (l["T1"] - l["T0"]) / 3); u = klem((T - l["T0"]) / kort); v = klem((l["T1"] - T) / kort); w = min(1 - (1 - u) ** 3, 1 - (1 - v) ** 3)
                if w > 0: ops.append(("tegel", l["i"], round(l["x"] - l["m"] + l["dx"] * (1 - w)), round(l["y"] - l["m"] + l["dy"] * (1 - w)), round(min(u, v), 3)))
        z = min(ease(T / .5), ease((s.duur - T - 1 / FPS) / .9)) if s.d.get("zwart", True) else 1.
        if z < 1: ops.append(("donker", round(z, 3)))
        return tuple(ops)

    # --- tekenen ---
    def teken(s, plan):
        im = None
        for op in plan:
            if op[0] == "shot": n = s.teken_shot(op[1]); im = n if im is None or op[2] >= 1 else Image.blend(im, n, op[2])
            elif op[0] == "tegel":
                rgb, a = s.tegels[op[1]]; im.paste(rgb, op[2:4], a if op[4] >= 1 else a.point([round(i * op[4]) for i in range(256)]))
            else: im = Image.blend(Image.new("RGB", (B, H), DONKER), im, op[1])
        return im

    def teken_shot(s, ops):
        im = Image.new("RGB", (B, H), DONKER)
        for op in ops:
            if op[0] == "beeld":
                _, p, (x, y, b), px, bb = op; br = lees(p); k = br.width / 1920; h = b * H / bb
                im.paste(br if br.size == (bb, H) and b == bb else br.resize((bb, H), Image.BICUBIC, box=(x * k, y * k, min((x + b) * k, br.width), min((y + h) * k, br.height))), (px, 0))
            elif op[0] == "naad": im.paste(DONKER, (957, 0, 963, H))
            elif op[0] == "ring": im.paste(CYAAN, (op[2] - 70, op[3] - 70), ring(op[1]))
            else: im.paste(PIJL[0], (op[1] - 10, op[2] - 10), PIJL[0])
        return im

PIJL = pijl()

@lru_cache(4)
def lees(p):
    im = Image.open(p)
    if im.mode in ("RGBA", "LA", "P"): im = im.convert("RGBA"); a = Image.new("RGBA", im.size, DONKER + (255,)); im = Image.alpha_composite(a, im)
    im = im.convert("RGB"); w, h = im.size
    if abs(w / h - 16 / 9) > .004:                      # andere verhouding: passend op een donker vlak
        W, V = (round(h * 16 / 9), h) if w / h < 16 / 9 else (w, round(w * 9 / 16)); a = Image.new("RGB", (W, V), DONKER); a.paste(im, ((W - w) // 2, (V - h) // 2)); im = a
    return im


# ---------- uitvoer ----------
def stuk(a):
    i, f0, f1, pad = a
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{B}x{H}", "-r", str(FPS), "-i", "-", "-an",
                          "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-preset", FILM.d.get("preset", "medium"), "-crf", str(FILM.d.get("crf", 17)), "-threads", "2",
                          "-g", "60", "-flags", "+cgop", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv", pad], stdin=subprocess.PIPE)
    oud, b, getekend = None, None, 0
    for f in range(f0, f1):
        pl = FILM.plan(f / FPS)
        if pl != oud: b = FILM.teken(pl).tobytes(); oud = pl; getekend += 1
        p.stdin.write(b)
    p.stdin.close()
    if p.wait(): raise RuntimeError(f"stuk {i} mislukt")
    return i, f1 - f0, getekend

def st(T): m = round(T * 1000); return f"{m // 3600000:02d}:{m // 60000 % 60:02d}:{m // 1000 % 60:02d},{m % 1000:03d}"

def ondertitels(film, pad):
    """Echte zinnen; een zin langer dan twee regels van 42 tekens wordt bij een komma of tussen woorden geknipt."""
    r = []
    for sc in film.scenes:
        g = film.stem.get(sc["id"])
        if not g: continue
        i = 0; t = sc["_t"] + sc["_voor"]
        for z in film.zin(" ".join(sc["tekst"].split())):
            ws = g["woorden"][i:i + len(z.split())]; i += len(ws); delen = [ws]
            while max(len(" ".join(w[0] for w in q)) for q in delen) > 80:
                q = max(delen, key=lambda q: len(" ".join(w[0] for w in q))); p = delen.index(q); L = len(" ".join(w[0] for w in q)); pos, best = 0, None
                for k in range(len(q) - 1):
                    pos += len(q[k][0]) + 1; score = abs(pos - L / 2) - (25 if q[k][0][-1] in ",:;" else 0)
                    if best is None or score < best[0]: best = (score, k + 1)
                delen[p:p + 1] = [q[:best[1]], q[best[1]:]]
            for q in delen: r.append([t + q[0][1], t + q[-1][2], " ".join(w[0] for w in q)])
    uit = []
    for i, (a, e, z) in enumerate(r):
        vlg = r[i + 1][0] if i + 1 < len(r) else film.duur
        e = min(max(e + .15, a + 1.), vlg - .02) if vlg - e < 5 else max(e + .15, a + 1.)
        if len(z) > 42:                               # twee regels, zo gelijk mogelijk
            ws = z.split(); k = min(range(1, len(ws)), key=lambda k: abs(len(" ".join(ws[:k])) - len(" ".join(ws[k:])))); z = " ".join(ws[:k]) + "\n" + " ".join(ws[k:])
        uit.append(f"{i + 1}\n{st(a)} --> {st(e)}\n{z}\n")
    open(pad, "w").write("\n".join(uit)); return len(uit)

def hoofdstukken(film, pad):
    """YouTube: eerste op 0:00, elk minstens 10 s, minstens 3. Te kort gaat op in het vorige."""
    h = [[int(sc["_t"]) if i else 0, sc["hoofdstuk"]] for i, sc in enumerate(film.scenes) if sc.get("hoofdstuk")]
    if not h: return 0
    h[0][0] = 0; uit = [h[0]]
    for i, x in enumerate(h[1:], 1):
        if x[0] - uit[-1][0] < 10: let_op(f"hoofdstuk '{uit[-1][1]}' duurt maar {x[0] - uit[-1][0]} s; '{x[1]}' weggelaten"); continue
        uit.append(x)
    if len(uit) > 1 and film.duur - uit[-1][0] < 10: let_op(f"laatste hoofdstuk '{uit[-1][1]}' te kort, weggelaten"); uit.pop()
    if len(uit) < 3: let_op("minder dan 3 hoofdstukken: YouTube toont ze dan niet")
    open(pad, "w").write("".join(f"{t // 60}:{t % 60:02d} {n}\n" for t, n in uit)); return len(uit)

def proef(film, vraag, pad):
    ts = []
    for v in ([x for x in vraag.split(",") if x]):
        sc = {x["id"]: x for x in film.scenes}
        if v == "alles": ts += [(x["T"] + max(x["ov"], (x["T1"] - x["T"]) * .6)) for x in film.shots]; continue
        i, _, r = v.partition("@")
        if i in sc: ts.append(sc[i]["_t"] + (film.tijd(sc[i], float(r) if re.match(r"^[\d.]+$", r) else r, "proef") if r else sc[i]["_duur"] / 2))
        else:
            try: ts.append(float(v))
            except ValueError: stop("proef: geen tijd en geen scene:", v)
    k = 1 if len(ts) == 1 else 2 if len(ts) <= 8 else 3 if len(ts) <= 18 else 4; b = 1920 // k; h = b * 9 // 16; blad = Image.new("RGB", (1920, (h + 34) * -(-len(ts) // k)), (32, 36, 44)); d = ImageDraw.Draw(blad)
    for i, T in enumerate(ts):
        T = min(max(T, 0), film.duur - 1 / FPS); im = film.teken(film.plan(round(T * FPS) / FPS)); x, y = i % k * b, i // k * (h + 34); blad.paste(im if k == 1 else im.resize((b - 6, h), Image.LANCZOS), (x, y))
        s = [q for q in film.scenes if q["_t"] <= T + 1e-6][-1]; d.text((x + 8, y + h + 25), f"{T:.2f} s   {s['id']} @ {T - s['_t']:.2f}", font=font(20, "Medium"), fill=WIT, anchor="ls")
    blad.save(pad); print("contactblad:", pad)

def main():
    global FILM
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("film"); ap.add_argument("uit", nargs="?"); ap.add_argument("--proef"); ap.add_argument("--scenes"); ap.add_argument("--werk")
    ap.add_argument("--concept", action="store_true"); ap.add_argument("--woorden", action="store_true"); a = ap.parse_args()
    naam = os.path.splitext(os.path.basename(a.film))[0]; werk = a.werk or f"/tmp/film/{naam}"; os.makedirs(werk, exist_ok=True); t = time.time()
    FILM = film = Film(a.film, werk, a.concept, a.scenes.split(",") if a.scenes else None)
    print(f"{len(film.scenes)} scenes, {film.duur:.2f} s")
    if a.woorden:
        for sc in film.scenes: print(f"\n{sc['id']}  begint {sc['_t']:.2f}, duurt {sc['_duur']:.2f}\n  " + "  ".join(f"{w[0]} {sc['_voor'] + w[1]:.2f}" for w in film.stem.get(sc["id"], {}).get("woorden", [])))
        return
    if a.proef: return proef(film, a.proef, a.uit or f"{werk}/proef.png")
    if not a.uit: stop("geef een uitvoerbestand, --proef of --woorden")
    import geluid
    basis = os.path.splitext(a.uit)[0]; wav = f"{werk}/geluid.wav"
    L, P = geluid.mix(wav, film.duur, [(sc["_t"] + sc["_voor"], f"{werk}/stem/{sc['id']}.wav") for sc in film.scenes if sc["id"] in film.stem], film.tikken, film.d.get("muziek", {}))
    print(f"geluid: {L:.1f} LUFS, piek {P:.1f} dBTP ({time.time() - t:.0f} s)", flush=True)
    n = round(film.duur * FPS); per = 300; werkjes = [(i, f, min(n, f + per), f"{werk}/stuk{i:03d}.mp4") for i, f in enumerate(range(0, n, per))]; klaar = tek = 0
    with multiprocessing.get_context("fork").Pool(int(os.environ.get("KERNEN", "2"))) as pool:
        for i, k, g in pool.imap_unordered(stuk, werkjes, 1):
            klaar += k; tek += g; print(f"  {klaar}/{n} beelden ({time.time() - t:.0f} s)", flush=True)
    open(f"{werk}/stukken.txt", "w").write("".join(f"file '{os.path.abspath(w[3])}'\n" for w in werkjes))
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", f"{werk}/stukken.txt", "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", a.uit], check=True)
    for w in werkjes: os.remove(w[3])
    z = ondertitels(film, basis + ".srt"); h = hoofdstukken(film, basis + "-hoofdstukken.txt")
    r = json.loads(subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-show_entries", "stream=codec_name,pix_fmt,duration,nb_read_packets", "-of", "json", a.uit], capture_output=True, text=True).stdout)["streams"]
    L, P = geluid.meet(a.uit); beelden = int(r[0]["nb_read_packets"])
    print(f"klaar in {time.time() - t:.0f} s: {a.uit}\n  beeld {float(r[0]['duration']):.2f} s, {beelden} beelden (waarvan {tek} getekend), geluid {float(r[1]['duration']):.2f} s\n  {L:.1f} LUFS, piek {P:.1f} dBTP, {z} ondertitels, {h} hoofdstukken")
    if beelden != n or abs(L + 15) > 1 or P > -1: stop("eindcontrole: aantal beelden, geluidssterkte of piek klopt niet")

if __name__ == "__main__": main()
