"""Galerijbeeld Pro (#1074): zet twee uitsneden van één echte schermafbeelding (Blender 5.3, Pro 1.2.16) op een
vlak met kop. Pixels van Blender worden alleen geschaald, nooit bewerkt.
    python3 maak.py <schermbeeld.png> <graden.json> <naam> <fontmap> <uitmap>
"""
import json
import os
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

png, js, naam, fmap, uit = sys.argv[1:6]
d = json.load(open(js))
rec = next(b for b in d["beelden"] if b["naam"] == naam)
src = Image.open(png).convert("RGB")
W, H = 1920, int(os.environ.get("HOOGTE", "1080"))  # 960 = 2:1 voor Superhive (#1148)
L = H == 960  # 2:1-opmaak: alles iets compacter, zelfde pixels van Blender
BG1, BG2 = (29, 22, 38), (74, 48, 96)
GEEL, WIT, GRIJS = (255, 204, 92), (255, 248, 238), (190, 180, 205)


def font(f, px, w):
    ft = ImageFont.truetype(os.path.join(fmap, f), px)
    try:
        ft.set_variation_by_axes([min(32, max(14, px)), w] if f == "Inter.ttf" else [96, w, 100])
    except Exception:  # noqa: BLE001
        pass
    return ft


# achtergrond: zachte diagonale overgang
bg = Image.new("RGB", (W, H))
px = bg.load()
for y in range(H):
    for x in range(W):
        t = min(1.0, max(0.0, (x / W) * 0.65 + (y / H) * 0.35))
        px[x, y] = tuple(int(BG1[i] + (BG2[i] - BG1[i]) * t) for i in range(3))
dr = ImageDraw.Draw(bg)

# uitsnede 1: de figuur met de bogen (3D-weergave zonder zijbalk)
zx, zy, zw, zh = rec["zijbalk"]
vx, vy, vw, vh = rec["beeld3d"]
fig_box = [int(v) for v in os.environ.get("FIG_BOX", "").split(",")] if os.environ.get("FIG_BOX") else None
if not fig_box:
    # keuring #1086 M1 (route a): alleen heupen en knieën, daar staan de bogen duidelijk bij hun gewricht
    fig_box = [1280, 880, 1950, 1490]
fig = src.crop(fig_box)
# uitsnede 2: lijst Figure joints (teller, Labels, 9 regels)
lijst_box = [int(v) for v in os.environ.get("LIJST_BOX", "2705,375,3098,765").split(",")]  # #1086: vast vastgelegd
lijst = src.crop(lijst_box)


def kaart(img, maxw, maxh, straal=22):
    s = min(maxw / img.width, maxh / img.height)
    img = img.resize((int(img.width * s), int(img.height * s)), Image.LANCZOS)
    m = Image.new("L", img.size, 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, img.width - 1, img.height - 1], straal, fill=255)
    return img, m, s


# figuur rechts
FX0, FY0, FX1, FY1 = (860, 50, 1860, 890) if L else (860, 60, 1860, 1000)  # #1086 M2: breder, labels groter dan de lijsttekst
f_img, f_m, f_s = kaart(fig, FX1 - FX0, FY1 - FY0)
fx = FX1 - f_img.width
fy = FY0 + (FY1 - FY0 - f_img.height) // 2
schaduw = Image.new("L", (W, H), 0)
ImageDraw.Draw(schaduw).rounded_rectangle([fx + 8, fy + 14, fx + f_img.width + 8, fy + f_img.height + 14], 22, fill=150)
schaduw = schaduw.filter(ImageFilter.GaussianBlur(18))
bg.paste((10, 6, 16), (0, 0), schaduw)
bg.paste(f_img, (fx, fy), f_m)
dr.rounded_rectangle([fx, fy, fx + f_img.width - 1, fy + f_img.height - 1], 22, outline=(120, 95, 140), width=2)

# lijst links onder, groter dan op het scherm zodat hij leest
l_img, l_m, l_s = kaart(lijst, 700, 360 if L else 430, 16)
lx, ly = 84, (852 if L else 960) - l_img.height
sch2 = Image.new("L", (W, H), 0)
ImageDraw.Draw(sch2).rounded_rectangle([lx + 6, ly + 10, lx + l_img.width + 6, ly + l_img.height + 10], 16, fill=160)
bg.paste((10, 6, 16), (0, 0), sch2.filter(ImageFilter.GaussianBlur(14)))
bg.paste(l_img, (lx, ly), l_m)
dr.rounded_rectangle([lx, ly, lx + l_img.width - 1, ly + l_img.height - 1], 16, outline=GEEL, width=3)

# tekst (y-waarden per hoogte: 1080 zoals gekeurd in #1086, 960 voor Superhive #1148)
Y = dict(top=56, k1=94, k2=176, k3=258, kpx=76, sub=366, subpx=29, noot=866, nootpx=22, echt=914) if L else \
    dict(top=70, k1=118, k2=210, k3=302, kpx=84, sub=420, subpx=31, noot=978, nootpx=23, echt=1032)
dr.text((84, Y["top"]), "CLICK JOINTS PRO  ·  FIGURE FROM RIG", font=font("Inter.ttf", 30, 600), fill=GRIJS)
k = font("Bricolage.ttf", Y["kpx"], 800)
dr.text((80, Y["k1"]), "Every joint and", font=k, fill=WIT)
dr.text((80, Y["k2"]), "how far it bends,", font=k, fill=WIT)
dr.text((80, Y["k3"]), "in one view.", font=k, fill=GEEL)
dr.text((84, Y["sub"]), "One click on a rigged figure: hinges and ball joints\nwith end stops, each with its bend range in degrees.",
        font=font("Inter.ttf", Y["subpx"], 400), fill=WIT, spacing=10)
dr.text((84, Y["noot"]), "VRoid rigs carry no bend limits, so Pro uses its presets here.",
        font=font("Inter.ttf", Y["nootpx"], 500), fill=GRIJS)
dr.text((84, Y["echt"]), "Real Blender 5.3 screenshot, Click Joints Pro 1.2.16, Figure from rig. "
        "Free VRoid sample avatar from opengameart (CC0), 300 mm tall. Not a photo of a print.",
        font=font("Inter.ttf", 21, 400), fill=GRIJS)
os.makedirs(uit, exist_ok=True)
if L:
    bg.save(os.path.join(uit, "pro-galerij-graden-1920x960.png"))
else:
    bg.save(os.path.join(uit, "pro-galerij-graden-1920x1080.png"))
    bg.resize((1280, 720), Image.LANCZOS).save(os.path.join(uit, "pro-galerij-graden-1280x720.png"))
print("schaal figuur", round(f_s, 3), "lijst", round(l_s, 3), "fig_box", fig_box, "lijst_box", lijst_box)
