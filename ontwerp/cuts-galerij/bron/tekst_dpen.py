"""Galerijbeeld Click Cuts 1.1.13 "Pins that can't twist" (Beeldmaker, 1 dec 2026): tekst op de render van dpen.py.

python3 tekst_dpen.py <dpen-render.png> <dpen.json> <uitmap> <fontmap met Bricolage.ttf en Inter.ttf> <icoon.svg>

Maakt dpen-2400x1200.jpg (Superhive) en dpen-1920x1080.jpg (Gumroad). Links merk, titel en de zin uit de
releasenote 1.1.13 (`producten/blender-splitser/CHANGELOG.md`), rechts de render: stuk 6 van het paard (Poly Haven,
CC0) met het D-gat dat de echte knop Split to fit maakte en een D-pen erboven. Een render, geen foto van een print.
"""
import json
import os
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

RENDER, META, UIT, FONTS, ICOON = sys.argv[1:6]
os.makedirs(UIT, exist_ok=True)
CREME, GOUD, ZACHT, NACHT = (255, 246, 230), (255, 210, 92), (222, 212, 232), (14, 8, 20)
W, H = 2400, 1350


def font(naam, maat, gewicht):
    f = ImageFont.truetype(os.path.join(FONTS, naam), maat)
    try:
        f.set_variation_by_name(gewicht)
    except Exception:  # noqa: BLE001
        pass
    return f


def icoon(maat):
    p = os.path.join(UIT, f"_icoon_{maat}.png")
    os.system(f"rsvg-convert -w {maat} '{ICOON}' -o '{p}'")
    im = Image.open(p).convert("RGBA")
    os.remove(p)
    return im


def schaduwtekst(img, xy, tekst, f, kleur, schaduw=10, anchor="la"):
    laag = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(laag).text(xy, tekst, font=f, fill=(0, 0, 0, 170), anchor=anchor)
    img.alpha_composite(laag.filter(ImageFilter.GaussianBlur(schaduw)))
    ImageDraw.Draw(img).text(xy, tekst, font=f, fill=kleur, anchor=anchor)


def regels(tekst, f, breed):
    uit, nu = [], ""
    for w in tekst.split(" "):
        t = (nu + " " + w).strip()
        if f.getlength(t) > breed and nu:
            uit.append(nu)
            nu = w
        else:
            nu = t
    return uit + [nu]


def main():
    m = json.load(open(META))
    assert m["vorm"] == "D", m
    img = Image.open(RENDER).convert("RGBA").resize((W, H), Image.LANCZOS)
    verloop = Image.new("L", (W, H), 0)
    dv = ImageDraw.Draw(verloop)
    for x in range(1100):
        dv.line([(x, 0), (x, H)], fill=int(190 * (1 - x / 1100) ** 1.5))
    img = Image.composite(Image.new("RGBA", (W, H), NACHT + (255,)), img, verloop)

    x = 120
    y0 = int(os.environ.get("DP_Y0", "200"))
    img.alpha_composite(icoon(84), (x, y0))
    schaduwtekst(img, (x + 104, y0 + 42), "Click Cuts", font("Bricolage.ttf", 64, "Bold"), CREME, anchor="lm")
    y = y0 + 150
    for regel, kl in (("Pins that", CREME), ("can't twist.", GOUD)):
        schaduwtekst(img, (x, y), regel, font("Bricolage.ttf", 112, "ExtraBold"), kl)
        y += 132
    y += 34
    zin = ("Where a cut only has room for one pin, like an arm, a neck or a leg, the pin gets a flat side, "
           "in a hole of the same shape on both parts. It lines up one way only.")
    fz = font("Inter.ttf", 44, "Medium")
    for r in regels(zin, fz, 760):
        schaduwtekst(img, (x, y), r, fz, ZACHT, schaduw=6)
        y += 62
    y += 40
    schaduwtekst(img, (x, y), f"D-pin {m['pen_d_mm']:g} mm, {m['speling_mm']:.2f} mm clearance",
                 font("Inter.ttf", 38, "SemiBold"), GOUD, schaduw=6)
    schaduwtekst(img, (x, y + 58), "New in 1.1.13. Faces with room for more keep round pins.",
                 font("Inter.ttf", 32, "Medium"), ZACHT, schaduw=5)

    img = img.convert("RGB")
    img.crop((0, 75, 2400, 1275)).save(os.path.join(UIT, "dpen-2400x1200.jpg"), quality=92)
    img.resize((1920, 1080), Image.LANCZOS).save(os.path.join(UIT, "dpen-1920x1080.jpg"), quality=92)
    print("klaar", UIT)


main()
