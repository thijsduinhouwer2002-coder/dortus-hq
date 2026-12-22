"""Maakt van een kale render een winkelbeeld: logo, kop, labels en "3D render", in elk formaat op de vaste plek.
Regels: organisatie/codex/team/rollen-2112/winkelset-stijlgids.md (deel 4 en 6). Alleen Pillow, numpy en fontTools.

  python opmaak.py opmaak-voorbeeld.json                  alle beelden, alle formaten
  python opmaak.py x.json --beeld 1 --formaat 1920x1080   alleen dat
  python opmaak.py x.json --blad blad.jpg                 testblad erbij, met 390 en 120 breed
  python opmaak.py x.json --laag                          alleen de doorzichtige laag (png), voor over een GIF of film
  python opmaak.py x.json --proef                         kleine render toestaan (stand-in), nooit voor de winkel

Per formaat zoekt het script eerst <render>-<formaat>.png (apart gerenderd) en anders de gewone render. Kan die niet zonder
het figuur af te snijden, of zou hij wazig worden, dan komt het beeld in <uit>/OPNIEUW/ en staat in het verslag wat er
gerenderd moet worden. In de json: figuur = vak om het hele figuur in de render (links, boven, rechts, onder, 0 tot 1). Labels: punt en plek tellen
binnen dat vak. Een render mag ook een <render>.json naast zich hebben met alleen {"figuur": [...]}, dat gaat voor.
Uitgang 0 = alles bruikbaar, 1 = iets moet opnieuw, 2 = fout in de json."""
import argparse, io, json, os, re, subprocess, sys, tempfile, types
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HIER = Path(__file__).resolve().parent
LETTERS = Path(os.environ.get("DORTUS_LETTERS", HIER.parents[2] / "dortus-site" / "assets" / "fonts"))
WIT, GOUD, STIL, NACHT = (247, 244, 238), (255, 176, 32), (201, 209, 220), (11, 16, 23)
SS = 4  # letters en lijnen worden 4 keer zo groot getekend en dan verkleind
MAX_VERGROTEN = 1.12
MAX_WOORDEN = 8
VERBODEN = r"\bprinted\b|\bprints\b|snaps?\b|clicks? (in|together)|guarantee|\b(any|every) (model|character|rig)\b|perfect fit|always"

# m = marge, logo = letterhoogte merk, kop = letter, onder = onderkant kop, breed = kopbreedte, regels = hooguit,
# label = letter "3D render" en deellabels, zone = waar het hele figuur in moet passen, cx = midden van het figuur
F = {
 "1920x1080": dict(m=96, logo=36, top=66, kop=100, onder=984, breed=740, regels=3, label=26, zone=(790, 24, 1850, 1062), cx=1300),
 "1920x800":  dict(m=80, logo=34, top=54, kop=92, onder=724, breed=760, regels=3, label=24, zone=(900, 16, 1850, 788), cx=1370),
 "2400x1200": dict(m=120, logo=42, top=76, kop=116, onder=1086, breed=880, regels=3, label=30, zone=(1060, 26, 2300, 1180), cx=1660),
 "1200x1200": dict(m=72, logo=34, top=58, kop=96, onder=1132, breed=1056, regels=2, label=26, zone=(50, 112, 1150, 930), cx=600),
 "1200x630":  dict(m=56, logo=26, top=42, kop=66, onder=574, breed=470, regels=3, label=18, zone=(500, 14, 1170, 620), cx=820),
 "630x500":   dict(m=32, logo=21, top=26, kop=47, onder=464, breed=300, regels=3, label=15, zone=(290, 10, 622, 492), cx=452),
 "1080x1920": dict(m=72, logo=42, top=110, kop=112, onder=1610, breed=936, regels=2, label=30, zone=(40, 210, 1040, 1350), cx=540),
 "1080x1080": dict(m=48, logo=34, top=40, kop=0, onder=1036, breed=0, regels=0, label=28, pil=46, zone=(20, 14, 1060, 1066), cx=540),  # bericht met grote labels, zonder kop
 "800x1000":  dict(m=48, logo=26, top=42, kop=0, onder=952, breed=0, regels=0, label=20, zone=(30, 90, 770, 930), cx=400),
 "1280x720":  dict(m=64, logo=26, top=44, kop=68, onder=656, breed=493, regels=3, label=18, zone=(525, 16, 1234, 708), cx=867),
 "960x540":   dict(m=48, logo=20, top=33, kop=50, onder=492, breed=370, regels=3, label=15, zone=(394, 12, 926, 531), cx=650),
}
STAAND = {"1200x1200", "1080x1920", "800x1000", "1080x1080"}  # kop onder het figuur; anders links ernaast


# ---------- letters ----------
def _brotli():
    """fontTools heeft brotli nodig voor woff2. Is het er niet, dan pakt Node het uit (staat op de HP en in Actions)."""
    try:
        import brotli  # noqa: F401
        return
    except ImportError:
        pass
    class Decompressor:
        klaar = False
        def process(self, data, output_buffer_limit=None): self.klaar = True; return uitpakken(bytes(data))
        def is_finished(self): return self.klaar
    def uitpakken(data):
        js = "const c=[];process.stdin.on('data',d=>c.push(d)).on('end',()=>process.stdout.write(require('zlib').brotliDecompressSync(Buffer.concat(c))))"
        return subprocess.run(["node", "-e", js], input=data, capture_output=True, check=True).stdout
    nep = types.ModuleType("brotli"); nep.decompress, nep.Decompressor, nep.error = uitpakken, Decompressor, Exception
    sys.modules["brotli"] = nep


class Letter:
    """Eén letter op één dikte, met de echte tussenruimte (kerning): Pillow zonder raqm slaat die over."""
    _bewaard = {}

    def __new__(cls, bestand, dikte, spatie=0.0):
        k = (bestand, dikte, spatie)
        if k not in cls._bewaard:
            z = super().__new__(cls); z._laad(bestand, dikte); z.spatie = spatie; cls._bewaard[k] = z
        return cls._bewaard[k]

    def _laad(self, bestand, dikte):
        _brotli()
        from fontTools.ttLib import TTFont
        from fontTools.varLib import instancer
        cache = Path(tempfile.gettempdir()) / "dortus-letters"; cache.mkdir(exist_ok=True)
        pad = cache / f"{Path(bestand).stem}-{dikte}.ttf"
        if not pad.exists():
            t = TTFont(bestand); t.flavor = None
            if "fvar" in t: t = instancer.instantiateVariableFont(t, {"wght": dikte})
            t.save(pad)
        self.tt, self.pad, self.maten = TTFont(pad), str(pad), {}
        self.em, self.cmap = self.tt["head"].unitsPerEm, self.tt.getBestCmap()
        self.paren = []
        if "GPOS" in self.tt:
            g = self.tt["GPOS"].table; nrs = {i for fr in g.FeatureList.FeatureRecord if fr.FeatureTag == "kern" for i in fr.Feature.LookupListIndex}
            for i in sorted(nrs):
                for st in g.LookupList.Lookup[i].SubTable:
                    st = getattr(st, "ExtSubTable", st)
                    if st.LookupType == 2: self.paren.append((st, {n: j for j, n in enumerate(st.Coverage.glyphs)}))

    def font(self, maat):
        if maat not in self.maten: self.maten[maat] = ImageFont.truetype(self.pad, maat, layout_engine=ImageFont.Layout.BASIC)
        return self.maten[maat]

    def kern(self, a, b):
        a, b = self.cmap.get(ord(a)), self.cmap.get(ord(b))
        for st, dek in self.paren:
            if a not in dek: continue
            if st.Format == 1:
                for r in st.PairSet[dek[a]].PairValueRecord:
                    if r.SecondGlyph == b: return getattr(r.Value1, "XAdvance", 0) or 0
            else:
                r = st.Class1Record[st.ClassDef1.classDefs.get(a, 0)].Class2Record[st.ClassDef2.classDefs.get(b, 0)]
                w = getattr(r.Value1, "XAdvance", 0) or 0
                if w: return w
        return 0

    def plekken(self, tekst, maat):
        """x van elke letter en de totale breedte, in pixels bij deze maat."""
        x, uit, hmtx = 0.0, [], self.tt["hmtx"]
        for i, c in enumerate(tekst):
            uit.append(x); g = self.cmap.get(ord(c))
            if g is None: raise SystemExit(f"FOUT: teken {c!r} zit niet in {Path(self.pad).stem}")
            x += (hmtx[g][0] + (self.kern(c, tekst[i + 1]) if i + 1 < len(tekst) else 0)) * maat / self.em + self.spatie * maat
        return uit, x - (self.spatie * maat if tekst else 0)

    def breedte(self, tekst, maat): return self.plekken(tekst, maat)[1]


def kopletter(taal):
    if taal == "ja":
        for p in (os.environ.get("NOTO_SANS_JP"), LETTERS / "NotoSansJP.ttf", HIER.parents[2] / "dortus-uitgaven/winkelset-2212/letters/NotoSansJP.ttf", "C:/Windows/Fonts/YuGothB.ttc"):
            if p and Path(p).exists():
                return Letter(str(p), 800, 0.0) if str(p).lower().endswith(".ttf") else _systeem(p)
        raise SystemExit("FOUT: geen Japanse letter. Zet NOTO_SANS_JP op het pad van NotoSansJP[wght].ttf (OFL, Google Fonts)")
    return Letter(str(LETTERS / "bricolage-grotesque-latin-wght-normal.woff2"), 800, -0.022)


def _systeem(p):
    print("  let op: Noto Sans JP niet gevonden, Yu Gothic gebruikt (alleen voor proeven)")
    from fontTools.ttLib import TTCollection
    z = object.__new__(Letter); z.tt = TTCollection(p).fonts[0]; z.pad, z.maten, z.paren, z.spatie = p, {}, [], 0.0
    z.em, z.cmap = z.tt["head"].unitsPerEm, z.tt.getBestCmap(); return z


INTER = str(LETTERS / "inter-latin-wght-normal.woff2")


class Laag:
    """Doorzichtige laag. Alles wordt op SS keer getekend per stukje, zodat ook 2400 breed licht blijft."""
    def __init__(self, w, h): self.b = Image.new("RGBA", (w, h), (0, 0, 0, 0))

    def _plak(self, x, y, w, h, teken, kleur):
        x0, y0 = int(np.floor(x)) - 2, int(np.floor(y)) - 2; w, h = int(np.ceil(w)) + 6, int(np.ceil(h)) + 6
        m = Image.new("L", (w * SS, h * SS), 0); teken(ImageDraw.Draw(m), (x - x0) * SS, (y - y0) * SS)
        m = m.resize((w, h), Image.LANCZOS)
        alfa = kleur[3] / 255 if len(kleur) == 4 else 1.0
        stuk = Image.new("RGBA", (w, h), (*kleur[:3], 0)); stuk.putalpha(m.point(lambda v: round(v * alfa)))
        self.b.alpha_composite(stuk, (max(0, x0), max(0, y0)), (max(0, -x0), max(0, -y0)))

    def tekst(self, x, basis, tekst, letter, maat, kleur):
        plek, w = letter.plekken(tekst, maat); f = letter.font(maat * SS)
        def t(d, ox, oy):
            for c, px in zip(tekst, plek): d.text((ox + px * SS, oy + maat * 1.1 * SS), c, font=f, fill=255, anchor="ls")
        self._plak(x, basis - maat * 1.1, w + maat * .1, maat * 1.5, t, kleur); return w

    def vak(self, x, y, w, h, r, kleur):
        self._plak(x, y, w, h, lambda d, ox, oy: d.rounded_rectangle((ox, oy, ox + w * SS, oy + h * SS), r * SS, fill=255), kleur)

    def lijn(self, a, b, dik, kleur):
        x, y = min(a[0], b[0]) - dik, min(a[1], b[1]) - dik
        def t(d, ox, oy): d.line([((p[0] - x) * SS + ox, (p[1] - y) * SS + oy) for p in (a, b)], fill=255, width=max(1, round(dik * SS)))
        self._plak(x, y, abs(a[0] - b[0]) + 2 * dik, abs(a[1] - b[1]) + 2 * dik, t, kleur)

    def ring(self, p, r, dik, kleur):
        self._plak(p[0] - r, p[1] - r, 2 * r, 2 * r, lambda d, ox, oy: d.ellipse((ox, oy, ox + 2 * r * SS, oy + 2 * r * SS), outline=255, width=max(1, round(dik * SS))), kleur)

    def merk(self, x, y, h, kleur=GOUD):
        """Het productteken van de winkelpagina: de D met een kogel in de kom. Goud, want het is een gewricht."""
        s = 0.155 * h
        def t(d, ox, oy):
            H, S = h * SS, s * SS
            for o, v in ((0, 255), (S, 0)):
                r = (H - 2 * o) / 2; mx = ox + H - 0.0 * H - H / 2
                d.rectangle((ox + o, oy + o, mx, oy + H - o), fill=v); d.pieslice((mx - r, oy + o, mx + r, oy + H - o), -90, 90, fill=v)
            r = .205 * H; cx, cy = ox + .515 * H, oy + .5 * H; d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=255)
        self._plak(x, y, h, h, t, kleur)


# ---------- indeling ----------
def woorden(s): return re.findall(r"[A-Za-z0-9][\w'-]*", s)


def breek(tekst, letter, maat, breed, hooguit, taal):
    """Regels met zo gelijk mogelijke lengte; een eigen \\n gaat voor. Japans breekt per teken, nooit vóór 。、."""
    if "\n" in tekst:  # liever kleiner dan een zelfgekozen regel breken
        r = tekst.split("\n"); return r if len(r) <= hooguit and max(letter.breedte(x, maat) for x in r) <= breed else None
    delen, lijm = (list(tekst), "") if taal == "ja" else (tekst.split(" "), " ")
    beste = None
    def zoek(i, regels):
        nonlocal beste
        if i == len(delen):
            w = [letter.breedte(r, maat) for r in regels]; straf = (len(regels), sum(bool(re.search(r"[.!?] ", r)) for r in regels), sum((max(w) - v) ** 2 for v in w))
            if beste is None or straf < beste[0]: beste = (straf, list(regels))
            return
        if len(regels) == hooguit: return
        for j in range(i + 1, len(delen) + 1):
            r = lijm.join(delen[i:j])
            if letter.breedte(r, maat) > breed: break
            if taal == "ja" and j < len(delen) and delen[j] in "。、」ーィァョュャっッ・": continue
            zoek(j, regels + [r])
    if taal == "ja" and len(delen) > 40: raise SystemExit("FOUT: Japanse kop langer dan 40 tekens")
    zoek(0, []); return beste[1] if beste else None


def pas_uitsnede(fmt, maat, figuur, vf):
    """Schaal en verschuiving zodat het hele figuur in de zone valt. Verzint nooit achtergrond. Geeft (schaal, dx, dy, klacht)."""
    W, H = map(int, fmt.split("x")); w, h = maat; x0, y0, x1, y1 = figuur[0] * w, figuur[1] * h, figuur[2] * w, figuur[3] * h
    zx0, zy0, zx1, zy1 = vf["zone"]; vul = max(W / w, H / h)
    past = min((zx1 - zx0) / (x1 - x0), (zy1 - zy0) / (y1 - y0)); eigen = abs(W / H - w / h) < .01 * W / H
    s = vul if eigen else max(vul, min(past, vul * 1.06)); klacht = []  # zelfde verhouding: niets verschuiven, schaal blijft in de hele set gelijk
    if s > past * 1.001: klacht.append("figuur te groot")
    dx = vf["cx"] - s * (x0 + x1) / 2; dy = (zy0 + zy1) / 2 - s * (y0 + y1) / 2
    dx, dy = min(0, max(W - s * w, dx)), min(0, max(H - s * h, dy))
    speling = 0.004 * W
    if not klacht and (s * x0 + dx < zx0 - speling or s * x1 + dx > zx1 + speling): klacht.append("figuur staat op de verkeerde plek")
    if not klacht and (s * y0 + dy < zy0 - speling or s * y1 + dy > zy1 + speling): klacht.append("figuur valt boven of onder weg")
    return s, dx, dy, klacht


def verloop(fmt, vf, kop_top):
    """Zachte schaduw in kamerkleur achter de tekst, geen vak en geen rand."""
    W, H = map(int, fmt.split("x")); a = np.zeros((H, W), np.float32)
    zacht = lambda t: (lambda u: u * u * (3 - 2 * u))(np.clip(t, 0, 1))
    y, x = np.arange(H, dtype=np.float32)[:, None], np.arange(W, dtype=np.float32)[None, :]
    a = np.maximum(a, 0.80 * zacht(1 - y / (vf["top"] + vf["logo"] * 3.2)) * zacht(1 - x / (W * .62)))
    if kop_top is not None:
        if fmt in STAAND: a = np.maximum(a, 0.90 * zacht((y - (kop_top - H * .10)) / (H * .13)))
        else:
            eind = vf["m"] + vf["breed"]; a = np.maximum(a, 0.80 * zacht((eind * 1.12 - x) / (eind * .80)))
    ruis = np.random.default_rng(1).uniform(-.5, .5, a.shape)  # tegen strepen in het verloop
    uit = np.zeros((H, W, 4), np.uint8); uit[..., :3] = NACHT; uit[..., 3] = np.clip(a * 255 + ruis * (a > .004), 0, 255).astype(np.uint8)
    return Image.fromarray(uit, "RGBA")


def zet_labels(laag, labels, punt_naar, fmt, vf, figuur_px, bezet):
    W, H = map(int, fmt.split("x")); L = Letter(INTER, 600, 0.0); maat = vf.get("pil") or round(vf["label"] * 1.18); klein = maat < 17
    if klein: return ["labels weggelaten: onleesbaar in dit formaat"] if labels else []
    noot = []
    for lb in labels:
        p = punt_naar(lb["punt"]); w = L.breedte(lb["tekst"], maat) + maat * 1.3; h = maat * 1.85
        kant = lb.get("kant") or ("rechts" if p[0] >= (figuur_px[0] + figuur_px[2]) / 2 else "links"); rr = maat * .42
        keus = None
        if "plek" in lb:  # zelf gekozen midden van het label, ook vanaf het vak van het figuur (mag erbuiten)
            q = punt_naar(lb["plek"]); keus = ((q[0] - w / 2, q[1] - h / 2, q[0] + w / 2, q[1] + h / 2), "rechts" if q[0] > p[0] else "links")
            if keus[0][0] < 8 or keus[0][1] < 8 or keus[0][2] > W - 8 or keus[0][3] > H - 8: keus = None
        for zijde in () if keus else (kant, "links" if kant == "rechts" else "rechts"):
            for afst in (1.6, 2.6, 3.8, 5.2, 7):
                for schuin in (-1.1, 0, 1.1, -2.4, 2.4, -4, 4):
                    x = figuur_px[2] + afst * maat if zijde == "rechts" else figuur_px[0] - afst * maat - w
                    y = p[1] + schuin * maat - h / 2; v = (x, y, x + w, y + h)
                    if x < vf["m"] * .5 or x + w > W - vf["m"] * .5 or y < vf["m"] * .5 or y + h > H - vf["m"] * .5: continue
                    if any(v[0] < b[2] + maat * .5 and v[2] > b[0] - maat * .5 and v[1] < b[3] + maat * .5 and v[3] > b[1] - maat * .5 for b in bezet): continue
                    keus = (v, zijde); break
                if keus: break
            if keus: break
        if not keus: noot.append(f"label '{lb['tekst']}' past niet, weggelaten"); continue
        v, zijde = keus; bezet.append(v); eind = (v[0] if zijde == "rechts" else v[2], (v[1] + v[3]) / 2)
        lang = np.hypot(eind[0] - p[0], eind[1] - p[1]) or 1; start = (p[0] + (eind[0] - p[0]) * rr / lang, p[1] + (eind[1] - p[1]) * rr / lang)
        dik = max(1.6, maat * .1); laag.lijn(start, eind, dik, GOUD); laag.ring(p, rr, dik, GOUD)
        laag.vak(v[0], v[1], w, h, h * .32, (14, 19, 27, 224)); laag.tekst(v[0] + maat * .65, v[1] + h * .5 + maat * .36, lb["tekst"], L, maat, WIT)
    return noot


def maak(beeld, fmt, bron, figuur, proef, alleen_laag=False):
    vf = F[fmt]; W, H = map(int, fmt.split("x")); taal = beeld.get("taal", "en"); noten = []
    im = Image.open(bron).convert("RGB"); s, dx, dy, klacht = pas_uitsnede(fmt, im.size, figuur, vf)
    if s > MAX_VERGROTEN and not proef: klacht.append(f"render te klein ({im.width}x{im.height}, zou {s:.2f} keer vergroot worden)")
    naar = lambda p: (p[0] * im.width * s + dx, p[1] * im.height * s + dy)
    # punten van labels tellen vanaf het vak van het figuur (0 tot 1), dus ze kloppen ook in een apart gerenderd formaat
    in_figuur = lambda p: naar((figuur[0] + p[0] * (figuur[2] - figuur[0]), figuur[1] + p[1] * (figuur[3] - figuur[1])))
    fp = (*naar(figuur[:2]), *naar(figuur[2:]))
    laag = Laag(W, H); bezet = []
    # logo
    lh = vf["logo"]; M = Letter(str(LETTERS / "bricolage-grotesque-latin-wght-normal.woff2"), 700, -0.012); hoog = lh * 1.14
    naam = beeld.get("merk", "Click Joints Pro")  # "" = alleen het teken, voor tegels waar de kop de naam al is
    laag.merk(vf["m"], vf["top"], hoog); w = laag.tekst(vf["m"] + hoog * 1.38, vf["top"] + hoog * .5 + lh * .35, naam, M, lh, WIT) if naam else 0
    bezet.append((vf["m"], vf["top"], vf["m"] + hoog * 1.38 + w, vf["top"] + hoog))
    # 3D render
    R = Letter(INTER, 600, 0.0); regels = beeld.get("renderlabel", "3D render").split(" · "); lm = vf["label"]
    if len(regels) > 1 and fmt not in STAAND and W - vf["m"] - R.breedte(" · ".join(regels), lm) > fp[2] + lm: regels = [" · ".join(regels)]
    lw = max(R.breedte(r, lm) for r in regels); onder = vf["onder"]
    for i, r in enumerate(reversed(regels)): laag.tekst(W - vf["m"] - R.breedte(r, lm), onder - i * lm * 1.35, r, R, lm, STIL)
    bezet.append((W - vf["m"] - lw, onder - lm * 1.35 * len(regels), W - vf["m"], onder + lm * .3))
    if fmt not in STAAND and W - vf["m"] - lw < fp[2] and onder - lm * 1.35 * len(regels) < fp[3]: noten.append("renderlabel raakt het vak van het figuur: zelf kijken")
    # kop
    kop_top, kop = None, beeld.get("kop", "")
    if kop and vf["kop"]:
        L = kopletter(taal); breed = vf["breed"] - (lw + vf["m"] * .5 if fmt in STAAND else 0); groot, delen = round(vf["kop"] * (.86 if taal == "ja" else 1) * beeld.get("kopmaat", 1)), None
        for maat in range(groot, int(groot * .62), -1):
            delen = breek(kop, L, maat, breed, vf["regels"], taal)
            if delen: break
        if delen and "\n" not in kop:  # een regel minder is rustiger, zolang de letter hooguit 14% kleiner wordt
            for klein in range(maat - 1, int(maat * .86), -1):
                minder = breek(kop, L, klein, breed, len(delen) - 1, taal) if len(delen) > 1 else None
                if minder: maat, delen = klein, minder; break
        if not delen: raise SystemExit(f"FOUT: kop past niet in {fmt}: {kop!r}")
        rh = maat * (1.22 if taal == "ja" else 1.0); kop_top = onder - rh * (len(delen) - 1) - maat * .80
        goud = beeld.get("goud", ""); goud = [goud] if isinstance(goud, str) else goud
        for i, r in enumerate(delen):
            basis, x = onder - rh * (len(delen) - 1 - i), vf["m"] - maat * .035; plek, _ = L.plekken(r, maat)
            merk = [any(g and r[max(0, j - len(g) + 1):j + len(g)].find(g) >= 0 and any(r[q:q + len(g)] == g and q <= j < q + len(g) for q in range(len(r))) for g in goud) for j in range(len(r))]
            j = 0
            while j < len(r):  # stukken van dezelfde kleur
                k = j
                while k < len(r) and merk[k] == merk[j]: k += 1
                laag.tekst(x + plek[j], basis, r[j:k], L, maat, GOUD if merk[j] else WIT); j = k
        kw = max(L.breedte(r, maat) for r in delen); kv = (vf["m"], kop_top, vf["m"] + kw, onder + maat * .2); bezet.append(kv)
        if kv[2] > fp[0] and kv[0] < fp[2] and kv[1] < fp[3] and kv[3] > fp[1]: noten.append("kop raakt het vak van het figuur: zelf kijken")
    schaduw = verloop(fmt, vf, kop_top)
    noten += zet_labels(laag, beeld.get("labels", []), in_figuur, fmt, vf, fp, bezet)
    if alleen_laag:
        schaduw.alpha_composite(laag.b); return schaduw, [n for n in noten if "past niet" in n], noten, fp
    klacht += [n for n in noten if "past niet" in n]  # een ontbrekend label is geen "goed"
    # uitsnede in één stap, dus maar één keer verkleinen
    uit = im.resize((W, H), Image.LANCZOS, box=(max(0, -dx / s), max(0, -dy / s), min(im.width, (W - dx) / s), min(im.height, (H - dy) / s))).convert("RGBA")
    uit.alpha_composite(schaduw); uit.alpha_composite(laag.b); return uit.convert("RGB"), klacht, noten, fp


def advies(fmt, figuur, maat):
    vf = F[fmt]; W, H = map(int, fmt.split("x")); zx0, zy0, zx1, zy1 = vf["zone"]; w, h = maat
    fw, fh = (figuur[2] - figuur[0]) * w, (figuur[3] - figuur[1]) * h; k = min((zx1 - zx0) / fw, (zy1 - zy0) / fh)
    deel = k * fh / H; nu = figuur[3] - figuur[1]
    return f"RX={W} RY={H}, midden-x {vf['cx'] / W:.2f}, figuur hooguit {deel * 100:.0f}% hoog (camera-afstand keer {nu / deel:.2f}), bewaar als <render>-{fmt}.png"


def controle(b):
    fout = []; n = len(woorden(b.get("kop", ""))) + sum(len(woorden(x["tekst"])) for x in b.get("labels", []) if x["tekst"] not in ("Free", "Pro"))
    if b.get("taal", "en") != "ja" and n > MAX_WOORDEN: fout.append(f"{n} woorden in beeld, hooguit {MAX_WOORDEN}")
    alles = " ".join([b.get("kop", "")] + [x["tekst"] for x in b.get("labels", [])])
    if re.search(VERBODEN, alles, re.I): fout.append(f"mag niet beloofd worden: {re.search(VERBODEN, alles, re.I).group(0)!r}")
    if not b.get("renderlabel", "3D render").startswith("3D render"): fout.append("renderlabel moet met '3D render' beginnen")
    if len(b.get("labels", [])) > (3 if b.get("kop") else 4): fout.append("hooguit drie labels, of vier zonder kop")
    for g in ([b["goud"]] if isinstance(b.get("goud"), str) and b["goud"] else b.get("goud") or []):
        if g not in b.get("kop", ""): fout.append(f"gouden woord {g!r} staat niet in de kop")
    for f in b.get("formaten", []):
        if f not in F: fout.append(f"onbekend formaat {f}")
    return fout


def blad(beelden, pad, kb=295, kopregel=""):
    """Alles op één vel, plus 390 en 120 breed op ware grootte."""
    rij, x, y, hoog, W = [], 20, 50 if kopregel else 20, 0, 1800; T = ImageFont.load_default(15)
    def zet(im, naam):
        nonlocal x, y, hoog
        if x + im.width > W - 20: x, y, hoog = 20, y + hoog + 34, 0
        rij.append((im, x, y, naam)); x += im.width + 16; hoog = max(hoog, im.height)
    for naam, im in beelden: zet(im.resize((round(im.width * 330 / im.height), 330), Image.LANCZOS), naam)
    x, y, hoog = 20, y + hoog + 40, 0
    for naam, im in beelden[:4]: zet(im.resize((390, round(im.height * 390 / im.width)), Image.LANCZOS), "390: " + naam)
    x, y, hoog = 20, y + hoog + 40, 0
    for naam, im in beelden: zet(im.resize((120, round(im.height * 120 / im.width)), Image.LANCZOS), "120")
    vel = Image.new("RGB", (W, y + hoog + 34), (232, 232, 234)); d = ImageDraw.Draw(vel); d.text((20, 16), kopregel, fill=(190, 20, 30), font=ImageFont.load_default(20))
    for im, a, b, naam in rij: vel.paste(im, (a, b)); d.text((a, b + im.height + 4), naam, fill=(40, 40, 46), font=T)
    for q in range(90, 30, -4):
        buf = io.BytesIO(); vel.save(buf, "JPEG", quality=q, optimize=True, progressive=True)
        if buf.tell() <= kb * 1000: break
    Path(pad).write_bytes(buf.getvalue()); print(f"blad {pad} {buf.tell() // 1000} kB")


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser(); p.add_argument("json"); p.add_argument("--beeld"); p.add_argument("--formaat"); p.add_argument("--uit"); p.add_argument("--blad")
    p.add_argument("--laag", action="store_true"); p.add_argument("--proef", action="store_true"); a = p.parse_args()
    basis = Path(a.json).resolve().parent; d = json.loads(Path(a.json).read_text(encoding="utf-8")); uit = Path(a.uit) if a.uit else (basis / d.get("uit", "opgemaakt"))
    alle, opnieuw = [], 0; reeks = [{**d.get("standaard", {}), **b} for b in d["beelden"] if not a.beeld or str(b["naam"]) == a.beeld]
    if not reeks: raise SystemExit("FOUT: geen beeld met die naam")
    for b in reeks:
        fout = controle(b)
        if fout: print(f"FOUT {b['naam']}: " + "; ".join(fout)); sys.exit(2)
    for b in reeks:
        for fmt in ([a.formaat] if a.formaat else b.get("formaten") or list(F)[:7]):
            gewoon = (basis / b["render"]).resolve(); eigen = gewoon.with_name(f"{gewoon.stem}-{fmt}.png"); bron = eigen if eigen.exists() else gewoon
            naast = bron.with_suffix(".json"); figuur = json.loads(naast.read_text(encoding="utf-8")).get("figuur") if naast.exists() else b.get("figuur")
            if not figuur: print(f"FOUT {b['naam']}: geen 'figuur' (vak van het figuur, 0 tot 1: links, boven, rechts, onder)"); sys.exit(2)
            im, klacht, noten, fp = maak(b, fmt, bron, figuur, a.proef, a.laag)
            map_ = uit / "OPNIEUW" if klacht else uit; map_.mkdir(parents=True, exist_ok=True); naam = f"{b['naam']}-{b.get('taal', 'en')}-{fmt}"
            ander = (uit if klacht else uit / "OPNIEUW") / (naam + ".jpg"); ander.unlink(missing_ok=True)  # eigen oude uitslag niet laten rondslingeren
            if a.laag: im.save(map_ / (naam + "-laag.png"), optimize=True)
            else: im.save(map_ / (naam + ".jpg"), quality=93, subsampling=0, optimize=True)
            print(f"{'OPNIEUW' if klacht else 'goed   '} {naam}" + (f"  {', '.join(klacht)}" if klacht else "") + (f". Render: {advies(fmt, figuur, Image.open(bron).size)}" if any("figuur" in k or "render" in k for k in klacht) else ". Pas plek of formaat aan" if klacht else "") + ("".join(f"\n         {n}" for n in noten)))
            opnieuw += bool(klacht); alle.append((naam + (" OPNIEUW" if klacht else ""), im.convert("RGB")))
    if a.blad: blad(alle, a.blad, kopregel="PROEF van de opmaak, niet plaatsen. Vierkant en staand hebben nog een geknutselde achtergrond." if a.proef else "")
    print(f"{len(alle)} beelden, {opnieuw} opnieuw renderen"); sys.exit(1 if opnieuw else 0)


if __name__ == "__main__":
    main()
