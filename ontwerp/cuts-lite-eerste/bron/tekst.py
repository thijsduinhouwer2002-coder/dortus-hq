"""Eerste beeld Click Cuts Lite (issue #570), stap 4: tekst, paneel en uitvergroting op de render.

python3 tekst.py <render.png> <render.json> <snij.json> <scherm.png> <uit.jpg> <icoon.svg> [variant]

1920x1080 (galerijbeeld 1 op Blender Extensions). Links boven: icoon, naam, FREE en één regel wat het doet.
Midden: de render (twee delen open, gaten naar de camera, pennen in het rechterdeel) met een ronde uitvergroting
van één pen in zijn gat (zelfde scène, tweede camera). Rechts: een uitsnede van het echte paneel van Lite na de snede
(schermafbeelding uit paneel.py, niet nagetekend). Alle cijfers komen uit snij.json (de knop Cut with pins).
Lettertype Poppins (OFL 1.1).
"""
import json
import os
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

RENDER, RMETA, SMETA, SCHERM, UIT, ICOON = sys.argv[1:7]
VARIANT = sys.argv[7] if len(sys.argv) > 7 else "a"
CREME, GOUD, ZACHT = (255, 246, 230), (255, 210, 92), (222, 212, 232)
W, H = 1920, 1080
rm, sm = json.load(open(RMETA)), json.load(open(SMETA))
PANEEL = tuple(int(v) for v in os.environ.get("LT_PANEEL", "1012,172,1514,922").split(","))


def font(naam, maat):
    return ImageFont.truetype(os.path.join("/usr/share/fonts/truetype/google-fonts", naam), maat)


def icoon(maat):
    p = UIT + f"._icoon_{maat}.png"
    os.system(f"rsvg-convert -w {maat} '{ICOON}' -o '{p}'")
    im = Image.open(p).convert("RGBA")
    os.remove(p)
    return im


def schaduw(img, vak, straal=24, kracht=170, rond=18):
    laag = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(laag).rounded_rectangle(vak, rond, fill=(0, 0, 0, kracht))
    img.alpha_composite(laag.filter(ImageFilter.GaussianBlur(straal)))


def tekst(img, xy, t, f, kleur, anchor="la"):
    laag = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(laag).text((xy[0], xy[1] + 3), t, font=f, fill=(0, 0, 0, 200), anchor=anchor)
    img.alpha_composite(laag.filter(ImageFilter.GaussianBlur(6)))
    ImageDraw.Draw(img).text(xy, t, font=f, fill=kleur, anchor=anchor)


img = Image.open(RENDER).convert("RGBA").resize((W, H), Image.LANCZOS)
d = ImageDraw.Draw(img)

# ---- kop links boven
ic = icoon(92)
img.alpha_composite(ic, (64, 56))
fk = font("Poppins-Bold.ttf", 84)
tekst(img, (176, 44), "Click Cuts Lite", fk, CREME)
breed = d.textlength("Click Cuts Lite", font=fk)
fp = font("Poppins-Bold.ttf", 34)
px = int(176 + breed + 26)
d.rounded_rectangle((px, 70, px + 118, 122), 26, fill=GOUD)
d.text((px + 59, 97), "FREE", font=fp, fill=(40, 24, 50), anchor="mm")
n_pen = sum(p["n"] for p in sm["pennen"])
pen_d = sm["pennen"][0]["d"]
regel = {"a": "Cut a model in two, with pin holes in both parts",
         "b": "One straight cut. Pin holes in both parts."}[VARIANT]
tekst(img, (178, 146), regel, font("Poppins-Medium.ttf", 40), ZACHT)

# ---- uitvergroting van één pen in zijn gat
pen = [g for g in rm["gaten_px"] if g["deel"] == 2][int(os.environ.get("LT_INZET", "3"))]
R = int(os.environ.get("LT_INZET_R", "165"))
cx, cy = int(os.environ.get("LT_INZET_X", "820")), int(os.environ.get("LT_INZET_Y", "430"))
if rm.get("inzet") and os.path.exists(rm["inzet"]):
    iz = Image.open(rm["inzet"]).convert("RGBA").resize((2 * R, 2 * R), Image.LANCZOS)
    masker = Image.new("L", (2 * R, 2 * R), 0)
    ImageDraw.Draw(masker).ellipse((0, 0, 2 * R - 1, 2 * R - 1), fill=255)
    laag = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(laag).ellipse((cx - R - 4, cy - R + 8, cx + R + 4, cy + R + 16), fill=(0, 0, 0, 180))
    img.alpha_composite(laag.filter(ImageFilter.GaussianBlur(18)))
    # lijn van de pen naar de cirkel
    d = ImageDraw.Draw(img)
    d.line((pen["x"], pen["y"], cx, cy), fill=GOUD + (255,), width=3)
    d.ellipse((pen["x"] - 22, pen["y"] - 22, pen["x"] + 22, pen["y"] + 22), outline=GOUD, width=3)
    img.paste(iz, (cx - R, cy - R), masker)
    d = ImageDraw.Draw(img)
    d.ellipse((cx - R, cy - R, cx + R, cy + R), outline=GOUD, width=5)
    lab = f"{pen_d:g} mm pin, half in its hole"
    fl = font("Poppins-SemiBold.ttf", 28) if os.path.exists("/usr/share/fonts/truetype/google-fonts/Poppins-SemiBold.ttf") \
        else font("Poppins-Bold.ttf", 28)
    lw = d.textlength(lab, font=fl)
    d.rounded_rectangle((cx - lw / 2 - 18, cy + R - 6, cx + lw / 2 + 18, cy + R + 42), 22, fill=(30, 20, 40, 235),
                        outline=GOUD, width=2)
    d.text((cx, cy + R + 18), lab, font=fl, fill=CREME, anchor="mm")

# ---- echt paneel rechts
sc = Image.open(SCHERM).convert("RGBA").crop(PANEEL)
f = float(os.environ.get("LT_PANEEL_SCHAAL", "1.08"))
sc = sc.resize((int(sc.width * f), int(sc.height * f)), Image.LANCZOS)
x0 = W - sc.width - 52
y0 = int((H - sc.height) / 2) + 34
schaduw(img, (x0 - 6, y0 - 6, x0 + sc.width + 6, y0 + sc.height + 6), straal=26, kracht=200)
masker = Image.new("L", sc.size, 0)
ImageDraw.Draw(masker).rounded_rectangle((0, 0, sc.width - 1, sc.height - 1), 16, fill=255)
img.paste(sc, (x0, y0), masker)
d = ImageDraw.Draw(img)
d.rounded_rectangle((x0, y0, x0 + sc.width - 1, y0 + sc.height - 1), 16, outline=(120, 104, 140), width=2)
# de uitslagregel van het paneel extra aanwijzen
uy = int(os.environ.get("LT_UITSLAG_Y", "782"))
ry = y0 + int((uy - PANEEL[1]) * f)
d.rounded_rectangle((x0 + 10, ry - 34, x0 + sc.width - 10, ry + 34), 12, outline=GOUD, width=4)
fs = font("Poppins-Medium.ttf", 26)
d.text((x0 + sc.width / 2, y0 - 22), "The real panel in Blender, after the cut", font=fs, fill=ZACHT, anchor="mm")

img.convert("RGB").save(UIT, quality=93)
print("klaar", UIT, n_pen, "pennen")
