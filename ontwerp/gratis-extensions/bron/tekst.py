"""Tekst en gradenboog op de previews van de gratis Click Joints (Beeldmaker, 30 nov 2026, issue #636).

python3 tekst.py <rendermap met pv-*-render.png en previews.json> <uitmap> <fontmap> <icoon.svg> <ronde>

Getallen (Good fit, wand, speling, Bends, +N° past limit) komen uit previews.json: wat de add-on zelf meldde.
De gradenboog volgt waaier.py van de add-on (wit vlak 15%, booglijn, aslijn, grenslijn, streepjes om de 5°, getal,
pose-lijn, rood vlak en rode tekst voorbij de grens), op de punten van gradenboog.vorm; alleen dikker voor 1920 px.
"""
import json
import os
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

BRON, UIT, FONTS, ICOON, RONDE = sys.argv[1:6]
os.makedirs(UIT, exist_ok=True)
M = json.load(open(os.path.join(BRON, "previews.json")))
G = M["gewricht"]
CREME, GOUD, ZACHT, ROOD, GROEN = (255, 246, 230), (255, 196, 84), (226, 216, 232), (255, 77, 77), (98, 220, 150)
W, H = 1920, 1080


def font(naam, maat, gewicht):
    f = ImageFont.truetype(os.path.join(FONTS, naam), maat)
    try:
        f.set_variation_by_name(gewicht)
    except Exception:  # noqa: BLE001
        pass
    return f


def icoon(maat):
    p = os.path.join(UIT, f"_icoon_{maat}.png")
    if not os.path.exists(p):
        os.system(f"rsvg-convert -w {maat} '{ICOON}' -o '{p}'")
    return Image.open(p).convert("RGBA")


def links_donker(img, breed, sterk=170):
    m = Image.new("L", (W, 1), 0)
    for x in range(W):
        m.putpixel((x, 0), int(sterk * max(0.0, 1 - x / breed) ** 1.5))
    m = m.resize((W, H))
    zwart = Image.new("RGBA", (W, H), (10, 6, 14, 255))
    img.paste(zwart, (0, 0), m)


def schaduw_tekst(img, stukken, blur=10):
    laag = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(laag)
    for (x, y), t, f, _k in stukken:
        d.text((x, y + 3), t, font=f, fill=(0, 0, 0, 200))
    img.alpha_composite(laag.filter(ImageFilter.GaussianBlur(blur)))
    d = ImageDraw.Draw(img)
    for (x, y), t, f, k in stukken:
        d.text((x, y), t, font=f, fill=k)


def kop(img, titel, regel, titel_kleur=None):
    ic = icoon(64)
    img.alpha_composite(ic, (96, 70))
    fm = font("Bricolage.ttf", 40, "Bold")
    d = ImageDraw.Draw(img)
    d.text((176, 80), "Click Joints", font=fm, fill=CREME)
    bx = 176 + d.textlength("Click Joints", font=fm) + 18
    fp = font("Inter.ttf", 26, "Bold")
    tw = d.textlength("FREE", font=fp)
    d.rounded_rectangle((bx, 84, bx + tw + 28, 124), radius=20, fill=GOUD)
    d.text((bx + 14, 88), "FREE", font=fp, fill=(30, 18, 8))
    ft = font("Bricolage.ttf", int(os.environ.get("TK_TITEL", "96")), "ExtraBold")
    fr = font("Inter.ttf", 40, "Medium")
    stukken = []
    x = 92
    for deel, kl in titel:
        stukken.append(((x, 168), deel, ft, kl))
        x += d.textlength(deel, font=ft)
    stukken.append(((96, 300), regel, fr, ZACHT))
    schaduw_tekst(img, stukken)


def pil(img, xy, tekst, kleur, rand=None, maat=36, vink=False):
    d = ImageDraw.Draw(img)
    f = font("Inter.ttf", maat, "Bold")
    x, y = xy
    tw = d.textlength(tekst, font=f)
    extra = maat + 10 if vink else 0
    h = maat + 30
    d.rounded_rectangle((x, y, x + tw + 48 + extra, y + h), radius=h // 2, fill=(22, 14, 30, 235),
                        outline=rand or kleur, width=3)
    if vink:
        cx, cy = x + 24 + maat // 2 - 4, y + h // 2
        d.line([(cx - 12, cy), (cx - 3, cy + 10), (cx + 14, cy - 12)], fill=kleur, width=6, joint="curve")
    d.text((x + 24 + extra, y + 13), tekst, font=f, fill=kleur)
    return x + tw + 48 + extra


def boog(img, b, schaal=2.2):
    """Gradenboog zoals waaier.teken_een van de add-on, op de punten uit previews.json."""
    c = tuple(b["centrum"])
    laag = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(laag)
    rand = [tuple(p) for p in b["boog"] if p]
    d.polygon([c] + rand, fill=(20, 12, 28, 110))
    d.polygon([c] + rand, fill=(255, 255, 255, 46))
    if b["voorbij"] and b["rood_vlak"]:
        d.polygon([c] + [tuple(p) for p in b["rood_vlak"] if p], fill=(*ROOD, 92))
    d.line([c, tuple(b["as_eind"])], fill=(255, 255, 255, 150), width=int(2 * schaal))
    d.line([c, tuple(b["grens_eind"])], fill=(255, 255, 255, 235), width=int(3 * schaal))
    d.line(rand, fill=(255, 255, 255, 235), width=int(3 * schaal), joint="curve")
    for g, p0, p1 in b["streepjes"]:
        p0, p1 = complex(*p0), complex(*p1)
        r = (p1 - p0)
        if abs(r) == 0:
            continue
        lang = (14 if g % 10 == 0 else 8) * schaal
        e = p0 + r / abs(r) * lang
        d.line([(p0.real, p0.imag), (e.real, e.imag)], fill=(255, 255, 255, 235), width=int(2 * schaal))
    if b["pose_eind"]:
        kl = (*ROOD, 255) if b["voorbij"] else (255, 255, 255, 255)
        d.line([c, tuple(b["pose_eind"])], fill=kl, width=int(4 * schaal))
    rand_laag = laag.split()[3].point(lambda v: 255 if v > 120 else 0).filter(ImageFilter.MaxFilter(7))
    zwart = Image.new("RGBA", img.size, (0, 0, 0, 200))
    img.paste(zwart, (0, 0), rand_laag)
    img.alpha_composite(laag)
    # getal en rode tekst met donkere rand, zoals blf met SHADOW 6
    f = font("Inter.ttf", int(20 * schaal * 1.5), "Bold")
    stukken = [(tuple(b["label"]), b["tekst"], CREME)]
    if b["voorbij"] and b["voorbij_tekst"]:
        lx, ly = b["pose_eind"]
        stukken.append(((lx + 34, ly), b["voorbij_tekst"], ROOD))
    d2 = ImageDraw.Draw(img)
    for (x, y), t, kl in stukken:
        d2.text((x, y), t, font=f, fill=kl, anchor="lm" if kl == ROOD else "mm", stroke_width=5, stroke_fill=(0, 0, 0))


def opslaan(img, naam):
    p = os.path.join(UIT, f"{naam}-{RONDE}-1920x1080.jpg")
    img.convert("RGB").save(p, quality=92)
    print("klaar", p)


# 1. Place joint: heel figuur met Exploded view, uitvergroting van de knie
img = Image.open(os.path.join(BRON, "pv-vol-render.png")).convert("RGBA").resize((W, H))
links_donker(img, 1150, 190)
kop(img, [("Ball joints ", CREME), ("in one click", GOUD)], "3D cursor in the knee, click Place joint.")
x = pil(img, (96, 380), "Good fit", GROEN, vink=True)
x = pil(img, (x + 18, 380), f"Wall {G['wand_mm']:.2f} mm".replace(".645", ".65"), CREME, rand=(120, 100, 140))
pil(img, (96, 470), f"Clearance {G['speling_mm']:.2f} mm, measured", CREME, rand=(120, 100, 140))
kn = Image.open(os.path.join(BRON, "pv-knie-render.png")).convert("RGBA").resize((W, H))
kx, ky = [(p + q) / 2 for p, q in zip(M["knie_px"]["kogel"], M["knie_px"]["centrum"])]
D = 470
z = 0.75   # uitvergroting van de knie-render (al dichtbij), alleen bijsnijden
bx0, by0 = int(kx - D / 2 / z), int(ky - D / 2 / z)
uit = kn.crop((bx0, by0, bx0 + int(D / z), by0 + int(D / z))).resize((D, D), Image.LANCZOS)
masker = Image.new("L", (D, D), 0)
ImageDraw.Draw(masker).ellipse((0, 0, D - 1, D - 1), fill=255)
ox, oy = 150, 565
d = ImageDraw.Draw(img)
vx, vy = M["vol_knie_px"]
d.line([(ox + D - 30, oy + D * 0.42), (vx - 18, vy)], fill=GOUD, width=4)
d.ellipse((vx - 18, vy - 18, vx + 18, vy + 18), outline=GOUD, width=4)
img.paste(uit, (ox, oy), masker)
d.ellipse((ox - 3, oy - 3, ox + D + 3, oy + D + 3), outline=GOUD, width=6)
opslaan(img, "gratis-preview-1-place")

# 2. Bends ±20°: knie op de grens, gradenboog van de add-on
img = Image.open(os.path.join(BRON, "pv-boog-render.png")).convert("RGBA").resize((W, H))
links_donker(img, 1100, 180)
boog(img, M["boog"]["boog"])
kop(img, [("See how far ", CREME), ("it bends", GOUD)], "Measured on your mesh, before you print.")
pil(img, (96, 390), f"Bends ±{G['bends']}°", CREME, rand=GOUD, maat=48)
opslaan(img, "gratis-preview-2-bends")

# 3. Too far: pose voorbij de grens, rood vlak en rode botsing van de add-on
img = Image.open(os.path.join(BRON, "pv-rood-render.png")).convert("RGBA").resize((W, H))
links_donker(img, 1100, 180)
b = M["rood"]["boog"]
boog(img, b)
kop(img, [("Too far? ", CREME), ("It turns red.", ROOD)], "Bend past the limit and you see by how much.")
pil(img, (96, 390), b["voorbij_tekst"], ROOD, maat=48)
opslaan(img, "gratis-preview-3-te-ver")
