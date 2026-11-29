"""Eindbeelden voor Shorts, 1080x1920 (Beeldmaker, 29 nov 2026, issue #513).

python3 eindbeeld.py pro|cuts <uit.jpg>

Pro: uitsnede uit het hoofdbeeld held-knie-r4 (echte Cycles-render, Blender Human Base Meshes, CC0 1.0, door de echte
knop Figure from rig van Pro; bron en licentie in ontwerp/pro-hoofdbeeld-held/).
Cuts: uitsnede uit paard-render.jpg van het hoofdbeeld Click Cuts (echte render, paard in het bouwvolume en de 12 stukken
die de add-on maakte; bron en licentie in ontwerp/cuts-hoofdbeeld/).
Geen AI-beeld, geen foto van een print. Letters: Poppins ExtraBold (OFL 1.1).

Veilige zone Shorts: onderaan ±380 px (titel, kanaal, link naar de gerelateerde video) en rechts ±140 px (knoppen)
worden door YouTube bedekt. Naam en product staan daarboven; de pijl wijst naar de plek van de link.
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

HIER = os.path.dirname(os.path.abspath(__file__))
R = HIER + "/../../.."
FONT = R + "/commercie/filmpjes/regisseur-31/fonts/Poppins-ExtraBold.ttf"
W, H = 1080, 1920
GOUD = (255, 205, 80)
WIT = (255, 255, 255)
LILA = (215, 204, 240)
DONKER = (12, 8, 18)

soort, uit = sys.argv[1], sys.argv[2]


def f(n):
    return ImageFont.truetype(FONT, n)


bg = Image.new("RGB", (W, H))
d = ImageDraw.Draw(bg)
for y in range(H):
    t = y / H
    d.line([(0, y), (W, y)], fill=(int(14 + 14 * t), int(7 + 7 * t), int(26 + 12 * t)))

if soort == "pro":
    bron = Image.open(R + "/ontwerp/pro-hoofdbeeld-held/beelden/held-knie-r4-2400x1200.jpg").convert("RGB")
    # onderschrift van de knie-inzet weg (dat valt in het eindbeeld half buiten de rand): donker vlak, zacht overgevloeid
    vlak = Image.new("L", bron.size, 0)
    ImageDraw.Draw(vlak).rectangle((1060, 1042, 1525, 1200), fill=255)
    bron = Image.composite(Image.new("RGB", bron.size, (20, 10, 30)), bron, vlak.filter(ImageFilter.GaussianBlur(6)))
    snede = bron.crop((1165, 40, 2300, 1170))
    naam1, naam2 = "CLICK JOINTS", "PRO"
    regel = "POSABLE JOINTS FOR 3D PRINTING"
    gloedkleur = (80, 40, 140)
    breedte = 920
else:
    bron = Image.open(R + "/ontwerp/cuts-hoofdbeeld/beelden/paard-render.jpg").convert("RGB")
    snede = bron.crop((1040, 90, 2400, 1110))
    naam1, naam2 = "CLICK", "CUTS"
    regel = "SPLIT BIG MODELS FOR 3D PRINTING"
    gloedkleur = (70, 40, 120)
    # r2 (Daan #514 moet 1): 10% kleiner en iets naar links, zodat de stukken voor x 940 eindigen (knoppen YouTube)
    breedte = 972

s = breedte / snede.width
snede = snede.resize((breedte, int(snede.height * s)), Image.LANCZOS)
SY = 570 if soort == "pro" else 625
SX = (W - breedte) // 2 - 30 if soort == "pro" else -14

# zachte gloed achter het product
gloed = Image.new("L", (W, H), 0)
ImageDraw.Draw(gloed).ellipse((100, SY + 80, 1000, SY + snede.height - 40), fill=110)
bg = Image.composite(Image.new("RGB", (W, H), gloedkleur), bg, gloed.filter(ImageFilter.GaussianBlur(150)))

# uitsnede met zachte randen
m = Image.new("L", snede.size, 0)
rand = 90
ImageDraw.Draw(m).rounded_rectangle((rand, rand, snede.width - rand, snede.height - rand), radius=60, fill=255)
m = m.filter(ImageFilter.GaussianBlur(55))
bg.paste(snede, (SX, SY), m)
d = ImageDraw.Draw(bg)


def midden(tekst, y, n, kleur, stroke=8):
    ft = f(n)
    tb = d.textbbox((0, 0), tekst, font=ft, stroke_width=stroke)
    x = (W - (tb[2] - tb[0])) // 2 - tb[0]
    d.text((x, y - tb[1]), tekst, font=ft, fill=kleur, stroke_width=stroke, stroke_fill=DONKER)
    return tb[3] - tb[1]


def passend(tekst, maxb, n):
    while d.textbbox((0, 0), tekst, font=f(n), stroke_width=8)[2] > maxb:
        n -= 4
    return n


y = 120
y += midden("BLENDER ADD-ON", y, 44, LILA, 0) + 34
n1 = passend(naam1, 980, 170)
y += midden(naam1, y, n1, WIT) + 14
y += midden(naam2, y, passend(naam2, 980, 190) if soort == "cuts" else 190, GOUD) + 26
midden(regel, y, passend(regel, 940, 46), WIT, 0)

# onderaan: verwijzing naar de link (boven de balk van YouTube)
ft = f(54)
t = "LINK IN RELATED VIDEO"
tb = d.textbbox((0, 0), t, font=ft)
tw, th = tb[2] - tb[0], tb[3] - tb[1]
py = 1440
v = ((W - tw) // 2 - 40, py, (W + tw) // 2 + 40, py + th + 44)
d.rounded_rectangle((v[0] - 5, v[1] - 5, v[2] + 5, v[3] + 5), radius=44, fill=WIT)
d.rounded_rectangle(v, radius=40, fill=GOUD)
d.text(((W - tw) // 2 - tb[0], py + 22 - tb[1]), t, font=ft, fill=DONKER)
if soort == "pro":
    # pijl naar beneden (r1, gekeurd)
    ax, ay = W // 2, v[3] + 30
    d.polygon([(ax - 46, ay), (ax + 46, ay), (ax, ay + 50)], fill=GOUD)
else:
    # r2 (Daan #514 kan 2): korte pijl schuin naar linksonder, naar de link; blijft boven y 1580
    ax, ay = v[0] + 40, v[3] + 14
    d.polygon([(ax + 10, ay), (ax + 56, ay), (ax - 6, ay + 52)], fill=GOUD)

bg.save(uit, quality=92)
bg.resize((270, 480), Image.LANCZOS).save(uit.replace(".jpg", "-270.jpg"), quality=92)
print("klaar", uit)
