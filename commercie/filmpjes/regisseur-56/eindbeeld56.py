#!/usr/bin/env python3
"""Eindbeeld Pro-Short met prijs (hoofdchat 3 dec 07:55: eindbeeld "Click Joints Pro, $19").
Het gekeurde eindbeeld van de Beeldmaker (ontwerp/shorts-eindbeeld, Daan ja 8 #514) met een gele prijssticker "$19"
rechts naast PRO (buiten de knoppenkolom en de onderste zone van YouTube).
    python3 eindbeeld56.py <uit.jpg>"""
import sys
from PIL import Image, ImageDraw, ImageFont

BRON = "/home/claude/dortus-hq/ontwerp/shorts-eindbeeld/beelden/eindbeeld-pro-r1-1080x1920.jpg"
F = "/home/claude/dortus-hq/commercie/filmpjes/regisseur-31/fonts/Poppins-ExtraBold.ttf"
im = Image.open(BRON).convert("RGB")
st = Image.new("RGBA", (220, 136), (0, 0, 0, 0))
d = ImageDraw.Draw(st)
d.rounded_rectangle((6, 6, 214, 130), radius=28, fill=(255, 214, 64, 255), outline=(20, 14, 30, 255), width=6)
f = ImageFont.truetype(F, 82)
w = d.textlength("$19", font=f)
d.text(((220 - w) / 2, 10), "$19", font=f, fill=(22, 16, 34, 255))
st = st.rotate(-6, resample=Image.BICUBIC, expand=True)
im.paste(st, (748, 330), st)
im.save(sys.argv[1], quality=94)
