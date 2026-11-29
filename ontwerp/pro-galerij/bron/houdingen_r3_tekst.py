"""Houdingen r3 (#546, Daan #548 moet 1 en 2): alleen tekst en opmaak, geen nieuwe render.

Moet 1: het kaartje Kneel zei "elbows 125°", maar de json zegt links 125°, rechts 110°. Nu "elbows 110°/125°".
Moet 2: de 1920x1080 had boven ±160 px leeg en onder ±15 px; nu staat de inhoud midden, met gelijke ruimte boven en onder.

De ruwe renders van r2 staan niet in de repo, dus dit script werkt op houdingen-r2-2400x1200.jpg zelf: het oude kaartje
(vulling (18,11,24) met dekking 215/255) wordt teruggerekend naar de achtergrond, de plekken van de oude letters en rand
worden ingevuld (OpenCV inpaint), en daarop tekent kaartje() uit houdingen.py het nieuwe kaartje, breder dan het oude,
zodat alles van het oude eronder valt. Graden uit beelden/houdingen-kneel.json (GEZIEN).

    python3 houdingen_r3_tekst.py <beelden-map> <fontmap met Bricolage.ttf en Inter.ttf>
Uit: houdingen-r3-2400x1200.jpg en houdingen-r3-1920x1080.jpg in de beelden-map.
"""
import json
import os
import sys

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

BEELDEN, FONTS = sys.argv[1:3]
CREME, GOUD = (255, 246, 230), (255, 196, 84)
VUL, DEK = np.array([18, 11, 24], float), 215 / 255


def font(naam, maat, gewicht):
    f = ImageFont.truetype(os.path.join(FONTS, naam), maat)
    try:
        f.set_variation_by_name(gewicht)
    except Exception:  # noqa: BLE001
        pass
    return f


F1, F2 = font("Bricolage.ttf", 46, "ExtraBold"), font("Inter.ttf", 27, "SemiBold")


def maat(kop, regel):
    d = ImageDraw.Draw(Image.new("RGB", (8, 8)))
    return int(max(d.textlength(kop, font=F1), d.textlength(regel, font=F2))) + 64, 104


def kaartje(img, cx, y, kop, regel):
    """Gelijk aan kaartje() in houdingen.py."""
    w, h = maat(kop, regel)
    x = cx - w // 2
    laag = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(laag).rounded_rectangle((x, y, x + w, y + h), 26, fill=(18, 11, 24, 215), outline=GOUD + (255,), width=3)
    img.alpha_composite(laag)
    d = ImageDraw.Draw(img)
    d.text((cx, y + 12), kop, font=F1, fill=CREME, anchor="mt")
    d.text((cx, y + 66), regel, font=F2, fill=GOUD, anchor="mt")


C = json.load(open(os.path.join(BEELDEN, "houdingen-kneel.json")))["pose"]
OUD = f"knees {C['Left knee']:.0f}°  ·  elbows {C['Left elbow']:.0f}°"
lo, hi = sorted((C["Left elbow"], C["Right elbow"]))
knie = f"{C['Left knee']:.0f}°" if C["Left knee"] == C["Right knee"] else f"{min(C['Left knee'], C['Right knee']):.0f}°/{max(C['Left knee'], C['Right knee']):.0f}°"
NIEUW = f"knees {knie}  ·  elbows {lo:.0f}°/{hi:.0f}°" if lo != hi else f"knees {knie}  ·  elbows {lo:.0f}°"
CX, Y = 2000, 1078

src = Image.open(os.path.join(BEELDEN, "houdingen-r2-2400x1200.jpg")).convert("RGB")
a = np.asarray(src).astype(float)

# masker van het oude kaartje: binnen (alleen vulling) en lijnen (rand en letters)
w0, h0 = maat("Kneel", OUD)
x0 = CX - w0 // 2
binnen = Image.new("L", src.size, 0)
ImageDraw.Draw(binnen).rounded_rectangle((x0, Y, x0 + w0, Y + h0), 26, fill=255)
lijn = Image.new("L", src.size, 0)
dl = ImageDraw.Draw(lijn)
dl.rounded_rectangle((x0, Y, x0 + w0, Y + h0), 26, outline=255, width=3)
dl.text((CX, Y + 12), "Kneel", font=F1, fill=255, anchor="mt")
dl.text((CX, Y + 66), OUD, font=F2, fill=255, anchor="mt")
lijn = np.asarray(lijn.filter(ImageFilter.MaxFilter(7))) > 0
binnen = np.asarray(binnen) > 0

# achtergrond terugrekenen waar alleen de vulling lag
terug = a.copy()
alleen = binnen & ~lijn
terug[alleen] = np.clip((a[alleen] - DEK * VUL) / (1 - DEK), 0, 255)
# lijnen en randje net buiten het kaartje invullen uit de buren
gat = (lijn | (binnen & ~alleen)).astype(np.uint8) * 255
bg = cv2.inpaint(terug.astype(np.uint8)[:, :, ::-1], gat, 6, cv2.INPAINT_TELEA)[:, :, ::-1]

img = Image.fromarray(bg).convert("RGBA")
w1, _ = maat("Kneel", NIEUW)
assert w1 >= w0, "nieuw kaartje moet het oude bedekken"
kaartje(img, CX, Y, "Kneel", NIEUW)

rgb = img.convert("RGB")
rgb.save(os.path.join(BEELDEN, "houdingen-r3-2400x1200.jpg"), quality=92)

# 1920x1080: verkleind tot 1920x960; de vrije 120 px gelijk verdelen over boven en onder.
# Inhoud loopt (op 2400) van y 56 (icoon) tot y 1182 (onderkant kaartjes): op 960 hoog 45 en 946.
klein = rgb.resize((1920, 960), Image.LANCZOS)
boven_inh, onder_inh = round(56 * 0.8), round(1182 * 0.8)
vrij = 1080 - (onder_inh - boven_inh)
dy = vrij // 2 - boven_inh            # verschuiving van het verkleinde beeld omlaag
k = np.asarray(klein)
g = np.zeros((1080, 1920, 3), np.uint8)
g[dy:dy + 960] = k
g[:dy] = k[0:1]                        # boven: bovenste rij doortrekken (het donkere verloop)
# onder: zachte kleur van de vloer (onderste rijen sterk vervaagd), naar donker toe; een doorgetrokken rij gaf strepen,
# een spiegeling liet de kaartjes in spiegelschrift zien
n = 1080 - (dy + 960)
rand = np.asarray(Image.fromarray(k[-12:]).filter(ImageFilter.GaussianBlur(60))).astype(float).mean(0)
donker = rand.mean(0) * 0.55
t = (np.linspace(0, 1, n) ** 0.7)[:, None, None]
g[dy + 960:] = (rand[None] * (1 - t) + donker * t).clip(0, 255).astype(np.uint8)
# de overgang zelf: laatste 24 rijen van het beeld langzaam naar die kleur
for i in range(24):
    r = dy + 960 - 24 + i
    s = (i + 1) / 25 * 0.6
    g[r] = (g[r].astype(float) * (1 - s) + rand * s).astype(np.uint8)
Image.fromarray(g).save(os.path.join(BEELDEN, "houdingen-r3-1920x1080.jpg"), quality=92)
print("oud:", OUD, "| nieuw:", NIEUW, "| 1920 boven", boven_inh + dy, "onder", 1080 - (onder_inh + dy))
