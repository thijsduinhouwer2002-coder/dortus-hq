"""Opmaak galerijbeeld #699: render van de Ranger (render_personage.py) plus een uitvergroting van de linkerelleboog
(zelfde script met HB_KNIE_CAM), titel en één regel wat het doet. Getallen komen uit de json van de render (wat de
add-on meldde), niet verzonnen.

    python3 opmaak.py <r1-render.png> <r1.json> <elleboog-render.png> <Inter.ttf> <uitmap> <naam>

Maakt <naam>-2400x1200.jpg (Superhive) en <naam>-1920x1080.jpg (Gumroad).
"""
import json
import os
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

RENDER, META, ELLE, FONT, UIT, NAAM = sys.argv[1:7]
os.makedirs(UIT, exist_ok=True)
CREME, GOUD, ZACHT = (255, 246, 230), (255, 196, 84), (214, 204, 226)
meta = json.load(open(META, encoding="utf-8"))
gew = meta.get("gewrichten") or []


def font(maat, gewicht):
    if os.path.isdir(FONT):   # map met losse gewichten (Inter-Bold.otf, ...) in plaats van een variabel lettertype
        return ImageFont.truetype(os.path.join(FONT, f"Inter-{gewicht}.otf"), maat)
    f = ImageFont.truetype(FONT, maat)
    try:
        f.set_variation_by_name(gewicht)
    except Exception:
        pass
    return f


def label_van(naam):
    for g in gew:
        t = g if isinstance(g, str) else str(g)
        if t.startswith(naam):
            return " · ".join(p.strip() for p in t.split("·")[:3])
    return naam


def maak(w, h):
    bron = Image.open(RENDER).convert("RGB")
    s = h / 1200 if w / h > 1.9 else h / 1080
    # render is 2400x1350; uitsnede met de figuur rechts, iets van de vloer weg
    bw, bh = bron.size
    kh = int(bw * h / w)
    top = max(0, int((bh - kh) * 0.35))
    beeld = bron.crop((0, top, bw, top + kh)).resize((w, h), Image.LANCZOS)
    d = ImageDraw.Draw(beeld)
    x0 = int(110 * s)
    y = int(120 * s)
    d.text((x0, y), "CLICK JOINTS PRO", font=font(int(34 * s), "SemiBold"), fill=GOUD)
    y += int(62 * s)
    for regel in ("Your character,", "ready to pose"):
        d.text((x0, y), regel, font=font(int(96 * s), "Bold"), fill=CREME)
        y += int(108 * s)
    y += int(14 * s)
    d.text((x0, y), os.environ.get("OPM_REGEL1", "Figure from rig puts working elbows and hips"), font=font(int(36 * s), "Regular"), fill=ZACHT)
    y += int(48 * s)
    d.text((x0, y), os.environ.get("OPM_REGEL2", "into a detailed, dressed model in one click."), font=font(int(36 * s), "Regular"), fill=ZACHT)
    # uitvergroting
    iw, ih = int(620 * s), int(380 * s)
    ix, iy = x0, h - ih - int(110 * s)
    e = Image.open(ELLE).convert("RGB")
    ew, eh = e.size
    k = max(iw / ew, ih / eh)
    e = e.resize((int(ew * k) + 1, int(eh * k) + 1), Image.LANCZOS)
    e = e.crop(((e.width - iw) // 2, (e.height - ih) // 2, (e.width - iw) // 2 + iw, (e.height - ih) // 2 + ih))
    schaduw = Image.new("L", (w, h), 0)
    ImageDraw.Draw(schaduw).rounded_rectangle((ix + 10, iy + 16, ix + iw + 10, iy + ih + 16), int(24 * s), fill=170)
    beeld.paste((0, 0, 0), (0, 0), schaduw.filter(ImageFilter.GaussianBlur(int(18 * s))))
    masker = Image.new("L", (iw, ih), 0)
    ImageDraw.Draw(masker).rounded_rectangle((0, 0, iw - 1, ih - 1), int(24 * s), fill=255)
    beeld.paste(e, (ix, iy), masker)
    d = ImageDraw.Draw(beeld)
    d.rounded_rectangle((ix, iy, ix + iw, iy + ih), int(24 * s), outline=GOUD, width=max(2, int(3 * s)))
    t = label_van(os.environ.get("OPM_LABEL", "Left elbow"))
    f = font(int(28 * s), "SemiBold")
    tw = d.textlength(t, font=f)
    px, py = ix + int(22 * s), iy + ih - int(62 * s)
    d.rounded_rectangle((px - int(14 * s), py - int(8 * s), px + tw + int(14 * s), py + int(42 * s)), int(12 * s), fill=(24, 16, 34))
    d.text((px, py), t, font=f, fill=GOUD)
    pad = os.path.join(UIT, f"{NAAM}-{w}x{h}.jpg")
    beeld.save(pad, quality=92)
    print(pad)


maak(2400, 1200)
maak(1920, 1080)
