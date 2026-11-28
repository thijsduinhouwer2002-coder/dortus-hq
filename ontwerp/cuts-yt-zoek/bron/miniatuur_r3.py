"""YouTube-miniatuur zoekvideo Click Cuts, ronde 3 (#441 voor #332): hooguit 4 woorden, groter op 168x94.
Bron: dezelfde Blender-render als r1a (ontwerp/cuts-hoofdbeeld/beelden/paard-render.jpg): het paard
(Poly Haven Horse Statue 01, CC0) heel in het gouden bouwvolume van 256 mm, en de 12 stukken met pennen die de
echte knop Split to fit van Click Cuts maakte (paard.json). Geen AI-beeld, geen foto van een print.
    python3 miniatuur_r3.py <paard-render.jpg> <uit.jpg> [variant]
variant d: "TOO BIG / TO PRINT?" (4 woorden). variant e: "TOO BIG?" plus pil "BLENDER" (3 woorden).
Letters: Poppins ExtraBold (OFL 1.1, commercie/filmpjes/regisseur-31/fonts)."""
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

HIER = __file__.rsplit("/", 1)[0]
FONT = HIER + "/../../../commercie/filmpjes/regisseur-31/fonts/Poppins-ExtraBold.ttf"
bron, uit = sys.argv[1], sys.argv[2]
variant = sys.argv[3] if len(sys.argv) > 3 else "d"
W, H = 1280, 720
GOUD = (255, 201, 74)
ZWART = (10, 8, 14)

r = Image.open(bron).convert("RGB")
r = ImageEnhance.Brightness(r).enhance(1.35)
r = ImageEnhance.Contrast(r).enhance(1.12)
r = ImageEnhance.Color(r).enhance(1.2)

bg = Image.new("RGB", (W, H))
dg = ImageDraw.Draw(bg)
for y in range(H):
    t = y / H
    dg.line([(0, y), (W, y)], fill=(int(22 + 14 * t), int(14 + 8 * t), int(34 + 20 * t)))
gloed = Image.new("L", (W, H), 0)
ImageDraw.Draw(gloed).ellipse((620, -40, 1360, 760), fill=130)
gloed = gloed.filter(ImageFilter.GaussianBlur(150))
bg = Image.composite(Image.new("RGB", (W, H), (74, 50, 102)), bg, gloed)


def plak(vak, hoogte, x, y):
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


heel = (1080, 300, 1530, 1000)   # paard in het gouden bouwvolume (pixels van de render 2400x1350)
delen = (1770, 120, 2330, 1010)  # de 12 stukken met pennen
HX, HY, HH = 190, 262, 452
(hw, hh), hs = plak(heel, HH, HX, HY)
DH = 690
dw = int(560 * DH / 890)
DX = W - 34 - dw
plak(delen, DH, DX, 14)

d = ImageDraw.Draw(bg, "RGBA")
# bouwvolume van 256 mm uit de render nagetrokken in goud (zelfde punten als r2, omgerekend naar deze plek)
oud = lambda p: ((p[0] - 540) / (440 / 700) * hs + HX, (p[1] - 250) / (440 / 700) * hs + HY)
A, B, C, Dk = (551, 470), (736, 482), (809, 447), (636, 442)
E, F, G, Hk = (554, 663), (737, 679), (810, 633), (636, 603)
for p0, p1, w in [(Dk, Hk, 2), (A, Dk, 3), (Dk, C, 3), (A, B, 4), (B, C, 4), (A, E, 4), (B, F, 4),
                  (C, G, 4), (E, F, 4), (F, G, 4)]:
    d.line([oud(p0), oud(p1)], fill=GOUD + (255,), width=w + 1)
# pijl
ax0, ax1, ay = HX + hw + 4, DX + 10, 500
d.polygon([(ax0, ay - 18), (ax1 - 38, ay - 18), (ax1 - 38, ay - 42), (ax1, ay), (ax1 - 38, ay + 42),
           (ax1 - 38, ay + 18), (ax0, ay + 18)], fill=(255, 255, 255, 245))

f = lambda n: ImageFont.truetype(FONT, n)
if variant == "d":
    d.text((40, 22), "TOO BIG", font=f(128), fill=(255, 255, 255), stroke_width=6, stroke_fill=ZWART)
    d.text((40, 150), "TO PRINT?", font=f(128), fill=GOUD, stroke_width=6, stroke_fill=ZWART)
else:
    d.text((40, 22), "TOO BIG?", font=f(132), fill=(255, 255, 255), stroke_width=6, stroke_fill=ZWART)
    fb = f(104)
    bb = d.textbbox((0, 0), "BLENDER", font=fb)
    pw, ph = bb[2] - bb[0] + 52, bb[3] - bb[1] + 38
    y = 178
    d.rounded_rectangle((40, y, 40 + pw, y + ph), radius=20, fill=(234, 118, 0, 255), outline=ZWART, width=4)
    d.text((40 + 26 - bb[0], y + 19 - bb[1]), "BLENDER", font=fb, fill=(255, 255, 255))
bg = bg.filter(ImageFilter.UnsharpMask(radius=2, percent=30, threshold=2))
bg.save(uit, quality=93)
bg.resize((168, 94), Image.LANCZOS).save(uit.replace(".jpg", "-168.jpg"), quality=93)
print(uit, bg.size)
