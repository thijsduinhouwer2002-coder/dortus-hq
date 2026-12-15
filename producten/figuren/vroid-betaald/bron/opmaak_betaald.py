"""Winkelbeelden betaald figuur G (15 dec 2026): render (doorzichtige PNG van render_betaald.py) op een effen
achtergrond, met de feiten als tekst. Zoals de best verkopende figuren op Gumroad (ZIPGUY, CGPro): figuur groot, effen
kleur, het getal op het beeld (commercie/vinden/2026-12-15-betaalde-figuren.md).

    python3 opmaak_betaald.py <kit_figuur.png> <kit_uit.png> <aantal gewrichten> <uitmap>

Maakt hoofd-1600x1200.jpg, hoofd-1200x1200.jpg, delen-1600x1200.jpg en voor de gids delen.png.
Tekst alleen wat waar is: 30 cm en het aantal gewrichten uit uitslag.json (GEZIEN). Render, geen foto.
Letters: Poppins Bold en Montserrat (OFL, al in de repo).
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

FIG, UITP, GEW, UIT = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
os.makedirs(UIT, exist_ok=True)
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", ".."))
POP = os.path.join(REPO, "commercie", "plaatsrij", "beelden", "2026-12-11-tipvideos", "Poppins-Bold.ttf")
MON = os.path.join(REPO, "commercie", "filmpjes", "regisseur-31", "fonts", "Montserrat.ttf")
BG = (54, 88, 140)            # effen staalblauw: wit en roze van de jurk springen eruit
WIT, GOUD, DONKER, ZACHT = (255, 255, 255), (255, 205, 96), (30, 30, 46), (214, 226, 242)
FEIT = f"30 cm  ·  {GEW} points of articulation"
RENDER = "Render in Blender, not a photo of a print."


def f(pad, maat):
    return ImageFont.truetype(pad, maat)


def zet(im, pad, vak, onder=True):
    r = Image.open(pad).convert("RGBA")
    r = r.crop(r.getbbox())
    x0, y0, x1, y1 = vak
    k = min((x1 - x0) / r.width, (y1 - y0) / r.height)
    r = r.resize((max(1, int(r.width * k)), max(1, int(r.height * k))), Image.LANCZOS)
    x = int(x0 + (x1 - x0 - r.width) / 2)
    y = int(y1 - r.height) if onder else int(y0 + (y1 - y0 - r.height) / 2)
    s = Image.new("L", im.size, 0)
    yb = y + r.height
    ImageDraw.Draw(s).ellipse((x + r.width * 0.12, yb - 14, x + r.width * 0.88, yb + 14), fill=120)
    im = Image.composite(Image.new("RGBA", im.size, (20, 34, 60, 255)), im, s.filter(ImageFilter.GaussianBlur(16)))
    im.alpha_composite(r, (x, y))
    return im


def pil(d, x, y, t, font, h):
    tw = d.textlength(t, font=font)
    d.rounded_rectangle((x, y, x + tw + h, y + h), radius=h // 2, fill=GOUD)
    d.text((x + h / 2, y + h / 2), t, font=font, fill=DONKER, anchor="lm")


def hoofd(w, h, naam):
    im = Image.new("RGBA", (w, h), BG + (255,))
    k = w / 1600
    if w > h:
        im = zet(im, FIG, (int(w * 0.44), int(h * 0.04), int(w * 0.98), int(h * 0.95)))
        d = ImageDraw.Draw(im)
        d.text((int(70 * k), int(120 * k)), "Poseable", font=f(POP, int(92 * k)), fill=WIT)
        d.text((int(70 * k), int(225 * k)), "Anime Figure", font=f(POP, int(92 * k)), fill=WIT)
        d.text((int(72 * k), int(350 * k)), "STL files  ·  stand included", font=f(MON, int(40 * k)), fill=ZACHT)
        pil(d, int(70 * k), int(440 * k), FEIT, f(POP, int(40 * k)), int(76 * k))
        d.text((int(72 * k), h - int(70 * k)), RENDER, font=f(MON, int(30 * k)), fill=ZACHT)
    else:
        im = zet(im, FIG, (int(w * 0.30), int(h * 0.05), int(w * 0.98), int(h * 0.95)))
        d = ImageDraw.Draw(im)
        k = w / 1200
        d.text((int(56 * k), int(80 * k)), "Poseable", font=f(POP, int(74 * k)), fill=WIT)
        d.text((int(56 * k), int(165 * k)), "Anime", font=f(POP, int(74 * k)), fill=WIT)
        d.text((int(56 * k), int(250 * k)), "Figure", font=f(POP, int(74 * k)), fill=WIT)
        pil(d, int(56 * k), int(370 * k), "30 cm", f(POP, int(36 * k)), int(66 * k))
        pil(d, int(56 * k), int(452 * k), f"{GEW} points of articulation", f(POP, int(30 * k)), int(60 * k))
        d.text((int(56 * k), int(530 * k)), "stand included", font=f(MON, int(32 * k)), fill=ZACHT)
        d.text((int(56 * k), h - int(60 * k)), RENDER, font=f(MON, int(27 * k)), fill=ZACHT)
    im.convert("RGB").save(os.path.join(UIT, naam), quality=92)


def delen(w, h):
    im = Image.new("RGBA", (w, h), BG + (255,))
    k = w / 1600
    im = zet(im, UITP, (int(w * 0.03), int(h * 0.20), int(w * 0.97), int(h * 0.90)))
    d = ImageDraw.Draw(im)
    d.text((int(60 * k), int(48 * k)), "The parts and the stand", font=f(POP, int(64 * k)), fill=WIT)
    pil(d, int(62 * k), int(140 * k), FEIT, f(POP, int(34 * k)), int(64 * k))
    d.text((int(62 * k), h - int(62 * k)), RENDER, font=f(MON, int(28 * k)), fill=ZACHT)
    im.convert("RGB").save(os.path.join(UIT, "delen-1600x1200.jpg"), quality=92)
    # voor de printgids: alleen de delen, lichte achtergrond
    g = Image.new("RGBA", (1600, 1000), (246, 243, 250, 255))
    r = Image.open(UITP).convert("RGBA")
    r = r.crop(r.getbbox())
    kk = min(1500 / r.width, 920 / r.height)
    r = r.resize((int(r.width * kk), int(r.height * kk)), Image.LANCZOS)
    g.alpha_composite(r, ((1600 - r.width) // 2, (1000 - r.height) // 2))
    g.convert("RGB").save(os.path.join(UIT, "delen.png"))


hoofd(1600, 1200, "hoofd-1600x1200.jpg")
hoofd(1200, 1200, "hoofd-1200x1200.jpg")
delen(1600, 1200)
print("[opmaak] KLAAR", UIT)
