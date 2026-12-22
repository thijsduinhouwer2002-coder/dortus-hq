"""Maakt van kale renders de hele winkelreeks: logo, kop, labels en "3D render", in elk formaat op de vaste plek, stil en GIF.
Regels: organisatie/codex/team/rollen-2112/winkelset-stijlgids.md (deel 4 en 6). Pillow, numpy, fontTools; ffmpeg voor GIF's.

  python opmaak.py reeks.json --blad reeks-blad.jpg    ALLES: maakt wat er kan, slaat over wat er nog niet is, zegt wat er mist
  python opmaak.py reeks.json --beeld 1,8              alleen die beelden (ook --formaat 1920x1080, --gif nee, --gif alleen)
  python opmaak.py reeks.json --opdrachten             print de Blender-opdrachten voor atelier.py (B = pad naar blender)
  python opmaak.py reeks.json --opdrachten --proefopname --beeld 1c   eerst klein proberen (SAMPLES=16)
  python opmaak.py reeks.json --proef --renders MAP    met proefbeelden: kleine renders mogen, nooit voor de winkel

Renders staan in één map: <naam>.png, of <naam>-<formaat>.png voor een eigen camera, met <naam>.json ernaast: {"figuur": [links,
boven, rechts, onder], "gewrichten": {...}} in delen van het beeld (0 tot 1). Clips zijn een map <naam>/0001.png en verder, of
<naam>.mp4. Een label wijst naar een gewricht ("right upper arm") of naar een punt binnen het vak van het figuur ([0.7, 0.26]).
Snijdt een formaat het figuur af of wordt het wazig, dan gaat het naar <uit>/OPNIEUW/ met de reden erbij.
Uitgang 0 = alles wat er is, is bruikbaar; 1 = iets moet opnieuw; 2 = fout in de json."""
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
 "1200x1200": dict(m=72, logo=34, top=58, kop=96, onder=1132, breed=1056, regels=2, label=26, zone=(50, 100, 1150, 948), cx=600),
 "1200x630":  dict(m=56, logo=26, top=42, kop=66, onder=574, breed=470, regels=3, label=18, zone=(500, 14, 1170, 620), cx=820),
 "630x500":   dict(m=32, logo=21, top=26, kop=47, onder=464, breed=300, regels=3, label=15, zone=(290, 10, 622, 492), cx=452),
 "1080x1920": dict(m=72, logo=42, top=110, kop=112, onder=1610, breed=936, regels=2, label=30, zone=(40, 200, 1040, 1378), cx=540),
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
            z = super().__new__(cls); z._laad(bestand, dikte); z.bron, z.spatie = bestand, spatie; cls._bewaard[k] = z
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


def labelletter(tekst):
    """Inter voor labels en pillen; staat er Japans in, dan Noto Sans JP op dezelfde dikte."""
    if all(ord(c) < 0x2E80 for c in tekst): return Letter(INTER, 600, 0.0)
    k = kopletter("ja"); return Letter(k.bron, 600, 0.0) if getattr(k, "bron", None) else k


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


def breek(tekst, letter, maat, breed, hooguit, taal, heel=()):
    """Regels met zo gelijk mogelijke lengte; een eigen \\n gaat voor. Japans breekt per teken, nooit vóór 。、."""
    if "\n" in tekst:  # liever kleiner dan een zelfgekozen regel breken
        r = tekst.split("\n"); return r if len(r) <= hooguit and max(letter.breedte(x, maat) for x in r) <= breed else None
    delen, lijm = (list(tekst), "") if taal == "ja" else (tekst.split(" "), " ")
    if taal != "ja":  # een gouden woordgroep blijft op één regel
        for g in heel: tekst = tekst.replace(g, g.replace(" ", "\x01"))
        delen = [x.replace("\x01", " ") for x in tekst.split(" ")]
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


def verloop(fmt, vf, kop_top, sterk=.80, links=0):
    """Zachte schaduw in kamerkleur achter de tekst, geen vak en geen rand."""
    W, H = map(int, fmt.split("x")); a = np.zeros((H, W), np.float32)
    zacht = lambda t: (lambda u: u * u * (3 - 2 * u))(np.clip(t, 0, 1))
    y, x = np.arange(H, dtype=np.float32)[:, None], np.arange(W, dtype=np.float32)[None, :]
    a = np.maximum(a, 0.80 * zacht(1 - y / (vf["top"] + vf["logo"] * 3.2)) * zacht(1 - x / (W * .62)))
    if kop_top is not None:
        if fmt in STAAND: a = np.maximum(a, 0.90 * zacht((y - (kop_top - H * .10)) / (H * .13)) * (zacht((links * 1.25 - x / W) / (links * .5)) if links else 1))  # links = alleen achter de kop, niet over het onderwerp
        else:
            eind = vf["m"] + vf["breed"]; a = np.maximum(a, sterk * zacht((eind * 1.12 - x) / (eind * .80)))
    ruis = np.random.default_rng(1).uniform(-.5, .5, a.shape)  # tegen strepen in het verloop
    uit = np.zeros((H, W, 4), np.uint8); uit[..., :3] = NACHT; uit[..., 3] = np.clip(a * 255 + ruis * (a > .004), 0, 255).astype(np.uint8)
    return Image.fromarray(uit, "RGBA")


def onderkant(W, H, vanaf):
    """Zachte donkere rand onderin, voor beelden zonder kop."""
    y = np.clip((np.arange(H, dtype=np.float32) - vanaf) / max(1, H - vanaf), 0, 1); uit = np.zeros((H, W, 4), np.uint8); uit[..., :3] = NACHT; uit[..., 3] = (np.sqrt(y) * 185)[:, None]
    return Image.fromarray(uit, "RGBA")


def zet_labels(laag, labels, punt_naar, fmt, vf, figuur_px, bezet):
    W, H = map(int, fmt.split("x")); L = Letter(INTER, 600, 0.0); maat = vf.get("pil") or round(vf["label"] * 1.18); klein = maat < 17
    if klein: return ["labels weggelaten: onleesbaar in dit formaat"] if labels else []
    noot = []
    for lb in labels:
        try: p = punt_naar(lb["punt"])
        except KeyError as e: noot.append(f"label '{lb['tekst']}' past niet: gewricht {e} staat niet in het json-bestand van de render"); continue
        w = labelletter(lb["tekst"]).breedte(lb["tekst"], maat) + maat * 1.3; h = maat * 1.85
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
        laag.vak(v[0], v[1], w, h, h * .32, (14, 19, 27, 224)); laag.tekst(v[0] + maat * .65, v[1] + h * .5 + maat * .36, lb["tekst"], labelletter(lb["tekst"]), maat, GOUD if lb.get("goud") else WIT)
    return noot


def lees_vak(bron, anders=None):
    """Het vak van het figuur (en de plek van de gewrichten) uit <render>.json, dat atelier er zelf naast zet via --opdrachten."""
    p = Path(bron).with_suffix(".json")
    if p.exists():
        d = json.loads(p.read_text(encoding="utf-8"))
        if d.get("figuur"): return d["figuur"], d.get("gewrichten", {})
    return anders, {}


# "kop_onder": panelen over de hele breedte, kop eronder. (einde panelen, bovenkant logo, onderkant kop, kopbreedte) als deel van het beeld, en regels
KOP_ONDER = {"630x500": (.72, .815, .93, .52, 2), "1200x630": (.755, .84, .915, .66, 1)}


def kop_onder(beeld, fmt):
    if not beeld.get("kop_onder") or fmt in STAAND or fmt == "1920x800": return None  # staand staat de kop er al onder; de smalle banner krijgt hem links
    return KOP_ONDER.get(fmt, (.765, .845, .915, .68, 1))


def paneelzone(fmt, vol, beeld={}):
    """Waar de panelen komen: over het hele beeld, rechts naast de kop, of boven de kop (vierkant en staand)."""
    vf = F[fmt]; W, H = map(int, fmt.split("x"))
    if vol: return 0, 0, W, H
    ko = kop_onder(beeld, fmt)
    if ko: return 0, 0, W, round(H * ko[0])
    if beeld.get("kop_onder") and fmt == "1920x800": beeld = {"kopvlak": .36, **beeld}
    if beeld.get("kop_onder") and fmt == "1080x1920": return 0, 300, W, 1320  # drie smalle panelen: hoger past het figuur niet in de breedte
    return (0, round(vf["top"] + vf["logo"] * 1.14 + vf["m"] * .5), W, round(vf["zone"][3] - H * .012)) if fmt in STAAND else (round(W * beeld["kopvlak"] if "kopvlak" in beeld else vf["m"] + vf["breed"] + W * .012), 0, W, H)


def verdeel(zone, n, fmt):
    kol = n if n <= 3 else (3 if n > 4 or fmt not in STAAND else 2); rij = -(-n // kol); x0, y0, x1, y1 = zone; lijn = 2; uit = []
    if n == 2 and fmt == "1080x1920": kol, rij = 1, 2
    if n == 4: kol, rij = (4, 1) if fmt in ("1200x1200", "1080x1080") else (2, 2)  # vier: nooit lege vakken
    for i in range(n):
        k, r = i % kol, i // kol; a, b = x0 + round((x1 - x0) * k / kol), x0 + round((x1 - x0) * (k + 1) / kol); c, e = y0 + round((y1 - y0) * r / rij), y0 + round((y1 - y0) * (r + 1) / rij)
        uit.append((a + (lijn if k else 0), c + (lijn if r else 0), b, e))
    return uit


def in_paneel(im, vak, figuur, proef, uitlijnen=True, vol=False, vast=None, passend=None, grens=MAX_VERGROTEN, rem=False):
    """Snijdt een render op maat van een paneel. Met figuur: zo groot als past. Zonder: gewoon het midden. passend = kleur: niets afsnijden, rand in die kleur (schermopname)."""
    if passend:
        w, h = vak[2] - vak[0], vak[3] - vak[1]; s = min(w / im.width, h / im.height, grens if rem else 1e9); m = (round(im.width * s), round(im.height * s)); uit = Image.new("RGB", (w, h), passend); x, y = (w - m[0]) // 2, (h - m[1]) // 2
        uit.paste(im.resize(m, Image.LANCZOS), (x, y)); return uit, lambda p: (vak[0] + x + p[0] * m[0], vak[1] + y + p[1] * m[1]), [f"render te klein ({im.width}x{im.height}, {s:.2f} keer vergroot)"] if s > grens and not proef else []
    w, h = vak[2] - vak[0], vak[3] - vak[1]; vul = max(w / im.width, h / im.height); s, klacht = vul, []
    if figuur and uitlijnen:
        fw, fh = (figuur[2] - figuur[0]) * im.width, (figuur[3] - figuur[1]) * im.height; past = min(.94 * w / fw, (.85 if vol else .93) * h / fh)
        if past < vul * .999: klacht.append("figuur past niet in het paneel, render met meer ruimte eromheen")
        s = max(vul, past); cx, cy = (figuur[0] + figuur[2]) / 2 * im.width, (figuur[1] + figuur[3]) / 2 * im.height + (.035 * h / s if vol else 0)
        if vast: s = max(vul, vast[0]); cy = vast[1] * im.height  # naast elkaar: zelfde schaal, zelfde vloer
    else: cx, cy = im.width / 2, im.height / 2
    if s > MAX_VERGROTEN and not proef: klacht.append(f"render te klein ({im.width}x{im.height}, {s:.2f} keer vergroot)")
    x, y = max(0.0, min(cx - w / 2 / s, im.width - w / s)), max(0.0, min(cy - h / 2 / s, im.height - h / s))
    naar = lambda p: (vak[0] + (p[0] * im.width - x) * s, vak[1] + (p[1] * im.height - y) * s)
    return im.resize((w, h), Image.LANCZOS, box=(x, y, min(im.width, x + w / s), min(im.height, y + h / s))), naar, klacht


def boven_stap(vak, fmt, wel):
    """Ruimte onder de opname voor het staplabel, zodat het nooit over een voet valt."""
    pm = max(15, round(F[fmt]["label"] * 1.18)); return (*vak[:3], vak[3] - round(pm * 3.3)) if wel else vak


def kamer(map_, fmt):
    """De lege kamer achter een kop naast panelen. Zonder render: effen verloop in kamerkleur."""
    W, H = map(int, fmt.split("x"))
    for p in (map_ / f"leeg-{fmt}.png", map_ / "leeg.png"):
        if p.exists():
            im = Image.open(p).convert("RGB"); s = max(W / im.width, H / im.height); return im.resize((W, H), Image.LANCZOS, box=(0, (im.height - H / s) / 2, W / s, (im.height + H / s) / 2))
    t = np.linspace(0, 1, H)[:, None, None]; a = (1 - t) * np.array([16, 21, 29]) + t * np.array([23, 32, 44]); return Image.fromarray(np.broadcast_to(a, (H, W, 3)).astype(np.uint8))


def opmaaklaag(beeld, fmt, fp, naar_label, panelen=()):
    """Alles wat bij elk beeldje hetzelfde blijft: schaduw achter de tekst, logo, renderlabel, kop, labels en pillen."""
    vf = F[fmt]; W, H = map(int, fmt.split("x")); taal = beeld.get("taal", "en"); noten = []; laag = Laag(W, H); bezet = []
    lh = vf["logo"]; M = Letter(str(LETTERS / "bricolage-grotesque-latin-wght-normal.woff2"), 700, -0.012); hoog = lh * 1.14
    if beeld.get("vol"): vf = {**vf, "top": H - hoog * 1.45, "onder": H - hoog * .68}  # panelen over het hele beeld: logo en label onder de voeten, niet over een hoofd
    if beeld.get("kop_onder") and fmt == "1920x800": beeld = {"kopvlak": .36, **beeld}
    if "kopvlak" in beeld and fmt not in STAAND: vf = {**vf, "breed": W * (beeld["kopvlak"] - .012) - vf["m"]}
    ko = kop_onder(beeld, fmt)
    if ko:  # kop onder de panelen, logo rechts
        vf = {**vf, "top": H * ko[1], "onder": H * ko[2], "breed": W * ko[3], "regels": ko[4]}
        if ko[4] == 1: beeld = {**beeld, "kop": beeld.get("kop", "").replace("\n", "" if taal == "ja" else " ")}
    bij = beeld.get("bij_logo", ""); bm = round(lh * .94) if bij else 0  # klein regeltje bij het logo ("Blender add-on"), nooit ten koste van de kop
    if bij and ko: vf = {**vf, "top": H * (ko[0] + .5 * (1 - ko[0])) - (hoog + bm * 1.35 + (vf["label"] * 1.7 if fmt != "630x500" else 0)) / 2}
    naam = beeld.get("merk", "Click Joints Pro")  # "" = alleen het teken, voor tegels waar de kop de naam al is
    mx0 = W - vf["m"] - hoog * 1.38 - M.breedte(naam, lh) if ko else vf["m"]; laag.merk(mx0, vf["top"], hoog); w = laag.tekst(mx0 + hoog * 1.38, vf["top"] + hoog * .5 + lh * .35, naam, M, lh, WIT) if naam else 0
    bezet.append((mx0, vf["top"], mx0 + hoog * 1.38 + w, vf["top"] + hoog))
    if bij:
        Q = labelletter(bij); bw = Q.breedte(bij, bm)
        if ko: bx, by = W - vf["m"] - bw, vf["top"] + hoog + bm * 1.18
        elif fmt in STAAND: bx, by = W - vf["m"] - bw, vf["top"] + hoog * .5 + bm * .35  # op de regel van het logo, rechts
        else: bx, by = vf["m"], vf["top"] + hoog + bm * 1.35
        laag.tekst(bx, by, bij, Q, bm, STIL); bezet.append((bx, by - bm * .8, bx + bw, by + bm * .3))
    R = Letter(INTER, 600, 0.0); regels = beeld.get("renderlabel", "3D render").split(" · "); lm = vf["label"]
    heel, onder = " · ".join(regels), vf["onder"]
    onder_kop = (bool(panelen) and fmt not in STAAND and not beeld.get("vol") and not ko) or fmt == "630x500"  # naast panelen en in het kleine beeld: onder de kop, nooit over een figuur
    if beeld.get("vol") or ko or onder_kop or beeld.get("label_boven") or (fmt not in STAAND and W - vf["m"] - R.breedte(heel, lm) > fp[2] + lm): regels = [heel]
    lw = max(R.breedte(r, lm) for r in regels); lx = W - vf["m"]
    if onder_kop: lx, onder = vf["m"] + lw, vf["onder"] + lm * (1.5 if fmt == "630x500" else 2)
    if bij and ko and not onder_kop: onder = vf["top"] + hoog + bm * 1.35 + lm * 1.5
    if beeld.get("label_boven"): onder = vf["top"] + hoog * .5 + lm * (.35 + .675 * (len(regels) - 1))  # rechtsboven, op de hoogte van het logo
    for i, r in enumerate(reversed(regels)): laag.tekst(lx - (lw if onder_kop else R.breedte(r, lm)), onder - i * lm * 1.35, r, R, lm, STIL)
    lv = (lx - lw, onder - lm * (.8 + 1.35 * (len(regels) - 1)), lx, onder + lm * .3); bezet.append(lv); onder = vf["onder"]
    if not panelen and lv[0] < fp[2] and lv[2] > fp[0] and lv[1] < fp[3] and lv[3] > fp[1]: noten.append("renderlabel raakt het vak van het figuur: zelf kijken")
    kop_top, kop = None, beeld.get("kop", "")
    if kop and vf["kop"]:
        goud = beeld.get("goud", ""); goud = [g for g in ([goud] if isinstance(goud, str) else goud) if g]
        L = kopletter(taal); breed = vf["breed"] - (lw + vf["m"] * .5 if fmt in STAAND else 0); groot, delen = round(vf["kop"] * (.86 if taal == "ja" else 1) * beeld.get("kopmaat", 1)), None
        for maat in range(groot, int(groot * .62), -1):
            delen = breek(kop, L, maat, breed, vf["regels"], taal, goud)
            if delen: break
        if delen and "\n" not in kop:  # een regel minder is rustiger, zolang de letter hooguit 14% kleiner wordt
            for klein in range(maat - 1, int(maat * .86), -1):
                minder = breek(kop, L, klein, breed, len(delen) - 1, taal, goud) if len(delen) > 1 else None
                if minder: maat, delen = klein, minder; break
        if not delen: raise SystemExit(f"FOUT: kop past niet in {fmt}: {kop!r}")
        rh = maat * (1.22 if taal == "ja" else 1.0); kop_top = onder - rh * (len(delen) - 1) - maat * .80
        for i, r in enumerate(delen):
            basis, x = onder - rh * (len(delen) - 1 - i), vf["m"] - maat * .035; plek, _ = L.plekken(r, maat); merk = [False] * len(r)
            for g in goud:
                for q in range(len(r)):
                    if g and r[q:q + len(g)] == g: merk[q:q + len(g)] = [True] * len(g)
            j = 0
            while j < len(r):  # stukken van dezelfde kleur
                k = j
                while k < len(r) and merk[k] == merk[j]: k += 1
                laag.tekst(x + plek[j], basis, r[j:k], L, maat, GOUD if merk[j] else WIT); j = k
        kw = max(L.breedte(r, maat) for r in delen); kv = (vf["m"], kop_top, vf["m"] + kw, onder + maat * .2); bezet.append(kv)
        if kv[2] > fp[0] and kv[0] < fp[2] and kv[1] < fp[3] and kv[3] > fp[1]: noten.append("kop raakt het vak van het figuur: zelf kijken")
        if kv[2] > lv[0] and kv[0] < lv[2] and kv[1] < lv[3] and kv[3] - maat * .2 > lv[1]: noten.append("kop en renderlabel raken elkaar: past niet")
    schaduw = verloop(fmt, vf, kop_top, beeld.get("schaduw", .80), beeld.get("schaduw_links", 0)) if not beeld.get("vol") and not ko else Image.new("RGBA", (W, H), (0, 0, 0, 0))
    if beeld.get("vol"): laag.b = Image.alpha_composite(onderkant(W, H, H - hoog * 3.2), laag.b)
    pm = max(15, round(vf["label"] * 1.18))
    for vak, pil, *kant in panelen:
        if not pil: continue
        P = labelletter(pil); w = P.breedte(pil, pm) + pm * 1.3; h = pm * 1.8; x, y = vak[2] - w - pm * .8 if kant and kant[0] == "rechts" else vak[0] + pm * .8, vak[1] + pm * .8  # linksboven, nooit over voeten of "3D render"
        laag.vak(x, y, w, h, h * .32, (14, 19, 27, 224)); laag.tekst(x + pm * .65, y + h * .5 + pm * .36, pil, P, pm, WIT); bezet.append((x, y, x + w, y + h))
    stappen = beeld.get("stap") or []
    for (vak, *_), stap in zip(panelen, [stappen] if isinstance(stappen, str) else stappen):  # staplabel linksonder in elk vak van de opname: "1 Figure from rig"
        sm = round(pm * 1.25); P = labelletter(stap); nr = stap.partition(" ")[0]; w = P.breedte(stap, sm) + sm * 1.4; h = sm * 1.85; x, y = vak[0] + pm * .8, vak[3] - h - pm * (.8 if fmt not in STAAND else .4)
        laag.vak(x, y, w, h, h * .32, (14, 19, 27, 236)); basis = y + h * .5 + sm * .36; laag.tekst(x + sm * .7, basis, stap, P, sm, WIT); nr.isdigit() and laag.tekst(x + sm * .7, basis, nr, P, sm, GOUD); bezet.append((x, y, x + w, y + h))
    for q in beeld.get("ringen", []):  # gouden ring om een plek op het model: "hier"
        try: 
            top, voet = (naar_label({"paneel": q["paneel"], "punt": z}) if "paneel" in q else naar_label(z) for z in ([0, 0], [0, 1]))  # straal = deel van de hoogte van het figuur
            laag.ring(naar_label(q["punt"]), (voet[1] - top[1]) * q.get("straal", .07), max(3, H * .0052), GOUD)
        except KeyError as e: noten.append(f"ring past niet: gewricht {e} staat niet in het json-bestand van de render")
    noten += zet_labels(laag, beeld.get("labels", []), naar_label, fmt, vf, fp, bezet)
    schaduw.alpha_composite(laag.b); return schaduw, noten


def label_punt(gewr, figuur, naar):
    """Labels wijzen naar een gewricht uit het json-bestand van de render, of naar een punt in het vak van het figuur."""
    def f(p):
        if isinstance(p, str):
            d, _, bij = p.partition("@"); g = gewr.get(d)
            if not g: raise KeyError(d)
            return naar(g.get(bij or "ouder") or g["kind"])
        return naar((figuur[0] + p[0] * (figuur[2] - figuur[0]), figuur[1] + p[1] * (figuur[3] - figuur[1])))
    return f


def opname_delen(map_, naam):
    """De tijdstippen uit opname.json (opname_blender.py) die bij de gemonteerde beeldjes in <naam>/ horen."""
    n = len(list((map_ / naam).glob("*.png")))
    for p in sorted(map_.glob("*ruw*/opname.json"), key=lambda q: (not (q.parent.name.startswith(naam + "-") or q.parent.name == "ruw-" + naam), -q.stat().st_mtime)):  # eerst de eigen naam, anders op aantal beeldjes
        d = json.loads(p.read_text(encoding="utf-8"))
        if d.get("klaar") and d.get("modus") == "vol" and len(d["beelden"]) == n: return d["delen"]
    return {}


def moment(delen, wat):
    """"klik-1" = één beeldje vóór de klik."""
    m = re.fullmatch(r"([a-z_]+)([+-]\d+)?", wat); return delen[m[1]] + int(m[2] or 0) if m and m[1] in delen else None


def opname_beeldje(map_, naam, wat):
    k = moment(opname_delen(map_, naam), wat); p = map_ / naam / f"{k:04d}.png" if k is not None else None
    return p if p and p.exists() else None


def zoek_render(map_, naam, fmt):
    naam = naam.removesuffix(".png")
    for n in ([f"{naam}-{fmt}.png"] if fmt else []) + [f"{naam}.png"]:
        if (map_ / n).exists():
            try:
                with Image.open(map_ / n) as im: im.load()  # Blender kan hem nog aan het schrijven zijn
                return map_ / n
            except OSError: pass
    return None


def maak(beeld, fmt, map_, proef, gepland=()):
    """Eén stil beeld. Geeft (beeld of None, klachten, noten)."""
    beeld = {**beeld, **beeld.get("per_formaat", {}).get(fmt, {})}  # één formaat mag van een andere render komen
    W, H = map(int, fmt.split("x")); vf = F[fmt]
    if beeld.get("panelen"):
        pn, pmaat = [{**p, "render": p["anders"]} if p.get("anders") and not zoek_render(map_, p["render"], None) else p for p in beeld["panelen"]], beeld.get("paneelmaat", {}).get(fmt); bronnen = [opname_beeldje(map_, p["render"], p["beeldje"]) if p.get("beeldje") else zoek_render(map_, p["render"], pmaat) for p in pn]; mist = [p["render"] + ".png" for p, b in zip(pn, bronnen) if not b]
        smal = [b.stem.endswith(str(pmaat)) for b in bronnen if b]  # smalle en gewone renders door elkaar: andere schaal en vloer per vak
        if pmaat and any(smal) and not all(smal): mist += [f"{p['render']}-{pmaat}.png" for p, b in zip(pn, bronnen) if b and not b.stem.endswith(pmaat)]
        if mist: return None, mist, []
        uit, vakken, klacht = kamer(map_, fmt), verdeel(paneelzone(fmt, beeld.get("vol"), beeld), len(pn), fmt), []; wijs = {}
        zone = paneelzone(fmt, beeld.get("vol"), beeld); uit.paste(NACHT, tuple(zone))
        vast = None
        if beeld.get("kop_onder") or beeld.get("gelijk"):
            fs = [(lees_vak(b)[0], Image.open(b).size, v) for b, v in zip(bronnen, vakken)]
            if all(f for f, _, _ in fs) and len({m for _, m, _ in fs}) == 1:
                boven, onder = min(f[1] for f, _, _ in fs), max(f[3] for f, _, _ in fs); mw, mh = fs[0][1]
                vast = (min(min(.94 * (v[2] - v[0]) / ((f[2] - f[0]) * mw), .95 * (v[3] - v[1]) / ((onder - boven) * mh)) for f, _, v in fs), (boven + onder) / 2)
        for p, b, v in zip(pn, bronnen, vakken):
            fig, gewr = lees_vak(b, p.get("figuur")); bron = Image.open(b).convert("RGB"); kn = p.get("knip"); bron = bron.crop([round(q * z) for q, z in zip(kn, bron.size * 2)]) if kn else bron
            if p.get("vervaag") and beeld.get("passend"):  # figuur loopt onder door: zacht weg in de achtergrond in plaats van een harde rand
                m = np.clip((np.arange(bron.height, 0, -1) - 1) / (bron.height * p["vervaag"]), 0, 1)[:, None] * np.ones((1, bron.width)); bron = Image.composite(bron, Image.new("RGB", bron.size, beeld["passend"]), Image.fromarray((m * 255).astype(np.uint8)))
            if beeld.get("passend"): uit.paste(beeld["passend"], tuple(v)); v = boven_stap(v, fmt, isinstance(beeld.get("stap"), list))
            stuk, naar, k = in_paneel(bron, v, fig, proef, not p.get("midden"), bool(beeld.get("vol")), vast, beeld.get("passend"), beeld.get("vergroot_tot", MAX_VERGROTEN), bool(beeld.get("rem")))
            uit.paste(stuk, v[:2]); eigen = pmaat and not b.stem.endswith(pmaat)
            if k and eigen: mist.append(f"{p['render']}-{pmaat}.png"); continue  # eigen, smallere camera komt nog
            klacht += [f"{p['render']}: {x}" for x in k]; wijs[p["render"]] = label_punt(gewr, fig or (0, 0, 1, 1), naar)
        if mist: return None, mist, []
        fp = (W, 0, W, 0) if fmt not in STAAND else (0, H, 0, H)  # panelen en kop overlappen nooit
        kies = lambda q: wijs[q["paneel"]](q["punt"]) if isinstance(q, dict) else q
        b2 = {**beeld, "labels": [{**l, "punt": {"paneel": l["paneel"], "punt": l["punt"]}, **({"plek": {"paneel": l["paneel"], "punt": l["plek"]}} if "plek" in l else {})} for l in beeld.get("labels", [])], "ringen": [{**q, "punt": {"paneel": q["paneel"], "punt": q["punt"]}} for q in beeld.get("ringen", [])]}
        laag, noten = opmaaklaag(b2, fmt, fp, kies, [(v, p.get("pil", ""), p.get("pilkant", "links")) for p, v in zip(pn, vakken)])
    else:
        bron = zoek_render(map_, beeld["render"], fmt)
        if not bron: return None, [f"{beeld['render']}.png"], []
        im = Image.open(bron).convert("RGB"); figuur, gewr = lees_vak(bron, beeld.get("figuur"))
        if beeld.get("knip"): kn = beeld["knip"]; im = im.crop([round(q * z) for q, z in zip(kn, im.size * 2)])  # één render, meer uitsnedes; samen met "dichtbij"
        if not figuur: return None, [f"{bron.stem}.json (vak van het figuur)"], []
        if beeld.get("dichtbij"): s, dx, dy, klacht = max(W / im.width, H / im.height), 0, 0, []  # bewust afgesneden: de render is al op maat
        else: s, dx, dy, klacht = pas_uitsnede(fmt, im.size, figuur, vf)
        if s > MAX_VERGROTEN and not proef: klacht.append(f"render te klein ({im.width}x{im.height}, zou {s:.2f} keer vergroot worden)")
        if klacht and bron.stem == beeld["render"] and fmt in gepland: return None, [f"{bron.stem}-{fmt}.png"], []  # eigen camera voor dit formaat komt nog
        if klacht: klacht.append("render " + advies(fmt, figuur, im.size, beeld["render"]))
        naar = lambda p: (p[0] * im.width * s + dx, p[1] * im.height * s + dy)
        # uitsnede in één stap, dus maar één keer verkleinen
        uit = im.resize((W, H), Image.LANCZOS, box=(max(0, -dx / s), max(0, -dy / s), min(im.width, (W - dx) / s), min(im.height, (H - dy) / s)))
        laag, noten = opmaaklaag(beeld, fmt, (0, H, 0, H) if beeld.get("dichtbij") else (*naar(figuur[:2]), *naar(figuur[2:])), label_punt(gewr, figuur, naar))
    klacht += [n for n in noten if "past niet" in n]  # een ontbrekend label is geen "goed"
    uit = uit.convert("RGBA"); uit.alpha_composite(laag); return uit.convert("RGB"), klacht, noten


def beeldjes(map_, naam, werk):
    """Losse beeldjes van een clip: een map <naam>/0001.png en verder, een reeks lus/robot-00.png uit atelier (LUS=robot), of een opname <naam>.mp4."""
    d = map_ / naam
    if naam.startswith("lus-"):
        for m in (map_ / "lus", map_.parent / "lus"):
            for k in dict.fromkeys((naam[4:], naam[4:].replace("-", ""))):  # robot-b mag ook robotb heten
                r = [q for q in sorted(m.glob(k + "-*.png")) if re.fullmatch(re.escape(k) + r"-\d+", q.stem)]
                if len(r) >= 28: return r
    if d.is_dir():
        r = sorted(d.glob("*.png"))
        if r: return r
    for e in (".mp4", ".mov", ".mkv"):
        if (map_ / (naam + e)).exists():
            doel = Path(werk) / naam; doel.mkdir(parents=True, exist_ok=True)
            subprocess.run(["ffmpeg", "-v", "error", "-threads", "2", "-y", "-i", str(map_ / (naam + e)), "-vf", "fps=20", str(doel / "%04d.png")], check=True); return sorted(doel.glob("*.png"))
    return []


def ritme(rijen, rust, verzet, begin):
    """Beeldjes van een drietal-lus. rust = {beeldje: extra}: een stil moment (kost in een GIF bijna niets). verzet = de vakken wisselen
    zoveel beeldjes na elkaar in plaats van samen. begin = beeldje van de eerste clip waar de lus start (staat ook stil als voorbeeld)."""
    n = min(len(c) for r in rijen for c in r); volg = [i for i in range(n) for _ in range(1 + int(rust.get(str(i), 0)))]; rond = len(volg) * len(rijen); start = volg.index(begin)
    kies = lambda f, vak: rijen[(f % rond) // len(volg)][vak][volg[(f % rond) % len(volg)]]
    return [[kies(start + f - vak * verzet, vak) for vak in range(len(rijen[0]))] for f in range(rond)]


def maak_gif(beeld, fmt, map_, uit, mb):
    """Legt de vaste opmaaklaag over alle beeldjes en zoekt de mooiste instelling die onder de grens blijft."""
    W, H = map(int, fmt.split("x")); g = beeld["gif"]; beeld = {**beeld, **g.get("beeld", {}), "renderlabel": g.get("renderlabel", beeld.get("renderlabel", "3D render"))}
    with tempfile.TemporaryDirectory() as werk:
        nrs = None
        if "drietallen" in g:
            rijen, mist, op = [], [], set()
            for t in g["drietallen"]:
                if len(rijen) >= g.get("hooguit", 4) or op & set(t): continue
                r = [beeldjes(map_, n, werk) for n in t]
                if all(r): rijen.append(r); op |= set(t)
                else: mist += [n + "/" for n, x in zip(t, r) if not x]
            if len(rijen) < g.get("minstens", 2): return None, mist, []
            noten = [f"{len(rijen)} drietallen" + (f", nog niet: {', '.join(sorted(set(mist)))}" if mist else "")]
            lijst = ritme(rijen, g.get("rust", {}), g.get("verzet", 0), g.get("begin", 0)); vakken = verdeel((0, 0, W, H), 3, fmt); pil = [(v, "") for v in vakken]; basis = Image.new("RGB", (W, H), NACHT)
        else:
            if g.get("anders") and not beeldjes(map_, g["render"], werk): g = {**g, **g["anders"]}  # nieuwe clip nog niet gerenderd: de vorige
            namen = g["panelen"] if "panelen" in g else [g["render"]]; r = [beeldjes(map_, n, werk) for n in namen]; mist = [n + "/" for n, x in zip(namen, r) if not x]
            if mist: return None, mist, []
            lijst = [list(x) for x in zip(*r)]; noten = []
            if g.get("weg"): nrs = [k for k in range(len(lijst)) if k not in g["weg"]]; lijst = [lijst[k] for k in nrs]  # foute beeldjes uit een opname, geteld vanaf 0
            if g.get("heen_en_terug"):  # [extra stil aan het eind, extra stil aan het begin]: vloeiend heen en weer, naadloos rond
                e, b_ = g["heen_en_terug"]; lijst = [lijst[0]] * b_ + lijst + [lijst[-1]] * e + lijst[-2:0:-1]
            if g.get("stil"):  # [[van, tot, hooguit]]: stilstaande beeldjes inkorten, elk bewegend beeldje blijft
                weg = {k for a, z, m in g["stil"] for k in range(a + m, z)}; lijst = [x for k, x in enumerate(lijst) if k not in weg]
            if g.get("stukken"):  # alleen deze delen van de opname, in volgorde: [["begin", "klik+2"], ...]
                dl = opname_delen(map_, namen[0]); gr = [[moment(dl, w) for w in s] for s in g["stukken"]]
                if any(k is None for s in gr for k in s): return None, [f"{namen[0]} met opname.json"], []
                nrs = [k for a, z in gr for k in range(a, min(z + 1, len(lijst)))]; lijst = [lijst[k] for k in nrs]
            if "panelen" in g: vakken = verdeel(paneelzone(fmt, False, beeld), len(namen), fmt); pil = [(v, p, k) for v, p, k in zip(vakken, g.get("pillen", [""] * len(namen)), g.get("pilkant", ["links"] * len(namen)))]; basis = kamer(map_, fmt)
            else: vakken, pil, basis = [(0, 0, W, H)], [], None
        eerste = lijst[0][0]; fig, gewr = lees_vak(eerste, g.get("figuur") or (.56, .03, .9, .97))
        laag, n2 = opmaaklaag({**beeld, "labels": [], "vol": "drietallen" in g}, fmt, (W, 0, W, 0) if pil else (fig[0] * W, fig[1] * H, fig[2] * W, fig[3] * H), None, pil); noten += n2
        stappen = []
        for t in g.get("stappen", []):
            k = moment(opname_delen(map_, g["panelen"][0]), t["vanaf"])
            if k is None: noten.append(f"staplabel {t['tekst']!r} weggelaten: opname.json hoort niet bij deze beeldjes"); continue
            stappen.append((k, opmaaklaag({**beeld, "labels": [], "stap": t["tekst"]}, fmt, (W, 0, W, 0), None, pil)[0]))
        klaar = Path(werk) / "ruw.mkv"
        ff = subprocess.Popen(["ffmpeg", "-v", "error", "-threads", "2", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", fmt, "-r", str(g.get("fps", 20)), "-i", "-", "-c:v", "ffv1", str(klaar)], stdin=subprocess.PIPE)
        vorige = None
        for bnr, rij in enumerate(lijst):
            if nrs: bnr = nrs[bnr]  # tijdstip in de hele opname
            laag = next((q for k, q in reversed(stappen) if bnr >= k), laag)
            im = basis.copy() if basis else Image.new("RGB", (W, H))
            for p, v in zip(rij, vakken):
                if beeld.get("passend"): im.paste(beeld["passend"], tuple(v)); v = boven_stap(v, fmt, bool(g.get("stappen")))
                im.paste(in_paneel(Image.open(p).convert("RGB"), v, None, True, passend=beeld.get("passend"))[0], v[:2])
            im = im.convert("RGBA"); im.alpha_composite(laag); nu = np.array(im.convert("RGB"))
            if vorige is not None:  # wat bijna niet verandert (ruis, 6 van 255) blijft staan: dat scheelt de helft van een GIF
                stil = np.abs(nu.astype(np.int16) - vorige).max(2) <= 6; nu[stil] = vorige[stil]
            vorige = nu.astype(np.int16); ff.stdin.write(nu.tobytes())
        ff.stdin.close()
        if ff.wait(): return None, ["ffmpeg gaf een fout"], noten
        duur = len(lijst) / g.get("fps", 20); doel = uit / f"{beeld['naam']}-{fmt}.gif"
        # vloeiend gaat voor groot: eerst kleuren, dan breedte, en pas helemaal aan het eind minder beeldjes per seconde
        trap = ((1, 20, 224, "bayer:bayer_scale=4"), (1, 20, 192, "none"), (.9, 20, 192, "none"), (.8, 20, 192, "none"), (.75, 20, 160, "none"), (.7, 20, 128, "none"), (.62, 20, 128, "none"), (.55, 20, 96, "none"), (.5, 20, 64, "none"), (.5, 10, 64, "none"))
        def pers(stap, naar, deel):
            breed, fps, kl, dith = stap; flt = f"fps={fps},scale={round(W * breed / 2) * 2}:-2:flags=lanczos,split[a][b];[a]palettegen=max_colors={kl}:stats_mode=full[p];[b][p]paletteuse=dither={dith}:diff_mode=rectangle"
            subprocess.run(["ffmpeg", "-v", "error", "-threads", "2", "-y", *(["-t", str(deel)] if deel else []), "-i", str(klaar), "-lavfi", flt, "-loop", "0", str(naar)], check=True); return Path(naar).stat().st_size / 1e6
        proef_s = (duur / len(rijen) if "drietallen" in g else min(2, duur / 2)) if duur > 2.5 else 0  # eerst een stukje persen om de stap te kiezen, pas dan het geheel
        for nr, stap in enumerate(trap):
            if proef_s and nr < len(trap) - 1 and pers(stap, Path(werk) / "stuk.gif", proef_s) * duur / proef_s > mb * 1.03: continue
            maat = pers(stap, doel, 0)
            if maat <= mb: noten.append(f"{maat:.1f} MB, {duur:.1f} s, {round(W * stap[0] / 2) * 2} breed, {stap[1]} per seconde, {stap[2]} kleuren"); break
        else: return doel, [f"{maat:.1f} MB, boven de grens van {mb}"], noten
        return doel, [], noten


def advies(fmt, figuur, maat, naam="<render>"):
    vf = F[fmt]; W, H = map(int, fmt.split("x")); zx0, zy0, zx1, zy1 = vf["zone"]; w, h = maat
    fw, fh = (figuur[2] - figuur[0]) * w, (figuur[3] - figuur[1]) * h; k = min((zx1 - zx0) / fw, (zy1 - zy0) / fh)
    deel = k * fh / H; nu = figuur[3] - figuur[1]
    return f"{naam}-{fmt}.png: midden-x {vf['cx'] / W:.2f}, figuur hooguit {deel * 100:.0f}% hoog (camera-afstand keer {nu / deel:.2f})"


def controle(b):
    fout = []; vrij = lambda t: t in ("Free", "Pro", "Before", "After") or t.isdigit()
    los = [x["tekst"] for x in b.get("labels", [])] + [p.get("pil", "") for p in b.get("panelen", [])]
    n = len(woorden(b.get("kop", ""))) + sum(len(woorden(t)) for t in los if not vrij(t))
    if b.get("taal", "en") != "ja" and n > MAX_WOORDEN: fout.append(f"{n} woorden in beeld, hooguit {MAX_WOORDEN}")
    alles = " ".join([b.get("kop", "")] + los); v = re.search(VERBODEN, alles, re.I)
    if v: fout.append(f"mag niet beloofd worden: {v.group(0)!r}")
    if not re.match("3D render|Blender recording|Still from a Blender recording|Stills from a Blender recording|Blender screenshot", b.get("renderlabel", "3D render")): fout.append("renderlabel moet met '3D render', 'Blender recording' of 'Still from a Blender recording' beginnen")
    if len(b.get("labels", [])) > (3 if b.get("kop") else 4): fout.append("hooguit drie labels, of vier zonder kop")
    for g in ([b["goud"]] if isinstance(b.get("goud"), str) and b["goud"] else b.get("goud") or []):
        if g not in b.get("kop", ""): fout.append(f"gouden woord {g!r} staat niet in de kop")
    for f in b.get("formaten", []) + [x["formaat"] for x in b.get("gif", {}).get("uit", [])]:
        if f not in F: fout.append(f"onbekend formaat {f}")
    if not (b.get("render") or b.get("panelen") or b.get("gif")): fout.append("geen render, panelen of gif")
    return fout


def talen(b):
    """Eén beeld kan andere talen meenemen: "talen": {"ja": {"kop": ..., "formaten": [...]}}."""
    yield b
    for t, x in b.get("talen", {}).items(): yield {**{k: v for k, v in b.items() if k not in ("talen", "gif", "goud", "kopmaat")}, "taal": t, **x}


def zonder(b, map_):
    """"zonder": {"render": X, "kop": ...}: is render X er nog niet, dan valt dat paneel weg en geldt de andere kop. Ook per taal."""
    z = b.get("zonder")
    if not z or zoek_render(map_, z["render"], None): return b
    print(f"  let op: {b['naam']} zonder {z['render']}, dus met de kop {z['kop']!r}"); b = {**b, **{k: v for k, v in z.items() if k != "render"}, "panelen": [p for p in b["panelen"] if p["render"] != z["render"]]}
    b["talen"] = {t: {**x, **{k: v for k, v in x.get("zonder", {}).items() if k != "render"}} for t, x in b.get("talen", {}).items()}; return b


def tijdelijk(b, alle, map_):
    """"tijdelijk": "1e": zolang de eigen render van dit beeld er niet is, wordt het gemaakt van beeld 1e (zelfde bestandsnaam)."""
    if not b.get("tijdelijk") or zoek_render(map_, b["render"], None): return b
    v = next(x for x in alle if x["naam"] == b["tijdelijk"]); print(f"  let op: {b['naam']} is nog tijdelijk beeld {v['naam']}, render {b['render']} is er niet")
    return {**{k: x for k, x in v.items() if k not in ("talen", "gif")}, "naam": b["naam"], "formaten": b["formaten"]}


def blad(beelden, pad, kb=295, kopregel="", klein=True):
    """Alles op één vel, plus 390 en 120 breed op ware grootte. Wat er nog niet is, wordt een leeg vak met de naam erin."""
    rij, x, y, hoog, W = [], 20, 50 if kopregel else 20, 0, 1800; T = ImageFont.load_default(15); mk = lambda im, b, h: im.resize((max(1, b), max(1, h)), Image.LANCZOS)
    def zet(im, naam):
        nonlocal x, y, hoog
        if x + im.width > W - 20: x, y, hoog = 20, y + hoog + 34, 0
        rij.append((im, x, y, naam)); x += im.width + 16; hoog = max(hoog, im.height)
    vol = [(n, i) for n, i in beelden if i is not None]
    for naam, im in beelden:
        if im is None:
            leeg = Image.new("RGB", (569, 320), (206, 208, 213)); ImageDraw.Draw(leeg).text((284, 160), "nog geen render", fill=(120, 122, 130), font=ImageFont.load_default(24), anchor="mm"); zet(leeg, naam)
        else: zet(mk(im, round(im.width * 320 / im.height), 320), naam)
    if klein and vol:
        x, y, hoog = 20, y + hoog + 40, 0
        for naam, im in vol[:4]: zet(mk(im, 390, round(im.height * 390 / im.width)), "390: " + naam)
        x, y, hoog = 20, y + hoog + 40, 0
        for naam, im in vol: zet(mk(im, 120, round(im.height * 120 / im.width)), "120")
    vel = Image.new("RGB", (W, y + hoog + 34), (232, 232, 234)); d = ImageDraw.Draw(vel); d.text((20, 16), kopregel, fill=(190, 20, 30), font=ImageFont.load_default(20))
    for im, a, b, naam in rij: vel.paste(im, (a, b)); d.text((a, b + im.height + 4), naam, fill=(40, 40, 46), font=T)
    for q in range(90, 30, -4):
        buf = io.BytesIO(); vel.save(buf, "JPEG", quality=q, optimize=True, progressive=True)
        if buf.tell() <= kb * 1000: break
    Path(pad).write_bytes(buf.getvalue()); print(f"blad {pad} {buf.tell() // 1000} kB")


def opdrachten(d, json_pad, alleen=None, proef=False):
    """Print per render de Blender-opdracht voor atelier.py, uit "opnames" en "cameras" in de json. Draait zelf niets."""
    renders = (Path(json_pad).resolve().parent / d["renders"]).resolve().as_posix()
    for naam in alleen or d["opnames"]:  # in de volgorde van --beeld
        o = d["opnames"].get(naam)
        if not o: print(f"# {naam}: staat niet in opnames"); continue
        if o.get("hand"): print(f"# {naam}: met de hand. {o['hand']}\n"); continue
        voor = d.get("voor", {}).get(o["figuur"])
        if not voor: raise SystemExit(f"FOUT: zet bij \"voor\" in de json waar de voorkant van {o['figuur']} zit (-y of +y)")
        for maat in o["maten"][:1 if proef else None]:
            RX, RY = maat.split("x"); uit = renders
            if proef and not o.get("bewaar"): k = 2 / 3 if int(RX) > int(RY) else 1 / 2; RX, RY = f"{round(int(RX) * k)} ", f"{round(int(RY) * k)} SAMPLES=16 PROEF=1"; uit = renders.rsplit("/", 1)[0] + "/proef-n4"
            RX = RX.strip(); los = naam if maat == o["maten"][0] else f"{naam}-{maat}"; extra = "".join(f" {k}='{v}'" for k, v in o.get("omgeving", {}).items())
            print(f"# {los}: {o['wat']}\nREEKS='{naam}' REEKS_JSON='{Path(json_pad).resolve().as_posix()}' RX={RX} RY={RY} VOOR='{voor}'{extra} EXTRA_SHOTS=\"exec(open(r'{(HIER / 'reeks_shots.py').as_posix()}',encoding='utf-8').read())\" "
                  f"\"$B\" -b '{d['figuren_map']}/{o['figuur']}.blend' --factory-startup --python '{(HIER / 'atelier.py').as_posix()}' -- '{uit}' 100\n")


def main():
    sys.stdout.reconfigure(encoding="utf-8", line_buffering=True)
    p = argparse.ArgumentParser(); p.add_argument("json"); p.add_argument("--beeld"); p.add_argument("--formaat"); p.add_argument("--renders"); p.add_argument("--uit"); p.add_argument("--blad")
    p.add_argument("--gif", choices=("ja", "nee", "alleen"), default="ja"); p.add_argument("--opdrachten", action="store_true"); p.add_argument("--proefopname", action="store_true", help="met --opdrachten: klein en snel, naar proef-n4"); p.add_argument("--proef", action="store_true"); a = p.parse_args()
    basis = Path(a.json).resolve().parent; d = json.loads(Path(a.json).read_text(encoding="utf-8"))
    if a.opdrachten: return opdrachten(d, a.json, a.beeld.split(",") if a.beeld else None, a.proefopname)
    map_ = Path(a.renders) if a.renders else (basis / d.get("renders", ".")).resolve(); uit = Path(a.uit) if a.uit else (basis / d.get("uit", "opgemaakt")).resolve()
    reeks = [{**d.get("standaard", {}), **b} for b in d["beelden"] if (str(b["naam"]) in a.beeld.split(",") if a.beeld else not b.get("vervallen"))]  # vervallen beelden alleen als je ze bij naam noemt
    alle = [{**d.get("standaard", {}), **b} for b in d["beelden"]]; reeks = [tijdelijk(zonder(b, map_), alle, map_) for b in reeks]
    if not reeks: raise SystemExit("FOUT: geen beeld met die naam")
    fouten = [f"FOUT {b['naam']} ({t.get('taal', 'en')}): " + "; ".join(f) for b in reeks for t in talen(b) if (f := controle(t))]
    if fouten: print("\n".join(fouten)); sys.exit(2)
    uit.mkdir(parents=True, exist_ok=True); tel = {"goed": 0, "OPNIEUW": 0, "nog niet": 0}; op_blad, mist = [], {}
    def meld(naam, stand, regels, noten): print(f"{stand:8} {naam}" + "".join(f"\n           {r}" for r in regels + noten)); tel[stand] += 1
    for b0 in reeks:
        voor_blad = None
        for b in talen(b0):
            for fmt in ([a.formaat] if a.formaat else b.get("formaten", [])) if a.gif != "alleen" else []:
                if not (b.get("render") or b.get("panelen")): continue
                naam = f"{b['naam']}-{b.get('taal', 'en')}-{fmt}"; im, klacht, noten = maak(b, fmt, map_, a.proef, d.get("opnames", {}).get(b.get("render"), {}).get("maten", ()))
                for q in (uit / f"{naam}.jpg", uit / "OPNIEUW" / f"{naam}.jpg"): q.unlink(missing_ok=True)  # alleen onze eigen vorige uitslag van precies dit beeld
                if im is None: tel["nog niet"] += 1; [mist.setdefault(k, set()).add(b["naam"]) for k in klacht]; continue
                doel = uit / "OPNIEUW" if klacht else uit; doel.mkdir(exist_ok=True); im.save(doel / f"{naam}.jpg", quality=93, subsampling=0, optimize=True)
                meld(naam, "OPNIEUW" if klacht else "goed", klacht, [n for n in noten if n not in klacht])
                if voor_blad is None: voor_blad = (f"{b['naam']}" + (" OPNIEUW" if klacht else ""), im)
        for g in b0.get("gif", {}).get("uit", []) if a.gif != "nee" else []:
            if a.formaat and g["formaat"] != a.formaat: continue
            doel, klacht, noten = maak_gif(b0, g["formaat"], map_, uit, g["mb"])
            if doel is None: tel["nog niet"] += 1; [mist.setdefault(k, set()).add(f"{b0['naam']} (gif)") for k in klacht]; continue
            meld(doel.name, "OPNIEUW" if klacht else "goed", klacht, noten)
            if voor_blad is None:
                gi = Image.open(doel); gi.seek(min(gi.n_frames - 1, b0["gif"].get("toon", gi.n_frames // 2))); voor_blad = (f"{b0['naam']} (gif)", gi.convert("RGB"))
        op_blad.append(voor_blad or (b0["naam"], None))
    if mist: print("\nNOG TE RENDEREN:" + "".join(f"\n  {k}  voor {', '.join(sorted(v))}" for k, v in sorted(mist.items())))
    if a.blad: blad(op_blad, a.blad, kb=480, kopregel="PROEF van de opmaak, niet plaatsen." if a.proef else "", klein=False)
    print(f"\n{tel['goed']} goed, {tel['OPNIEUW']} opnieuw, {tel['nog niet']} nog niet. Map: {uit}"); sys.exit(1 if tel["OPNIEUW"] else 0)


if __name__ == "__main__":
    main()
