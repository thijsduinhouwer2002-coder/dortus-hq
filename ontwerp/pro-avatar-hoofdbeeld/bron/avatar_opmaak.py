"""Opmaak hoofdbeeld avatar naar figuur (#867): de render van avatar_render.py (doorzichtig) op de pruimkleurige
studio van het bewijsbeeld, met titel, één regel wat het doet en de getallen uit avatar.json (wat de add-on meldde).

    python3 avatar_opmaak.py <avatar.png> <avatar.json> <fontmap met Bricolage.ttf en Inter.ttf> <icoon.svg> <uitmap>

Maakt avatar-1920x1080.jpg (Gumroad, dortus.com) en avatar-2400x1200.jpg (Superhive).
"""
import json
import os
import subprocess
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

RENDER, RJ, FONTS, ICOON, UIT = sys.argv[1:6]
os.makedirs(UIT, exist_ok=True)
CREME, GOUD, ZACHT = (255, 246, 230), (255, 205, 96), (206, 194, 222)
j = json.load(open(RJ, encoding="utf-8"))
DELEN = j["delen"]
GEW = len(j["gewrichten"])
SCHARN = sum(1 for g in j["gewrichten"] if "elbow" in g or "knee" in g)
KOG = GEW - SCHARN


def font(naam, maat, gewicht="Regular"):
    f = ImageFont.truetype(os.path.join(FONTS, naam), maat)
    try:
        f.set_variation_by_name(gewicht)
    except Exception:  # noqa: BLE001
        pass
    return f


def achtergrond(w, h):
    bg = Image.new("RGB", (w, h), (29, 20, 38))
    gl = Image.new("L", (w, h), 0)
    ImageDraw.Draw(gl).ellipse([int(w * 0.3), int(h * 0.0), int(w * 1.15), int(h * 1.2)], fill=255)
    gl = gl.filter(ImageFilter.GaussianBlur(w * 0.12))
    bg = Image.composite(Image.new("RGB", (w, h), (78, 50, 96)), bg, gl)
    vl = Image.new("L", (w, h), 0)
    ImageDraw.Draw(vl).rectangle([0, int(h * 0.87), w, h], fill=150)
    vl = vl.filter(ImageFilter.GaussianBlur(h * 0.05))
    return Image.composite(Image.new("RGB", (w, h), (22, 15, 29)), bg, vl).convert("RGBA")


def icoon(maat):
    uit = os.path.join(UIT, f"_icoon{maat}.png")
    subprocess.run(["rsvg-convert", "-w", str(maat), "-h", str(maat), ICOON, "-o", uit], check=True)
    im = Image.open(uit).convert("RGBA")
    os.remove(uit)
    return im


def schaduw(w, h, vak, k):
    """Zachte schaduw onder elk figuur op de vloer."""
    s = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(s)
    x0, y0, x1, y1 = vak
    y1 -= (y1 - y0) * 0.035
    cx, bw = (x0 + x1) / 2, (x1 - x0) * 0.5
    d.ellipse([cx - bw / 2, y1 - 14 * k, cx + bw / 2, y1 + 14 * k], fill=140)
    return s.filter(ImageFilter.GaussianBlur(16 * k))


def maak(W, H, naam):
    k = H / 1080
    im = achtergrond(W, H)
    d = ImageDraw.Draw(im)
    links = int(90 * k)
    # render rechts: vak van x 0,47 tot 0,99 van de breedte
    r = Image.open(RENDER).convert("RGBA")
    # bijsnijden tot wat zichtbaar is
    bb = r.getbbox()
    r = r.crop(bb)
    vrij_x0, vrij_x1 = int(W * (0.455 if W / H < 1.9 else 0.42)), int(W - 50 * k)
    vrij_y0, vrij_y1 = int(50 * k), int(H - 190 * k)
    s = min((vrij_x1 - vrij_x0) / r.width, (vrij_y1 - vrij_y0) / r.height)
    r = r.resize((int(r.width * s), int(r.height * s)), Image.LANCZOS)
    rx = vrij_x0 + ((vrij_x1 - vrij_x0) - r.width) // 2
    ry = vrij_y1 - r.height
    # waar de figuren in het geheel vallen (fracties van de render vóór bijsnijden)
    RW, RH = Image.open(RENDER).size

    def plek(v):
        return (rx + (v[0] * RW - bb[0]) * s, ry + (v[1] * RH - bb[1]) * s,
                rx + (v[2] * RW - bb[0]) * s, ry + (v[3] * RH - bb[1]) * s)
    va, vf = plek(j["vak_avatar"]), plek(j["vak_figuur"])
    zw = Image.new("RGBA", (W, H), (10, 6, 14, 255))
    for v in (va, vf):
        im = Image.composite(zw, im, schaduw(W, H, v, k))
    im.alpha_composite(r, (rx, ry))
    d = ImageDraw.Draw(im)
    # merkregel
    ic = icoon(int(64 * k))
    im.alpha_composite(ic, (links, int(84 * k)))
    d.text((links + int(82 * k), int(116 * k)), "Click Joints Pro  ·  Add-on for Blender", font=font("Inter.ttf", int(28 * k), "Medium"),
           fill=ZACHT, anchor="lm")
    # titel
    tf = font("Bricolage.ttf", int(84 * k), "Bold")
    y = int(210 * k)
    d.text((links, y), "Your avatar,", font=tf, fill=CREME)
    d.text((links, y + int(96 * k)), "as a poseable", font=tf, fill=GOUD)
    d.text((links, y + int(192 * k)), "figure.", font=tf, fill=GOUD)
    # één regel wat het doet
    lf = font("Inter.ttf", int(31 * k))
    regels = ["Figure from rig reads your VRoid", "avatar's rig and cuts it into",
              f"{DELEN} printable parts with {GEW} joints."]
    y2 = y + int(330 * k)
    for i, t in enumerate(regels):
        d.text((links, y2 + i * int(45 * k)), t, font=lf, fill=ZACHT)
    # pillen
    pf = font("Inter.ttf", int(27 * k), "SemiBold")
    py = y2 + int(170 * k)
    for t in (f"Hinges: elbows and knees", f"Ball joints: shoulders and neck"):
        tw = d.textlength(t, font=pf)
        d.rounded_rectangle([links, py, links + tw + 28 * k, py + 44 * k], radius=22 * k, fill=GOUD)
        d.text((links + 14 * k, py + 22 * k), t, font=pf, fill=(46, 31, 58), anchor="lm")
        py += int(64 * k)
    # onderschriften onder de figuren
    of = font("Inter.ttf", int(27 * k), "Bold")
    of2 = font("Inter.ttf", int(25 * k))
    oy = int(H - 150 * k)
    for v, a, b in ((va, "YOUR AVATAR", "as it comes from VRoid"),
                    (vf, "THE FIGURE PRO MAKES", f"{DELEN} parts, {GEW} joints, pulled apart")):
        cx = (v[0] + v[2]) / 2
        d.text((cx, oy), a, font=of, fill=GOUD, anchor="mm")
        d.text((cx, oy + int(38 * k)), b, font=of2, fill=CREME, anchor="mm")
    # pijl tussen de twee
    ax0, ax1 = va[2] + 10 * k, vf[0] - 10 * k
    if ax1 - ax0 > 50 * k:
        ay = (va[1] + va[3]) / 2 + 40 * k
        d.line([ax0, ay, ax1 - 16 * k, ay], fill=GOUD, width=int(5 * k))
        d.polygon([(ax1, ay), (ax1 - 22 * k, ay - 13 * k), (ax1 - 22 * k, ay + 13 * k)], fill=GOUD)
    d.text((links, int(H - 58 * k)), "Free VRoid sample avatar (CC0). Rendered in Blender with the add-on's own joints.",
           font=font("Inter.ttf", int(22 * k)), fill=(170, 156, 188))
    pad = os.path.join(UIT, naam)
    im.convert("RGB").save(pad, quality=92)
    print("BEELD", pad)


maak(1920, 1080, "avatar-1920x1080.jpg")
maak(2400, 1200, "avatar-2400x1200.jpg")
