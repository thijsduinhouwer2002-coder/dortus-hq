"""Gumroad-hoofdbeeld Click Joints Pro uit de VRoid-pose-render (14 dec 2026), opmaak gelijk aan
commercie/filmpjes/recept/opmaak_vervang.py (tekst links, figuur rechts, label Render).

    python opmaak.py <render 1920x1080.png> <uit.jpg>

Render: commercie/filmpjes/vroid-hoofdrender/ (LEESMIJ) met RX=1920 RY=1080 LENS=62 SHIFT_X=-0.28, rest gelijk.
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

RENDER, UIT = sys.argv[1], sys.argv[2]
FONT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "filmpjes", "regisseur-31", "fonts", "Poppins-ExtraBold.ttf")
GEEL, DONKER = (250, 180, 40), (20, 20, 24)
w, h = 1920, 1080
im = Image.open(RENDER).convert("RGB").resize((w, h), Image.LANCZOS)
d = ImageDraw.Draw(im)
k = h / 720
f1 = ImageFont.truetype(FONT, round(66 * k)); f2 = ImageFont.truetype(FONT, round(46 * k))
f3 = ImageFont.truetype(FONT, round(26 * k)); f4 = ImageFont.truetype(FONT, round(20 * k))
mid = round(0.24 * w)
y = round(150 * k)


def regel(t, f, kleur, y, rand):
    l, tp, r, bt = d.textbbox((0, 0), t, font=f, stroke_width=rand)
    d.text((mid - (r - l) // 2 - l, y - tp), t, font=f, fill=kleur, stroke_width=rand, stroke_fill=DONKER)
    return y + (bt - tp)


y = regel("Your avatar.", f1, (255, 255, 255), y, round(6 * k)) + round(4 * k)
y = regel("In your hand.", f1, GEEL, y, round(6 * k)) + round(28 * k)
knop = "Click Joints Pro"
l, tp, r, bt = d.textbbox((0, 0), knop, font=f2)
pw, ph = (r - l) + round(48 * k), (bt - tp) + round(30 * k)
d.rounded_rectangle((mid - pw // 2, y, mid + pw // 2, y + ph), round(12 * k), fill=(250, 246, 238))
d.text((mid - (r - l) // 2 - l, y + round(15 * k) - tp), knop, font=f2, fill=DONKER)
y += ph + round(22 * k)
regel("No Blender experience needed", f3, (255, 255, 255), y, round(4 * k))
l, tp, r, bt = d.textbbox((0, 0), "Render", font=f4)
x, yl = round(34 * k), h - round(58 * k)
d.rounded_rectangle((x, yl, x + (r - l) + round(24 * k), yl + (bt - tp) + round(20 * k)), round(8 * k), fill=(24, 24, 28))
d.text((x + round(12 * k) - l, yl + round(10 * k) - tp), "Render", font=f4, fill=(255, 255, 255))
im.save(UIT, quality=90, optimize=True, progressive=True)
print(UIT, im.size)
