"""Galerijbeeld 'houdingen' (#546): hetzelfde figuur met de gewrichten van Click Joints Pro in drie houdingen.

Drie renders van hoofdbeeld.py (800x1200 elk, zelfde schaal door HB_VAST_H) naast elkaar, met titel, één regel en per
houding een kaartje met de graden uit de json van die render (pose, GEZIEN). Geen AI-beeld, geen foto van een print.

    python3 houdingen.py <render A> <json A> <render B> <json B> <render C> <json C> <uitmap> <fontmap> <icoon.svg>
Uit: houdingen-2400x1200.jpg (Superhive) en houdingen-1920x1080.jpg (Gumroad).
"""
import json
import os
import subprocess
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

a = sys.argv[1:]
RA, JA, RB, JB, RC, JC, UIT, FONTS, ICOON = a[:9]
CREME, GOUD, ZACHT = (255, 246, 230), (255, 196, 84), (226, 216, 232)
W, H = 2400, 1200


def font(naam, maat, gewicht):
    f = ImageFont.truetype(os.path.join(FONTS, naam), maat)
    try:
        f.set_variation_by_name(gewicht)
    except Exception:  # noqa: BLE001
        pass
    return f


def icoon(maat):
    p = os.path.join(UIT, f"_icoon_{maat}.png")
    subprocess.run(["rsvg-convert", "-w", str(maat), "-h", str(maat), ICOON, "-o", p], check=True)
    im = Image.open(p).convert("RGBA")
    os.remove(p)
    return im


def schaduw_tekst(img, stukken, straal):
    laag = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(laag)
    for (xy, t, f, _k) in stukken:
        d.text(xy, t, font=f, fill=(0, 0, 0, 200))
    img.alpha_composite(laag.filter(ImageFilter.GaussianBlur(straal)))
    d = ImageDraw.Draw(img)
    for (xy, t, f, k) in stukken:
        d.text(xy, t, font=f, fill=k)


def kaartje(img, cx, y, kop, regel):
    """Kaartje onder een houding, midden op cx: kop groot, regel met graden eronder."""
    f1, f2 = font("Bricolage.ttf", 46, "ExtraBold"), font("Inter.ttf", 27, "SemiBold")
    d = ImageDraw.Draw(img)
    w = int(max(d.textlength(kop, font=f1), d.textlength(regel, font=f2))) + 64
    h = 104
    x = cx - w // 2
    laag = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(laag).rounded_rectangle((x, y, x + w, y + h), 26, fill=(18, 11, 24, 215), outline=GOUD + (255,), width=3)
    img.alpha_composite(laag)
    d = ImageDraw.Draw(img)
    d.text((cx, y + 12), kop, font=f1, fill=CREME, anchor="mt")
    d.text((cx, y + 66), regel, font=f2, fill=GOUD, anchor="mt")


os.makedirs(UIT, exist_ok=True)
img = Image.new("RGBA", (W, H), (20, 12, 26, 255))
renders = [(RA, JA), (RB, JB), (RC, JC)]
poses = []
for i, (r, j) in enumerate(renders):
    p = Image.open(r).convert("RGBA").resize((800, 1200), Image.LANCZOS)
    img.alpha_composite(p, (i * 800, 0))
    poses.append(json.load(open(j))["pose"])

# naden: de drie renders hebben elk hun eigen gloed; een zachte overgang van 120 px en een dunne gouden lijn
for x in (800, 1600):
    links = img.crop((x - 60, 0, x, H))
    rechts = img.crop((x, 0, x + 60, H))
    band = Image.new("RGBA", (120, H))
    for k in range(120):
        t = k / 119
        kol_l = (links if k < 60 else rechts).crop((k % 60, 0, k % 60 + 1, H))
        kol_m = Image.blend(img.crop((x - 1, 0, x, H)), img.crop((x, 0, x + 1, H)), t)
        band.paste(Image.blend(kol_l, kol_m, 1 - abs(t - 0.5) * 2), (k, 0))
    img.paste(band, (x - 60, 0))
    lijn = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(lijn).line((x, 360, x, 1090), fill=GOUD + (70,), width=2)
    img.alpha_composite(lijn)

# boven: donker verloop voor de leesbaarheid van de titel
verloop = Image.new("RGBA", img.size, (0, 0, 0, 0))
dv = ImageDraw.Draw(verloop)
for y in range(330):
    dv.line((0, y, W, y), fill=(10, 6, 14, int(200 * (1 - y / 330) ** 1.3)))
img.alpha_composite(verloop)

ic = icoon(64)
img.alpha_composite(ic, (96, 56))
schaduw_tekst(img, [((180, 72), "Click Joints Pro", font("Inter.ttf", 32, "SemiBold"), ZACHT)], 8)
schaduw_tekst(img, [((92, 140), "One figure. Every pose.", font("Bricolage.ttf", 112, "ExtraBold"), CREME)], 14)
schaduw_tekst(img, [((96, 272), "Hinges and ball joints with end stops, cut into your mesh. Pose it, then print the parts.",
                     font("Inter.ttf", 38, "Medium"), GOUD)], 8)

A, B, C = poses
kaartje(img, 400, 1078, "Stand", f"knees {A['Left knee']:.0f}°  ·  elbows {A['Left elbow']:.0f}°")
kaartje(img, 1200, 1078, "Run", f"knee {B['Right knee']:.0f}°  ·  hip {B['Left hip']:.0f}°  ·  elbow {B['Left elbow']:.0f}°")
kaartje(img, 2000, 1078, "Kneel", f"knees {C['Left knee']:.0f}°  ·  elbows {C['Left elbow']:.0f}°")

os.makedirs(UIT, exist_ok=True)
rgb = img.convert("RGB")
rgb.save(os.path.join(UIT, "houdingen-2400x1200.jpg"), quality=92)
# Gumroad 16:9: zelfde beeld verkleind tot 1920x960, boven 120 px in de kleur van de bovenrand erbij
klein = rgb.resize((1920, 960), Image.LANCZOS)
g = Image.new("RGB", (1920, 1080), klein.getpixel((960, 2)))
g.paste(klein, (0, 120))
g.save(os.path.join(UIT, "houdingen-1920x1080.jpg"), quality=92)
json.dump({"pose": {"stand": A, "run": B, "kneel": C}}, open(os.path.join(UIT, "houdingen.json"), "w"), indent=1)
print("klaar")
