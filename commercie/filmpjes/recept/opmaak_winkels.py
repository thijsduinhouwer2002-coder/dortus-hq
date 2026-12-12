"""Vervangers nep-rok voor de winkelbeelden (hoofdchat 12 dec): zelfde naam, maat, tekst en opbouw als de oude
droombeelden (dortus-uitgaven/werk-droomvideo/maak_eerste.py, maak_gratis.py, maak_gratis_ja.py), maar op een render van
de echte delen uit Pro 1.2.25 (proef_a.py, POSE=SCHEEF, geen rokband).

    python opmaak_winkels.py <bgA.png 1920x1080 figuur rechts> <bgB.png 1920x1080 figuur links> <bgC.png 1200x1200 figuur rechts> <uitmap>

Geen gewrichtsbolletjes-varianten: die stonden op een T-pose (lat: geen T-pose).
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

A, B, C, U = sys.argv[1:5]
os.makedirs(U, exist_ok=True)
GEEL = (255, 182, 39); WIT = (255, 255, 255)
SBF = "C:/Windows/Fonts/seguibl.ttf"; SBS = "C:/Windows/Fonts/segoeuib.ttf"; JF = "C:/Windows/Fonts/YuGothB.ttc"
F = lambda p, n: ImageFont.truetype(p, n)  # noqa: E731


def tekst(dr, cx, y, s, font, kleur=WIT, rand=10):
    l, t, r, b = dr.textbbox((0, 0), s, font=font); x = cx - (r - l) / 2 - l
    dr.text((x + 5, y - t + 7), s, font=font, fill=(0, 0, 0, 120))
    dr.text((x, y - t), s, font=font, fill=kleur, stroke_width=rand, stroke_fill=(14, 12, 20))
    return y + (b - t)


def pil(dr, cx, y, s, f):
    l, t, r, b = dr.textbbox((0, 0), s, font=f)
    dr.rounded_rectangle((cx - (r - l) / 2 - 30, y - 18, cx + (r - l) / 2 + 30, y + (b - t) + 26), radius=20, fill=(250, 246, 238, 248))
    dr.text((cx - (r - l) / 2 - l, y - t), s, font=f, fill=(24, 22, 30)); return y + (b - t) + 26


def label(im, s, f, x=40, y=None):
    dr = ImageDraw.Draw(im); l, t, r, b = dr.textbbox((0, 0), s, font=f); y = im.height - 80 if y is None else y
    dr.rounded_rectangle((x, y, x + (r - l) + 32, y + (b - t) + 22), radius=10, fill=(18, 18, 24, 190))
    dr.text((x + 16 - l, y + 11 - t), s, font=f, fill=WIT)


def schaduw(c, breed, rechts=False, sterk=120):
    lg = Image.new("RGBA", c.size, (0, 0, 0, 0)); d2 = ImageDraw.Draw(lg)
    for x in range(breed):
        xx = c.width - 1 - x if rechts else x
        d2.line((xx, 0, xx, c.height), fill=(10, 8, 6, int(sterk * (1 - x / breed))))
    c.alpha_composite(lg)


def bewaar(im, naam, maat=None):
    im = im.convert("RGB")
    if maat: im = im.resize(maat, Image.LANCZOS)
    im.save(os.path.join(U, naam), quality=92); print(naam, im.size)


a = Image.open(A).convert("RGBA"); b = Image.open(B).convert("RGBA"); c = Image.open(C).convert("RGBA")
assert a.size == (1920, 1080) and b.size == (1920, 1080) and c.size == (1200, 1200)

# eerste 16:9 Engels en Japans (Gumroad Pro, itch Pro galerij, YouTube-winkels)
for taal in ("en", "ja"):
    im = a.copy(); schaduw(im, 900, sterk=110); dr = ImageDraw.Draw(im)
    if taal == "en":
        y = tekst(dr, 470, 250, "Your avatar.", F(SBF, 110), WIT, 11) + 24
        y = tekst(dr, 470, y, "In your hand.", F(SBF, 110), GEEL, 11) + 70
        y = pil(dr, 470, y, "Click Joints Pro", F(SBF, 76)) + 40
        tekst(dr, 470, y, "No Blender experience needed", F(SBF, 44), WIT, 6)
        label(im, "Render", F(SBF, 34), 40, 990)
    else:
        y = tekst(dr, 530, 260, "あなたのアバターを、", F(JF, 86), WIT, 10) + 24
        y = tekst(dr, 530, y, "その手に。", F(JF, 128), GEEL, 12) + 70
        y = pil(dr, 530, y, "Click Joints Pro", F(SBF, 72)) + 40
        tekst(dr, 530, y, "Blender未経験でもOK", F(JF, 46), WIT, 6)
        label(im, "レンダー", F(JF, 32), 40, 990)
    bewaar(im, f"2026-12-12-eerste-16x9-{taal}-1920x1080.jpg")
    if taal == "en":
        # Superhive 2:1 (2400x1200): zelfde beeld, smalle band van boven en onder eraf
        im = a.copy().crop((0, 60, 1920, 1020)); schaduw(im, 900, sterk=110); dr = ImageDraw.Draw(im)
        y = tekst(dr, 470, 200, "Your avatar.", F(SBF, 110), WIT, 11) + 24
        y = tekst(dr, 470, y, "In your hand.", F(SBF, 110), GEEL, 11) + 70
        y = pil(dr, 470, y, "Click Joints Pro", F(SBF, 76)) + 40
        tekst(dr, 470, y, "No Blender experience needed", F(SBF, 44), WIT, 6)
        label(im, "Render", F(SBF, 34), 40, 880)
        bewaar(im, "2026-12-12-eerste-2x1-en-2400x1200.jpg", (2400, 1200))

# itch-cover Pro 630x500, Engels en Japans: uitsnede van A met de figuur rechts
for taal in ("en", "ja"):
    im = a.copy().crop((280, 0, 1640, 1080)); schaduw(im, 760, sterk=120); dr = ImageDraw.Draw(im)
    if taal == "en":
        y = tekst(dr, 400, 230, "Your avatar.", F(SBF, 96), WIT, 10) + 20
        y = tekst(dr, 400, y, "In your hand.", F(SBF, 96), GEEL, 10) + 60
        y = pil(dr, 400, y, "Click Joints Pro", F(SBF, 70)) + 36
        tekst(dr, 400, y, "No Blender experience needed", F(SBF, 40), WIT, 5)
        label(im, "Render", F(SBF, 40), 40, 980)
    else:
        y = tekst(dr, 400, 240, "あなたのアバターを、", F(JF, 72), WIT, 9) + 22
        y = tekst(dr, 400, y, "その手に。", F(JF, 110), GEEL, 11) + 60
        y = pil(dr, 400, y, "Click Joints Pro", F(SBF, 70)) + 36
        tekst(dr, 400, y, "Blender未経験でもOK", F(JF, 44), WIT, 6)
        label(im, "レンダー", F(JF, 40), 40, 980)
    bewaar(im, f"2026-12-12-eerste-itch-cover-{taal}-630x500.jpg", (630, 500))

# vierkant Japans 1200x1200 (BOOTH Pro)
im = c.copy(); schaduw(im, 640, sterk=105); dr = ImageDraw.Draw(im)
y = tekst(dr, 330, 300, "あなたの", F(JF, 92), WIT, 9) + 20
y = tekst(dr, 330, y, "アバターを、", F(JF, 92), WIT, 9) + 24
y = tekst(dr, 330, y, "その手に。", F(JF, 116), GEEL, 11) + 70
y = pil(dr, 330, y, "Click Joints Pro", F(SBF, 54)) + 26
tekst(dr, 330, y, "Blender未経験でもOK", F(JF, 40), WIT, 6)
label(im, "レンダー", F(JF, 32), 36, 1120)
bewaar(im, "2026-12-12-eerste-vierkant-ja-1200x1200.jpg")

# gratis 16:9 Engels (Gumroad gratis, itch gratis galerij): figuur links, tekst rechts
im = b.copy(); schaduw(im, int(im.width * 0.47), rechts=True, sterk=110); dr = ImageDraw.Draw(im)
cx = 1480
y = tekst(dr, cx, 300, "Your avatar.", F(SBF, 96), WIT, 10) + 22
y = tekst(dr, cx, y, "In your hand.", F(SBF, 96), GEEL, 10) + 60
y = pil(dr, cx, y, "Click Joints  FREE", F(SBF, 64)) + 36
y = tekst(dr, cx, y, "Free: place each joint yourself", F(SBS, 40), WIT, 5) + 14
tekst(dr, cx, y, "Pro: the whole figure in one click", F(SBS, 40), WIT, 5)
label(im, "Render", F(SBF, 34), 50, 990)
bewaar(im, "2026-12-12-gratis-16x9-en-1920x1080.jpg")

# gratis itch-cover 630x500
im = a.copy().crop((280, 0, 1640, 1080)); schaduw(im, 760, sterk=125); dr = ImageDraw.Draw(im)
y = tekst(dr, 400, 150, "Your avatar.", F(SBF, 84), WIT, 9) + 18
y = tekst(dr, 400, y, "In your hand.", F(SBF, 84), GEEL, 9) + 50
y = pil(dr, 400, y, "Click Joints  FREE", F(SBF, 60)) + 46
y = tekst(dr, 400, y, "Free: joint by joint", F(SBF, 62), WIT, 7) + 22
tekst(dr, 400, y, "Pro: the whole figure", F(SBF, 62), GEEL, 7)
label(im, "Render", F(SBF, 40), 40, 980)
bewaar(im, "2026-12-12-gratis-itch-cover-en-630x500.jpg", (630, 500))

# gratis vierkant Japans 1200x1200 (BOOTH gratis)
im = c.copy(); schaduw(im, 660, sterk=110); dr = ImageDraw.Draw(im)
y = tekst(dr, 330, 210, "あなたの", F(JF, 92), WIT, 9) + 20
y = tekst(dr, 330, y, "アバターを、", F(JF, 92), WIT, 9) + 24
y = tekst(dr, 330, y, "その手に。", F(JF, 116), GEEL, 11) + 64
y = pil(dr, 330, y, "Click Joints  無料", F(JF, 52)) + 40
y = tekst(dr, 330, y, "無料：関節を1か所ずつ", F(JF, 50), WIT, 7) + 18
tekst(dr, 330, y, "Pro：全身をワンクリック", F(JF, 50), GEEL, 7)
label(im, "レンダー", F(JF, 32), 36, 1120)
bewaar(im, "2026-12-12-gratis-vierkant-ja-1200x1200.jpg")
