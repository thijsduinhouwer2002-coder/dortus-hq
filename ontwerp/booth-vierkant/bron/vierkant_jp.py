"""BOOTH-variant (Beeldmaker 3 dec 2026, issue #817, kan-punt Daan #778): zelfde beeld als het
GESLAAGDE gratis Blendkit-vierkant, plus één Japanse regel onder de kop; pillen iets kleiner.

Origineel: Vierkant hoofdbeeld 1200x1200 voor de gratis Click Joints op Blendkit (Bram, 2 dec 2026, issue #764).

Geen nieuwe render: opgebouwd uit de GESLAAGDE preview 1 van de Beeldmaker (#636,
ontwerp/gratis-extensions/beelden/gratis-preview-1-place-r1-1920x1080.jpg: robot van Dortus,
echte Place joint van de gratis add-on, Good fit, wand 1,65 mm, speling 0,20 mm).
Alleen wat de gratis versie doet: geen Pro, geen eindstop.

python3 vierkant.py <uitmap> <ronde>
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

HQ = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../.."))
BRON = os.path.join(HQ, "ontwerp/gratis-extensions/beelden/gratis-preview-1-place-r1-1920x1080.jpg")
ICOON = os.path.join(HQ, "ontwerp/click-joints/bron/icoon.svg")
BRIC = "/mnt/skills/examples/canvas-design/canvas-fonts/BricolageGrotesque-Bold.ttf"
INTER_B = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
INTER_M = "/usr/share/fonts/opentype/inter/Inter-Medium.otf"
UIT, RONDE = sys.argv[1], sys.argv[2]
os.makedirs(UIT, exist_ok=True)
CREME, GOUD, ZACHT, GROEN = (255, 246, 230), (255, 196, 84), (226, 216, 232), (88, 214, 141)
S = 1200

bron = Image.open(BRON).convert("RGBA")
# De oude kop, regel en pillen van preview 1 (links van x 1130, boven y 560) weg: daar is de achtergrond zwart (GEZIEN).
ImageDraw.Draw(bron).rectangle((0, 0, 1130, 555), fill=(0, 0, 0, 255))
# Het stukje verbindingslijn links van de nieuwe cirkel (x 700 tot 745) ook weg.
_vloer = bron.getpixel((725, 800))
ImageDraw.Draw(bron).rectangle((690, 740, 745, 780), fill=_vloer)
# Rechterdeel van preview 1 (robot heel in beeld) als achtergrond, vierkant.
X0 = 700
img = bron.crop((X0, 0, X0 + 1080, 1080)).resize((S, S), Image.LANCZOS)
k = S / 1080

# Links donkerder, zodat de tekst rust heeft (de oude verbindingslijn valt weg en wordt opnieuw getekend).
m = Image.new("L", (S, 1), 0)
for x in range(S):
    m.putpixel((x, 0), int(235 * max(0.0, 1 - x / 640) ** 1.2))
img.paste(Image.new("RGBA", (S, S), (9, 5, 13, 255)), (0, 0), m.resize((S, S)))

d = ImageDraw.Draw(img)

# Merk: icoon, naam, FREE.
ic = os.path.join(UIT, "_icoon.png")
os.system(f"rsvg-convert -w 76 '{ICOON}' -o '{ic}'")
img.alpha_composite(Image.open(ic).convert("RGBA"), (64, 60))
fm = ImageFont.truetype(BRIC, 50)
d.text((158, 66), "Click Joints", font=fm, fill=CREME)
bx = 158 + d.textlength("Click Joints", font=fm) + 20
fp = ImageFont.truetype(INTER_B, 32)
tw = d.textlength("FREE", font=fp)
d.rounded_rectangle((bx, 72, bx + tw + 32, 72 + 50), radius=25, fill=GOUD)
d.text((bx + 16, 78), "FREE", font=fp, fill=(30, 18, 8))

# Kop in twee regels.
fk = ImageFont.truetype(BRIC, 104)
laag = Image.new("RGBA", (S, S), (0, 0, 0, 0))
dl = ImageDraw.Draw(laag)
for (x, y), t in (((60, 170), "Ball joints"), ((60, 284), "in one click")):
    dl.text((x, y + 4), t, font=fk, fill=(0, 0, 0, 220))
img.alpha_composite(laag.filter(ImageFilter.GaussianBlur(12)))
d = ImageDraw.Draw(img)
d.text((60, 170), "Ball joints", font=fk, fill=CREME)
d.text((60, 284), "in one click", font=fk, fill=GOUD)

# Pillen: wat het paneel echt zegt (preview 1, GEZIEN).
JP = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc", 44, index=0)  # Noto Sans CJK JP Bold (OFL)
d.text((62, 420), "関節をワンクリックで", font=JP, fill=CREME)
fpil = ImageFont.truetype(INTER_B, 34)
y = 506


def pil(x, y, tekst, rand, kleur, vink=False):
    w = d.textlength(tekst, font=fpil) + 56 + (44 if vink else 0)
    d.rounded_rectangle((x, y, x + w, y + 62), radius=31, fill=(20, 12, 28), outline=rand, width=3)
    tx = x + 28
    if vink:
        d.line((tx, y + 33, tx + 12, y + 45, tx + 32, y + 19), fill=kleur, width=6, joint="curve")
        tx += 44
    d.text((tx, y + 11), tekst, font=fpil, fill=kleur)
    return x + w


x = pil(60, y, "Good fit", GROEN, GROEN, vink=True)
pil(60, y + 78, "Clearance 0.20 mm", (120, 100, 140), CREME)

# Uitvergroting van de knie (cirkel uit preview 1), linksonder.
cx0, cy0, cr = 385, 801, 237  # middelpunt en straal in preview 1
zoom = bron.crop((cx0 - cr, cy0 - cr, cx0 + cr, cy0 + cr))
D = 430
zoom = zoom.resize((D, D), Image.LANCZOS)
mask = Image.new("L", (D, D), 0)
ImageDraw.Draw(mask).ellipse((6, 6, D - 6, D - 6), fill=255)
zx, zy = 40, 690
img.paste(zoom, (zx, zy), mask)
d = ImageDraw.Draw(img)
d.ellipse((zx + 4, zy + 4, zx + D - 4, zy + D - 4), outline=GOUD, width=6)
# De verbindingslijn en de kniering komen uit preview 1 zelf; de cirkel dekt het begin van de lijn af.

uit = os.path.join(UIT, f"booth-vierkant-jp-{RONDE}-1200x1200.jpg")
img.convert("RGB").save(uit, quality=92)
img.convert("RGB").resize((300, 300), Image.LANCZOS).save(uit.replace("1200x1200", "300x300"), quality=90)
print(uit)
