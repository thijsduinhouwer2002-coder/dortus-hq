"""Galerijbeeld Click Cuts "Ready for your slicer" (Beeldmaker, 4 dec 2026, issue #830): tekst op de render van bed.py.

python3 tekst_bed.py <bed-render.png> <bed.json> <uitmap> <fontmap met Bricolage.ttf en Inter.ttf> <icoon.svg>

Ronde 2 (Daan #833): zin begint met "With 3MF", en het hele paard (<render>-paard.png) staat in de lege vakken.
Maakt bed-2400x1200.jpg (Superhive) en bed-1920x1080.jpg (Gumroad). Links merk, titel en één zin over Export met 3MF
(1.1.15, #729, `producten/blender-splitser/CHANGELOG.md`), rechts de render: de stukken van het paard (Poly Haven, CC0)
zoals de echte Export ze in het 3MF-bestand op de bedden legde. Alle cijfers uit <bed.json>. Een render, geen foto van
een print.
"""
import json
import os
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

RENDER, META, UIT, FONTS, ICOON = sys.argv[1:6]
os.makedirs(UIT, exist_ok=True)
CREME, GOUD, ZACHT, NACHT = (255, 246, 230), (255, 210, 92), (222, 212, 232), (14, 8, 20)
W, H = 2400, 1350
NAAM = os.environ.get("BD_NAAM", "bed")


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
    assert m["export"] == ["FINISHED"] and m["bedden"] >= 1, m
    n_pen = len(m["pennenplaten"])
    img = Image.open(RENDER).convert("RGBA").resize((W, H), Image.LANCZOS)
    verloop = Image.new("L", (W, H), 0)
    dv = ImageDraw.Draw(verloop)
    for x in range(1000):
        dv.line([(x, 0), (x, H)], fill=int(170 * (1 - x / 1000) ** 1.6))
    img = Image.composite(Image.new("RGBA", (W, H), NACHT + (255,)), img, verloop)

    # bednummer onder elk bed
    fb = font("Inter.ttf", 30, "SemiBold")
    for i, (x0, x1, _y0, y1) in enumerate(m["vak_bed"], 1):
        schaduwtekst(img, ((x0 + x1) / 2 * W, y1 * H + 14), f"Bed {i}", fb, GOUD, schaduw=5, anchor="ma")

    # ronde 2: het hele paard (aparte render, doorzichtig) in de lege vakken naast het laatste bed
    inzet = RENDER.replace(".png", "-paard.png")
    if m.get("vak_leeg") and os.path.exists(inzet):
        x0, x1, y0_, y1 = m["vak_leeg"]
        px = Image.open(inzet).convert("RGBA")
        hoog = int((y1 - y0_) * H * float(os.environ.get("BD_INZET_SCHAAL", "1.35")))
        px = px.resize((hoog, hoog), Image.LANCZOS)
        cx = int((x0 + x1) / 2 * W)
        img.alpha_composite(px, (cx - hoog // 2 - int(hoog * 0.28), int((y0_ + y1) / 2 * H) - hoog // 2))
        fi = font("Inter.ttf", 30, "SemiBold")
        tx = cx + int(hoog * 0.22)
        schaduwtekst(img, (tx, int((y0_ + y1) / 2 * H) - 22), "The whole horse,", fi, CREME, schaduw=5, anchor="lm")
        schaduwtekst(img, (tx, int((y0_ + y1) / 2 * H) + 22), f"{m['hoogte_mm']:g} mm tall", fi, CREME,
                     schaduw=5, anchor="lm")

    x = 120
    y0 = int(os.environ.get("BD_Y0", "190"))
    img.alpha_composite(icoon(84), (x, y0))
    schaduwtekst(img, (x + 104, y0 + 42), "Click Cuts", font("Bricolage.ttf", 64, "Bold"), CREME, anchor="lm")
    y = y0 + 150
    for regel, kl in (("Ready for", CREME), ("your slicer.", GOUD)):
        schaduwtekst(img, (x, y), regel, font("Bricolage.ttf", 112, "ExtraBold"), kl)
        y += 132
    y += 34
    zin = ("With 3MF, Export turns the parts so a cut face lies on the bed, packs them onto the beds of your "
           "printer and writes it all to one file.")
    fz = font("Inter.ttf", 44, "Medium")
    for r in regels(zin, fz, 720):
        schaduwtekst(img, (x, y), r, fz, ZACHT, schaduw=6)
        y += 62
    y += 40
    platen = f" and {n_pen} pin plate{'s' if n_pen != 1 else ''}" if n_pen else ""
    schaduwtekst(img, (x, y), f"{m['stukken']} parts{platen} on {m['bedden']} beds",
                 font("Inter.ttf", 38, "SemiBold"), GOUD, schaduw=6)
    schaduwtekst(img, (x, y + 58), f"Horse {m['hoogte_mm']:g} mm tall, Bambu Lab A1 ({m['bed_mm']:g} mm bed)",
                 font("Inter.ttf", 32, "Medium"), ZACHT, schaduw=5)
    schaduwtekst(img, (x, y + 106), "New in 1.1.15. One file per part still works too.",
                 font("Inter.ttf", 32, "Medium"), ZACHT, schaduw=5)

    img = img.convert("RGB")
    img.crop((0, 75, 2400, 1275)).save(os.path.join(UIT, f"{NAAM}-2400x1200.jpg"), quality=92)
    img.resize((1920, 1080), Image.LANCZOS).save(os.path.join(UIT, f"{NAAM}-1920x1080.jpg"), quality=92)
    print("klaar", UIT)


main()
