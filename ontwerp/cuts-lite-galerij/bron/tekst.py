"""Galerij Click Cuts Lite (issue #612), stap 3: titel, één regel en aanwijzingen op de render.

python3 tekst.py <modus> <render.png> <render.json> <snij.json> <uit.jpg> <icoon.svg>

1920x1080 (galerijbeelden 2 tot 4 op Blender Extensions). Elk beeld: één titel en één regel wat Lite doet, klein merk
linksonder. Alle cijfers komen uit snij.json (de knoppen van Lite) en render.json (maten in de scène).
Lettertype Poppins (OFL 1.1).
"""
import json
import os
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

MODUS, RENDER, RMETA, SMETA, UIT, ICOON = sys.argv[1:7]
CREME, GOUD, ZACHT, ROOD = (255, 246, 230), (255, 210, 92), (222, 212, 232), (255, 96, 86)
DONKER = (30, 20, 40)
W, H = 1920, 1080
rm, sm = json.load(open(RMETA)), json.load(open(SMETA))
FD = "/usr/share/fonts/truetype/google-fonts"


def font(naam, maat):
    p = os.path.join(FD, naam)
    return ImageFont.truetype(p if os.path.exists(p) else os.path.join(FD, "Poppins-Bold.ttf"), maat)


def icoon(maat):
    p = UIT + f"._icoon_{maat}.png"
    os.system(f"rsvg-convert -w {maat} '{ICOON}' -o '{p}'")
    im = Image.open(p).convert("RGBA")
    os.remove(p)
    return im


def tekst(img, xy, t, f, kleur, anchor="la", schaduw=200):
    laag = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(laag).text((xy[0], xy[1] + 3), t, font=f, fill=(0, 0, 0, schaduw), anchor=anchor)
    img.alpha_composite(laag.filter(ImageFilter.GaussianBlur(7)))
    ImageDraw.Draw(img).text(xy, t, font=f, fill=kleur, anchor=anchor)


def kop(img, titel, regel, x=72, y=58, maat=92, rmaat=40):
    ft = font("Poppins-Bold.ttf", maat)
    regels = titel.split("\n")
    for i, r in enumerate(regels):
        tekst(img, (x, y + i * int(maat * 1.12)), r, ft, CREME)
    y2 = y + len(regels) * int(maat * 1.12) + 12
    fr = font("Poppins-Medium.ttf", rmaat)
    for i, r in enumerate(regel.split("\n")):
        tekst(img, (x + 3, y2 + i * 54), r, fr, ZACHT)
    return y2 + len(regel.split("\n")) * 54


def merk(img, x=72, y=H - 104):
    ic = icoon(56)
    img.alpha_composite(ic, (x, y))
    f = font("Poppins-Bold.ttf", 36)
    tekst(img, (x + 72, y + 28), "Click Cuts Lite", f, CREME, anchor="lm")
    d = ImageDraw.Draw(img)
    bx = x + 72 + d.textlength("Click Cuts Lite", font=f) + 18
    d.rounded_rectangle((bx, y + 9, bx + 92, y + 47), 19, fill=GOUD)
    d.text((bx + 46, y + 28), "FREE", font=font("Poppins-Bold.ttf", 25), fill=(40, 24, 50), anchor="mm")


def label(img, xy, t, kleur, rand, maat=34, anchor="mm"):
    d = ImageDraw.Draw(img)
    f = font("Poppins-SemiBold.ttf", maat)
    w = d.textlength(t, font=f)
    x, y = xy
    if anchor == "lm":
        x += w / 2 + 22
    laag = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(laag).rounded_rectangle((x - w / 2 - 22, y - 28 + 8, x + w / 2 + 22, y + 28 + 8), 28, fill=(0, 0, 0, 170))
    img.alpha_composite(laag.filter(ImageFilter.GaussianBlur(12)))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((x - w / 2 - 22, y - 28, x + w / 2 + 22, y + 28), 28, fill=DONKER + (238,), outline=rand, width=3)
    d.text((x, y), t, font=f, fill=kleur, anchor="mm")


img = Image.open(RENDER).convert("RGBA").resize((W, H), Image.LANCZOS)
pennen = sum(p["n"] for p in sm["pennen"])
pen_d = sm["pennen"][0]["d"]

if MODUS == "bed":
    hoog = rm["heel_mm"][2]
    dh = sorted(round(d[2]) for d in rm["delen_mm"])
    regel1 = os.environ.get("LT_REGEL1", "One straight cut with pins. Both parts fit a 256 mm printer.")
    kop(img, "Too big for your printer? Cut it.", regel1)
    px = rm["px"]
    if os.environ.get("LT_GRENS") == "1":  # ronde 2 (Daan #619 M1): rode lijn op 256 mm over de bovenrand links
        lt = px["links_top"]
        bw = int(os.environ.get("LT_GRENS_HALF", "360"))
        gl = Image.new("RGBA", img.size, (0, 0, 0, 0))
        ImageDraw.Draw(gl).line((lt[0] - bw, lt[1], lt[0] + bw, lt[1]), fill=ROOD + (230,), width=10)
        img.alpha_composite(gl.filter(ImageFilter.GaussianBlur(6)))
        dd = ImageDraw.Draw(img)
        dd.line((lt[0] - bw, lt[1], lt[0] + bw, lt[1]), fill=ROOD, width=4)
        tekst(img, (lt[0] + bw + 14, lt[1]), "256 mm", font("Poppins-SemiBold.ttf", 30), ROOD, anchor="lm")
    label(img, (px["links_top"][0] + 30, 272), f"{hoog:.0f} mm tall: too big for 256 mm", ROOD, ROOD)
    label(img, (px["rechts_top"][0] - 30, 272), f"2 parts: {dh[0]} and {dh[1]} mm tall", GOUD, GOUD)
    k = rm["px"]["kop"]
    d = ImageDraw.Draw(img)

elif MODUS == "pen":
    kop(img, "Pins with clearance", f"Round {pen_d:g} mm pins, placed where the wall is thick.",
        x=1000, y=70, maat=88, rmaat=35)
    ds = rm["doorsnede"]
    src = Image.open(ds["pad"]).convert("RGBA")
    mpx = 1 / ds["mm_per_px"]
    cx, cy = ds["midden_px"]
    C = int(os.environ.get("LT_CROP", "620"))
    dx, dz = float(os.environ.get("LT_CROP_DX", "1.2")), float(os.environ.get("LT_CROP_DZ", "1.0"))
    ox, oy = int(cx + dx * mpx - C / 2), min(int(cy + dz * mpx - C / 2), src.height - C)
    crop = src.crop((ox, oy, ox + C, oy + C))
    N = int(os.environ.get("LT_INZET_N", "500"))
    f = N / C
    crop = crop.resize((N, N), Image.LANCZOS)
    X0, Y0 = int(os.environ.get("LT_INZET_X", "1004")), int(os.environ.get("LT_INZET_Y", "300"))
    # lijn van de pen in de render naar het vak
    g = rm["gat_px"]
    d = ImageDraw.Draw(img)
    d.line((g[0], g[1] - 18, X0, Y0 + N // 2), fill=GOUD + (255,), width=3)
    d.ellipse((g[0] - 26, g[1] - 44, g[0] + 26, g[1] + 8), outline=GOUD, width=3)
    laag = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(laag).rounded_rectangle((X0 - 6, Y0 + 6, X0 + N + 6, Y0 + N + 18), 26, fill=(0, 0, 0, 190))
    img.alpha_composite(laag.filter(ImageFilter.GaussianBlur(18)))
    masker = Image.new("L", (N, N), 0)
    ImageDraw.Draw(masker).rounded_rectangle((0, 0, N - 1, N - 1), 24, fill=255)
    img.paste(crop, (X0, Y0), masker)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((X0, Y0, X0 + N - 1, Y0 + N - 1), 24, outline=GOUD, width=4)

    def naar(xmm, zmm):  # mm rond het gatmidden naar beeldpixels
        return X0 + (cx + xmm * mpx - ox) * f, Y0 + (cy - zmm * mpx - oy) * f

    sp = ds["r_gat"] - ds["r_pen"]
    # speling rechts van de pen
    gx, gy = naar((ds["r_pen"] + ds["r_gat"]) / 2, -3.0)
    d.line((gx + 4, gy, X0 + N + 30, gy), fill=GOUD, width=3)
    d.ellipse((gx - 9, gy - 9, gx + 9, gy + 9), outline=GOUD, width=3)
    label(img, (X0 + N + 30, gy), f"{sp:.2f} mm per side", CREME, GOUD, maat=30, anchor="lm")
    # lucht onder de pen
    lucht = ds["diepte"] - 12.0 / 2
    bx, by = naar(0.0, -(ds["diepte"] + 12.0 / 2) / 2)
    d = ImageDraw.Draw(img)
    d.line((bx, by, X0 + N + 30, by), fill=GOUD, width=3)
    d.ellipse((bx - 9, by - 9, bx + 9, by + 9), outline=GOUD, width=3)
    label(img, (X0 + N + 30, by), f"{lucht:.1f} mm under the pin", CREME, GOUD, maat=30, anchor="lm")
    if os.environ.get("LT_DELEN") == "1":  # ronde 2 (Daan #619 M2): zeg welk vlak welk deel is
        fd = font("Poppins-Bold.ttf", 24)
        for zmm, t_ in ((3.5, "TOP\nPART"), (-3.5, "BOTTOM\nPART")):
            ty = naar(0.0, zmm)[1]
            for j, rg in enumerate(t_.split("\n")):
                tekst(img, (X0 + 22, ty + (j - 0.5) * 30), rg, fd, (255, 255, 255), anchor="lm", schaduw=150)
        px_, py_ = naar(0.0, 0.0)
        d = ImageDraw.Draw(img)
        d.text((px_, py_), "PIN", font=fd, fill=(70, 52, 30), anchor="mm")
    fl = font("Poppins-Medium.ttf", 28)
    tekst(img, (X0 + 4, Y0 + N + 26), os.environ.get("LT_ONDERSCHRIFT", "Cut through one pin and its two holes"), fl, ZACHT)
    # startwaarde per materiaal
    tekst(img, (X0 + 4, Y0 + N + 82), "Start clearance per material, per side:", font("Poppins-SemiBold.ttf", 30), CREME)
    tekst(img, (X0 + 4, Y0 + N + 124), "PLA 0.20 · PETG 0.25 · ABS/ASA 0.25", font("Poppins-Medium.ttf", 30), GOUD)
    tekst(img, (X0 + 4, Y0 + N + 166), "TPU 0.30 · Resin 0.10 mm", font("Poppins-Medium.ttf", 30), GOUD)

else:  # meer
    n_snedes = len(sm["snedes"])
    n_delen = len(sm["delen"])
    kop(img, "Need more pieces?\nCut again.", "Click a part and cut it again, with new pins.",
        maat=96, y=150)
    d = ImageDraw.Draw(img)
    fy = 560
    for i, (getal, wat) in enumerate(((n_snedes, "cuts"), (n_delen, "parts"), (pennen, f"pins of {pen_d:g} mm"))):
        y = fy + i * 92
        tekst(img, (76, y), str(getal), font("Poppins-Bold.ttf", 72), GOUD, anchor="lm")
        tekst(img, (150, y + 4), wat, font("Poppins-Medium.ttf", 40), CREME, anchor="lm")
    tekst(img, (78, fy + 3 * 92 - 10), "on this horse, straight from the panel", font("Poppins-Medium.ttf", 28), ZACHT,
          anchor="lm")

if MODUS != "bed":  # bij bed loopt de rand van het bouwvolume door de hoek
    merk(img)
img.convert("RGB").save(UIT, quality=93)
print("klaar", UIT)
