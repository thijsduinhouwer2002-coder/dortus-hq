# Voor/na-blad: per rij een kit (oud | nieuw), kolommen voor, achter, schuin. Uit renders van render.py.
import sys, os
from PIL import Image, ImageDraw, ImageFont
B = "C:/Users/thijs/dortus-lokaal/kits-eg-2026-12-17/beelden"; uit = sys.argv[1]; rijen = sys.argv[2:]  # rij = label=set1,set2
f = ImageFont.truetype("arial.ttf", 24); S = 450; K = ("voor", "achter", "schuin")
rs = [(r.split("=")[0], r.split("=")[1].split(",")) for r in rijen]
im = Image.new("RGB", (len(K) * 2 * S, len(rs) * (S + 40)), "white"); d = ImageDraw.Draw(im)
for i, (lab, sets) in enumerate(rs):
    for j, s in enumerate(sets):
        for k, kant in enumerate(K):
            x = (j * len(K) + k) * S; y = i * (S + 40)
            p = f"{B}/{s}-{kant}.png"
            if os.path.exists(p): im.paste(Image.open(p).convert("RGB").resize((S, S)), (x, y + 40))
            d.text((x + 8, y + 8), f"{s} " + {"voor": "achterkant", "achter": "voorkant", "schuin": "schuin achter"}[kant], fill="black", font=f)
im.save(uit, quality=88); print(uit, im.size)
