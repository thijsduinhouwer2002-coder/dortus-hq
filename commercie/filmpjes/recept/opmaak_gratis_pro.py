"""Gratis-winkelbeelden met de rok-render (hoofdchat 12 dec, terugvaloptie): de gratis 0.1.9 houdt de rok niet bij
Make watertight (kapitein gemeten), dus de figuur krijgt een duidelijk label "Made with Pro" / "Pro版で作成" bij de voeten.
Zo leest de figuur als wat Pro maakt, niet als wat gratis oplevert.

    python opmaak_gratis_pro.py <winkelmap van opmaak_winkels.py> <uitmap>
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

W, U = sys.argv[1:3]
os.makedirs(U, exist_ok=True)
GEEL, DONKER = (255, 184, 28), (24, 20, 16)
SB, JA = "C:/Windows/Fonts/seguibl.ttf", "C:/Windows/Fonts/YuGothB.ttc"
# naam: (tekst, letter, grootte, midden x, boven y van de pil)
PLEK = {
    "2026-12-12-gratis-16x9-en-1920x1080.jpg": ("Made with Pro", SB, 44, 570, 858),
    "2026-12-12-gratis-itch-cover-en-630x500.jpg": ("Made with Pro", SB, 20, 485, 398),
    "2026-12-12-gratis-vierkant-ja-1200x1200.jpg": ("Pro版で作成", JA, 46, 828, 925),
}
for naam, (s, letter, g, cx, y) in PLEK.items():
    im = Image.open(os.path.join(W, naam)).convert("RGB"); d = ImageDraw.Draw(im)
    f = ImageFont.truetype(letter, g); l, t, r, b = d.textbbox((0, 0), s, font=f)
    px, py = g * 0.55, g * 0.3
    box = (cx - (r - l) / 2 - px, y, cx + (r - l) / 2 + px, y + (b - t) + 2 * py)
    d.rounded_rectangle((box[0] + 3, box[1] + 4, box[2] + 3, box[3] + 4), radius=g * 0.5, fill=(0, 0, 0))
    d.rounded_rectangle(box, radius=g * 0.5, fill=GEEL)
    d.text((cx - (r - l) / 2 - l, y + py - t), s, font=f, fill=DONKER)
    im.save(os.path.join(U, naam), quality=92); print(naam, im.size)
