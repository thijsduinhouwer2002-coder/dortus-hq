"""itch.io-omslag van Click Cuts (630x500, verhouding 315:250) uit de render van het GESLAAGDE paard-hoofdbeeld.
Bram, 4 dec 2026, issue #827.

python3 omslag_cuts.py <uitmap> [r1]

Geen nieuwe render en geen AI-beeld: een bredere uitsnede van dezelfde Blender-render als het hoofdbeeld
(ontwerp/cuts-hoofdbeeld/beelden/paard-render.jpg, paard voor en na de echte knop Split to fit), met dezelfde
opbouw als het GESLAAGDE Gumroad-vierkant (ontwerp/cuts-hoofdbeeld/bron/vierkant.py, blinde test 26 nov,
Gemini 1,0 en ChatGPT 1,0): icoon en "Click Cuts" bovenaan, "Too big to print? One click.", pil "Blender add-on",
"1 click" met pijl, en de twee labels met cijfers uit paard.json. Maakt 1260x1000 (werkmaat) en schaalt naar
630x500 en 315x250 (zo toont itch.io hem in lijsten).
"""
import json
import math
import os
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

HIER = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HIER, "..", "..", "..", ".."))
RENDER = os.path.join(REPO, "ontwerp/cuts-hoofdbeeld/beelden/paard-render.jpg")
META = os.path.join(REPO, "ontwerp/cuts-hoofdbeeld/beelden/paard.json")
ICOON = os.path.join(REPO, "producten/blender-splitser/merk/icoon.svg")
BRIC = "/mnt/skills/examples/canvas-design/canvas-fonts/BricolageGrotesque-Bold.ttf"
INTER_B = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
INTER_SB = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"

UIT = sys.argv[1]
RONDE = sys.argv[2] if len(sys.argv) > 2 else "r1"
os.makedirs(UIT, exist_ok=True)
CREME, GOUD = (255, 246, 230), (255, 196, 84)
X0, X1 = 700, 2375            # uitsnede in render-pixels (2400x1350), 1675 breed
ONDER = 1130                  # onderkant van de uitsnede, ruimte voor de labels
H = round((X1 - X0) * 250 / 315)  # 1214: hoogte van het doek in render-pixels
BOVEN = H - ONDER             # lucht die boven de render wordt bijgemaakt
SW, SH = 1260, 1000
F = SW / (X1 - X0)


def icoon(maat):
    p = os.path.join(UIT, f"_icoon_{maat}.png")
    os.system(f"rsvg-convert -w {maat} '{ICOON}' -o '{p}'")
    im = Image.open(p).convert("RGBA")
    os.remove(p)
    return im


def schaduwtekst(img, xy, tekst, f, kleur, schaduw=10, anchor="la"):
    laag = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(laag).text(xy, tekst, font=f, fill=(0, 0, 0, 190), anchor=anchor)
    img.alpha_composite(laag.filter(ImageFilter.GaussianBlur(schaduw)))
    ImageDraw.Draw(img).text(xy, tekst, font=f, fill=kleur, anchor=anchor)


def pijl(img, x0, y0, x1, y1, kleur, dik=8):
    d = ImageDraw.Draw(img)
    mx, my = (x0 + x1) / 2, min(y0, y1) - 55
    pts = []
    for i in range(41):
        t = i / 40
        pts.append(((1 - t) ** 2 * x0 + 2 * (1 - t) * t * mx + t ** 2 * x1,
                    (1 - t) ** 2 * y0 + 2 * (1 - t) * t * my + t ** 2 * y1))
    d.line(pts[:-3], fill=kleur, width=dik, joint="curve")
    (ax, ay), (bx, by) = pts[-6], pts[-1]
    h = math.atan2(by - ay, bx - ax)
    L = 26
    d.polygon([(bx, by), (bx - L * math.cos(h - 0.45), by - L * math.sin(h - 0.45)),
               (bx - L * math.cos(h + 0.45), by - L * math.sin(h + 0.45))], fill=kleur)


def naar(x, y):
    """render-pixel naar omslag-pixel"""
    return (x - X0) * F, (y + BOVEN) * F


def main():
    meta = json.load(open(META))
    r = Image.open(RENDER).convert("RGB").resize((2400, 1350), Image.LANCZOS)
    W = X1 - X0
    stuk = r.crop((X0, 0, X1, ONDER))
    doek = Image.new("RGB", (W, H))
    lucht = stuk.crop((0, 0, W, 4)).resize((W, BOVEN + 40)).filter(ImageFilter.GaussianBlur(30))
    doek.paste(lucht, (0, 0))
    doek.paste(stuk, (0, BOVEN))
    naad = doek.crop((0, BOVEN - 20, W, BOVEN + 40)).filter(ImageFilter.GaussianBlur(12))
    doek.paste(naad, (0, BOVEN - 20))
    img = doek.resize((SW, SH), Image.LANCZOS).convert("RGBA")
    m = Image.new("L", (1, SH), 0)
    for y in range(SH):
        m.putpixel((0, y), int(130 * max(0.0, 1 - y / 300) ** 1.4))
    img.paste(Image.new("RGBA", (SW, SH), (12, 7, 18, 255)), (0, 0), m.resize((SW, SH)))

    x = 52
    ic = icoon(112)
    img.alpha_composite(ic, (x, 40))
    schaduwtekst(img, (x + 134, 40 + 58), "Click Cuts", ImageFont.truetype(BRIC, 150), CREME, schaduw=14,
                 anchor="lm")
    fs = ImageFont.truetype(BRIC, 60)
    y = 178
    d = ImageDraw.Draw(img)
    t1 = "Too big to print? "
    w1 = d.textlength(t1, font=fs)
    schaduwtekst(img, (x, y), t1, fs, CREME)
    schaduwtekst(img, (x + w1, y), "One click.", fs, GOUD)
    fpil = ImageFont.truetype(INTER_B, 28)
    tp = "Blender add-on"
    px0 = x + w1 + d.textlength("One click.", font=fs) + 24
    bb = d.textbbox((0, 0), tp, font=fpil)
    d.rounded_rectangle((px0, y + 6, px0 + bb[2] + 32, y + 64), radius=29, fill=(24, 16, 30, 235),
                        outline=GOUD + (255,), width=3)
    d.text((px0 + 16, y + 35 - (bb[3] + bb[1]) / 2), tp, font=fpil, fill=CREME)

    v, n, b = meta["vak_voor"], meta["vak_na"], meta["vak_bed"]
    vx1, vy1 = naar(v[1] * 2400, v[3] * 1350)
    nx0, ny0 = naar(n[0] * 2400, n[2] * 1350)
    nx1, ny1 = naar(n[1] * 2400, n[3] * 1350)
    _, by0 = naar(0, b[2] * 1350)
    _, by1 = naar(0, b[3] * 1350)
    bx_mid, _ = naar((b[0] + b[1]) / 2 * 2400, 0)
    py = by0 + 0.15 * (by1 - by0)
    pijl(img, vx1 + 10, py, nx0 - 4, py, GOUD)
    schaduwtekst(img, ((vx1 + nx0) / 2, py - 108), "1 click", ImageFont.truetype(BRIC, 50), GOUD, anchor="ma")
    onder = min(max(vy1, ny1) + 8, SH - 104)
    fl = ImageFont.truetype(INTER_B, 40)
    fk = ImageFont.truetype(INTER_SB, 36)
    schaduwtekst(img, (bx_mid, onder), f"{meta['hoogte_mm']:.0f} mm tall", fl, CREME, schaduw=6, anchor="ma")
    schaduwtekst(img, (bx_mid, onder + 48), f"gold box: {meta['bed_mm']:.0f} mm bed", fk, GOUD, schaduw=6,
                 anchor="ma")
    nm = (nx0 + nx1) / 2
    schaduwtekst(img, (nm, onder), f"{meta['stukken']} parts, {meta['pennen']} pins", fl, CREME, schaduw=6,
                 anchor="ma")
    schaduwtekst(img, (nm, onder + 48), "every part fits", fk, GOUD, schaduw=6, anchor="ma")

    rgb = img.convert("RGB")
    for w, h in ((630, 500), (315, 250)):
        rgb.resize((w, h), Image.LANCZOS).save(os.path.join(UIT, f"itchio-cuts-omslag-{RONDE}-{w}x{h}.png"),
                                               optimize=True)
    print("klaar", H, BOVEN)


main()
