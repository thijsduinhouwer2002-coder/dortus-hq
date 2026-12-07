"""Opmaak hoofdbeeld kitdienst 'No Blender? We make the kit.' (#1022, Beeldmaker, ma 7 dec 2026).

Links de avatar zoals de klant hem stuurt (.vrm), een pijl, rechts de kit zoals hij terugkomt: de 10 STL-delen plat
op tafel met hun bestandsnaam, en de Fit test-delen. Zelfde pruimkleurige studio en letters als #944.

    python3 kitdienst_opmaak.py <rendermap met avatar.png/.json en kit.png/.json> <Bricolage.ttf> <Inter-map> <uitmap>

Maakt kitdienst-1920x1080.jpg en kitdienst-1200x1200.jpg.
"""
import json
import os
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

RM, BRIC, INTER, UIT = sys.argv[1:5]
os.makedirs(UIT, exist_ok=True)
CREME, GOUD, ZACHT, DONKER, VOETK = (255, 246, 230), (255, 205, 96), (206, 194, 222), (46, 31, 58), (170, 156, 188)
JA = json.load(open(os.path.join(RM, "avatar.json"), encoding="utf-8"))
JK = json.load(open(os.path.join(RM, "kit.json"), encoding="utf-8"))
DELEN, GEW, FIT = JK["delen"], len(JK["gewrichten"]), JK.get("fit_test", 0)


def bric(maat):
    return ImageFont.truetype(BRIC, maat)


def inter(maat, w="Regular"):
    return ImageFont.truetype(os.path.join(INTER, f"Inter-{w}.otf"), maat)


def achtergrond(w, h, gx0=0.3):
    bg = Image.new("RGB", (w, h), (29, 20, 38))
    gl = Image.new("L", (w, h), 0)
    ImageDraw.Draw(gl).ellipse([int(w * gx0), int(-h * 0.1), int(w * 1.15), int(h * 1.15)], fill=255)
    gl = gl.filter(ImageFilter.GaussianBlur(w * 0.12))
    bg = Image.composite(Image.new("RGB", (w, h), (78, 50, 96)), bg, gl)
    return bg.convert("RGBA")


def zet(im, pad, js, vak, onder=True, droog=False):
    """Render bijgesneden in vak (x0, y0, x1, y1); geeft (plek-functie, vak in beeld) terug. droog: alleen meten."""
    r0 = Image.open(pad).convert("RGBA")
    RW, RH = r0.size
    bb = r0.getbbox()
    r = r0.crop(bb)
    x0, y0, x1, y1 = (int(v) for v in vak)
    s = min((x1 - x0) / r.width, (y1 - y0) / r.height)
    r = r.resize((int(r.width * s), int(r.height * s)), Image.LANCZOS)
    rx = x0 + ((x1 - x0) - r.width) // 2
    ry = (y1 - r.height) if onder else y0 + ((y1 - y0) - r.height) // 2
    if not droog:
        im.alpha_composite(r, (rx, ry))

    def plek(v):
        return (rx + (v[0] * RW - bb[0]) * s, ry + (v[1] * RH - bb[1]) * s,
                rx + (v[2] * RW - bb[0]) * s, ry + (v[3] * RH - bb[1]) * s)
    return plek, (rx, ry, rx + r.width, ry + r.height)


def schaduw(im, vak, k):
    s = Image.new("L", im.size, 0)
    x0, y0, x1, y1 = vak
    cx, bw = (x0 + x1) / 2, (x1 - x0) * 0.5
    ImageDraw.Draw(s).ellipse([cx - bw / 2, y1 - 12 * k, cx + bw / 2, y1 + 12 * k], fill=150)
    s = s.filter(ImageFilter.GaussianBlur(14 * k))
    return Image.composite(Image.new("RGBA", im.size, (10, 6, 14, 255)), im, s)


def tafel(im, vak, k):
    """Donkere tafel onder de kit, zodat de delen samen als één doos lezen."""
    x0, y0, x1, y1 = vak
    lg = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(lg).rounded_rectangle([x0, y0, x1, y1], radius=int(26 * k), fill=(20, 13, 27, 150),
                                         outline=(255, 205, 96, 70), width=max(1, int(2 * k)))
    im.alpha_composite(lg)


NAAM = {"head": "head", "torso": "torso", "left_upper_arm": "upper_arm_L", "right_upper_arm": "upper_arm_R",
        "left_forearm": "forearm_L", "right_forearm": "forearm_R", "left_thigh": "thigh_L", "right_thigh": "thigh_R",
        "left_shin": "shin_L", "right_shin": "shin_R"}


def namen(d, plek, k, f):
    onder = 0
    for kort, v in JK["vak_deel"].items():
        x0, y0, x1, y1 = plek(v)
        d.text(((x0 + x1) / 2, y1 + 5 * k), NAAM.get(kort, kort) + ".stl", font=f, fill=ZACHT, anchor="mt")
    if JK.get("vak_fit"):
        x0, y0, x1, y1 = plek(JK["vak_fit"])
        d.text(((x0 + x1) / 2, y1 + 8 * k), f"fit test strip: {FIT} small pieces, print these first", font=f, fill=GOUD,
               anchor="mt")
        onder = y1 + 8 * k + f.size
    return onder


def pijl(d, x0, x1, y, k):
    d.line([x0, y, x1 - 14 * k, y], fill=GOUD, width=max(3, int(5 * k)))
    d.polygon([(x1, y), (x1 - 22 * k, y - 13 * k), (x1 - 22 * k, y + 13 * k)], fill=GOUD)


def kopje(d, x, y, a, b, k, fa, fb, anchor="mm"):
    d.text((x, y), a, font=fa, fill=GOUD, anchor=anchor)
    d.text((x, y + 32 * k), b, font=fb, fill=CREME, anchor=anchor)


def pillen(d, x, y, k, items, pf):
    for t in items:
        tw = d.textlength(t, font=pf)
        d.rounded_rectangle([x, y, x + tw + 30 * k, y + 46 * k], radius=23 * k, fill=GOUD)
        d.text((x + 15 * k, y + 23 * k), t, font=pf, fill=DONKER, anchor="lm")
        y += 60 * k


def kitpaneel(im, k, x0, x1, ymid, hmax, titel, fa, fb, fn):
    """Paneel met kop 'WE SEND' bovenin en de kit eronder, zo hoog als de kit nodig heeft, rond ymid."""
    kop = int(96 * k)
    pad = int(30 * k)
    vak = (x0 + pad, 0, x1 - pad, hmax - kop - pad - int(40 * k))
    _p, b = zet(im, os.path.join(RM, "kit.png"), JK, vak, onder=False, droog=True)
    hkit = b[3] - b[1]
    hpan = kop + hkit + int(46 * k) + pad
    top = int(ymid - hpan / 2)
    tafel(im, (x0, top, x1, top + hpan), k)
    vak = (x0 + pad, top + kop, x1 - pad, top + kop + hkit)
    plek, b = zet(im, os.path.join(RM, "kit.png"), JK, vak, onder=False)
    d = ImageDraw.Draw(im)
    d.text(((x0 + x1) / 2, top + 38 * k), "WE SEND", font=fa, fill=GOUD, anchor="mm")
    d.text(((x0 + x1) / 2, top + 70 * k), titel, font=fb, fill=CREME, anchor="mm")
    namen(d, plek, k, fn)
    return (x0, top, x1, top + hpan)


VOET = "Example: free VRoid sample avatar (CC0) through our add-on Click Joints Pro. Rendered in Blender, not a photo of a print."


def breed(W=1920, H=1080):
    k = H / 1080
    im = achtergrond(W, H)
    L = int(84 * k)
    pv = kitpaneel(im, k, int(1080 * k), int(W - 44 * k), int(520 * k), int(960 * k),
                   f"{DELEN} STL parts with {GEW} joints, plus a fit test", inter(int(26 * k), "Bold"),
                   inter(int(24 * k)), inter(int(16 * k), "Medium"))
    av = (int(630 * k), int(300 * k), int(1010 * k), int(940 * k))
    _p, ba = zet(im, os.path.join(RM, "avatar.png"), JA, av, droog=True)
    im = schaduw(im, ba, k)
    _p, ba = zet(im, os.path.join(RM, "avatar.png"), JA, av)
    d = ImageDraw.Draw(im)
    d.text((L, int(92 * k)), "DORTUS  ·  KIT SERVICE", font=inter(int(24 * k), "SemiBold"), fill=ZACHT, anchor="lm")
    tf = bric(int(100 * k))
    y = int(150 * k)
    d.text((L, y), "No Blender?", font=tf, fill=CREME)
    d.text((L, y + int(112 * k)), "We make", font=tf, fill=GOUD)
    d.text((L, y + int(224 * k)), "the kit.", font=tf, fill=GOUD)
    lf = inter(int(30 * k))
    y2 = y + int(372 * k)
    for i, t in enumerate(["Send your .vrm, get printable", "STL parts and a fit test."]):
        d.text((L, y2 + i * int(42 * k)), t, font=lf, fill=CREME)
    pillen(d, L, y2 + int(122 * k), k, ["Ball joints and hinges", "Parts in millimetres", "Files within 5 days"],
           inter(int(24 * k), "SemiBold"))
    kopje(d, (ba[0] + ba[2]) / 2, int(985 * k), "YOU SEND", "your .vrm", k, inter(int(26 * k), "Bold"),
          inter(int(24 * k)))
    pijl(d, (ba[0] + ba[2]) / 2 + (ba[2] - ba[0]) * 0.2, pv[0] - 14 * k, ba[1] + (ba[3] - ba[1]) * 0.52, k)
    d.text((L, int(H - 26 * k)), VOET, font=inter(int(17 * k)), fill=VOETK, anchor="lm")
    return im


def vierkant(W=1200):
    k = W / 1200
    im = achtergrond(W, W, gx0=-0.1)
    tf = bric(int(92 * k))
    d = ImageDraw.Draw(im)
    d.text((W / 2, int(88 * k)), "No Blender?", font=tf, fill=CREME, anchor="mm")
    d.text((W / 2, int(190 * k)), "We make the kit.", font=tf, fill=GOUD, anchor="mm")
    d.text((W / 2, int(278 * k)), "Send your .vrm, get printable STL parts and a fit test.", font=inter(int(32 * k)),
           fill=CREME, anchor="mm")
    pv = kitpaneel(im, k, int(360 * k), int(W - 18 * k), int(742 * k), int(860 * k),
                   f"{DELEN} STL parts, {GEW} joints, fit test", inter(int(24 * k), "Bold"), inter(int(22 * k)),
                   inter(int(13 * k), "Medium"))
    av = (int(10 * k), int(420 * k), int(345 * k), int(1060 * k))
    _p, ba = zet(im, os.path.join(RM, "avatar.png"), JA, av, droog=True)
    im = schaduw(im, ba, k)
    _p, ba = zet(im, os.path.join(RM, "avatar.png"), JA, av)
    d = ImageDraw.Draw(im)
    kopje(d, (ba[0] + ba[2]) / 2, int(1098 * k), "YOU SEND", "your .vrm", k, inter(int(24 * k), "Bold"),
          inter(int(23 * k)))
    pijl(d, (ba[0] + ba[2]) / 2 + (ba[2] - ba[0]) * 0.2, pv[0] - 8 * k, ba[1] + (ba[3] - ba[1]) * 0.52, k)
    d.text((W / 2, int(W - 16 * k)), "Example: free VRoid sample avatar (CC0). Rendered in Blender, not a photo of a print.",
           font=inter(int(17 * k)), fill=VOETK, anchor="mb")
    return im


for im, naam in ((breed(), "kitdienst-1920x1080.jpg"), (vierkant(), "kitdienst-1200x1200.jpg")):
    pad = os.path.join(UIT, naam)
    im.convert("RGB").save(pad, quality=92)
    print("BEELD", pad)
