"""Plakt beelden naast elkaar. python blad.py <uit.jpg> <maat> <naam=map/voorvoegsel> ...   Per regel: dicht, half, open, dichtbij."""
import os, sys
from PIL import Image, ImageDraw
uit, maat = sys.argv[1], int(sys.argv[2])
rijen = [a.split("=", 1) for a in sys.argv[3:]]
soort = ("origineel",) if os.path.exists(rijen[0][1] + "-origineel.jpg") else ("dicht", "half", "open", "dichtbij")
per = 6 if len(soort) == 1 else 1
b = Image.new("RGB", (maat * max(per, len(soort)), -(-len(rijen) // per) * (maat + 18)), "white")
t = ImageDraw.Draw(b)
for i, (naam, voor) in enumerate(rijen):
    y, x0 = i // per * (maat + 18), i % per * maat
    t.text((x0 + 4, y + 3), naam, fill="black")
    for k, s in enumerate(soort):
        f = voor + "-" + s + ".jpg"
        if not os.path.exists(f):
            f = voor + "-geenrits.jpg" if k == 0 else ""
        if os.path.exists(f):
            b.paste(Image.open(f).resize((maat, maat)), (x0 + k * maat, y + 18))
b.save(uit, quality=88)
