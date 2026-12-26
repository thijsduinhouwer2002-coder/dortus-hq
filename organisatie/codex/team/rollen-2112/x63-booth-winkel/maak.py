"""X63: winkelplaatje en kopbeeld voor dortus.booth.pm, alleen Pillow, uit bestaande renders.
python maak.py <assets-map> <x46g/site/touch> <winkelset-2212> <uitmap> [kijkblad.png]"""
import sys, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
A, T, W, U = sys.argv[1:5]
NACHT, WIT, GOUD, LILA = (29, 20, 38), (255, 255, 255), (255, 178, 46), (178, 160, 255)
def F(g, w=800):
    f = ImageFont.truetype(f"{W}/letters/NotoSansJP.ttf", g); f.set_variation_by_axes([w]); return f
def vul(i, x0, y0, x1, maat):
    h = round((x1 - x0) * maat[1] / maat[0]); assert 0 <= y0 and y0 + h <= i.height and x1 <= i.width, (y0 + h, i.size)
    return i.crop((x0, y0, x1, y0 + h)).resize(maat, Image.LANCZOS)
def klein(d, x, y, t, an): d.text((x, y), t, font=F(19, 600), fill=WIT, anchor=an, stroke_width=3, stroke_fill=NACHT)

# Winkelplaatje: deur-D van dortus.com. BOOTH snijdt rond; 400 px breed is het maximum.
i = Image.open(f"{A}/dortus-door-512.png").convert("RGB").resize((400, 400), Image.LANCZOS); i.save(f"{U}/icoon.png", optimize=True)

# Kopbeeld 1500 x 500
K = Image.new("RGB", (1500, 500), NACHT); d = ImageDraw.Draw(K)
hf = Image.open(f"{T}/high-five.jpg").convert("RGB"); K.paste(vul(hf, 226, 0, 936, (564, 500)), (0, 0))
r = Image.open(f"{W}/renders/3-800x1000.png").convert("RGB"); K.paste(vul(r, 186, 78, 644, (250, 500)), (980, 0))
o = Image.open(f"{W}/renders/1-1200x1200.png").convert("RGB"); K.paste(vul(o, 352, 90, 850, (266, 500)), (1234, 0))
x = 772; m = Image.open(f"{A}/dortus-door-512.png").convert("RGB").crop((90, 60, 436, 452)).resize((67, 76), Image.LANCZOS)
K.paste(m, (x - 118, 52)); d.text((x - 40, 88), "Dortus", font=F(48), fill=WIT, anchor="lm")
d.text((x + 10, 206), "うちの子を、", font=F(66), fill=WIT, anchor="mm"); d.text((x + 10, 296), "動かそう。", font=F(66), fill=GOUD, anchor="mm")
d.text((x, 408), "Blenderアドオン", font=F(44), fill=LILA, anchor="mm")
klein(d, 10, 490, "3Dレンダー・笑顔と目線はあとから追加", "ls"); klein(d, 1490, 490, "3Dレンダー", "rs")
K.save(f"{U}/kop.jpg", quality=90, optimize=True, progressive=True)
for n in ("icoon.png", "kop.jpg"): print(n, Image.open(f"{U}/{n}").size, os.path.getsize(f"{U}/{n}") // 1024, "kB")

# Kijkblad, niet plaatsen: kop op 1024 en 375 breed, plaatje rond op 96, 40 en 24
if len(sys.argv) > 5:
    q = Image.new("L", (400, 400), 0); ImageDraw.Draw(q).ellipse((0, 0, 399, 399), fill=255); B = Image.new("RGB", (1100, 540), "white"); B.paste(K.resize((1024, 341), Image.LANCZOS), (20, 10)); B.paste(K.resize((375, 125), Image.LANCZOS), (20, 380)); px = 440
    for g in (96, 40, 24): B.paste(i.resize((g, g), Image.LANCZOS), (px, 390), q.resize((g, g), Image.LANCZOS)); px += g + 30
    B.save(sys.argv[5])
