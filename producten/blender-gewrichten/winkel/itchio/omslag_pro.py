"""Omslag 630x500 (gemaakt op 1260x1000) voor Click Joints Pro op itch.io (Bram, 2 dec 2026, issue #771).

Zelfde bronnen en opbouw als het Blendkit-vierkant dat GESLAAGD is (`../blendkit/vierkant_pro.py`):
het Pro-vierkant van de Beeldmaker (figuur uit Human Base Meshes CC0, gewrichten van de echte knop
Figure from rig) en de knie-inzet van held-knie-r4 (rechterknie op de stop van 135 graden, gradenboog
van de add-on zelf). Geen nieuwe render, geen AI-beeld. Itch.io toont de omslag in lijsten op 315x250,
dus kop en pillen zijn groter dan op het vierkant.

python3 omslag_pro.py <uitmap> <ronde>
"""
import os
import sys

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HQ = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../.."))
BEELD = os.path.join(HQ, "ontwerp/pro-hoofdbeeld-held/beelden")
BRIC = "/mnt/skills/examples/canvas-design/canvas-fonts/BricolageGrotesque-Bold.ttf"
INTER_B = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
UIT, RONDE = sys.argv[1], sys.argv[2]
os.makedirs(UIT, exist_ok=True)
CREME, GOUD = (255, 246, 230), (255, 196, 84)
DONKER = (9, 5, 13)
W, H = 1260, 1000

# 1. Bron: Pro-vierkant, oude tekst links weg (zelfde stap als vierkant_pro.py).
cv = cv2.imread(os.path.join(BEELD, "held-vierkant-1200x1200.jpg"))
hsv = cv2.cvtColor(cv, cv2.COLOR_BGR2HSV)
m = (hsv[..., 2] > 95).astype(np.uint8) * 255
m[:, 585:] = 0
m = cv2.dilate(m, np.ones((7, 7), np.uint8))
m[:, 590:] = 0
m[50:160, 46:156] = 255  # oude icoon ook weg; het nieuwe komt in stap 3
cv = cv2.inpaint(cv, m, 9, cv2.INPAINT_TELEA)
bron = Image.fromarray(cv2.cvtColor(cv, cv2.COLOR_BGR2RGB)).convert("RGBA")

# 2. Schaal naar 1000 hoog, rechts op het brede doek; links loopt het over in donker.
SCH = H / 1200
DX = W - H  # 260
bron = bron.resize((H, H), Image.LANCZOS)
img = Image.new("RGBA", (W, H), DONKER + (255,))
img.paste(bron, (DX, 0))
g = Image.new("L", (W, 1), 0)
for x in range(W):
    g.putpixel((x, 0), int(255 * max(0.0, 1 - max(0, x - DX * 0.6) / 560) ** 1.15))
img.paste(Image.new("RGBA", (W, H), DONKER + (255,)), (0, 0), g.resize((W, H)))
d = ImageDraw.Draw(img)

# 3. Merk.
ic = os.path.join(UIT, "_icoon.png")
os.system(f"rsvg-convert -w 76 '{os.path.join(HQ, 'ontwerp/click-joints/bron/icoon.svg')}' -o '{ic}'")
img.alpha_composite(Image.open(ic).convert("RGBA"), (56, 52))
fm = ImageFont.truetype(BRIC, 52)
d.text((150, 58), "Click Joints", font=fm, fill=CREME)
bx = 150 + d.textlength("Click Joints", font=fm) + 18
fp = ImageFont.truetype(INTER_B, 34)
tw = d.textlength("PRO", font=fp)
d.rounded_rectangle((bx, 62, bx + tw + 34, 62 + 54), radius=27, fill=GOUD)
d.text((bx + 17, 69), "PRO", font=fp, fill=(30, 18, 8))

# 4. Kop, groot: op 315 px breed nog zo'n 30 px hoog.
fk = ImageFont.truetype(BRIC, 132)
laag = Image.new("RGBA", (W, H), (0, 0, 0, 0))
dl = ImageDraw.Draw(laag)
for y, t in ((150, "Rig in."), (285, "Joints out.")):
    dl.text((50, y + 4), t, font=fk, fill=(0, 0, 0, 230))
img.alpha_composite(laag.filter(ImageFilter.GaussianBlur(12)))
d = ImageDraw.Draw(img)
d.text((50, 150), "Rig in.", font=fk, fill=CREME)
d.text((50, 285), "Joints out.", font=fk, fill=GOUD)

# 5. Pillen: wat Figure from rig op dit figuur echt zette (held-vierkant.json).
fpil = ImageFont.truetype(INTER_B, 44)


def pil(x, y, tekst, rand, kleur):
    w = d.textlength(tekst, font=fpil) + 60
    d.rounded_rectangle((x, y, x + w, y + 78), radius=39, fill=(20, 12, 28), outline=rand, width=4)
    d.text((x + 30, y + 14), tekst, font=fpil, fill=kleur)
    return x + w


x2 = pil(50, 462, "Hinges + end stops", GOUD, GOUD)
pil(50, 552, "Ball joints", (150, 128, 172), CREME)

# 6. Knie-inzet (rechterknie op de stop van 135 graden), linksonder, met lijn naar dezelfde knie.
kb = Image.open(os.path.join(BEELD, "held-knie-r4-2400x1200.jpg")).convert("RGBA")
inz = kb.crop((1138, 704, 1488, 1040))
IW = 312
IH = int(inz.height * IW / inz.width)
inz = inz.resize((IW, IH), Image.LANCZOS)
zx, zy = 50, H - IH - 46
mask = Image.new("L", (IW, IH), 0)
ImageDraw.Draw(mask).rounded_rectangle((0, 0, IW - 1, IH - 1), radius=24, fill=255)
img.paste(inz, (zx, zy), mask)
d = ImageDraw.Draw(img)
d.rounded_rectangle((zx - 2, zy - 2, zx + IW + 1, zy + IH + 1), radius=26, outline=GOUD, width=5)
kx, ky = DX + 772 * SCH, 864 * SCH  # zelfde knie als op het vierkant (GOK +-8 px)
d.line((zx + IW + 2, zy + IH * 0.45, kx, ky), fill=GOUD, width=4)
d.ellipse((kx - 10, ky - 10, kx + 10, ky + 10), fill=GOUD, outline=(30, 18, 8), width=3)
fo = ImageFont.truetype(INTER_B, 36)
t = "Knee stops at 135°"
tw = d.textlength(t, font=fo)
px, py = zx + IW + 28, zy + IH - 62
d.rounded_rectangle((px, py, px + tw + 48, py + 62), radius=31, fill=(20, 12, 28), outline=GOUD, width=3)
d.text((px + 24, py + 10), t, font=fo, fill=CREME)

uit = os.path.join(UIT, f"itchio-pro-omslag-{RONDE}-630x500.png")
klein = img.convert("RGB").resize((630, 500), Image.LANCZOS)
klein.save(uit)
img.convert("RGB").resize((315, 250), Image.LANCZOS).save(uit.replace("630x500", "315x250"))
print(uit)
