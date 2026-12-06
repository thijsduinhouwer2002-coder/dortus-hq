"""Opmaak beeld gratis kit AvatarSample_D (#983). Zelfde studio en letters als ontwerp/pro-avatar-geposeerd (#876).

    python3 opmaak_kit.py <rendermap> <kit_figuur.json> <Bricolage-Bold.ttf> <Inter-map (otf)> <icoon.svg> <uitmap>

Ronde 2 (keuring #985 "Kan"): twee aparte renders uit render_kit.py (AV_ALLEEN=figuur en AV_ALLEEN=uit), de geposeerde
figuur groot vooraan, de delen uit elkaar kleiner erachter.

Maakt kit-d-1920x1080.jpg en kit-d-1200x1200.jpg. Alleen tekst die waar is (uit het log van de kit, GEZIEN):
10 delen, 9 gewrichten, 30 cm; scharnieren ellebogen en knieën 0 tot 135, heupen 0 tot 60; kogels nek en schouders.
Niet: geprint, klikt, "the sample avatar from VRoid Studio" (keuring #891).
"""
import json
import os
import subprocess
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

RENDER, RJ, BRIC, INTER, ICOON, UIT = sys.argv[1:7]
os.makedirs(UIT, exist_ok=True)
CREME, GOUD, ZACHT, DONKER, GRIJS = (255, 246, 230), (255, 205, 96), (206, 194, 222), (46, 31, 58), (176, 162, 194)
j = json.load(open(RJ, encoding="utf-8"))
assert j["delen"] == 10 and len(j["gewrichten"]) == 9, "tekst klopt niet meer met de kit"
BRON = "Free VRoid sample avatar from opengameart (CC0, early VRoid Studio alpha). Rendered in Blender."


def titel(maat):
    return ImageFont.truetype(BRIC, maat)


def inter(maat, dik="Regular"):
    return ImageFont.truetype(os.path.join(INTER, f"Inter-{dik}.otf"), maat)


def achtergrond(w, h, gx=0.3):
    bg = Image.new("RGB", (w, h), (29, 20, 38))
    gl = Image.new("L", (w, h), 0)
    ImageDraw.Draw(gl).ellipse([int(w * gx), int(h * 0.0), int(w * 1.15), int(h * 1.2)], fill=255)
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
    s = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(s)
    x0, y0, x1, y1 = vak
    cx, bw = (x0 + x1) / 2, min((x1 - x0) * 0.45, 260 * k)
    d.ellipse([cx - bw / 2, y1 - 14 * k, cx + bw / 2, y1 + 14 * k], fill=140)
    return s.filter(ImageFilter.GaussianBlur(16 * k))


def zet(im, W, H, k, pad, vak, rechts=False):
    """Zet een render (doorzichtig) zo groot mogelijk in vak, onderaan op de vloer, met zachte schaduw."""
    r = Image.open(pad).convert("RGBA")
    r = r.crop(r.getbbox())
    x0, y0, x1, y1 = vak
    s = min((x1 - x0) / r.width, (y1 - y0) / r.height)
    r = r.resize((int(r.width * s), int(r.height * s)), Image.LANCZOS)
    rx = x1 - r.width if rechts else x0 + ((x1 - x0) - r.width) // 2
    ry = y1 - r.height
    v = (rx, ry, rx + r.width, ry + r.height)
    im = Image.composite(Image.new("RGBA", (W, H), (10, 6, 14, 255)), im, schaduw(W, H, v, k))
    im.alpha_composite(r, (rx, ry))
    return im, v


def zet_render(im, W, H, k, vak_uit, vak_fig):
    im, vu = zet(im, W, H, k, os.path.join(RENDER, "kit_uit.png"), vak_uit)
    im, vf = zet(im, W, H, k, os.path.join(RENDER, "kit_figuur.png"), vak_fig, rechts=True)
    return im, vu, vf


def pil(d, x, y, t, f, k, vol=True):
    tw = d.textlength(t, font=f)
    if vol:
        d.rounded_rectangle([x, y, x + tw + 30 * k, y + 46 * k], radius=23 * k, fill=GOUD)
        d.text((x + 15 * k, y + 23 * k), t, font=f, fill=DONKER, anchor="lm")
    else:
        d.rounded_rectangle([x, y, x + tw + 30 * k, y + 46 * k], radius=23 * k, outline=GOUD, width=max(2, int(2 * k)))
        d.text((x + 15 * k, y + 23 * k), t, font=f, fill=CREME, anchor="lm")


def onderschrift(d, vu, vf, oy, k, W, a_f, b_f, mx):
    for v, a, b in ((vu, "THE 10 PARTS", "pulled apart"), (vf, "THE SAME PARTS", "posed with their own joints")):
        cx = min(max((v[0] + v[2]) / 2, mx), W - 210 * k)
        d.text((cx, oy), a, font=a_f, fill=GOUD, anchor="mm")
        if b_f is not None:
            d.text((cx, oy + int(38 * k)), b, font=b_f, fill=CREME, anchor="mm")


def galerij(W=1920, H=1080, naam="kit-d-1920x1080.jpg"):
    k = H / 1080
    im = achtergrond(W, H)
    links = int(90 * k)
    im, vu, vf = zet_render(im, W, H, k, (int(W * 0.44), int(300 * k), int(W * 0.66), int(H - 185 * k)),
                            (int(W * 0.60), int(40 * k), int(W - 40 * k), int(H - 185 * k)))
    d = ImageDraw.Draw(im)
    im.alpha_composite(icoon(int(64 * k)), (links, int(84 * k)))
    d.text((links + int(82 * k), int(116 * k)), "Click Joints Pro  ·  Add-on for Blender",
           font=inter(int(28 * k), "Medium"), fill=ZACHT, anchor="lm")
    tf = titel(int(84 * k))
    y = int(200 * k)
    d.text((links, y), "Free print kit:", font=tf, fill=CREME)
    d.text((links, y + int(94 * k)), "a poseable figure.", font=tf, fill=GOUD)
    lf = inter(int(31 * k))
    regels = ["A VRoid sample avatar, cut into STL parts", "with joints by Click Joints Pro."]
    y2 = y + int(250 * k)
    for i, t in enumerate(regels):
        d.text((links, y2 + i * int(45 * k)), t, font=lf, fill=ZACHT)
    py = y2 + int(130 * k)
    pil(d, links, py, "10 parts, 9 joints, 30 cm", inter(int(27 * k), "Bold"), k)
    pf = inter(int(24 * k), "Medium")
    for i, t in enumerate(("Hinges: elbows, knees and hips", "Ball joints: neck and shoulders")):
        pil(d, links, py + int((64 + 60 * i) * k), t, pf, k, vol=False)
    onderschrift(d, vu, vf, int(H - 140 * k), k, W, inter(int(27 * k), "Bold"), inter(int(25 * k)), W * 0.47 + 150 * k)
    d.text((links, int(H - 58 * k)), BRON, font=inter(int(22 * k)), fill=GRIJS)
    pad = os.path.join(UIT, naam)
    im.convert("RGB").save(pad, quality=92)
    print("BEELD", pad)


def vierkant(W=1200, H=1200, naam="kit-d-1200x1200.jpg"):
    k = H / 1080
    im = achtergrond(W, H, gx=0.05)
    links = int(70 * k)
    im, vu, vf = zet_render(im, W, H, k, (int(40 * k), int(560 * k), int(W * 0.42), int(H - 140 * k)),
                            (int(W * 0.36), int(250 * k), int(W - 40 * k), int(H - 140 * k)))
    d = ImageDraw.Draw(im)
    im.alpha_composite(icoon(int(52 * k)), (links, int(52 * k)))
    d.text((links + int(68 * k), int(78 * k)), "Click Joints Pro  ·  Add-on for Blender",
           font=inter(int(25 * k), "Medium"), fill=ZACHT, anchor="lm")
    tf = titel(int(80 * k))
    d.text((links, int(122 * k)), "Free print kit:", font=tf, fill=CREME)
    d.text((links, int(208 * k)), "a poseable figure.", font=tf, fill=GOUD)
    pil(d, links, int(312 * k), "10 parts, 9 joints, 30 cm", inter(int(26 * k), "Bold"), k)
    onderschrift(d, vu, vf, int(H - 100 * k), k, W, inter(int(25 * k), "Bold"), None, 200 * k)
    d.text((W / 2, int(H - 44 * k)), BRON, font=inter(int(19 * k)), fill=GRIJS, anchor="mm")
    pad = os.path.join(UIT, naam)
    im.convert("RGB").save(pad, quality=92)
    print("BEELD", pad)


galerij()
vierkant()
