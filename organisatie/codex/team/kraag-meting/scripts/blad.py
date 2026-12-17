import sys, os
from PIL import Image, ImageDraw, ImageFont
uit, naam, rijen = sys.argv[1], sys.argv[2], sys.argv[3:]   # rij = "Label=pad1,pad2,..."
f = ImageFont.truetype("arial.ttf", 22)
rs = [(r.split("=")[0], r.split("=")[1].split(",")) for r in rijen]
S = 420; kol = max(len(p) for _, p in rs)
im = Image.new("RGB", (kol * S, len(rs) * (S + 34)), "white"); d = ImageDraw.Draw(im)
for i, (lab, ps) in enumerate(rs):
    for j, p in enumerate(ps):
        if os.path.exists(p):
            im.paste(Image.open(p).convert("RGB").crop(tuple(int(x) for x in os.environ.get("CROP", "230,90,630,490").split(","))).resize((S, S)), (j * S, i * (S + 34) + 34))
        else:
            d.text((j * S + 10, i * (S + 34) + 120), "ontbreekt", fill="red", font=f)
        d.text((j * S + 8, i * (S + 34) + 6), lab.split("|")[j] if "|" in lab else lab, fill="black", font=f)
im.save(naam, quality=88); print(naam, im.size)
