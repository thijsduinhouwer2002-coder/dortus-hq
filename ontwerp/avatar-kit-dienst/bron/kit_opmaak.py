"""Opmaak productbeeld proef A 'No Blender? Your VRoid avatar as a poseable print kit' (#944, Beeldmaker 5 dec 2026).

Neemt de render van kit_render.py (doorzichtig: links de avatar zoals hij uit VRoid komt, rechts de kit die het
leverscript ervan maakte, uit elkaar) en zet hem op de pruimkleurige studio van het avatar-hoofdbeeld (#867).

    python3 kit_opmaak.py <avatar.png> <avatar.json> <fontmap met Bricolage.ttf en Inter.ttf> <uitmap>

Maakt kit-1280x720.jpg (Gumroad hoofdbeeld) en kit-600x600.jpg (Gumroad vierkant).
"""
import json
import os
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

RENDER, RJ, FONTS, UIT = sys.argv[1:5]
os.makedirs(UIT, exist_ok=True)
CREME, GOUD, ZACHT, DONKER = (255, 246, 230), (255, 205, 96), (206, 194, 222), (46, 31, 58)
j = json.load(open(RJ, encoding="utf-8"))
DELEN, GEW = j["delen"], len(j["gewrichten"])


def font(naam, maat, gewicht="Regular"):
    f = ImageFont.truetype(os.path.join(FONTS, naam), maat)
    try:
        f.set_variation_by_name(gewicht)
    except Exception:  # noqa: BLE001
        pass
    return f


def achtergrond(w, h, gx0=0.3):
    bg = Image.new("RGB", (w, h), (29, 20, 38))
    gl = Image.new("L", (w, h), 0)
    ImageDraw.Draw(gl).ellipse([int(w * gx0), int(h * 0.0), int(w * 1.15), int(h * 1.2)], fill=255)
    gl = gl.filter(ImageFilter.GaussianBlur(w * 0.12))
    bg = Image.composite(Image.new("RGB", (w, h), (78, 50, 96)), bg, gl)
    vl = Image.new("L", (w, h), 0)
    ImageDraw.Draw(vl).rectangle([0, int(h * 0.87), w, h], fill=150)
    vl = vl.filter(ImageFilter.GaussianBlur(h * 0.05))
    return Image.composite(Image.new("RGB", (w, h), (22, 15, 29)), bg, vl).convert("RGBA")


def schaduw(w, h, vak, k):
    s = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(s)
    x0, y0, x1, y1 = vak
    y1 -= (y1 - y0) * 0.035
    cx, bw = (x0 + x1) / 2, (x1 - x0) * 0.45
    d.ellipse([cx - bw / 2, y1 - 9 * k, cx + bw / 2, y1 + 9 * k], fill=140)
    return s.filter(ImageFilter.GaussianBlur(11 * k))


def zet_render(im, vrij, k):
    """Render in het vrije vak (x0, y0, x1, y1), onderaan uitgelijnd. Geeft de vakken van avatar en kit terug."""
    r0 = Image.open(RENDER).convert("RGBA")
    RW, RH = r0.size
    bb = r0.getbbox()
    r = r0.crop(bb)
    x0, y0, x1, y1 = vrij
    s = min((x1 - x0) / r.width, (y1 - y0) / r.height)
    r = r.resize((int(r.width * s), int(r.height * s)), Image.LANCZOS)
    rx, ry = x0 + ((x1 - x0) - r.width) // 2, y1 - r.height

    def plek(v):
        return (rx + (v[0] * RW - bb[0]) * s, ry + (v[1] * RH - bb[1]) * s,
                rx + (v[2] * RW - bb[0]) * s, ry + (v[3] * RH - bb[1]) * s)
    va, vf = plek(j["vak_avatar"]), plek(j["vak_figuur"])
    zw = Image.new("RGBA", im.size, (10, 6, 14, 255))
    for v in (va, vf):
        im = Image.composite(zw, im, schaduw(im.width, im.height, v, k))
    im.alpha_composite(r, (rx, ry))
    return im, va, vf


def pijl(d, va, vf, k, dy=0):
    ax0, ax1 = va[2] + 6 * k, vf[0] - 6 * k
    if ax1 - ax0 > 30 * k:
        ay = (va[1] + va[3]) / 2 + dy
        d.line([ax0, ay, ax1 - 10 * k, ay], fill=GOUD, width=max(3, int(4 * k)))
        d.polygon([(ax1, ay), (ax1 - 15 * k, ay - 9 * k), (ax1 - 15 * k, ay + 9 * k)], fill=GOUD)


def onderschrift(d, va, vf, y, k, f1, f2):
    for v, a, b in ((va, "YOUR VROID AVATAR", "you send the .vrm"),
                    (vf, "YOUR PRINT KIT", f"{DELEN} STL parts, {GEW} joints")):
        cx = (v[0] + v[2]) / 2
        d.text((cx, y), a, font=f1, fill=GOUD, anchor="mm")
        d.text((cx, y + int(26 * k)), b, font=f2, fill=CREME, anchor="mm")


def pillen(d, x, y, k, items, pf, stap):
    for t in items:
        tw = d.textlength(t, font=pf)
        d.rounded_rectangle([x, y, x + tw + 22 * k, y + 34 * k], radius=17 * k, fill=GOUD)
        d.text((x + 11 * k, y + 17 * k), t, font=pf, fill=DONKER, anchor="lm")
        y += stap
    return y


VOET = "Example: free VRoid sample avatar (CC0). Rendered in Blender, not a photo of a print."


def breed(W=1280, H=720):
    k = H / 720
    im = achtergrond(W, H)
    im, va, vf = zet_render(im, (int(W * 0.47), int(30 * k), int(W - 28 * k), int(H - 120 * k)), k)
    d = ImageDraw.Draw(im)
    L = int(60 * k)
    d.text((L, int(66 * k)), "DORTUS  ·  KIT SERVICE", font=font("Inter.ttf", int(19 * k), "SemiBold"), fill=ZACHT,
           anchor="lm")
    tf = font("Bricolage.ttf", int(64 * k), "Bold")
    y = int(112 * k)
    d.text((L, y), "No Blender?", font=tf, fill=CREME)
    d.text((L, y + int(72 * k)), "We make your", font=tf, fill=GOUD)
    d.text((L, y + int(144 * k)), "print kit.", font=tf, fill=GOUD)
    lf = font("Inter.ttf", int(22 * k))
    y2 = y + int(242 * k)
    for i, t in enumerate(["Send us your VRoid avatar. You get every", "part as an STL file, with joints built in."]):
        d.text((L, y2 + i * int(32 * k)), t, font=lf, fill=ZACHT)
    pillen(d, L, y2 + int(88 * k), k, ["Ball joints and hinges", "Fit test strip included", "Files within 5 days"],
           font("Inter.ttf", int(19 * k), "SemiBold"), int(46 * k))
    onderschrift(d, va, vf, int(H - 92 * k), k, font("Inter.ttf", int(18 * k), "Bold"), font("Inter.ttf", int(17 * k)))
    pijl(d, va, vf, k, dy=20 * k)
    d.text((L, int(H - 32 * k)), VOET, font=font("Inter.ttf", int(15 * k)), fill=(170, 156, 188), anchor="lm")
    return im


def vierkant(W=600):
    k = W / 600
    im = achtergrond(W, W, gx0=-0.1)
    im, va, vf = zet_render(im, (int(18 * k), int(150 * k), int(W - 18 * k), int(W - 92 * k)), k)
    d = ImageDraw.Draw(im)
    tf = font("Bricolage.ttf", int(46 * k), "Bold")
    d.text((W / 2, int(52 * k)), "No Blender?", font=tf, fill=CREME, anchor="mm")
    d.text((W / 2, int(104 * k)), "We make your print kit.", font=tf, fill=GOUD, anchor="mm")
    onderschrift(d, va, vf, int(W - 72 * k), k, font("Inter.ttf", int(15 * k), "Bold"), font("Inter.ttf", int(14 * k)))
    pijl(d, va, vf, k, dy=14 * k)
    d.text((W / 2, int(W - 10 * k)), "Free VRoid sample avatar (CC0). Render, not a photo of a print.",
           font=font("Inter.ttf", int(11 * k)), fill=(170, 156, 188), anchor="mb")
    return im


for im, naam in ((breed(), "kit-1280x720.jpg"), (vierkant(), "kit-600x600.jpg")):
    pad = os.path.join(UIT, naam)
    im.convert("RGB").save(pad, quality=92)
    print("BEELD", pad)
