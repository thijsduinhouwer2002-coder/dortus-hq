"""Beelden gratis voorbeeldfiguur (14 dec 2026). Zelfde opbouw als ontwerp/pro-avatar-kit-d (kit D), weinig tekst,
zoals de best gedownloade poseerbare figuren op Printables (beeld van de figuur zelf, geen tekstbord).

    python opmaak.py <map met <N>_render_kit_figuur.png, <N>_render_kit_uit.png, <N>_uitslag.json> <N> <uitmap>

Maakt <N>-hoofd-1600x1200.jpg (4:3, eerste beeld per platform), <N>-1200x1200.jpg, <N>-figuur-1200x1500.jpg
(alleen de geposeerde figuur) en <N>-delen-1600x1200.jpg (alleen de delen uit elkaar).
Alleen tekst die waar is, uit uitslag.json (GEZIEN): aantal delen, aantal gewrichten, 30 cm. Render, geen foto.
Letters: Poppins Bold en Montserrat (OFL, al in de repo).
"""
import json
import os
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

MAP, N, UIT = sys.argv[1:4]
os.makedirs(UIT, exist_ok=True)
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
POP = os.path.join(REPO, "commercie", "plaatsrij", "beelden", "2026-12-11-tipvideos", "Poppins-Bold.ttf")
MON = os.path.join(REPO, "commercie", "filmpjes", "regisseur-31", "fonts", "Montserrat.ttf")
CREME, GOUD, ZACHT, GRIJS = (255, 246, 230), (255, 205, 96), (206, 194, 222), (176, 162, 194)
u = json.load(open(os.path.join(MAP, f"{N}_uitslag.json"), encoding="utf-8"))
DELEN, GEW = u["delen"], len(u["gewrichten"])
FEIT = f"{DELEN} parts, {GEW} joints, 30 cm"
BRON = "Render in Blender, not a photo of a print. Free VRoid sample avatar, CC0."


def f(pad, maat):
    return ImageFont.truetype(pad, maat)


def achtergrond(w, h):
    bg = Image.new("RGB", (w, h), (29, 20, 38))
    gl = Image.new("L", (w, h), 0)
    ImageDraw.Draw(gl).ellipse((int(w * 0.2), int(h * 0.05), int(w * 1.05), int(h * 1.05)), fill=150)
    bg = Image.composite(Image.new("RGB", (w, h), (78, 50, 96)), bg, gl.filter(ImageFilter.GaussianBlur(w // 6)))
    return bg.convert("RGBA")


def zet(im, pad, vak):
    """Render (doorzichtig) zo groot mogelijk in vak (x0, y0, x1, y1), onderaan, met zachte schaduw."""
    r = Image.open(pad).convert("RGBA")
    r = r.crop(r.getbbox())
    x0, y0, x1, y1 = vak
    k = min((x1 - x0) / r.width, (y1 - y0) / r.height)
    r = r.resize((max(1, int(r.width * k)), max(1, int(r.height * k))), Image.LANCZOS)
    x, y = int(x0 + (x1 - x0 - r.width) / 2), int(y1 - r.height)
    s = Image.new("L", im.size, 0)
    ImageDraw.Draw(s).ellipse((x + r.width * 0.1, y1 - r.height * 0.03, x + r.width * 0.9, y1 + r.height * 0.03), fill=160)
    im = Image.composite(Image.new("RGBA", im.size, (10, 6, 14, 255)), im, s.filter(ImageFilter.GaussianBlur(18)))
    im.alpha_composite(r, (x, y))
    return im


def pil(d, x, y, t, font, k):
    tw = d.textlength(t, font=font)
    d.rounded_rectangle((x, y, x + tw + 30 * k, y + 46 * k), radius=23 * k, fill=GOUD)
    d.text((x + 15 * k, y + 23 * k), t, font=font, fill=(46, 31, 58), anchor="lm")


def bewaar(im, naam):
    p = os.path.join(UIT, naam)
    im.convert("RGB").save(p, quality=92)
    print("BEELD", p)


fig = os.path.join(MAP, f"{N}_render_kit_figuur.png")
dln = os.path.join(MAP, f"{N}_render_kit_uit.png")


def kop(im, W, H, k, links):
    d = ImageDraw.Draw(im)
    d.text((links, int(60 * k)), "Free poseable figure", font=f(POP, int(64 * k)), fill=CREME)
    pil(d, links, int(150 * k), FEIT, f(POP, int(26 * k)), k)
    d.rounded_rectangle((int(W*0.12), H - int(70 * k), int(W*0.88), H - int(18 * k)), radius=int(26*k), fill=(20, 13, 27))
    d.text((W / 2, H - int(44 * k)), BRON, font=f(POP, int(27 * k)), fill=CREME, anchor="mm")
    return d


# 1. hoofdbeeld 4:3: geposeerd groot rechts, delen kleiner links
W, H = 1600, 1200
k = 1.0
im = achtergrond(W, H)
im = zet(im, dln, (40, 560, 700, H - 100))
im = zet(im, fig, (700, 60, W - 40, H - 90))
# uitvergroting van een echte kogel en een echt scharnier (linkerarm uit de render van de delen, keuring: gewricht tonen)
r = Image.open(dln).convert("RGBA").crop((420, 195, 800, 345))
r = r.resize((r.width * 17 // 10, r.height * 17 // 10), Image.LANCZOS)
kx, ky = 60, 245
ImageDraw.Draw(im).rounded_rectangle((kx - 8, ky - 8, kx + r.width + 8, ky + r.height + 52), radius=18, fill=(20, 13, 27))
im.alpha_composite(r, (kx, ky))
ImageDraw.Draw(im).text((kx + r.width / 2, ky + r.height + 24), "Ball joint and hinge, up close",
                        font=f(POP, 26), fill=GOUD, anchor="mm")
kop(im, W, H, k, 60)
bewaar(im, f"{N}-hoofd-1600x1200.jpg")

# 2. vierkant
W, H = 1200, 1200
im = achtergrond(W, H)
im = zet(im, dln, (30, 330, 560, H - 100))
im = zet(im, fig, (520, 70, W - 30, H - 80))
kop(im, W, H, 0.85, 50)
bewaar(im, f"{N}-1200x1200.jpg")

# 3. alleen de figuur, staand
W, H = 1200, 1500
im = achtergrond(W, H)
im = zet(im, fig, (80, 60, W - 80, H - 90))
ImageDraw.Draw(im).text((W / 2, H - 40), BRON, font=f(POP, 26), fill=CREME, anchor="mm")
bewaar(im, f"{N}-figuur-1200x1500.jpg")

# 4. alleen de delen, met onderschrift
W, H = 1600, 1200
im = achtergrond(W, H)
im = zet(im, dln, (80, 150, W - 80, H - 110))
d = ImageDraw.Draw(im)
d.text((W / 2, 80), f"The {DELEN} parts, pulled apart", font=f(POP, 48), fill=CREME, anchor="mm")
d.text((W / 2, H - 40), BRON, font=f(POP, 26), fill=CREME, anchor="mm")
bewaar(im, f"{N}-delen-1600x1200.jpg")
