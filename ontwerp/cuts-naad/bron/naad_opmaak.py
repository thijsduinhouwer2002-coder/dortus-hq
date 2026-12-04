"""Opmaak galerijbeeld Click Cuts "naad van dichtbij" (Beeldmaker, 4 dec 2026).

    python3 naad_opmaak.py <naad.png> <fontmap met Bricolage.ttf en Inter.ttf> <icoon.svg> <uitmap> <s100.png>

<s100.png> (met s100.json ernaast): het hele paard in 12 stukken uit de lus (release cuts-lus-splits-1), klein in de
hoek, zodat je ziet waar deze twee stukken vandaan komen.

Leest naad.json (naast de png, uit naad_render.py) voor alle getallen en voor waar de pen en het nummer in beeld
staan. Maakt <uitmap>/naad-1920x1080.jpg (Gumroad), naad-2400x1200.jpg (Superhive) en naad.json.
"""
import json
import os
import subprocess
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

PNG, FONTS, ICOON, UIT, HEEL = sys.argv[1:6]
JH = json.load(open(os.path.splitext(HEEL)[0] + ".json", encoding="utf-8"))
os.makedirs(UIT, exist_ok=True)
J = json.load(open(os.path.splitext(PNG)[0] + ".json", encoding="utf-8"))
CREME, GOUD, ZACHT, GROEN = (255, 246, 230), (255, 210, 92), (222, 212, 232), (120, 230, 150)

PEN = J["pen_d_mm"][0]
SPEL = J["speling_mm"][0]
NUM = max(J["nummers"], key=lambda n: n["hoogte_mm"])
A, B = J["stuk_onder"], J["stuk_boven"]
assert NUM["tekst"] == f"{A}-{B}", NUM


def font(naam, maat, gewicht="Regular"):
    f = ImageFont.truetype(os.path.join(FONTS, naam), maat)
    try:
        f.set_variation_by_name(gewicht)
    except Exception:  # noqa: BLE001
        pass
    return f


def schaduwtekst(img, xy, s, f, kleur, schaduw=8, anchor="la"):
    laag = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(laag).text(xy, s, font=f, fill=(0, 0, 0, 200), anchor=anchor)
    img.alpha_composite(laag.filter(ImageFilter.GaussianBlur(schaduw)))
    ImageDraw.Draw(img).text(xy, s, font=f, fill=kleur, anchor=anchor)


def wijzer(img, tekst, tx, ty, px, py, anchor):
    """Label met een dunne gouden lijn naar een punt in de render."""
    d = ImageDraw.Draw(img)
    d.line([(tx, ty), (px, py)], fill=GOUD + (230,), width=3)
    d.ellipse([px - 7, py - 7, px + 7, py + 7], outline=GOUD, width=3)
    f = font("Inter.ttf", 30, "SemiBold")
    bx = d.textbbox((0, 0), tekst, font=f)
    w, h = bx[2] - bx[0], bx[3] - bx[1]
    x = tx - w - 22 if anchor == "r" else tx + 6
    y = ty - h // 2 - 12
    d.rounded_rectangle([x - 16, y - 10, x + w + 16, y + h + 20], radius=12, fill=(22, 14, 30, 235), outline=GOUD, width=2)
    d.text((x - bx[0], y + 5 - bx[1]), tekst, font=f, fill=CREME)


def beeld(W, H):
    k = H / 1080
    bron = Image.open(PNG).convert("RGBA")
    if W / H > bron.width / bron.height:  # breder formaat: render schalen op breedte en midden houden
        s = W / bron.width
        bron = bron.resize((W, round(bron.height * s)), Image.LANCZOS)
        dy = (bron.height - H) // 2
        img = bron.crop((0, dy, W, dy + H))
        ox, oy, sx, sy = 0, -dy, W, bron.height
    else:
        img = bron.resize((W, H), Image.LANCZOS)
        ox, oy, sx, sy = 0, 0, W, H
    verloop = Image.new("L", (W, H), 0)
    dv = ImageDraw.Draw(verloop)
    for x in range(int(900 * k)):
        dv.line([(x, 0), (x, H)], fill=int(150 * (1 - x / (900 * k)) ** 1.5))
    img = Image.composite(Image.new("RGBA", (W, H), (14, 8, 20, 255)), img, verloop)

    def p(xy):
        return ox + xy[0] * sx, oy + xy[1] * sy

    # wijzers: naar de pen op het snijvlak en naar het gegraveerde nummer
    pen = min(J["pennen_xy"], key=lambda q: abs(q[0] - NUM["vak"][0]) + abs(q[1] - NUM["vak"][2]) + (q[0] > NUM["vak"][0]))
    px, py = p(pen)
    nx, ny = p((NUM["vak"][0], NUM["vak"][2]))
    wijzer(img, f"{PEN:g} mm pin", px - 230 * k, py + 190 * k, px, py + 4 * k, "r")
    wijzer(img, f"engraved {NUM['tekst']}", nx + 40 * k, ny - 120 * k, nx + 10 * k, ny - 8 * k, "l")

    d = ImageDraw.Draw(img)
    L = int(90 * k)
    ico = os.path.join(UIT, "_icoon.png")
    subprocess.run(["rsvg-convert", "-w", str(int(64 * k)), "-h", str(int(64 * k)), ICOON, "-o", ico], check=True)
    img.alpha_composite(Image.open(ico).convert("RGBA"), (L, int(84 * k)))
    os.remove(ico)
    d.text((L + 82 * k, 116 * k), "Click Cuts  ·  Add-on for Blender", font=font("Inter.ttf", int(28 * k), "SemiBold"),
           fill=ZACHT, anchor="lm")
    schaduwtekst(img, (L - 4, 200 * k), "Every part knows", font("Bricolage.ttf", int(80 * k), "Bold"), CREME)
    schaduwtekst(img, (L - 4, 292 * k), "where it goes.", font("Bricolage.ttf", int(80 * k), "Bold"), GOUD)
    d.multiline_text((L, 430 * k), "Split to fit adds pins and pin holes\nto every cut and engraves a part\n"
                     "number on each cut face.", font=font("Inter.ttf", int(32 * k)), fill=ZACHT, spacing=int(14 * k))
    # klein: het hele paard in stukken
    v = JH["vak_na"]
    hb = Image.open(HEEL).convert("RGBA")
    m = 0.02
    hb = hb.crop((int((v[0] - m) * hb.width), int((v[2] - m) * hb.height), int((v[1] + m) * hb.width),
                  int((v[3] + m) * hb.height)))
    ih = int(230 * k)
    hb = hb.resize((round(hb.width * ih / hb.height), ih), Image.LANCZOS)
    ix, iy = L, int(745 * k)
    kader = Image.new("RGBA", (hb.width + 2, hb.height + 2), (0, 0, 0, 0))
    msk = Image.new("L", hb.size, 0)
    ImageDraw.Draw(msk).rounded_rectangle([0, 0, hb.width - 1, hb.height - 1], radius=int(14 * k), fill=255)
    img.paste(hb, (ix, iy), msk)
    d.rounded_rectangle([ix, iy, ix + hb.width, iy + hb.height], radius=int(14 * k), outline=(120, 100, 140), width=2)
    d.multiline_text((ix + hb.width + 24 * k, iy + ih / 2), f"Close-up: parts {A} and {B}\nof the {JH['stukken']}-part horse.",
                     font=font("Inter.ttf", int(26 * k)), fill=(190, 178, 206), spacing=int(10 * k), anchor="lm")
    d.text((L, 610 * k), f"{PEN:g} mm pins, {SPEL:.2f} mm clearance", font=font("Inter.ttf", int(40 * k), "Bold"), fill=GROEN)
    d.text((L, 668 * k), f"{NUM['tekst']} on part {A} meets {B}-{A} on part {B}.", font=font("Inter.ttf", int(30 * k)),
           fill=ZACHT)
    d.text((L, 1010 * k), "Rendered in Blender with the add-on's own cuts.", font=font("Inter.ttf", int(22 * k)),
           fill=(150, 136, 168))
    return img.convert("RGB")


beeld(1920, 1080).save(os.path.join(UIT, "naad-1920x1080.jpg"), quality=92)
beeld(2400, 1200).save(os.path.join(UIT, "naad-2400x1200.jpg"), quality=92)
json.dump(J, open(os.path.join(UIT, "naad.json"), "w"), indent=1)
print("klaar")
