#!/usr/bin/env python3
"""Eindbeeld regisseur-67 stemversie (za 5 dec, Pro 1.2.15: ook Hip hinge; kaart uit het laatste beeld). Was: (#864): kop, prijs en adres-pil van het gekeurde eindbeeld62, maar in het midden de echte
gekleurde VRoid-avatar uit de eigen opname (laatste beeld van de weergave) met de drie gewrichten die Pro bij deze
avatar echt maakt: Shoulder ball, Elbow hinge, Knee hinge (geen Neck ball of Hip ball: die slaat Pro hier over).
    python3 eindbeeld67.py <laatste_opnamebeeld.png> <uit.jpg>"""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

R = "/home/claude/dortus-hq"
POP = R + "/commercie/filmpjes/regisseur-31/fonts/Poppins-ExtraBold.ttf"
basis = Image.open(R + "/commercie/filmpjes/regisseur-62/eindbeeld62.jpg").convert("RGB").resize((1080, 1920))
a = np.array(basis)
Y0, Y1 = 560, 1425                        # band met het oude figuur (Neck ball, Hip ball)
achter = tuple(int(v) for v in np.median(a[Y0:Y0 + 20, 20:60].reshape(-1, 3), axis=0))
onder = tuple(int(v) for v in np.median(a[Y1 - 20:Y1, 20:60].reshape(-1, 3), axis=0))
band = np.zeros((Y1 - Y0, 1080, 3), np.float32)
for i in range(Y1 - Y0):
    e = i / (Y1 - Y0 - 1)
    band[i, :] = np.array(achter) * (1 - e) + np.array(onder) * e
basis.paste(Image.fromarray(band.astype(np.uint8)), (0, Y0))

# stemversie (za 5 dec): geen uitsnede van het figuur (gaf losse stukjes), maar een nette kaart uit het echte laatste beeld
src = Image.open(sys.argv[1]).convert("RGB")
s = np.array(src).astype(int)
bg = np.median(s[300:400, 20:120].reshape(-1, 3), axis=0)
mask = (np.abs(s - bg).sum(axis=2) > 60)
mask[:150] = False
mask[:, 960:] = False      # navigatieknoppen rechts
mask[1850:] = False
mi = Image.fromarray((mask * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(9)).filter(ImageFilter.MaxFilter(9))
mask = np.array(mi) > 127
ry = np.where(mask.sum(axis=1) > 8)[0]; kx = np.where(mask.sum(axis=0) > 8)[0]
cy, cx = (ry.min() + ry.max()) / 2, (kx.min() + kx.max()) / 2
hh = min((ry.max() - ry.min()) * 1.1, 1300)
kh = Y1 - Y0 - 130
kw = int(kh * 0.78)
ww = hh * kw / kh
cx = min(max(cx, ww / 2), 1080 - ww / 2)
kaart = src.crop((int(cx - ww / 2), int(cy - hh / 2), int(cx + ww / 2), int(cy + hh / 2))).resize((kw, kh), Image.LANCZOS)
rm = Image.new("L", (kw, kh), 0)
ImageDraw.Draw(rm).rounded_rectangle((0, 0, kw - 1, kh - 1), radius=36, fill=255)
basis.paste(kaart, ((1080 - kw) // 2, Y0 + 14), rm)

d = ImageDraw.Draw(basis)
f = ImageFont.truetype(POP, 33)
labels = ["Shoulder ball", "Elbow hinge", "Hip hinge", "Knee hinge"]
gaps = 14
ws = [d.textbbox((0, 0), t, font=f)[2] + 40 for t in labels]
x = (1080 - (sum(ws) + gaps * (len(labels) - 1))) // 2
y = Y1 - 92
for t, w in zip(labels, ws):
    d.rounded_rectangle((x, y, x + w, y + 64), radius=32, fill=(255, 255, 255))
    bb = d.textbbox((0, 0), t, font=f)
    d.text((x + 20 - bb[0], y + 32 - (bb[3] - bb[1]) / 2 - bb[1]), t, font=f, fill=(22, 16, 34))
    x += w + gaps
basis.save(sys.argv[2], quality=94)
