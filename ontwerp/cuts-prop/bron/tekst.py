"""Tekst op het prop-hoofdbeeld van Click Cuts (Beeldmaker, 7 dec 2026, issue #1013).

python3 tekst.py <render.png> <render.json> <uit.jpg> <breed|vierkant> <fontmap> <icoon.svg>

Kop "Too big for your printer? Split it to fit." en één regel wat het doet. In het beeld: de lengte van het
zwaard en het bouwvolume, het nummer van elk stuk onder dat stuk, en hoeveel stukken en pennen de add-on maakte.
Alle getallen komen uit render.json (wat de add-on meldde), niet verzonnen.
Letters: Bricolage Grotesque Bold en Instrument Sans (beide OFL).
"""
import json
import math
import os
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

RENDER, META, UIT, VORM, FONTS, ICOON = sys.argv[1:7]
KAART = sys.argv[7] if len(sys.argv) > 7 else None  # close-up van snijvlak 1-2 (snijvlak.py), echte gaten en nummer
CREME, GOUD, ZACHT, NACHT = (255, 246, 230), (255, 210, 92), (222, 212, 232), (24, 16, 32)


def font(naam, maat):
    return ImageFont.truetype(os.path.join(FONTS, naam), maat)


def icoon(maat):
    p = UIT + f"._icoon_{maat}.png"
    os.system(f"rsvg-convert -w {maat} '{ICOON}' -o '{p}'")
    im = Image.open(p).convert("RGBA")
    os.remove(p)
    return im


def schaduwtekst(img, xy, tekst, f, kleur, schaduw=10, anchor="la"):
    laag = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(laag).text(xy, tekst, font=f, fill=(0, 0, 0, 190), anchor=anchor)
    laag = laag.filter(ImageFilter.GaussianBlur(schaduw))
    img.alpha_composite(laag)
    ImageDraw.Draw(img).text(xy, tekst, font=f, fill=kleur, anchor=anchor)


def labelpaar(img, x, y, boven, onder, fb, fo, anchor="la"):
    schaduwtekst(img, (x, y), boven, fb, CREME, schaduw=6, anchor=anchor)
    schaduwtekst(img, (x, y + fb.size * 1.25), onder, fo, GOUD, schaduw=6, anchor=anchor)


def kaart(img, x, y, w, k):
    """Kaart met de close-up van snijvlak 1-2: de pengaten, pennen en het gegraveerde nummer van de add-on."""
    h = int(w * 9 / 16)
    foto = Image.open(KAART).convert("RGBA")
    fw, fh = foto.size
    foto = foto.crop((int(0.27 * fw), int(0.17 * fh), int(0.80 * fw), int(0.70 * fh))).resize((w, h), Image.LANCZOS)
    masker = Image.new("L", (w, h), 0)
    ImageDraw.Draw(masker).rounded_rectangle((0, 0, w - 1, h - 1), radius=int(22 * k), fill=255)
    schaduw = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(schaduw).rounded_rectangle((x, y + 10 * k, x + w, y + h + 10 * k), radius=int(22 * k),
                                              fill=(0, 0, 0, 200))
    img.alpha_composite(schaduw.filter(ImageFilter.GaussianBlur(18 * k)))
    img.paste(foto, (x, y), masker)
    ImageDraw.Draw(img).rounded_rectangle((x, y, x + w - 1, y + h - 1), radius=int(22 * k), outline=GOUD,
                                          width=max(2, int(3 * k)))
    f = font("InstrumentSans-Bold.ttf", int(30 * k))
    regels = ["Cut 1-2: pins and engraved part number"] if VORM == "breed" else ["Cut 1-2: pins and", "engraved part number"]
    for i, r in enumerate(regels):
        schaduwtekst(img, (x + w / 2, y + h + 20 * k + i * 38 * k), r, f, CREME, schaduw=6, anchor="ma")


def main():
    meta = json.load(open(META))
    img = Image.open(RENDER).convert("RGBA")
    W, H = img.size
    k = W / 2400 if VORM == "breed" else W / 1600
    # donker verloop bovenaan achter de kop
    verloop = Image.new("L", (W, H), 0)
    dv = ImageDraw.Draw(verloop)
    tot = int(H * (0.42 if VORM == "breed" else 0.45))
    for y in range(tot):
        dv.line([(0, y), (W, y)], fill=int(170 * (1 - y / tot) ** 1.4))
    img = Image.composite(Image.new("RGBA", (W, H), (14, 8, 20, 255)), img, verloop)

    x = int(110 * k)
    ic_m = int(96 * k)
    img.alpha_composite(icoon(ic_m), (x, int(80 * k)))
    schaduwtekst(img, (x + ic_m + int(26 * k), int(80 * k) + ic_m // 2), "Click Cuts",
                 font("BricolageGrotesque-Bold.ttf", int(64 * k)), CREME, anchor="lm")
    schaduwtekst(img, (x + ic_m + int(26 * k) + int(380 * k), int(80 * k) + ic_m // 2), "Blender add-on",
                 font("InstrumentSans-Regular.ttf", int(38 * k)), ZACHT, schaduw=6, anchor="lm")
    kop = font("BricolageGrotesque-Bold.ttf", int((112 if VORM == "breed" else 118) * k))
    y = int(215 * k)
    schaduwtekst(img, (x, y), "Too big for your printer?", kop, CREME)
    y += int(kop.size * 1.08)
    schaduwtekst(img, (x, y), "Split it to fit.", kop, GOUD)
    y += int(kop.size * 1.22)
    regel = font("InstrumentSans-Regular.ttf", int(42 * k))
    zin = "Cuts big props into parts that fit your printer bed, with pins and part numbers."
    if VORM == "vierkant":
        for deel in ("Cuts big props into parts that fit your printer bed,", "with pins and part numbers."):
            schaduwtekst(img, (x, y), deel, regel, ZACHT, schaduw=6)
            y += int(regel.size * 1.3)
    else:
        schaduwtekst(img, (x, y), zin, regel, ZACHT, schaduw=6)

    # labels in de scène
    fb = font("InstrumentSans-Bold.ttf", int(40 * k))
    fo = font("InstrumentSans-Regular.ttf", int(34 * k))
    v, n, b = meta["vak_voor"], meta["vak_na"], meta["vak_bed"]
    vy = (v[2] + v[3]) / 2 * H
    if VORM == "breed":
        labelpaar(img, v[1] * W + 40 * k, vy - fb.size * 1.1, f"Sword: {meta['lengte_mm']:.0f} mm long",
                  f"gold box: {meta['bed_mm']:.0f} mm printer bed", fb, fo)
    else:
        labelpaar(img, v[1] * W, v[2] * H - fb.size * 2.9, f"Sword: {meta['lengte_mm']:.0f} mm long",
                  f"gold box: {meta['bed_mm']:.0f} mm printer bed", fb, fo, anchor="ra")
    # nummer van elk stuk (sj_stuk van de add-on) onder dat stuk
    fn = font("InstrumentSans-Bold.ttf", int(30 * k))
    r = int(25 * k)
    bodems = sorted(st["vak"][3] for st in meta["stuk"])
    onder = bodems[len(bodems) // 2] * H + 18 * k  # één rij onder de meeste stukken
    for st in meta["stuk"]:
        cx = (st["vak"][0] + st["vak"][1]) / 2 * W
        cy = onder + r
        if st["vak"][3] * H > onder + 30 * k:  # stuk dat verder naar beneden steekt (stang): naast de stang
            cx = (st["vak"][0] + 0.72 * (st["vak"][1] - st["vak"][0])) * W
        d = ImageDraw.Draw(img)
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=GOUD)
        d.text((cx, cy + 1), str(st["nr"]), font=fn, fill=NACHT, anchor="mm")
    ly = max(onder + 2 * r + 30 * k, n[3] * H + 24 * k)
    schaduwtekst(img, (W / 2, ly), f"{meta['stukken']} parts, {meta['pennen']} pins: every part fits the bed",
                 fb, CREME, schaduw=6, anchor="ma")

    if KAART:
        if VORM == "breed":
            kx, ky, kw = int(1690 * k), int(140 * k), int(600 * k)
        else:
            kx, ky, kw = int(1100 * k), int(610 * k), int(440 * k)
        kaart(img, kx, ky, kw, k)

    rgb = img.convert("RGB")
    doel = (1920, 1080) if VORM == "breed" else (1200, 1200)
    rgb.resize(doel, Image.LANCZOS).save(UIT, quality=92)
    print("klaar", UIT)


main()
