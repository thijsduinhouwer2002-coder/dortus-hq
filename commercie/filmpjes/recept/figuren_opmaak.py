"""Opmaak vervanger home avatar/figuren-2.jpg (1080x830), zelfde opzet als het origineel (werk-droomvideo/figuren_v2.py):
links de avatar uit VRoid, rechts de delen van Pro 1.2.25 uit elkaar. Bron: figuren_render.py (avatar.png, uit.png).

    python figuren_opmaak.py <map met avatar.png en uit.png> <uit.jpg>
"""
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

M, UIT = sys.argv[1:3]
W, H = 1080, 830
top, bot = np.array([0x3a, 0x29, 0x52]), np.array([0x52, 0x37, 0x6c])
yy = np.linspace(0, 1, H)[:, None, None]; xx = np.linspace(-1, 1, W)[None, :, None]
bg = (top + (bot - top) * yy) * (1 - 0.18 * (xx ** 2))
c = Image.fromarray(np.broadcast_to(bg, (H, W, 3)).clip(0, 255).astype(np.uint8)).convert("RGBA")


def schoon(n):
    im = Image.open(f"{M}/{n}").convert("RGBA")
    return im.crop(Image.fromarray((np.array(im)[..., 3] > 30).astype(np.uint8) * 255).getbbox())


def zet(im, hoogte, cx, voet, maxb):
    s = min(hoogte / im.height, maxb / im.width); im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
    sch = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(sch)
    d.ellipse((cx - im.width * 0.22, voet - 18, cx + im.width * 0.22, voet + 18), fill=(15, 8, 25, 150))
    c.alpha_composite(sch.filter(ImageFilter.GaussianBlur(14)))
    c.alpha_composite(im, (int(cx - im.width / 2), voet - im.height))
    return im.size


print(zet(schoon("avatar.png"), 505, 228, 650, 430), zet(schoon("uit.png"), 590, 772, 660, 560))
d = ImageDraw.Draw(c)
B = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", 30); R = ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf", 26)
GOUD = (255, 197, 107)
for cx, kop, sub in [(228, "YOUR AVATAR", "as it comes from VRoid"), (772, "THE FIGURE PRO MAKES", "10 parts, 9 joints, pulled apart")]:
    for y, t, f, k in [(732, kop, B, GOUD), (772, sub, R, (240, 236, 245))]:
        l, tt, r, b = d.textbbox((0, 0), t, font=f); d.text((cx - (r - l) / 2 - l, y - tt), t, font=f, fill=k)
d.text((W - 92, 18), "Render", font=ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf", 20), fill=(220, 210, 235))
c.convert("RGB").save(UIT, quality=90)
