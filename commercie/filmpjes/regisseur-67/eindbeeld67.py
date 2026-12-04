#!/usr/bin/env python3
"""Eindbeeld regisseur-67 (#864): kop, prijs en adres-pil van het gekeurde eindbeeld62, maar in het midden de echte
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

# avatar uit de opname: weergave links (0..687 breed), figuur zelf uitsnijden op alles wat niet de grijze achtergrond is
src = Image.open(sys.argv[1]).convert("RGB")
s = np.array(src)[70:1920, 0:687].astype(int)
bg = np.median(s[10:60, 10:60].reshape(-1, 3), axis=0)
mask = (np.abs(s - bg).sum(axis=2) > 40)
# dunne lijnen (vloerraster, rode en groene as, muis) eruit: eerst krimpen, dan weer groeien
mi = Image.fromarray((mask * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(7)).filter(ImageFilter.MaxFilter(7))
mask = np.array(mi) > 127
# alleen het grootste blok rond het midden: rijen/kolommen met genoeg figuurpixels
rij = mask.sum(axis=1) > 6
kol = mask.sum(axis=0) > 6
ry = np.where(rij)[0]; kx = np.where(kol)[0]
y0, y1, x0, x1 = ry.min(), ry.max(), kx.min(), kx.max()
fig = Image.fromarray(s[y0:y1, x0:x1].astype(np.uint8))
m = Image.fromarray((mask[y0:y1, x0:x1] * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(1.2))
h = Y1 - Y0 - 120
sc = h / fig.height
fig = fig.resize((int(fig.width * sc), h), Image.LANCZOS)
m = m.resize(fig.size, Image.LANCZOS)
fx = (1080 - fig.width) // 2
basis.paste(fig, (fx, Y0 + 20), m)

d = ImageDraw.Draw(basis)
f = ImageFont.truetype(POP, 40)
labels = ["Shoulder ball", "Elbow hinge", "Knee hinge"]
gaps = 24
ws = [d.textbbox((0, 0), t, font=f)[2] + 48 for t in labels]
x = (1080 - (sum(ws) + gaps * 2)) // 2
y = Y1 - 86
for t, w in zip(labels, ws):
    d.rounded_rectangle((x, y, x + w, y + 64), radius=32, fill=(255, 255, 255))
    bb = d.textbbox((0, 0), t, font=f)
    d.text((x + 24 - bb[0], y + 32 - (bb[3] - bb[1]) / 2 - bb[1]), t, font=f, fill=(22, 16, 34))
    x += w + gaps
basis.save(sys.argv[2], quality=94)
