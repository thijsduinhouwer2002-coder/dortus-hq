"""BOOTH-variant (Beeldmaker 3 dec 2026, issue #817, kan-punt Daan #778): zelfde beeld als het
GESLAAGDE Blendkit-vierkant, plus één Japanse regel onder de kop; pillen in één rij.

Origineel: Vierkant hoofdbeeld 1200x1200 voor Click Joints Pro op Blendkit (Bram, 2 dec 2026, issue #767).

Geen nieuwe render. Twee bestaande beelden van de Beeldmaker:
- het Pro-vierkant `ontwerp/pro-hoofdbeeld-held/beelden/held-vierkant-1200x1200.jpg` (figuur uit
  Human Base Meshes CC0, gewrichten van de echte knop Figure from rig, Blender Cycles);
- de knie-inzet van `held-knie-r4-2400x1200.jpg` (zelfde figuur, rechterknie op de stop van 135 graden,
  gradenboog van de add-on zelf, 0 en 135 graden).
De oude tekst links wordt weggewerkt (inpaint plus een donkere verloop, zoals het gratis Blendkit-vierkant
dat GESLAAGD is), daarna komt de nieuwe tekst erop. Kan-punten van Daan (#765) erin: de inzet is dezelfde
knie en hoek als de boog zegt, de kop blijft op 256 px leesbaar, en de buiging (135 graden) staat in beeld.

python3 vierkant_pro.py <uitmap> <ronde>
"""
import os
import sys

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HQ = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../.."))
BEELD = os.path.join(HQ, "ontwerp/pro-hoofdbeeld-held/beelden")
BRIC = "/mnt/skills/examples/canvas-design/canvas-fonts/BricolageGrotesque-Bold.ttf"
INTER_B = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
UIT, RONDE = sys.argv[1], sys.argv[2]
os.makedirs(UIT, exist_ok=True)
CREME, GOUD, GROEN = (255, 246, 230), (255, 196, 84), (88, 214, 141)
S = 1200

# 1. Oude tekst links weg (alles helder links van de figuur, het icoon blijft).
cv = cv2.imread(os.path.join(BEELD, "held-vierkant-1200x1200.jpg"))
hsv = cv2.cvtColor(cv, cv2.COLOR_BGR2HSV)
m = (hsv[..., 2] > 95).astype(np.uint8) * 255
m[:, 585:] = 0
m = cv2.dilate(m, np.ones((7, 7), np.uint8))
m[:, 590:] = 0
m[60:150, 58:146] = 0
cv = cv2.inpaint(cv, m, 9, cv2.INPAINT_TELEA)
img = Image.fromarray(cv2.cvtColor(cv, cv2.COLOR_BGR2RGB)).convert("RGBA")

# 2. Links donkerder, zodat de resten weg zijn en de tekst rust heeft.
g = Image.new("L", (S, 1), 0)
for x in range(S):
    g.putpixel((x, 0), int(240 * max(0.0, 1 - x / 640) ** 1.1))
img.paste(Image.new("RGBA", (S, S), (9, 5, 13, 255)), (0, 0), g.resize((S, S)))
d = ImageDraw.Draw(img)

# 3. Merk: icoon opnieuw (het verloop maakte het oude donker), naam en PRO ernaast.
ic = os.path.join(UIT, "_icoon.png")
os.system(f"rsvg-convert -w 78 '{os.path.join(HQ, 'ontwerp/click-joints/bron/icoon.svg')}' -o '{ic}'")
img.alpha_composite(Image.open(ic).convert("RGBA"), (64, 70))
fm = ImageFont.truetype(BRIC, 50)
d.text((164, 76), "Click Joints", font=fm, fill=CREME)
bx = 164 + d.textlength("Click Joints", font=fm) + 20
fp = ImageFont.truetype(INTER_B, 32)
tw = d.textlength("PRO", font=fp)
d.rounded_rectangle((bx, 82, bx + tw + 32, 82 + 50), radius=25, fill=GOUD)
d.text((bx + 16, 88), "PRO", font=fp, fill=(30, 18, 8))

# 4. Kop in twee regels, groot genoeg voor 256 px.
fk = ImageFont.truetype(BRIC, 112)
laag = Image.new("RGBA", (S, S), (0, 0, 0, 0))
dl = ImageDraw.Draw(laag)
for (x, y), t in (((58, 180), "Rig in."), ((58, 300), "Joints out.")):
    dl.text((x, y + 4), t, font=fk, fill=(0, 0, 0, 220))
img.alpha_composite(laag.filter(ImageFilter.GaussianBlur(12)))
d = ImageDraw.Draw(img)
d.text((58, 180), "Rig in.", font=fk, fill=CREME)
d.text((58, 300), "Joints out.", font=fk, fill=GOUD)

# 5. Pillen: wat Figure from rig op dit figuur echt zette (held-vierkant.json, GEZIEN).
JP = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc", 48, index=0)  # Noto Sans CJK JP Bold (OFL)
d.text((60, 438), "リグから可動フィギュアへ", font=JP, fill=CREME)
fpil = ImageFont.truetype(INTER_B, 32)


def pil(x, y, tekst, rand, kleur):
    w = d.textlength(tekst, font=fpil) + 56
    d.rounded_rectangle((x, y, x + w, y + 62), radius=31, fill=(20, 12, 28), outline=rand, width=3)
    d.text((x + 28, y + 11), tekst, font=fpil, fill=kleur)


pil(58, 540, "Hinges + end stops", GOUD, GOUD)
pil(58 + d.textlength("Hinges + end stops", font=fpil) + 56 + 16, 540, "Ball joints", (120, 100, 140), CREME)

# 6. Knie-inzet uit held-knie-r4 (rechterknie op de stop van 135 graden), linksonder, ronde hoeken.
bron = Image.open(os.path.join(BEELD, "held-knie-r4-2400x1200.jpg")).convert("RGBA")
inz = bron.crop((1138, 704, 1488, 1040))  # binnenkant van de oude rand (GEZIEN op het oog, GOK +-4 px)
W = 452
H = int(inz.height * W / inz.width)
inz = inz.resize((W, H), Image.LANCZOS)
zx, zy = 44, 1170 - H - 70
mask = Image.new("L", (W, H), 0)
ImageDraw.Draw(mask).rounded_rectangle((0, 0, W - 1, H - 1), radius=26, fill=255)
img.paste(inz, (zx, zy), mask)
d = ImageDraw.Draw(img)
d.rounded_rectangle((zx - 2, zy - 2, zx + W + 1, zy + H + 1), radius=28, outline=GOUD, width=5)
# Lijn naar dezelfde knie in het figuur (rechterknie, links in beeld; punt op het oog, GOK +-8 px).
kx, ky = 772, 864
d.line((zx + W + 2, zy + H * 0.45, kx, ky), fill=GOUD, width=3)
d.ellipse((kx - 10, ky - 10, kx + 10, ky + 10), fill=GOUD, outline=(30, 18, 8), width=3)
# Onderschrift onder de inzet.
fo = ImageFont.truetype(INTER_B, 34)
t = "Knee stops at 135°"
tw = d.textlength(t, font=fo)
px, py = zx + (W - tw) / 2 - 24, zy + H - 26
d.rounded_rectangle((px, py, px + tw + 48, py + 60), radius=30, fill=(20, 12, 28), outline=GOUD, width=3)
d.text((px + 24, py + 10), t, font=fo, fill=CREME)

uit = os.path.join(UIT, f"booth-pro-vierkant-jp-{RONDE}-1200x1200.jpg")
img.convert("RGB").save(uit, quality=92)
img.convert("RGB").resize((300, 300), Image.LANCZOS).save(uit.replace("1200x1200", "300x300"), quality=90)
print(uit)
