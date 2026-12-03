#!/usr/bin/env python3
"""Eindbeeld regisseur-62: het gekeurde eindbeeld56-r2 ($19, labels zonder getallen), met in de gele pil het korte adres
"dortus.com/yt" in plaats van "LINK IN RELATED VIDEO" (advies Meter in organisatie/meten/wat-werkt.md: het adres in beeld laten staan, want onder een Short is de
link niet aanklikbaar). dortus.com/yt geeft 200 (GEZIEN, curl 4 dec ±00:45 NL).
    python3 eindbeeld62.py <uit.jpg>"""
import sys
from PIL import Image, ImageDraw, ImageFont

R = "/home/claude/dortus-hq"
im = Image.open(R + "/commercie/filmpjes/regisseur-56/eindbeeld56-r2.jpg").convert("RGB")
d = ImageDraw.Draw(im)
POP = R + "/commercie/filmpjes/regisseur-31/fonts/Poppins-ExtraBold.ttf"
# de tekst in de gele pil (±190..890 x 1437..1527) wordt het adres; de pijl eronder wijst nog steeds naar de link
# van de related video boven de titel. Niets onder y 1600: daar ligt de titelbalk van YouTube Shorts.
import numpy as np
a = np.array(im)
geel = tuple(int(v) for v in np.median(a[1450:1455, 300:780].reshape(-1, 3), axis=0))
d.rounded_rectangle((205, 1447, 875, 1517), radius=30, fill=geel)
f2 = ImageFont.truetype(POP, 80)
t = "dortus.com/yt"
bb = d.textbbox((0, 0), t, font=f2)
d.text(((1080 - (bb[2] - bb[0])) / 2 - bb[0], 1482 - (bb[3] - bb[1]) / 2 - bb[1]), t, font=f2, fill=(22, 16, 34))
im.save(sys.argv[1], quality=94)
