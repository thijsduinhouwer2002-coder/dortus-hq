#!/usr/bin/env python3
"""Eindbeeld regisseur-61: zoals eindbeeld56_r2.py (labels zonder getallen), maar de prijs van de introweek:
sticker "$12" met een doorgestreepte "$19" en een regel "Intro price until Sun 6 Dec" (besluiten 3 dec 19:21:
INTRO12 t/m zo 6 dec 23:59 NL; dortus.com/yt/ toont "$12 once until Sun 6 Dec"). Alleen plaatsen t/m zo 6 dec.
    python3 eindbeeld61.py <uit.jpg>"""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

R = "/home/claude/dortus-hq"
BRON = R + "/ontwerp/shorts-eindbeeld/beelden/eindbeeld-pro-r1-1080x1920.jpg"
POP = R + "/commercie/filmpjes/regisseur-31/fonts/Poppins-ExtraBold.ttf"
INTER = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
CREME = (255, 246, 230)

# pilvormige labels: (x0, y0, x1, y1) van de buitenrand, nieuwe tekst
LABELS = [
    ((116, 725, 340, 770), "Neck ball"),
    ((753, 939, 955, 991), "Elbow hinge"),
    ((650, 1034, 801, 1080), "Hip ball"),
    ((647, 1164, 849, 1216), "Knee hinge"),
]

im = Image.open(BRON).convert("RGB")
a = np.array(im)


def vul_pil(x0, y0, x1, y1, rand=4):
    """Binnenkant van het label overschilderen met de kleur van een tekstvrije rij vlak onder de rand, per kolom."""
    h = y1 - y0
    m = Image.new("L", im.size, 0)
    ImageDraw.Draw(m).rounded_rectangle((x0 + rand, y0 + rand, x1 - rand, y1 - rand), radius=(h - 2 * rand) // 2, fill=255)
    m = np.array(m) > 0
    rij = np.median(a[y0 + 6:y0 + 9, :, :], axis=0).astype(np.uint8)  # (W, 3)
    ys, xs = np.nonzero(m)
    # bij de ronde uiteinden snijdt rij y0+6 door de rand: daar de kleur van de eerste kolom met een rechte rand
    a[ys, xs] = rij[np.clip(xs, x0 + h // 2, x1 - h // 2)]


for (x0, y0, x1, y1), _ in LABELS:
    vul_pil(x0, y0, x1, y1)
im = Image.fromarray(a)
d = ImageDraw.Draw(im)
f = ImageFont.truetype(INTER, 28)
for (x0, y0, x1, y1), t in LABELS:
    bb = d.textbbox((0, 0), t, font=f)
    w, h = bb[2] - bb[0], bb[3] - bb[1]
    tx = x0 + 18  # zelfde linkermarge als het origineel
    ty = (y0 + y1) / 2 - h / 2 - bb[1]
    d.text((tx, ty), t, font=f, fill=CREME)

# knie-inzet: kastje "135°" wordt "stop" (zelfde kastje, zelfde goudgrijze kleur)
kx0, ky0, kx1, ky1 = 78, 1185, 178, 1228
kast = tuple(int(v) for v in np.median(np.array(im)[ky0 + 3:ky0 + 6, kx0 + 10:kx1 - 10].reshape(-1, 3), axis=0))
d.rounded_rectangle((kx0, ky0, kx1, ky1), radius=9, fill=kast)
fk = ImageFont.truetype(INTER, 30)
bb = d.textbbox((0, 0), "stop", font=fk)
d.text(((kx0 + kx1) / 2 - (bb[2] - bb[0]) / 2 - bb[0], (ky0 + ky1) / 2 - (bb[3] - bb[1]) / 2 - bb[1]), "stop",
       font=fk, fill=(176, 142, 100))

# prijssticker: $12 groot, $19 klein doorgestreept erboven
st = Image.new("RGBA", (240, 176), (0, 0, 0, 0))
ds = ImageDraw.Draw(st)
ds.rounded_rectangle((6, 6, 234, 170), radius=28, fill=(255, 214, 64, 255), outline=(20, 14, 30, 255), width=6)
fo = ImageFont.truetype(POP, 40)
w = ds.textlength("$19", font=fo)
ds.text(((240 - w) / 2, 12), "$19", font=fo, fill=(90, 70, 60, 255))
ds.line(((240 - w) / 2 - 6, 40, (240 + w) / 2 + 6, 34), fill=(200, 40, 40, 255), width=6)
fp = ImageFont.truetype(POP, 92)
w = ds.textlength("$12", font=fp)
ds.text(((240 - w) / 2, 44), "$12", font=fp, fill=(22, 16, 34, 255))
st = st.rotate(-6, resample=Image.BICUBIC, expand=True)
# oude $19-sticker zat op (748, 330); eerst die plek leegschilderen met de achtergrond links ervan
a = np.array(im)
y0, y1 = 300, 500
for y in range(y0, y1):
    a[y, 740:1080] = a[y, 1070]
im = Image.fromarray(a)
d = ImageDraw.Draw(im)
im.paste(st, (744, 300), st)
d = ImageDraw.Draw(im)
fr = ImageFont.truetype(POP, 38)
t = "INTRO PRICE UNTIL SUN 6 DEC"
w = d.textlength(t, font=fr)
d.text(((1080 - w) / 2, 553), t, font=fr, fill=(255, 214, 64))
im.save(sys.argv[1], quality=94)
