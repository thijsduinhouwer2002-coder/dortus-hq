"""Opmaak avatar geposeerd (#876): de render van geposeerd_render.py (doorzichtig) op de pruimkleurige studio van het
hoofdbeeld (#867), met titel, één regel wat het doet en de hoeken uit de json (wat de add-on zette, binnen het bereik).

    python3 geposeerd_opmaak.py <render.png> <render.json> <fontmap met Bricolage.ttf en Inter.ttf> <cjk.ttc-map> <icoon.svg> <uitmap>

Maakt geposeerd-1920x1080.jpg (galerij) en booth-1200x1200.jpg (BOOTH, Japanse regel).
Japans: Noto Sans CJK JP (OFL). 「あなたのアバターを可動フィギュアに」 = "Turn your avatar into a poseable figure".
"""
import json
import os
import subprocess
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

RENDER, RJ, FONTS, CJK, ICOON, UIT = sys.argv[1:7]
os.makedirs(UIT, exist_ok=True)
CREME, GOUD, ZACHT, DONKER = (255, 246, 230), (255, 205, 96), (206, 194, 222), (46, 31, 58)
j = json.load(open(RJ, encoding="utf-8"))
POSE = {n: v for n, v in (j.get("pose") or {}).items() if v}
KOG = j.get("kogels") or {}


def hoek(naam):
    v = POSE.get(naam)
    return (round(v[0]), round(v[1])) if v else None


def font(naam, maat, gewicht="Regular"):
    f = ImageFont.truetype(os.path.join(FONTS, naam), maat)
    try:
        f.set_variation_by_name(gewicht)
    except Exception:  # noqa: BLE001
        pass
    return f


def jp(maat, dik="Black"):
    return ImageFont.truetype(os.path.join(CJK, f"NotoSansCJK-{dik}.ttc"), maat, index=0)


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
    y1 -= (y1 - y0) * 0.03
    cx, bw = (x0 + x1) / 2, (x1 - x0) * 0.45
    d.ellipse([cx - bw / 2, y1 - 14 * k, cx + bw / 2, y1 + 14 * k], fill=140)
    return s.filter(ImageFilter.GaussianBlur(16 * k))


def zet_render(im, W, H, k, vak):
    """Render in vak (x0, y0, x1, y1), onderkant op y1. Geeft de plekken van avatar en figuur terug."""
    r = Image.open(RENDER).convert("RGBA")
    RW, RH = r.size
    bb = r.getbbox()
    r = r.crop(bb)
    x0, y0, x1, y1 = vak
    s = min((x1 - x0) / r.width, (y1 - y0) / r.height)
    r = r.resize((int(r.width * s), int(r.height * s)), Image.LANCZOS)
    rx = x0 + ((x1 - x0) - r.width) // 2
    ry = y1 - r.height

    def plek(v):
        return (rx + (v[0] * RW - bb[0]) * s, ry + (v[1] * RH - bb[1]) * s,
                rx + (v[2] * RW - bb[0]) * s, ry + (v[3] * RH - bb[1]) * s)
    va, vf = plek(j["vak_avatar"]), plek(j["vak_figuur"])
    zw = Image.new("RGBA", (W, H), (10, 6, 14, 255))
    for v in (va, vf):
        im = Image.composite(zw, im, schaduw(W, H, v, k))
    im.alpha_composite(r, (rx, ry))
    return im, va, vf


def pijl(d, va, vf, k):
    ax0, ax1 = va[2] + 10 * k, vf[0] - 10 * k
    if ax1 - ax0 > 50 * k:
        ay = (va[1] + va[3]) / 2 + 40 * k
        d.line([ax0, ay, ax1 - 16 * k, ay], fill=GOUD, width=int(5 * k))
        d.polygon([(ax1, ay), (ax1 - 22 * k, ay - 13 * k), (ax1 - 22 * k, ay + 13 * k)], fill=GOUD)


def pillen():
    uit = []
    kn = next((hoek(n) for n in ("Left knee", "Right knee") if hoek(n) and hoek(n)[0] >= 20), None)
    el = next((hoek(n) for n in ("Left elbow", "Right elbow") if hoek(n) and hoek(n)[0] >= 20), None)
    if kn:
        uit.append(f"Knee bent back {kn[0]}°  (hinge stops at {kn[1]}°)")
    beide = [hoek(n) for n in ("Left elbow", "Right elbow") if hoek(n) and hoek(n)[0] >= 20]
    if len(beide) == 2 and beide[0][0] == beide[1][0]:
        # keuring #888: beide ellebogen gebogen, dan ook zo zeggen
        uit.append(f"Both elbows bent {beide[0][0]}°  (hinge stops at {min(b[1] for b in beide)}°)")
    elif el:
        uit.append(f"Elbow bent {el[0]}°  (hinge stops at {el[1]}°)")
    if KOG:
        uit.append("Shoulders and neck turn on ball joints")
    return uit


def galerij(W=1920, H=1080, naam="geposeerd-1920x1080.jpg"):
    k = H / 1080
    im = achtergrond(W, H)
    links = int(90 * k)
    im, va, vf = zet_render(im, W, H, k, (int(W * 0.44), int(75 * k), int(W - 80 * k), int(H - 180 * k)))
    d = ImageDraw.Draw(im)
    im.alpha_composite(icoon(int(64 * k)), (links, int(84 * k)))
    d.text((links + int(82 * k), int(116 * k)), "Click Joints Pro  ·  Add-on for Blender",
           font=font("Inter.ttf", int(28 * k), "Medium"), fill=ZACHT, anchor="lm")
    tf = font("Bricolage.ttf", int(88 * k), "Bold")
    y = int(205 * k)
    d.text((links, y), "Your avatar,", font=tf, fill=CREME)
    d.text((links, y + int(100 * k)), "in a real pose.", font=tf, fill=GOUD)
    lf = font("Inter.ttf", int(31 * k))
    regels = ["Figure from rig cuts your VRoid avatar", "into parts with working joints. Bend the",
              "knee, bend the elbow, turn the head."]
    y2 = y + int(240 * k)
    for i, t in enumerate(regels):
        d.text((links, y2 + i * int(45 * k)), t, font=lf, fill=ZACHT)
    pf = font("Inter.ttf", int(25 * k), "SemiBold")
    py = y2 + int(170 * k)
    for t in pillen():
        tw = d.textlength(t, font=pf)
        d.rounded_rectangle([links, py, links + tw + 28 * k, py + 44 * k], radius=22 * k, fill=GOUD)
        d.text((links + 14 * k, py + 22 * k), t, font=pf, fill=DONKER, anchor="lm")
        py += int(60 * k)
    of = font("Inter.ttf", int(27 * k), "Bold")
    of2 = font("Inter.ttf", int(25 * k))
    oy = int(H - 140 * k)
    for v, a, b in ((va, "YOUR AVATAR", "as it comes from VRoid"),
                    (vf, "THE FIGURE PRO MAKES", "posed with its own joints")):
        cx = min(max((v[0] + v[2]) / 2, W * 0.44 + 150 * k), W - 200 * k)
        d.text((cx, oy), a, font=of, fill=GOUD, anchor="mm")
        d.text((cx, oy + int(38 * k)), b, font=of2, fill=CREME, anchor="mm")
    pijl(d, va, vf, k)
    d.text((links, int(H - 58 * k)), "Free VRoid sample avatar (CC0). Rendered in Blender with the add-on's own joints.",
           font=font("Inter.ttf", int(22 * k)), fill=(170, 156, 188))
    pad = os.path.join(UIT, naam)
    im.convert("RGB").save(pad, quality=92)
    print("BEELD", pad)


def booth(W=1200, H=1200, naam="booth-1200x1200.jpg"):
    k = H / 1080
    im = achtergrond(W, H, gx=0.05)
    links = int(70 * k)
    im, va, vf = zet_render(im, W, H, k, (int(40 * k), int(330 * k), int(W - 40 * k), int(H - 150 * k)))
    d = ImageDraw.Draw(im)
    im.alpha_composite(icoon(int(52 * k)), (links, int(56 * k)))
    d.text((links + int(68 * k), int(82 * k)), "Click Joints Pro  ·  Blender アドオン",
           font=jp(int(25 * k), "Medium"), fill=ZACHT, anchor="lm")
    d.text((links, int(140 * k)), "あなたのアバターを", font=jp(int(70 * k)), fill=CREME)
    d.text((links, int(228 * k)), "可動フィギュアに", font=jp(int(70 * k)), fill=GOUD)
    of = jp(int(25 * k), "Bold")
    oy = int(H - 118 * k)
    for v, a in ((va, "VRoid アバター"), (vf, "Pro が作るフィギュア（ポーズ付き）")):
        cx = min(max((v[0] + v[2]) / 2, 220 * k), W - 240 * k)
        d.text((cx, oy), a, font=of, fill=GOUD, anchor="mm")
    pijl(d, va, vf, k)
    # keuring #888 (kan 2): onderschrift ook in het Japans
    d.text((W / 2, int(H - 66 * k)), "無料のVRoidサンプルアバター（CC0）。アドオンの関節を使いBlenderでレンダリング",
           font=jp(int(20 * k), "Regular"), fill=(190, 176, 206), anchor="mm")
    d.text((W / 2, int(H - 34 * k)), "Free VRoid sample avatar (CC0). Rendered in Blender with the add-on's own joints.",
           font=font("Inter.ttf", int(18 * k)), fill=(170, 156, 188), anchor="mm")
    pad = os.path.join(UIT, naam)
    im.convert("RGB").save(pad, quality=92)
    print("BEELD", pad)


def vierkant_en(W=1200, H=1200, naam="vierkant-en-1200x1200.jpg"):
    """#978: Engelse variant van booth() voor Jinxxy (en elke winkel met een vierkant hoofdbeeld). Zelfde render en
    opmaak, kop en onderschriften zoals de galerij, alleen de Engelse regel onderaan."""
    k = H / 1080
    im = achtergrond(W, H, gx=0.05)
    links = int(70 * k)
    im, va, vf = zet_render(im, W, H, k, (int(40 * k), int(330 * k), int(W - 40 * k), int(H - 150 * k)))
    d = ImageDraw.Draw(im)
    im.alpha_composite(icoon(int(52 * k)), (links, int(56 * k)))
    d.text((links + int(68 * k), int(82 * k)), "Click Joints Pro  ·  Add-on for Blender",
           font=font("Inter.ttf", int(25 * k), "Medium"), fill=ZACHT, anchor="lm")
    tf = font("Bricolage.ttf", int(84 * k), "Bold")
    d.text((links, int(132 * k)), "Your avatar,", font=tf, fill=CREME)
    d.text((links, int(222 * k)), "in a real pose.", font=tf, fill=GOUD)
    of = font("Inter.ttf", int(26 * k), "Bold")
    oy = int(H - 112 * k)
    for v, a in ((va, "VRoid avatar"), (vf, "The figure Pro makes (posed)")):
        cx = min(max((v[0] + v[2]) / 2, 220 * k), W - 240 * k)
        d.text((cx, oy), a, font=of, fill=GOUD, anchor="mm")
    pijl(d, va, vf, k)
    d.text((W / 2, int(H - 50 * k)), "Free VRoid sample avatar (CC0). Rendered in Blender with the add-on's own joints.",
           font=font("Inter.ttf", int(21 * k)), fill=(190, 176, 206), anchor="mm")
    pad = os.path.join(UIT, naam)
    im.convert("RGB").save(pad, quality=92)
    print("BEELD", pad)


galerij()
booth()
vierkant_en()
