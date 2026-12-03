#!/usr/bin/env python3
"""Eindbeeld Pro-Short r2 (Daan #796 moet 1): de getallen uit het eindbeeld weg, zodat het nooit botst met de film
of met een nieuwe versie (de render komt uit 1.2.9: elleboog en knie 0-135; nu elleboog 0-140, knie 0-120).
Labels worden "Neck ball", "Elbow hinge", "Hip ball", "Knee hinge"; in de knie-inzet wordt "135°" "stop" (de boog
toont de stop, het getal niet meer). Daarna de gele prijssticker zoals eindbeeld56.py.
    python3 eindbeeld56_r2.py <uit.jpg>"""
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

# prijssticker (gelijk aan eindbeeld56.py)
st = Image.new("RGBA", (220, 136), (0, 0, 0, 0))
ds = ImageDraw.Draw(st)
ds.rounded_rectangle((6, 6, 214, 130), radius=28, fill=(255, 214, 64, 255), outline=(20, 14, 30, 255), width=6)
fp = ImageFont.truetype(POP, 82)
w = ds.textlength("$19", font=fp)
ds.text(((220 - w) / 2, 10), "$19", font=fp, fill=(22, 16, 34, 255))
st = st.rotate(-6, resample=Image.BICUBIC, expand=True)
im.paste(st, (748, 330), st)
im.save(sys.argv[1], quality=94)
