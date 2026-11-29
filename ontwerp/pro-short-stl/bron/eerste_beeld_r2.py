"""Eerste beeld r2 Short Click Joints Pro 'STL zonder rig', 1080x1920 (Beeldmaker, 29 nov 2026, issue #477, punten Daan #482).

python3 eerste_beeld_r2.py <figuur.png> <figuur.json> <elleboog.png> <scherm.png> <uit.jpg>

- figuur.png: echte Cycles-render (render_knight_r2.py), Knight-STL (Quaternius, CC0 1.0) driekwart van voren, met de
  echte knoppen Knee en Elbow (Elbow in beide armen), knie en ellebogen gebogen met de pose van de add-on.
- elleboog.png: dezelfde render van dichtbij, elleboog met de echte schakelaar Exploded view: de vork en de lip met pen die
  Pro in de mesh snijdt (echte geometrie, niet getekend).
- scherm.png: beeld op 24 s uit de proeffilm regisseur-34; daaruit alleen de knoppen van Figure joints, pixel voor pixel.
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
WIT = (255, 255, 255)
fig_p, json_p, el_p, scherm_p, uit = sys.argv[1:6]
UITSNEDE = tuple(int(v) for v in os.environ.get("EB_UITSNEDE", "400,320,840,760").split(","))
CX, CY, CR = [int(v) for v in os.environ.get("EB_CIRKEL", "290,1020,230").split(",")]


def f(n):
    return ImageFont.truetype(FONT, n)


bg = Image.new("RGB", (W, H))
d = ImageDraw.Draw(bg)
for y in range(H):
    t = y / H
    d.line([(0, y), (W, y)], fill=(int(24 + 12 * t), int(16 + 6 * t), int(36 + 10 * t)))
gloed = Image.new("L", (W, H), 0)
ImageDraw.Draw(gloed).ellipse((200, 480, 1100, 1480), fill=90)
gloed = gloed.filter(ImageFilter.GaussianBlur(160))
bg = Image.composite(Image.new("RGB", (W, H), (90, 60, 130)), bg, gloed)

# figuur rechts van het midden
r = Image.open(fig_p).convert("RGBA")
info = json.load(open(json_p))
bb = r.getbbox()
fig = r.crop(bb)
schaal = min(640 / fig.width, 1040 / fig.height)
fig = fig.resize((int(fig.width * schaal), int(fig.height * schaal)), Image.LANCZOS)
fx, fy = W - fig.width - 50, 450
schaduw = Image.new("L", (W, H), 0)
ImageDraw.Draw(schaduw).ellipse((fx + fig.width * 0.2, fy + fig.height - 30, fx + fig.width * 0.8, fy + fig.height + 30), fill=120)
bg = Image.composite(Image.new("RGB", (W, H), (8, 5, 12)), bg, schaduw.filter(ImageFilter.GaussianBlur(25)))
bg.paste(fig, (fx, fy), fig)


def scherm(pt):
    return int(fx + (pt[0] - bb[0]) * schaal), int(fy + (pt[1] - bb[1]) * schaal)


d = ImageDraw.Draw(bg)
pose = info["pose"]
pts = info["schermpunten"]
elle_naam = next(k for k in pose if pose[k][1][2] >= 100)   # eerste elleboog: die staat in de uitvergroting
elle = scherm(pts[elle_naam])
knie = scherm(next(v for k, v in pts.items() if pose[k][1][2] < 100))
if os.environ.get("KNIE_STIP"):
    knie = tuple(int(v) for v in os.environ["KNIE_STIP"].split(","))

# uitvergroting elleboog: echte render, rond, gouden rand, lijn naar de elleboog
el = Image.open(el_p).convert("RGBA").crop(UITSNEDE).resize((2 * CR, 2 * CR), Image.LANCZOS)
schijf = Image.new("RGBA", (2 * CR, 2 * CR), (34, 22, 50, 255))
schijf.alpha_composite(el)
m = Image.new("L", schijf.size, 0)
ImageDraw.Draw(m).ellipse((0, 0, 2 * CR - 1, 2 * CR - 1), fill=255)
d.line([elle, (CX, CY)], fill=GOUD, width=7)
d.ellipse((CX - CR - 10, CY - CR - 10, CX + CR + 10, CY + CR + 10), fill=GOUD)
bg.paste(schijf, (CX - CR, CY - CR), m)
d.ellipse((elle[0] - 18, elle[1] - 18, elle[0] + 18, elle[1] + 18), fill=GOUD, outline=WIT, width=5)


def vak(tekst, x, y, n, kleur, tkleur=(10, 20, 24), mid=True):
    ft = f(n)
    tb = d.textbbox((0, 0), tekst, font=ft)
    tw, th = tb[2] - tb[0], tb[3] - tb[1]
    bx = x - (tw + 56) // 2 if mid else x
    v = (bx, y, bx + tw + 56, y + th + 40)
    d.rounded_rectangle((v[0] - 5, v[1] - 5, v[2] + 5, v[3] + 5), radius=36, fill=WIT)
    d.rounded_rectangle(v, radius=32, fill=kleur)
    d.text((bx + 28 - tb[0], y + 20 - tb[1]), tekst, font=ft, fill=tkleur)
    return v


vak(os.environ.get("EB_EL_LABEL", "ELBOW HINGE"), CX, CY + CR + 34, 50, GOUD)
# knie: label met lijn
ft = f(50)
KX, KY = [int(c) for c in os.environ.get("EB_KNIE_VAK", "560,1405").split(",")]
v = vak("KNEE", KX, KY, 50, TURK, mid=False)
d.line([(v[2] - 30, v[1] - 5), knie], fill=TURK, width=6)
d.ellipse((knie[0] - 16, knie[1] - 16, knie[0] + 16, knie[1] + 16), fill=TURK, outline=WIT, width=5)


def midden(tekst, y, n, kleur):
    ft = f(n)
    tb = d.textbbox((0, 0), tekst, font=ft, stroke_width=8)
    x = (W - (tb[2] - tb[0])) // 2 - tb[0]
    d.text((x, y - tb[1]), tekst, font=ft, fill=kleur, stroke_width=8, stroke_fill=(12, 8, 18))
    return tb[3] - tb[1]


h1 = midden("NO RIG?", 110, 150, WIT)
midden("ADD JOINTS", 110 + h1 + 20, 150, GOUD)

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
bg.resize((168, 299), Image.LANCZOS).save(uit.replace(".jpg", "-168.jpg"), quality=92)
print("klaar", uit, "knie", knie, "elleboog", elle)
