"""Eerste beeld Short Click Cuts Fit test, 1080x1920 (Beeldmaker, 29 nov 2026, issue #458 voor #457).

python3 eerste_beeld.py <paard-render.jpg> <testblok-render.png> <uit.jpg> [variant]

Twee echte Blender-renders (Blender 5.3.0, Cycles), geen AI-beeld, geen foto van een print:
boven het paard dat boven het bouwvolume van 256 mm uitsteekt (render hoofdbeeld, Horse Statue 01, Poly Haven, CC0),
onder het blok en de vier pennen uit de echte knop Make fit test van Click Cuts.
Letters: Poppins ExtraBold (OFL 1.1).
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

HIER = os.path.dirname(os.path.abspath(__file__))
FONT = HIER + "/../../../commercie/filmpjes/regisseur-31/fonts/Poppins-ExtraBold.ttf"
W, H = 1080, 1920
GOUD = (255, 205, 80)
ZWART = (12, 8, 18)
paard_p, blok_p, uit = sys.argv[1:4]
variant = sys.argv[4] if len(sys.argv) > 4 else "a"


def f(n):
    return ImageFont.truetype(FONT, n)


def zacht(im, boven, onder, links=0, rechts=0):
    """Masker dat naar de randen toe uitloopt."""
    w, h = im.size
    m = Image.new("L", (w, h), 255)
    d = ImageDraw.Draw(m)
    for i in range(boven):
        d.line([(0, i), (w, i)], fill=int(255 * i / boven))
    for i in range(onder):
        d.line([(0, h - 1 - i), (w, h - 1 - i)], fill=int(255 * i / onder))
    m2 = Image.new("L", (w, h), 255)
    d2 = ImageDraw.Draw(m2)
    for i in range(links):
        d2.line([(i, 0), (i, h)], fill=int(255 * i / links))
    for i in range(rechts):
        d2.line([(w - 1 - i, 0), (w - 1 - i, h)], fill=int(255 * i / rechts))
    from PIL import ImageChops
    return ImageChops.multiply(m, m2)


# achtergrond: donker paars verloop zoals de renders
bg = Image.new("RGB", (W, H))
d = ImageDraw.Draw(bg)
for y in range(H):
    t = y / H
    d.line([(0, y), (W, y)], fill=(int(20 + 14 * t), int(14 + 6 * t), int(30 + 14 * t)))

# paard met bouwvolume (uitsnede uit de render van het hoofdbeeld, 2400x1350)
paard = Image.open(paard_p).convert("RGB")
uits = paard.crop((990, 290, 1600, 1010))  # 610x720
ph = 640 if variant == "a" else 700
pw = int(uits.width * ph / uits.height)
uits = uits.resize((pw, ph), Image.LANCZOS)
from PIL import ImageEnhance
uits = ImageEnhance.Brightness(uits).enhance(1.25)
uits = ImageEnhance.Contrast(uits).enhance(1.08)
py = 440
from PIL import ImageChops
vak = ((W - pw) // 2, py, (W - pw) // 2 + pw, py + ph)
licht = ImageChops.lighter(bg.crop(vak), uits)  # zwart van de render valt weg, paard en bouwvolume blijven
bg.paste(licht, vak[:2], zacht(uits, 40, 60, 40, 40))

# testblok met pennen (render 1080x900)
blok = Image.open(blok_p).convert("RGB")
blok = ImageEnhance.Brightness(blok).enhance(1.12)
by = H - blok.height - 40
bg.paste(blok, (0, by), zacht(blok, 160, 120))

d = ImageDraw.Draw(bg)
# kop, hooguit 4 woorden
def midden(tekst, y, n, kleur):
    ft = f(n)
    bb = d.textbbox((0, 0), tekst, font=ft, stroke_width=8)
    x = (W - (bb[2] - bb[0])) // 2 - bb[0]
    d.text((x, y - bb[1]), tekst, font=ft, fill=kleur, stroke_width=8, stroke_fill=ZWART)
    return bb[3] - bb[1]

h1 = midden("TEST FIT", 90, 196, (255, 255, 255))
midden("FIRST", 90 + h1 + 24, 196, GOUD)

# pijl van het paard naar het blok
ax, ay0, ay1 = W // 2, py + ph - 10, by + 150
d.line([(ax, ay0), (ax, ay1 - 40)], fill=GOUD, width=16)
d.polygon([(ax - 44, ay1 - 52), (ax + 44, ay1 - 52), (ax, ay1 + 8)], fill=GOUD)

bg.save(uit, quality=92)
klein = bg.resize((168, 299), Image.LANCZOS)
klein.save(uit.replace(".jpg", "-168.jpg"), quality=92)
print("klaar", uit)
