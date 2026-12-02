"""Omslag 630x500 (gemaakt op 1260x1000) voor de gratis Click Joints op itch.io (Bram, 2 dec 2026, issue #771).

Zelfde bron en opbouw als het gratis Blendkit-vierkant dat GESLAAGD is (`../blendkit/vierkant.py`):
de GESLAAGDE preview 1 van de Beeldmaker (#636): robot van Dortus, echte Place joint van de gratis
add-on, Good fit, speling 0,20 mm. Alleen wat de gratis versie doet. Geen nieuwe render, geen AI-beeld.

python3 omslag_gratis.py <uitmap> <ronde>
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

HQ = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../.."))
BRON = os.path.join(HQ, "ontwerp/gratis-extensions/beelden/gratis-preview-1-place-r1-1920x1080.jpg")
ICOON = os.path.join(HQ, "ontwerp/click-joints/bron/icoon.svg")
BRIC = "/mnt/skills/examples/canvas-design/canvas-fonts/BricolageGrotesque-Bold.ttf"
INTER_B = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
UIT, RONDE = sys.argv[1], sys.argv[2]
os.makedirs(UIT, exist_ok=True)
CREME, GOUD, GROEN = (255, 246, 230), (255, 196, 84), (88, 214, 141)
W, H = 1260, 1000

bron = Image.open(BRON).convert("RGBA")
ImageDraw.Draw(bron).rectangle((0, 0, 1130, 555), fill=(0, 0, 0, 255))  # oude kop en pillen weg
X0 = 1920 - 1361  # rechterdeel met de hele robot, verhouding 1,26
img = bron.crop((X0, 0, 1920, 1080)).resize((W, H), Image.LANCZOS)
k = W / 1361

m = Image.new("L", (W, 1), 0)
for x in range(W):
    m.putpixel((x, 0), 255 if x < 70 else int(235 * max(0.0, 1 - x / 640) ** 1.2))  # rand oude cirkel weg
img.paste(Image.new("RGBA", (W, H), (9, 5, 13, 255)), (0, 0), m.resize((W, H)))
d = ImageDraw.Draw(img)

ic = os.path.join(UIT, "_icoon.png")
os.system(f"rsvg-convert -w 76 '{ICOON}' -o '{ic}'")
img.alpha_composite(Image.open(ic).convert("RGBA"), (56, 52))
fm = ImageFont.truetype(BRIC, 52)
d.text((150, 58), "Click Joints", font=fm, fill=CREME)
bx = 150 + d.textlength("Click Joints", font=fm) + 18
fp = ImageFont.truetype(INTER_B, 34)
tw = d.textlength("FREE", font=fp)
d.rounded_rectangle((bx, 62, bx + tw + 34, 62 + 54), radius=27, fill=GOUD)
d.text((bx + 17, 69), "FREE", font=fp, fill=(30, 18, 8))

fk = ImageFont.truetype(BRIC, 120)
laag = Image.new("RGBA", (W, H), (0, 0, 0, 0))
dl = ImageDraw.Draw(laag)
for y, t in ((140, "Ball joints"), (262, "in one click")):
    dl.text((50, y + 4), t, font=fk, fill=(0, 0, 0, 230))
img.alpha_composite(laag.filter(ImageFilter.GaussianBlur(12)))
d = ImageDraw.Draw(img)
d.text((50, 140), "Ball joints", font=fk, fill=CREME)
d.text((50, 262), "in one click", font=fk, fill=GOUD)

fpil = ImageFont.truetype(INTER_B, 42)


def pil(x, y, tekst, rand, kleur, vink=False):
    w = d.textlength(tekst, font=fpil) + 58 + (46 if vink else 0)
    d.rounded_rectangle((x, y, x + w, y + 74), radius=37, fill=(20, 12, 28), outline=rand, width=4)
    tx = x + 29
    if vink:
        d.line((tx, y + 39, tx + 12, y + 51, tx + 32, y + 25), fill=kleur, width=6, joint="curve")
        tx += 46
    d.text((tx, y + 13), tekst, font=fpil, fill=kleur)
    return x + w


x = pil(50, 412, "Good fit", GROEN, GROEN, vink=True)
pil(x + 18, 412, "Clearance 0.20 mm", (150, 128, 172), CREME)

# Uitvergroting van de knie uit preview 1, linksonder; de verbindingslijn en de kniering komen uit preview 1.
cx0, cy0, cr = 385, 801, 237
zoom = bron.crop((cx0 - cr, cy0 - cr, cx0 + cr, cy0 + cr))
D = 400
zoom = zoom.resize((D, D), Image.LANCZOS)
mask = Image.new("L", (D, D), 0)
ImageDraw.Draw(mask).ellipse((6, 6, D - 6, D - 6), fill=255)
zx, zy = 24, 540
img.paste(zoom, (zx, zy), mask)
d = ImageDraw.Draw(img)
d.ellipse((zx + 4, zy + 4, zx + D - 4, zy + D - 4), outline=GOUD, width=6)

uit = os.path.join(UIT, f"itchio-gratis-omslag-{RONDE}-630x500.png")
img.convert("RGB").resize((630, 500), Image.LANCZOS).save(uit)
img.convert("RGB").resize((315, 250), Image.LANCZOS).save(uit.replace("630x500", "315x250"))
print(uit)
