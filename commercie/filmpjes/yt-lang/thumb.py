"""Thumbnail lange tutorial yt-lang (11 dec 2026), naar regisseur-71/thumb.py (blinde test GESLAAGD 8 dec).
Twee echte beelden uit de opname naast elkaar: links de VRoid-avatar net geimporteerd in haar eigen kleuren, rechts
dezelfde avatar na Figure from rig in delen (knie gebogen of exploded view). Grote kop, hoekje "Free add-on + Pro".
Geen AI-beeld, geen nagebouwde interface, geen print.
    python thumb.py <beeld-links> <beeld-rechts> <uit.jpg> [links x0,y0,x1,y1] [rechts x0,y0,x1,y1]"""
import os
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

HIER = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.join(HIER, "..", "regisseur-31", "fonts", "Poppins-ExtraBold.ttf")   # OFL 1.1
links, rechts, uit = sys.argv[1:4]
vl = tuple(int(v) for v in (sys.argv[4] if len(sys.argv) > 4 else "560,95,1100,975").split(","))
vr = tuple(int(v) for v in (sys.argv[5] if len(sys.argv) > 5 else "330,95,1130,818").split(","))
W, H = 1280, 720
BL = 442                     # breedte linkerbeeld
im = Image.new("RGB", (W, H), (40, 40, 42))


def vul(pad, vak, breed):
    """Uitsnede vak, geschaald en bijgesneden tot breed x H (midden houden)."""
    b = Image.open(pad).convert("RGB").crop(vak)
    f = max(breed / b.width, H / b.height)
    b = b.resize((int(b.width * f + 0.5), int(b.height * f + 0.5)), Image.LANCZOS)
    x, y = (b.width - breed) // 2, (b.height - H) // 2
    return b.crop((x, y, x + breed, y + H))


im.paste(vul(links, vl, BL), (0, 0))
im.paste(vul(rechts, vr, W - BL - 44), (BL + 44, 0))
im = im.filter(ImageFilter.UnsharpMask(radius=2, percent=50, threshold=2))
d = ImageDraw.Draw(im, "RGBA")
d.rectangle([BL - 2, 0, BL + 44, H], fill=(20, 20, 22, 255))          # naad tussen de twee beelden
d.polygon([(BL + 6, 330), (BL + 38, 360), (BL + 6, 390)], fill=(255, 201, 74, 255))
for y in range(440, H):   # band onder voor de kop
    al = int(230 * max(0.0, min(1.0, (y - 440) / 110.0)))
    d.line([(0, y), (W, y)], fill=(14, 16, 20, al))
f1, f2 = ImageFont.truetype(FONT, 104), ImageFont.truetype(FONT, 76)
t1, t2 = "VRoid to", "poseable figure"   # 15 dec, afkijken-2026-12-15.md: hooguit 3 dikke woorden
d.text(((W - d.textlength(t1, font=f1)) / 2, 488), t1, font=f1, fill=(255, 255, 255), stroke_width=4, stroke_fill=(10, 10, 12))
d.text(((W - d.textlength(t2, font=f2)) / 2, 612), t2, font=f2, fill=(255, 201, 74), stroke_width=3, stroke_fill=(10, 10, 12))
f3 = ImageFont.truetype(FONT, 34)
t3 = "Free add-on + Pro"
bx = d.textlength(t3, font=f3)
d.rounded_rectangle([W - bx - 64, 22, W - 24, 74], radius=24, fill=(14, 16, 20, 225))
d.text((W - bx - 44, 26), t3, font=f3, fill=(255, 255, 255))
im.save(uit, quality=92)
print(uit, im.size)
