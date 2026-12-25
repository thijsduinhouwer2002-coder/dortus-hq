"""Miniatuur B: het figuur op het bureau. python miniatuur_b.py <R1.jpg> uit.jpg"""
import os, sys
from PIL import Image, ImageDraw, ImageFont
R, UIT = sys.argv[1:3]; Z = 2; W, H = 1280 * Z, 720 * Z
im = Image.open(R).convert("RGB"); w, h = im.size; s = w / 1600
b = im.resize((W, H), Image.LANCZOS, box=(330 * s, 112 * s, 1530 * s, 787 * s))
d = ImageDraw.Draw(b)
def font(g):
    for f in (os.environ.get("INTERB", ""), "/usr/share/fonts/opentype/inter/Inter-Black.otf", "C:/Windows/Fonts/ariblk.ttf"):
        if f and os.path.exists(f): return ImageFont.truetype(f, g * Z)
def t(x, y, tekst, g, kl): d.text((x * Z, y * Z), tekst, font=font(g), fill=kl, anchor="lm", stroke_width=max(3, g // 9) * Z, stroke_fill=(10, 14, 32))
t(690, 150, "YOUR AVATAR", 66, "white"); t(690, 250, "3D PRINT", 100, (74, 222, 128)); t(690, 350, "READY", 100, (74, 222, 128)); t(1100, 690, "3D render", 24, (235, 238, 245))
b.resize((1280, 720), Image.LANCZOS).save(UIT, quality=92)
