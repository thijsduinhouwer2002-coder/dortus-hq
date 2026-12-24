"""Tekent het deelbeeld (deelbeeld.png, 1200 x 630) en het plaatje op /tools/ (kaart.svg). Letters: Nunito Black uit de bron, OFL 1.1.
Gebruik: python beeld.py <map van maze-gift>"""
import math, random, re, sys
from pathlib import Path
from PIL import Image, ImageDraw

HIER = Path(__file__).parent
bron = (Path(sys.argv[1]) / "src/shape/font.ts").read_text(encoding="utf-8")
GLYPHS = {eval(k): (int(w), o) for k, w, o in re.findall(r'^\s+("(?:[^"\\]|\\.)"): \[(\d+), "([^"]*)"\]', bron, re.M)}
INKT, ROOM, ROOD, PAARS, BLAUW, GOUD = "#2b1a2c", "#f6dfc4", "#c8274f", "#5847d4", "#0b7bff", "#e0a526"
KOLOM, RIJ = 16, 9


def doolhof(zaad):
    """Gangen op een ronde wand: elke cel is bereikbaar en er is precies een weg."""
    r = random.Random(zaad); gezien = {(0, 0)}; stapel = [(0, 0)]; vader = {}; gang = []
    while stapel:
        c, y = stapel[-1]
        kan = [n for n in (((c + 1) % KOLOM, y), ((c - 1) % KOLOM, y), (c, y + 1), (c, y - 1)) if 0 <= n[1] < RIJ and n not in gezien]
        if not kan:
            stapel.pop(); continue
        n = r.choice(kan); gezien.add(n); vader[n] = (c, y); gang.append(((c, y), n)); stapel.append(n)
    eind = max(((c, RIJ - 1) for c in range(KOLOM)), key=lambda n: (abs(n[0] - 3) < 2, n[0]))
    weg = [eind]
    while weg[-1] in vader: weg.append(vader[weg[-1]])
    return gang, weg


def lijnen(paren, midden, straal, onder, boven, draai):
    """Projecteert gangen op de voorkant van de ronde wand."""
    uit = []
    for (c1, y1), (c2, y2) in paren:
        d = (c2 - c1 + KOLOM // 2) % KOLOM - KOLOM // 2; punten = []
        for s in range(0, 9, 4 if d else 8):
            hoek = (c1 + d * s / 8) * 2 * math.pi / KOLOM + draai
            if math.cos(hoek) > 0.05:
                y = y1 + (y2 - y1) * s / 8
                punten.append((midden + straal * math.sin(hoek), onder - (onder - boven) * y / (RIJ - 1)))
        if len(punten) > 1: uit.append(punten)
    return uit


class Png:
    def __init__(s, b, h, achter, keer=3):
        s.k, s.b, s.h = keer, b, h; s.im = Image.new("RGB", (b * keer, h * keer), achter); s.d = ImageDraw.Draw(s.im)
    def vlak(s, x, y, b, h, r, kleur, rand=0):
        k = s.k; s.d.rounded_rectangle([x * k, y * k, (x + b) * k, (y + h) * k], r * k, kleur, INKT if rand else None, int(rand * k))
    def ovaal(s, x, y, rx, ry, kleur, rand=0):
        k = s.k; s.d.ellipse([(x - rx) * k, (y - ry) * k, (x + rx) * k, (y + ry) * k], kleur, INKT if rand else None, int(rand * k))
    def lijnen(s, rijen, dik, kleur):
        for q in rijen: s.lijn(q, dik, kleur)
    def lijn(s, punten, dik, kleur):
        k = s.k; q = [(x * k, y * k) for x, y in punten]; s.d.line(q, kleur, int(dik * k), joint="curve")
        for x, y in (q[0], q[-1]): s.d.ellipse([x - dik * k / 2, y - dik * k / 2, x + dik * k / 2, y + dik * k / 2], kleur)
    def tekst(s, x, y, woorden, maat, kleur, midden=False):
        f = maat / 1000 * s.k; breed = sum(GLYPHS[t][0] for t in woorden) * f; px = x * s.k - (breed / 2 if midden else 0)
        masker = Image.new("L", s.im.size); m = ImageDraw.Draw(masker)
        for t in woorden:
            ringen = []
            for ring in GLYPHS[t][1].split("|"):
                n = [float(v) for v in ring.split()]; q = [(px + n[i] * f, y * s.k - n[i + 1] * f) for i in range(0, len(n), 2)]
                if len(q) > 2: ringen.append((sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(q, q[1:] + q[:1])), q))
            for opp, q in sorted(ringen, key=lambda v: -abs(v[0])): m.polygon(q, 255 if opp > 0 else 0)
            px += GLYPHS[t][0] * f
        s.im.paste(kleur, (0, 0), masker)
    def klaar(s, pad): s.im.resize((s.b, s.h), Image.LANCZOS).quantize(128, dither=Image.Dither.NONE).save(pad, optimize=True)


class Svg:
    def __init__(s): s.r = []
    def vlak(s, x, y, b, h, r, kleur, rand=0): s.r.append(f'<rect x="{x:g}" y="{y:g}" width="{b:g}" height="{h:g}" rx="{r:g}" fill="{kleur}"' + (f' stroke="#13213a" stroke-width="{rand:g}"' if rand else "") + " />")
    def ovaal(s, x, y, rx, ry, kleur, rand=0): s.r.append(f'<ellipse cx="{x:g}" cy="{y:g}" rx="{rx:g}" ry="{ry:g}" fill="{kleur}"' + (f' stroke="#13213a" stroke-width="{rand:g}"' if rand else "") + " />")
    def lijnen(s, rijen, dik, kleur):
        weg = "".join("M" + "L".join(f"{x:.0f} {y:.0f}" for x, y in q) for q in rijen)
        s.r.append(f'<path d="{weg}" fill="none" stroke="{kleur}" stroke-width="{dik:.1f}" stroke-linecap="round" stroke-linejoin="round" />')
    def tekst(s, x, y, woorden, maat, kleur, midden=False): s.r.append(f'<text x="{x:g}" y="{y:g}" text-anchor="{"middle" if midden else "start"}" font-size="{maat:g}" font-weight="700" fill="{kleur}" font-family="system-ui, sans-serif">{woorden}</text>')


def doosje(p, x, voet, m, deksel, rand, doos=ROOM, weg_kleur=BLAUW):
    """Doosje met doolhof, midden x, onderkant voet, m = maat per mm; het deksel staat ernaast."""
    gang, weg = doolhof(11); R, H = 24 * m, 78 * m
    p.vlak(x - 28 * m, voet - 10 * m, 56 * m, 10 * m, 2.5 * m, deksel, rand)
    p.vlak(x - R, voet - 10 * m - H, 2 * R, H, 1.5 * m, doos, rand)
    ruim = dict(midden=x, straal=R * 0.97, onder=voet - 17 * m, boven=voet - 3 * m - H, draai=-0.6)
    p.lijnen(lijnen(gang, **ruim), 3.4 * m, "#c9a987")
    p.lijnen(lijnen(list(zip(weg, weg[1:])), **ruim), 1.5 * m, weg_kleur)
    d = x + 66 * m
    p.vlak(d - 26 * m, voet - 92 * m, 52 * m, 92 * m, 3 * m, deksel, rand)
    p.vlak(d - 28 * m, voet - 92 * m, 56 * m, 9 * m, 2.5 * m, deksel, rand)
    p.vlak(d - 28 * m, voet - 9 * m, 56 * m, 9 * m, 2.5 * m, deksel, rand)
    p.tekst(d, voet - 42 * m, "Emma", 14 * m, "#ffffff", True)


png = Png(1200, 630, "#f7d5d6")
png.vlak(620, 545, 540, 14, 7, "#e7b9bd")
doosje(png, 755, 545, 4.4, ROOD, 0)
for i, regel in enumerate(["Make a gift", "box they have", "to solve"]): png.tekst(70, 215 + i * 84, regel, 80, INKT)
png.tekst(72, 455, "Free maze box generator", 36, ROOD)
png.tekst(72, 545, "dortus.com", 30, INKT)
png.klaar(HIER / "deelbeeld.png")

svg = Svg()
svg.vlak(20, 176, 360, 12, 3, "#cfd3dd")
doosje(svg, 150, 176, 1.42, PAARS, 2, "#f4efe6", GOUD)
svg.tekst(200, 26, "maze lock + their name", 15, "#3a4152", True)
svg.r[-1] = svg.r[-1].replace(' font-weight="700"', "")
(HIER / "kaart.svg").write_text('<svg viewBox="0 0 400 200" role="img">\n' + "\n".join("                " + r for r in svg.r) + "\n              </svg>\n", encoding="utf-8", newline="\n")
