"""Miniatuur A (voor de blinde test): links de jurk in flarden, rechts heel. python3 miniatuur.py <map met R3-*.jpg> uit.jpg"""
import os, sys
from PIL import Image, ImageDraw, ImageFont
M, UIT = sys.argv[1:3]; F = os.environ.get("INTER", "/usr/share/fonts/opentype/inter/"); Z = 2; W, H = 1280 * Z, 720 * Z; b = Image.new("RGB", (W, H))
for i, n in enumerate(("R3-zonder", "R3-goed")):
    im = Image.open(f"{M}/{n}.jpg"); w, h = im.size; hh = h * .92; bb = hh * 8 / 9; b.paste(im.resize((W // 2, H), Image.LANCZOS, box=((w - bb) / 2, (h - hh) / 2, (w + bb) / 2, (h + hh) / 2)), (i * W // 2, 0))
d = ImageDraw.Draw(b); d.rectangle((W // 2 - 5 * Z, 0, W // 2 + 5 * Z, H), fill="white")
def t(x, y, s, g, kl, dik="Black"): d.text((x * Z, y * Z), s, font=ImageFont.truetype(f"{F}Inter-{dik}.otf", g * Z), fill=kl, anchor="mm", stroke_width=max(3, g // 9) * Z, stroke_fill=(10, 14, 32))
t(320, 90, "SHREDDED", 84, (255, 92, 84)); t(960, 90, "SOLID", 104, (74, 222, 128)); t(100, 690, "3D render", 24, (235, 238, 245), "Medium"); b.resize((1280, 720), Image.LANCZOS).save(UIT, quality=92)
