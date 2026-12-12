"""Opmaak vervangers nep-rok (hoofdchat 12 dec): zelfde naam, maat en tekst als het oude beeld, nieuwe render zonder rokband.

    python opmaak_vervang.py <render.png> <uitmap> [en|ja]

Maakt droom-poster.jpg (1280x720) en og-droom-1200.jpg (1200x630): tekst links zoals het origineel, figuur rechts uit de
render (bijgesneden op het midden-rechts), label Render linksonder, altijd zichtbaar. Poppins ExtraBold (OFL).
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

RENDER, UIT = sys.argv[1], sys.argv[2]
TAAL = sys.argv[3] if len(sys.argv) > 3 else "en"
HIER = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(HIER, "..", "regisseur-31", "fonts", "Poppins-ExtraBold.ttf")
GEEL, DONKER = (250, 180, 40), (20, 20, 24)
TEKST = {"en": ("Your avatar.", "In your hand.", "Click Joints Pro", "No Blender experience needed", "Render")}


def opmaak(w, h, naam):
    bron = Image.open(RENDER).convert("RGB")
    s = max(w / bron.width, h / bron.height)
    bron = bron.resize((round(bron.width * s), round(bron.height * s)), Image.LANCZOS)
    x0 = (bron.width - w) // 2; y0 = (bron.height - h) // 2
    im = bron.crop((x0, y0, x0 + w, y0 + h)); d = ImageDraw.Draw(im)
    t1, t2, knop, onder, label = TEKST[TAAL]
    k = h / 720
    f1 = ImageFont.truetype(FONT, round(66 * k)); f2 = ImageFont.truetype(FONT, round(46 * k))
    f3 = ImageFont.truetype(FONT, round(26 * k)); f4 = ImageFont.truetype(FONT, round(20 * k))
    mid = round(0.235 * w) if w / h > 1.8 else round(0.23 * w)
    y = round(150 * k)

    def regel(t, f, kleur, y, rand):
        l, tp, r, bt = d.textbbox((0, 0), t, font=f, stroke_width=rand)
        d.text((mid - (r - l) // 2 - l, y - tp), t, font=f, fill=kleur, stroke_width=rand, stroke_fill=DONKER)
        return y + (bt - tp)

    y = regel(t1, f1, (255, 255, 255), y, round(6 * k)) + round(4 * k)
    y = regel(t2, f1, GEEL, y, round(6 * k)) + round(28 * k)
    l, tp, r, bt = d.textbbox((0, 0), knop, font=f2)
    pw, ph = (r - l) + round(48 * k), (bt - tp) + round(30 * k)
    d.rounded_rectangle((mid - pw // 2, y, mid + pw // 2, y + ph), round(12 * k), fill=(250, 246, 238))
    d.text((mid - (r - l) // 2 - l, y + round(15 * k) - tp), knop, font=f2, fill=DONKER)
    y += ph + round(22 * k)
    regel(onder, f3, (255, 255, 255), y, round(4 * k))
    l, tp, r, bt = d.textbbox((0, 0), label, font=f4)
    x, yl = round(34 * k), h - round(58 * k)
    d.rounded_rectangle((x, yl, x + (r - l) + round(24 * k), yl + (bt - tp) + round(20 * k)), round(8 * k), fill=(24, 24, 28))
    d.text((x + round(12 * k) - l, yl + round(10 * k) - tp), label, font=f4, fill=(255, 255, 255))
    os.makedirs(UIT, exist_ok=True)
    im.save(os.path.join(UIT, naam), quality=90)
    print(os.path.join(UIT, naam), im.size)


opmaak(1280, 720, "droom-poster.jpg")
opmaak(1200, 630, "og-droom-1200.jpg")
