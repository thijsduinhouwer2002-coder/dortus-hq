"""Opmaak eerlijk winkelbeeld (15 dec 2026): grijze Pro-uitvoer, hoofd en bovenlijf, met kort label.

    python opmaak_eerlijk_hoofd.py <vierkant.png> <16x9.png> <2x1.png> <uitmap> <pro-versie>
Renders (doorzichtig) uit eerlijk_hoofd.py; de brede met SHIFT_X=-0.45 (figuur rechts, arm loopt naar links).

Maakt de maten van de bestaande winkelbeelden: BOOTH 1200x1200 en 1920x1080 (ja), Gumroad 1920x1080 (en),
Superhive 2400x1200 (en), plus 1200x1200 en.
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

R, R169, R21, U, VERSIE = sys.argv[1:6]
os.makedirs(U, exist_ok=True)
WIT = (255, 255, 255)
SB = "C:/Windows/Fonts/segoeuib.ttf"
SR = "C:/Windows/Fonts/segoeui.ttf"
JB = "C:/Windows/Fonts/YuGothB.ttc"
JR = "C:/Windows/Fonts/YuGothM.ttc"
F = lambda p, n: ImageFont.truetype(p, n)  # noqa: E731

TEKST = {
    "en": ("Actual Pro output, uncolored",
           [f"Click Joints Pro {VERSIE}, VRoid sample avatar (CC0) at 30 cm.",
            "Blender render of the exported parts: no paint, flat shading.",
            "Head and arms pulled 9 mm out to show the joints.",
            "Face, eyes and hair tips come out rougher:",
            "Make watertight rebuilds the model from ~0.5 mm blocks.",
            "Color comes from your filament or paint."]),
    "ja": ("Proの実際の出力（色なし）",
           [f"Click Joints Pro {VERSIE}・VRoidサンプルアバター（CC0）・30 cm",
            "書き出したパーツのBlenderレンダー（塗装なし・フラットシェーディング）",
            "関節が見えるよう、頭と腕を9 mm離しています。",
            "顔・目・髪の毛先は粗くなります",
            "（約0.5 mmのブロックで形を作り直すため）。",
            "色はフィラメントや塗装で付けます。"]),
}


def achtergrond(w, h, cx, cy):
    """Donker neutraal grijs met een zachte lichte vlek achter de figuur."""
    im = Image.new("RGB", (w, h), (30, 32, 36))
    vlek = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(vlek)
    rr = int(h * 0.55)
    d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), fill=255)
    vlek = vlek.filter(ImageFilter.GaussianBlur(h * 0.22))
    licht = Image.new("RGB", (w, h), (58, 61, 67))
    return Image.composite(licht, im, vlek).convert("RGBA")


def label(dr, x, y, s, f):
    l, t, r, b = dr.textbbox((0, 0), s, font=f)
    pad = int(f.size * 0.45)
    dr.rounded_rectangle((x, y, x + (r - l) + 2 * pad, y + (b - t) + 2 * pad), radius=int(f.size * 0.3),
                         fill=(250, 246, 238, 250))
    dr.text((x + pad - l, y + pad - t), s, font=f, fill=(22, 22, 28))
    return y + (b - t) + 2 * pad


def regels(dr, x, y, lijst, f, kleur=(205, 208, 214)):
    for s in lijst:
        l, t, r, b = dr.textbbox((0, 0), s, font=f)
        dr.text((x - l, y - t), s, font=f, fill=kleur)
        y += int(f.size * 1.45)
    return y


fig = Image.open(R).convert("RGBA").resize((1200, 1200), Image.LANCZOS)
breed = {(1920, 1080): Image.open(R169).convert("RGBA"), (2400, 1200): Image.open(R21).convert("RGBA")}


def bewaar(im, naam):
    im.convert("RGB").save(os.path.join(U, naam), quality=92)
    print(naam, im.size)


for taal in ("en", "ja"):
    kop, sub = TEKST[taal]
    fb, fr = (SB, SR) if taal == "en" else (JB, JR)
    # vierkant 1200: figuur groot en vrij, label en uitleg samen in een band onder (borst, geen gewricht)
    im = achtergrond(1200, 1200, 600, 560)
    im.alpha_composite(fig)
    band = Image.new("RGBA", (1200, 390), (18, 19, 22, 225))
    im.alpha_composite(band, (0, 810))
    dr = ImageDraw.Draw(im)
    y = label(dr, 40, 832, kop, F(fb, 46 if taal == "en" else 42))
    regels(dr, 40, y + 22, sub, F(fr, 26 if taal == "en" else 25))
    bewaar(im, f"eerlijk-hoofd-{taal}-1200x1200.jpg")
    # breed: figuur rechts, label linksboven, uitleg linksonder (de arm loopt er tussendoor)
    for (w, h), r in breed.items():
        if taal == "ja" and w == 2400:
            continue
        assert r.size == (w, h), r.size
        im = achtergrond(w, h, int(w * 0.72), int(h * 0.45))
        im.alpha_composite(r)
        dr = ImageDraw.Draw(im)
        x0 = int(w * 0.045)
        label(dr, x0, int(h * 0.07), kop, F(fb, int(h * (0.062 if taal == "en" else 0.056))))
        fs = int(h * (0.03 if taal == "en" else 0.027))
        regels(dr, x0, int(h * 0.93) - len(sub) * int(fs * 1.45), sub, F(fr, fs))
        bewaar(im, f"eerlijk-hoofd-{taal}-{w}x{h}.jpg")
