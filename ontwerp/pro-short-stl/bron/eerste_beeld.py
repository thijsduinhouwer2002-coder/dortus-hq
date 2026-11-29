"""Eerste beeld Short Click Joints Pro 'STL zonder rig', 1080x1920 (Beeldmaker, 29 nov 2026, issue #477).

python3 eerste_beeld.py <knight-render.png> <knight-render.json> <scherm.jpg> <uit.jpg> [variant]

- knight-render.png: echte Cycles-render (render_knight.py): de Knight-STL (Quaternius, CC0 1.0) met de echte knoppen
  Knee en Elbow van Click Joints Pro, knie en elleboog gebogen met de pose van de add-on, nieuwe delen turquoise.
- scherm.png: beeld op 24 s uit de proeffilm regisseur-34 (pro-stl.mp4, echte Blender 5.3.0, release regisseur-34-proef);
  daaruit alleen de knoppen van Figure joints, pixel voor pixel.
Geen AI-beeld, geen foto van een print. Letters: Poppins ExtraBold (OFL 1.1).
"""
import json
import os
import sys

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

HIER = os.path.dirname(os.path.abspath(__file__))
FONT = HIER + "/../../../commercie/filmpjes/regisseur-31/fonts/Poppins-ExtraBold.ttf"
W, H = 1080, 1920
GOUD = (255, 205, 80)
TURK = (46, 196, 182)
render_p, json_p, scherm_p, uit = sys.argv[1:5]
variant = sys.argv[5] if len(sys.argv) > 5 else "a"
KOP = {"a": ("NO RIG?", "ADD JOINTS"), "b": ("ANY STL", "GETS JOINTS")}[variant]


def f(n):
    return ImageFont.truetype(FONT, n)


bg = Image.new("RGB", (W, H))
d = ImageDraw.Draw(bg)
for y in range(H):
    t = y / H
    d.line([(0, y), (W, y)], fill=(int(24 + 12 * t), int(16 + 6 * t), int(36 + 10 * t)))
# zachte gloed achter de figuur
gloed = Image.new("L", (W, H), 0)
ImageDraw.Draw(gloed).ellipse((90, 520, 990, 1420), fill=90)
gloed = gloed.filter(ImageFilter.GaussianBlur(160))
bg = Image.composite(Image.new("RGB", (W, H), (90, 60, 130)), bg, gloed)

# figuur: uitsnede op de alfarand, groot in het midden
r = Image.open(render_p).convert("RGBA")
info = json.load(open(json_p))
bb = r.getbbox()
fig = r.crop(bb)
schaal = min(980 / fig.width, 1000 / fig.height)
fig = fig.resize((int(fig.width * schaal), int(fig.height * schaal)), Image.LANCZOS)
fx, fy = (W - fig.width) // 2 + 20, 450
schaduw = Image.new("L", (W, H), 0)
ImageDraw.Draw(schaduw).ellipse((fx + fig.width * 0.2, fy + fig.height - 30, fx + fig.width * 0.8, fy + fig.height + 30), fill=120)
bg = Image.composite(Image.new("RGB", (W, H), (8, 5, 12)), bg, schaduw.filter(ImageFilter.GaussianBlur(25)))
bg.paste(fig, (fx, fy), fig)


def scherm(pt):
    return int(fx + (pt[0] - bb[0]) * schaal), int(fy + (pt[1] - bb[1]) * schaal)


d = ImageDraw.Draw(bg)
pts = info["schermpunten"]
knie = scherm(next(v for k, v in pts.items() if info["pose"][k][1][2] < 100))
elle = scherm(next(v for k, v in pts.items() if info["pose"][k][1][2] >= 100))
# de knie zelf zit achter het andere been: de stip gaat op het begin van het zichtbare turquoise onderbeen (op het oog, GOK)
KNIE_STIP = os.environ.get("KNIE_STIP")
if KNIE_STIP:
    knie = tuple(int(v) for v in KNIE_STIP.split(","))
ELLE_STIP = os.environ.get("ELLE_STIP")
if ELLE_STIP:
    elle = tuple(int(v) for v in ELLE_STIP.split(","))


def pil(tekst, punt, kant, dy):
    """Label met lijn naar het scharnier: kant -1 = links ervan, 1 = rechts."""
    ft = f(54)
    tb = d.textbbox((0, 0), tekst, font=ft)
    tw, th = tb[2] - tb[0], tb[3] - tb[1]
    bx = 60 if kant < 0 else W - 60 - tw - 56
    by = punt[1] + dy - th // 2 - 22
    vak = (bx, by, bx + tw + 56, by + th + 44)
    lx = vak[2] if kant < 0 else vak[0]
    d.line([(lx, (vak[1] + vak[3]) // 2), punt], fill=TURK, width=6)
    d.ellipse((punt[0] - 16, punt[1] - 16, punt[0] + 16, punt[1] + 16), fill=TURK, outline=(255, 255, 255), width=5)
    d.rounded_rectangle(vak, radius=34, fill=TURK)
    d.text((bx + 28 - tb[0], by + 22 - tb[1]), tekst, font=ft, fill=(10, 20, 24))


pil("ELBOW", elle, 1 if elle[0] < W / 2 else -1, -120)
pil("KNEE", knie, 1 if knie[0] < W / 2 else -1, 60)

# kop, 2 regels
def midden(tekst, y, n, kleur):
    ft = f(n)
    tb = d.textbbox((0, 0), tekst, font=ft, stroke_width=8)
    x = (W - (tb[2] - tb[0])) // 2 - tb[0]
    d.text((x, y - tb[1]), tekst, font=ft, fill=kleur, stroke_width=8, stroke_fill=(12, 8, 18))
    return tb[3] - tb[1]


h1 = midden(KOP[0], 120, 150, (255, 255, 255))
midden(KOP[1], 120 + h1 + 20, 150, GOUD)

# echt paneel Figure joints uit de proeffilm (pixel voor pixel), onderaan
sch = Image.open(scherm_p).convert("RGB")
paneel = sch.crop((636, 1702, 1012, 1862))
pw = 700
paneel = paneel.resize((pw, int(paneel.height * pw / paneel.width)), Image.LANCZOS)
py = H - paneel.height - 90
rand = Image.new("RGB", (pw + 12, paneel.height + 12), TURK)
masker = Image.new("L", rand.size, 0)
ImageDraw.Draw(masker).rounded_rectangle((0, 0, rand.width - 1, rand.height - 1), radius=22, fill=255)
bg.paste(rand, ((W - rand.width) // 2, py - 6), masker)
m2 = Image.new("L", paneel.size, 0)
ImageDraw.Draw(m2).rounded_rectangle((0, 0, pw - 1, paneel.height - 1), radius=18, fill=255)
bg.paste(paneel, ((W - pw) // 2, py), m2)
ft = f(40)
t = "BLENDER ADD-ON"
tb = d.textbbox((0, 0), t, font=ft)
d.text(((W - (tb[2] - tb[0])) // 2 - tb[0], py + paneel.height + 26 - tb[1]), t, font=ft, fill=(220, 210, 240))

bg = ImageEnhance.Contrast(bg).enhance(1.03)
bg.save(uit, quality=92)
klein = bg.resize((168, 299), Image.LANCZOS)
klein.save(uit.replace(".jpg", "-168.jpg"), quality=92)
print("klaar", uit, "knie", knie, "elleboog", elle)
