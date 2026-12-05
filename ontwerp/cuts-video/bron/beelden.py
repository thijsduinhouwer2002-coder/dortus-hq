"""Miniatuur (1280x720) en eerste beeld van de Short (1080x1920) voor de Click Cuts-video (#924 voor #909).
Bron: de Blender-render van het hoofdbeeld (ontwerp/cuts-hoofdbeeld/beelden/paard-render.jpg, Blender 5.3.0, Cycles):
het paard (Poly Haven Horse Statue 01, CC0) heel in het bouwvolume van 256 mm (Bambu Lab A1), en de 12 stukken met
48 pennen die de echte knop Split to fit van Click Cuts maakte (paard.json, alle 12 groen). Geen AI-beeld, geen foto
van een print. Letters: Poppins ExtraBold (OFL 1.1).
    python3 beelden.py <paard-render.jpg> <uitmap>
"""
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

HIER = __file__.rsplit("/", 1)[0]
FONT = HIER + "/../../../commercie/filmpjes/regisseur-31/fonts/Poppins-ExtraBold.ttf"
bron, map_ = sys.argv[1], sys.argv[2].rstrip("/")
GOUD = (255, 201, 74)
ROOD = (240, 64, 64)
GROEN = (70, 214, 110)
ZWART = (10, 8, 14)
WIT = (255, 255, 255)
f = lambda n: ImageFont.truetype(FONT, n)

r = Image.open(bron).convert("RGB")
r = ImageEnhance.Brightness(r).enhance(1.35)
r = ImageEnhance.Contrast(r).enhance(1.12)
r = ImageEnhance.Color(r).enhance(1.2)
HEEL = (1080, 300, 1530, 1000)   # paard in het bouwvolume (pixels van de render 2400x1350)
DELEN = (1770, 120, 2330, 1010)  # de 12 stukken met pennen


def achtergrond(W, H, gloed_vak):
    bg = Image.new("RGB", (W, H))
    dg = ImageDraw.Draw(bg)
    for y in range(H):
        t = y / H
        dg.line([(0, y), (W, y)], fill=(int(22 + 14 * t), int(14 + 8 * t), int(34 + 20 * t)))
    g = Image.new("L", (W, H), 0)
    ImageDraw.Draw(g).ellipse(gloed_vak, fill=130)
    g = g.filter(ImageFilter.GaussianBlur(150))
    return Image.composite(Image.new("RGB", (W, H), (74, 50, 102)), bg, g)


def plak(bg, vak, hoogte, x, y):
    stuk = r.crop(vak)
    s = hoogte / stuk.height
    stuk = stuk.resize((int(stuk.width * s), hoogte), Image.LANCZOS)
    m = Image.new("L", stuk.size, 255)
    rand = 40
    dm = ImageDraw.Draw(m)
    for i in range(rand):
        dm.rectangle((i, i, stuk.width - 1 - i, stuk.height - 1 - i), outline=int(255 * i / rand))
    grijs = stuk.convert("L").point(lambda v: max(0, min(255, (v - 36) * 9)))
    m = Image.fromarray(np.minimum(np.array(m), np.array(grijs))).filter(ImageFilter.GaussianBlur(2))
    bg.paste(stuk, (x, y), m)
    return stuk.size, s


def kader(d, hs, HX, HY, dik=1.0, kleur=GOUD):
    """Bouwvolume van 256 mm uit de render nagetrokken (zelfde punten als cuts-yt-zoek r2/r3)."""
    oud = lambda p: ((p[0] - 540) / (440 / 700) * hs + HX, (p[1] - 250) / (440 / 700) * hs + HY)
    A, B, C, Dk = (551, 470), (736, 482), (809, 447), (636, 442)
    E, F, G, Hk = (554, 663), (737, 679), (810, 633), (636, 603)
    for p0, p1, w in [(Dk, Hk, 2), (A, Dk, 3), (Dk, C, 3), (A, B, 4), (B, C, 4), (A, E, 4), (B, F, 4),
                      (C, G, 4), (E, F, 4), (F, G, 4)]:
        d.line([oud(p0), oud(p1)], fill=kleur + (255,), width=int((w + 1) * dik))
    return oud


def pil(d, x, y, tekst, n, vul, letter=WIT, rond=16):
    fb = f(n)
    bb = d.textbbox((0, 0), tekst, font=fb)
    pw, ph = bb[2] - bb[0] + int(n * 0.5), bb[3] - bb[1] + int(n * 0.36)
    d.rounded_rectangle((x, y, x + pw, y + ph), radius=rond, fill=vul + (255,), outline=ZWART, width=4)
    d.text((x + int(n * 0.25) - bb[0], y + int(n * 0.18) - bb[1]), tekst, font=fb, fill=letter)
    return pw, ph


# 1. YouTube-miniatuur 1280x720
W, H = 1280, 720
bg = achtergrond(W, H, (620, -40, 1360, 760))
HX, HY, HH = 150, 250, 464
(hw, hh), hs = plak(bg, HEEL, HH, HX, HY)
DH = 700
dw = int(560 * DH / 890)
DX = W - 30 - dw
plak(bg, DELEN, DH, DX, 10)
d = ImageDraw.Draw(bg, "RGBA")
kader(d, hs, HX, HY)
ax0, ax1, ay = HX + hw + 2, DX + 6, 470
d.polygon([(ax0, ay - 16), (ax1 - 36, ay - 16), (ax1 - 36, ay - 40), (ax1, ay), (ax1 - 36, ay + 40),
           (ax1 - 36, ay + 16), (ax0, ay + 16)], fill=(255, 255, 255, 245))
d.text((36, 14), "TOO BIG", font=f(128), fill=WIT, stroke_width=6, stroke_fill=ZWART)
d.text((36, 140), "TO PRINT?", font=f(128), fill=GOUD, stroke_width=6, stroke_fill=ZWART)
pil(d, 478, 372, "520 mm", 50, ROOD)
pil(d, 478, 520, "12 PARTS", 50, (26, 150, 70))
bg = bg.filter(ImageFilter.UnsharpMask(radius=2, percent=30, threshold=2))
uit = map_ + "/miniatuur-1280x720.jpg"
bg.save(uit, quality=93)
bg.resize((168, 94), Image.LANCZOS).save(uit.replace(".jpg", "-168.jpg"), quality=93)
bg.resize((360, 202), Image.LANCZOS).save(uit.replace(".jpg", "-360.jpg"), quality=93)
print(uit)

# 2. Eerste beeld van de Short 1080x1920
W, H = 1080, 1920
bg = achtergrond(W, H, (300, 500, 1300, 1600))
HX, HY, HH = 14, 560, 760
(hw, hh), hs = plak(bg, HEEL, HH, HX, HY)
DH = 880
dw = int(560 * DH / 890)
DX = W - 10 - dw
plak(bg, DELEN, DH, DX, 545)
d = ImageDraw.Draw(bg, "RGBA")
kader(d, hs, HX, HY, dik=1.3)
ax0, ax1, ay = HX + hw - 40, DX + 40, 1010
d.polygon([(ax0, ay - 18), (ax1 - 44, ay - 18), (ax1 - 44, ay - 48), (ax1, ay), (ax1 - 44, ay + 48),
           (ax1 - 44, ay + 18), (ax0, ay + 18)], fill=(255, 255, 255, 245))
for y, regel, kleur in [(110, "TOO BIG", WIT), (250, "FOR YOUR", WIT), (390, "PRINTER?", GOUD)]:
    fb = f(150)
    bb = d.textbbox((0, 0), regel, font=fb)
    d.text(((W - (bb[2] - bb[0])) // 2 - bb[0], y), regel, font=fb, fill=kleur, stroke_width=7, stroke_fill=ZWART)
pil(d, 40, 1400, "520 mm", 64, ROOD)
pil(d, 40, 1510, "BED 256 mm", 64, (60, 52, 74), letter=GOUD)
pil(d, 600, 1400, "12 PARTS", 64, (26, 150, 70))
pil(d, 600, 1510, "48 PINS", 64, (26, 150, 70))
bg = bg.filter(ImageFilter.UnsharpMask(radius=2, percent=30, threshold=2))
uit = map_ + "/short-eerste-1080x1920.jpg"
bg.save(uit, quality=93)
bg.resize((270, 480), Image.LANCZOS).save(uit.replace(".jpg", "-270.jpg"), quality=93)
print(uit)
