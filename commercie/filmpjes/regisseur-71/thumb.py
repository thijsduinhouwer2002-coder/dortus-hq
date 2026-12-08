"""Thumbnail lange video #1075 (Regisseur, 8 dec 2026): twee echte beelden uit de opname naast elkaar (links de VRoid-
avatar net geimporteerd in haar eigen kleuren, rechts dezelfde avatar na Figure from rig met de linkerknie gebogen,
label "Left knee 0-135°" uit de add-on zelf), met een grote kop. Geen AI-beeld, geen nagebouwde interface, geen print.
    python3 thumb.py <beeld-links.jpg> <beeld-rechts.jpg> <uit.jpg>"""
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

FONT = __file__.rsplit("/", 2)[0] + "/regisseur-31/fonts/Poppins-ExtraBold.ttf"   # OFL 1.1
links, rechts, uit = sys.argv[1:4]
W, H = 1280, 720
im = Image.new("RGB", (W, H), (40, 40, 42))
a = Image.open(links).convert("RGB").crop((560, 95, 1100, 975)).resize((442, 720), Image.LANCZOS)
b = Image.open(rechts).convert("RGB").crop((330, 95, 1130, 818)).resize((797, 720), Image.LANCZOS)
im.paste(a, (0, 0))
im.paste(b, (W - 797, 0))
im = im.filter(ImageFilter.UnsharpMask(radius=2, percent=50, threshold=2))
d = ImageDraw.Draw(im, "RGBA")
d.rectangle([440, 0, 484, H], fill=(20, 20, 22, 255))          # naad tussen de twee beelden
d.polygon([(446, 330), (478, 360), (446, 390)], fill=(255, 201, 74, 255))
# band onder voor de kop (boven staan het gezicht en de knie)
for y in range(440, H):
    al = int(230 * max(0.0, min(1.0, (y - 440) / 110.0)))
    d.line([(0, y), (W, y)], fill=(14, 16, 20, al))
f1, f2 = ImageFont.truetype(FONT, 92), ImageFont.truetype(FONT, 58)
t1, t2 = "VRoid avatar to", "poseable 3D print parts"
d.text(((W - d.textlength(t1, font=f1)) / 2, 500), t1, font=f1, fill=(255, 255, 255), stroke_width=4, stroke_fill=(10, 10, 12))
d.text(((W - d.textlength(t2, font=f2)) / 2, 610), t2, font=f2, fill=(255, 201, 74), stroke_width=3, stroke_fill=(10, 10, 12))
f3 = ImageFont.truetype(FONT, 34)
t3 = "Blender, step by step"
bx = d.textlength(t3, font=f3)
d.rounded_rectangle([W - bx - 64, 22, W - 24, 74], radius=24, fill=(14, 16, 20, 225))
d.text((W - bx - 44, 26), t3, font=f3, fill=(255, 255, 255))
im.save(uit, quality=92)
print(uit, im.size)
