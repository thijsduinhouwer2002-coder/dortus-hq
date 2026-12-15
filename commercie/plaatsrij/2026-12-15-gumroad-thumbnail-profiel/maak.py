"""Gumroad Click Joints Pro thumbnail (vierkant) en profielbanner, 15 dec 2026.

Zelfde render en stijl als de goedgekeurde droombeelden (commercie/filmpjes/recept/opmaak_winkels.py):
render uit Pro 1.2.25 van de VRoid-voorbeeldavatar (CC0), geen AI.

    python maak.py <bgA.png 1920x1080 figuur rechts> <bgC.png 1200x1200 figuur rechts> <avatar-1024.png> <uitmap>

De ruwe renders staan bij Thijs (dortus-uitgaven/recept-video/vervang/bgA en bgC, p0000.png).
"""
import os
import sys

from PIL import Image, ImageChops, ImageDraw, ImageFont

A, C, AV, U = sys.argv[1:5]
os.makedirs(U, exist_ok=True)
GEEL = (255, 182, 39); WIT = (255, 255, 255)
SBF = "C:/Windows/Fonts/seguibl.ttf"
F = lambda n: ImageFont.truetype(SBF, n)  # noqa: E731


def tekst(dr, x, y, s, font, kleur=WIT, rand=10):
    """Links uitgelijnd, met rand en zachte schaduw (zelfde stijl als opmaak_winkels.py)."""
    l, t, r, b = dr.textbbox((0, 0), s, font=font)
    dr.text((x - l + 5, y - t + 7), s, font=font, fill=(0, 0, 0, 120))
    dr.text((x - l, y - t), s, font=font, fill=kleur, stroke_width=rand, stroke_fill=(14, 12, 20))
    return y + (b - t)


def label(im, s, f, x, y):
    dr = ImageDraw.Draw(im); l, t, r, b = dr.textbbox((0, 0), s, font=f)
    dr.rounded_rectangle((x, y, x + (r - l) + 32, y + (b - t) + 22), radius=10, fill=(18, 18, 24, 200))
    dr.text((x + 16 - l, y + 11 - t), s, font=f, fill=WIT)


def schaduw(c, breed, sterk=120, boven=0):
    """Donker verloop van links (en zacht van boven); het sterkste van de twee telt, zonder naad."""
    m1 = Image.new("L", c.size, 0); d1 = ImageDraw.Draw(m1)
    for x in range(breed):
        d1.line((x, 0, x, c.height), fill=int(sterk * (1 - x / breed)))
    if boven:
        m2 = Image.new("L", c.size, 0); d2 = ImageDraw.Draw(m2)
        for y in range(boven):
            d2.line((0, y, c.width, y), fill=int(sterk * 0.7 * (1 - y / boven)))
        m1 = ImageChops.lighter(m1, m2)
    lg = Image.new("RGBA", c.size, (10, 8, 6, 0)); lg.putalpha(m1)
    c.alpha_composite(lg)


a = Image.open(A).convert("RGBA"); c = Image.open(C).convert("RGBA")
assert a.size == (1920, 1080) and c.size == (1200, 1200)

# 1. Thumbnail: uitsnede rond de figuur, figuur groot, tekst linksboven naast het hoofd
im = c.crop((330, 90, 1200, 960)).resize((1200, 1200), Image.LANCZOS)
schaduw(im, 760, sterk=125, boven=380); dr = ImageDraw.Draw(im)
y = tekst(dr, 40, 64, "Your avatar.", F(80), WIT, 9) + 22
tekst(dr, 40, y, "In your hand.", F(80), GEEL, 9)
label(im, "Render", F(44), 40, 1110)
rgb = im.convert("RGB")
rgb.save(os.path.join(U, "thumbnail-1200x1200.jpg"), quality=92)
rgb.resize((600, 600), Image.LANCZOS).save(os.path.join(U, "thumbnail-600x600.jpg"), quality=92)
rgb.resize((200, 200), Image.LANCZOS).save(os.path.join(U, "toets-thumbnail-200.png"))

# 2. Profielbanner 1920x800 (2,4:1): hele figuur rechts, belofte links
im = a.crop((0, 70, 1920, 870)); schaduw(im, 1150, sterk=120); dr = ImageDraw.Draw(im)
y = tekst(dr, 90, 250, "Blender add-ons for", F(84), WIT, 9) + 24
y = tekst(dr, 90, y, "3D printing", F(108), GEEL, 10) + 24
tekst(dr, 90, y, "your characters", F(108), GEEL, 10)
label(im, "Render", F(34), 40, 720)
rgb = im.convert("RGB")
rgb.save(os.path.join(U, "banner-1920x800.jpg"), quality=92)
rgb.resize((576, 240), Image.LANCZOS).save(os.path.join(U, "toets-banner-576.png"))

# 3. Avatar: het Dortus-merkteken (deur-D, ontwerp/merk/avatar-1024-v2.png), plus toets in een cirkel op 64 px
av = Image.open(AV).convert("RGB"); assert av.size == (1024, 1024)
av.save(os.path.join(U, "avatar-1024.png"))
k = av.resize((64, 64), Image.LANCZOS).convert("RGBA")
m = Image.new("L", (64, 64), 0); ImageDraw.Draw(m).ellipse((0, 0, 63, 63), fill=255)
t = Image.new("RGBA", (64, 64), (255, 255, 255, 255)); t.paste(k, (0, 0), m)
t.save(os.path.join(U, "toets-avatar-64-cirkel.png"))
print("klaar")
