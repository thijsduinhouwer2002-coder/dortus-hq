"""Ronde 2 van preview 2 en 3 (Beeldmaker, 30 nov 2026, issue #636, Daan #650 moet 1 tot 5). Preview 1 blijft r1.

python3 tekst_r2.py <rendermap met pv-boog/rood/zoom-render.png en previews.json> <uitmap> <fontmap> <icoon.svg> <ronde>

Wat anders is dan r1 (tekst.py):
- Heel been in beeld (bovenbeen, knie, onderbeen met voet), robot met de vuisten op borsthoogte (robot_prep_r2.py).
- De gradenboog komt uit "boog_dij" in previews.json: dezelfde meting als gradenboog.vorm van de add-on (getal,
  grens, pose, rood vlak, tekst), getekend vanaf het bovenbeen, zodat de schuine lijn langs het gebogen onderbeen
  loopt. Stijl zoals waaier.py (wit vlak, booglijn, streepjes om de 5°, getal, pose-lijn, rood vlak), dikker voor 1920.
- Preview 3 staat op 35° (P2 op 20°) en heeft een uitvergroting met Exploded view aan: daar zie je de vlakken die
  de add-on zelf rood zette (materiaal "Click Joints Too thin" van de add-on, niet bijgekleurd).
"""
import json
import math
import os
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

BRON, UIT, FONTS, ICOON, RONDE = sys.argv[1:6]
os.makedirs(UIT, exist_ok=True)
M = json.load(open(os.path.join(BRON, "previews.json")))
G = M["gewricht"]
CREME, GOUD, ZACHT, ROOD = (255, 246, 230), (255, 196, 84), (226, 216, 232), (255, 77, 77)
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
    img.paste(Image.new("RGBA", (W, H), (10, 6, 14, 255)), (0, 0), m.resize((W, H)))


def schaduw_tekst(img, stukken, blur=10):
    laag = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(laag)
    for (x, y), t, f, _k in stukken:
        d.text((x, y + 3), t, font=f, fill=(0, 0, 0, 200))
    img.alpha_composite(laag.filter(ImageFilter.GaussianBlur(blur)))
    d = ImageDraw.Draw(img)
    for (x, y), t, f, k in stukken:
        d.text((x, y), t, font=f, fill=k)


def kop(img, titel, regel):
    img.alpha_composite(icoon(64), (96, 70))
    fm = font("Bricolage.ttf", 40, "Bold")
    d = ImageDraw.Draw(img)
    d.text((176, 80), "Click Joints", font=fm, fill=CREME)
    bx = 176 + d.textlength("Click Joints", font=fm) + 18
    fp = font("Inter.ttf", 26, "Bold")
    tw = d.textlength("FREE", font=fp)
    d.rounded_rectangle((bx, 84, bx + tw + 28, 124), radius=20, fill=GOUD)
    d.text((bx + 14, 88), "FREE", font=fp, fill=(30, 18, 8))
    ft = font("Bricolage.ttf", 96, "ExtraBold")
    fr = font("Inter.ttf", 40, "Medium")
    stukken, x = [], 92
    for deel, kl in titel:
        stukken.append(((x, 168), deel, ft, kl))
        x += d.textlength(deel, font=ft)
    stukken.append(((96, 300), regel, fr, ZACHT))
    schaduw_tekst(img, stukken)


def pil(img, xy, tekst, kleur, rand=None, maat=36):
    d = ImageDraw.Draw(img)
    f = font("Inter.ttf", maat, "Bold")
    x, y = xy
    tw = d.textlength(tekst, font=f)
    h = maat + 30
    d.rounded_rectangle((x, y, x + tw + 48, y + h), radius=h // 2, fill=(22, 14, 30, 235), outline=rand or kleur, width=3)
    d.text((x + 24, y + 13), tekst, font=f, fill=kleur)
    return x + tw + 48


def verder(c, p, f):
    """Punt p verder van c af (factor f): zo staan getal en rode tekst los van de lijnen."""
    return (c[0] + (p[0] - c[0]) * f, c[1] + (p[1] - c[1]) * f)


def boog(img, b, schaal=2.2):
    """Gradenboog in de stijl van waaier.teken_een van de add-on, op de punten uit previews.json (boog_dij)."""
    c = tuple(b["centrum"])
    laag = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(laag)
    rand = [tuple(p) for p in b["boog"] if p]
    d.polygon([c] + rand, fill=(20, 12, 28, 110))
    d.polygon([c] + rand, fill=(255, 255, 255, 46))
    if b["voorbij"] and b["rood_vlak"]:
        d.polygon([c] + [tuple(p) for p in b["rood_vlak"] if p], fill=(*ROOD, 120))
    d.line([c, tuple(b["as_eind"])], fill=(255, 255, 255, 150), width=int(2 * schaal))
    d.line([c, tuple(b["grens_eind"])], fill=(255, 255, 255, 235), width=int(3 * schaal))
    d.line(rand, fill=(255, 255, 255, 235), width=int(3 * schaal), joint="curve")
    for g, p0, p1 in b["streepjes"]:
        p0, p1 = complex(*p0), complex(*p1)
        r = p1 - p0
        if abs(r) == 0:
            continue
        e = p0 + r / abs(r) * (14 if g % 10 == 0 else 8) * schaal
        d.line([(p0.real, p0.imag), (e.real, e.imag)], fill=(255, 255, 255, 235), width=int(2 * schaal))
    if b["pose_eind"]:
        d.line([c, tuple(b["pose_eind"])], fill=(*ROOD, 255) if b["voorbij"] else (255, 255, 255, 255), width=int(4 * schaal))
    rand_laag = laag.split()[3].point(lambda v: 255 if v > 120 else 0).filter(ImageFilter.MaxFilter(7))
    img.paste(Image.new("RGBA", img.size, (0, 0, 0, 200)), (0, 0), rand_laag)
    img.alpha_composite(laag)
    d2 = ImageDraw.Draw(img)
    f = font("Inter.ttf", 58, "Bold")
    # getal net buiten de grenslijn, aan de kant van het gestrekte been (links ervan), los van de pose-lijn
    lx, ly = verder(c, b["grens_eind"], 1.42)
    d2.text((lx - 20, ly), b["tekst"], font=f, fill=CREME, anchor="rm", stroke_width=5, stroke_fill=(0, 0, 0))
    if b["voorbij"] and b["voorbij_tekst"]:
        # Daan #650 moet 4: los van "20°"; onder de laars, rechts van het getal
        px_, py_ = b["pose_eind"]
        d2.text((W - 60, ly + 92), b["voorbij_tekst"], font=font("Inter.ttf", 50, "Bold"), fill=ROOD, anchor="rm",
                stroke_width=5, stroke_fill=(0, 0, 0))


def opslaan(img, naam):
    p = os.path.join(UIT, f"{naam}-{RONDE}-1920x1080.jpg")
    img.convert("RGB").save(p, quality=92)
    print("klaar", p)


# 2. Bends ±20°: heel been op de grens (20°)
img = Image.open(os.path.join(BRON, "pv-boog-render.png")).convert("RGBA").resize((W, H))
links_donker(img, 1100, 180)
boog(img, M["boog"]["boog_dij"])
kop(img, [("See how far ", CREME), ("it bends", GOUD)], "Measured on your mesh, before you print.")
pil(img, (96, 390), f"Bends ±{G['bends']}°", CREME, rand=GOUD, maat=48)
schaduw_tekst(img, [((100, 500), "The gauge follows the Bend slider live.", font("Inter.ttf", 34, "Medium"), ZACHT)])
opslaan(img, "gratis-preview-2-bends")

# 3. Too far: 35°, rood vlak voorbij 20°, uitvergroting met Exploded view
img = Image.open(os.path.join(BRON, "pv-rood-render.png")).convert("RGBA").resize((W, H))
links_donker(img, 1100, 180)
b = M["rood"]["boog_dij"]
boog(img, b)
kop(img, [("Too far? ", CREME), ("It turns red.", ROOD)], "Bend past the limit and you see by how much.")
pil(img, (96, 390), b["voorbij_tekst"], ROOD, maat=48)
zm = Image.open(os.path.join(BRON, "pv-zoom-render.png")).convert("RGBA").resize((W, H))
D, z = 430, float(os.environ.get("TK_ZOOM", "1.35"))
mx, my = M["zoom"]["midden_px"]
mx += float(os.environ.get("TK_ZOOM_DX", "0"))
w = int(D * z)
uit = zm.crop((int(mx - w / 2), int(my - w / 2), int(mx - w / 2) + w, int(my - w / 2) + w)).resize((D, D), Image.LANCZOS)
masker = Image.new("L", (D, D), 0)
ImageDraw.Draw(masker).ellipse((0, 0, D - 1, D - 1), fill=255)
ox, oy = 150, 540
d = ImageDraw.Draw(img)
rp = M["rood"]["rood_px"]
kx = sum(p[0] for p in rp) / len(rp)
ky = sum(p[1] for p in rp) / len(rp)
d.line([(ox + D - 20, oy + D * 0.40), (kx - 20, ky)], fill=ROOD, width=4)
d.ellipse((kx - 20, ky - 20, kx + 20, ky + 20), outline=ROOD, width=4)
img.paste(uit, (ox, oy), masker)
d.ellipse((ox - 3, oy - 3, ox + D + 3, oy + D + 3), outline=ROOD, width=6)
schaduw_tekst(img, [((ox + D + 34, oy + D - 96), "Exploded view:", font("Inter.ttf", 32, "Bold"), CREME),
                    ((ox + D + 34, oy + D - 52), "the faces that collide are red", font("Inter.ttf", 32, "Medium"), ZACHT)])
opslaan(img, "gratis-preview-3-te-ver")
