"""Tekst op de renders van render_hoofd.py. Gebruik: python maak_hoofd.py <rendermap> <uitmap>
Maakt hoofdbeeld-pro-1280x720.jpg (Gumroad, Superhive), hoofdbeeld-pro-ja-620x620.jpg (BOOTH)
en thumb-pro-1200x1200.jpg (kaart op het Gumroad-profiel) plus proeven op 390 en 120 px."""
import sys, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

SRC, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
BAHN = 'C:/Windows/Fonts/bahnschrift.ttf'
YU = 'C:/Windows/Fonts/YuGothB.ttc'
MINT, WHITE, GREY = (79, 232, 200), (250, 248, 244), (200, 196, 190)

def bahn(size, style='Bold Condensed'):
    f = ImageFont.truetype(BAHN, size)
    try: f.set_variation_by_name(style)
    except Exception: pass
    return f

def shade_left(im, frac, strength=190):
    """donkere verloop links zodat de tekst leest"""
    w, h = im.size; g = Image.new('L', (w, 1))
    for x in range(w):
        t = max(0.0, 1 - x / (w * frac)); g.putpixel((x, 0), int(strength * t ** 1.4))
    g = g.resize((w, h)); black = Image.new('RGB', (w, h), (8, 7, 6))
    return Image.composite(black, im, g)

def shade_top(im, frac, strength=200):
    w, h = im.size; g = Image.new('L', (1, h))
    for y in range(h):
        t = max(0.0, 1 - y / (h * frac)); g.putpixel((0, y), int(strength * t ** 1.3))
    g = g.resize((w, h)); black = Image.new('RGB', (w, h), (8, 7, 6))
    return Image.composite(black, im, g)

def text(d, xy, s, font, fill, shadow=True, anchor='la'):
    if shadow:
        d.text((xy[0] + 2, xy[1] + 3), s, font=font, fill=(0, 0, 0), anchor=anchor)
    d.text(xy, s, font=font, fill=fill, anchor=anchor)

def pill(d, xy, s, font, anchor_right=True):
    l, t, r, b = d.textbbox((0, 0), s, font=font)
    w, h = r - l + 24, b - t + 14
    x, y = (xy[0] - w, xy[1]) if anchor_right else xy
    d.rounded_rectangle((x, y, x + w, y + h), radius=h // 2, fill=(20, 18, 16), outline=(235, 230, 222), width=2)
    d.text((x + 12 - l, y + 7 - t), s, font=font, fill=WHITE)

# ---------- 1280x720 ----------
im = Image.open(os.path.join(SRC, 'wide.png')).convert('RGB').resize((1280, 720), Image.LANCZOS)
im = shade_left(im, 0.62)
d = ImageDraw.Draw(im)
text(d, (52, 52), 'CLICK JOINTS PRO', bahn(40, 'Bold'), MINT)
text(d, (48, 100), 'YOUR AVATAR', bahn(104), WHITE)
text(d, (48, 200), 'AS AN ACTION FIGURE', bahn(70), WHITE)
fb = bahn(33, 'SemiBold Condensed')
for i, s in enumerate(['JOINTS PLACED FROM THE RIG', 'BALL AND HINGE JOINTS', 'STL PARTS, READY TO SLICE']):
    y = 318 + i * 50
    d.ellipse((54, y + 11, 66, y + 23), fill=MINT)
    text(d, (82, y), s, fb, WHITE)
text(d, (52, 486), 'Blender add-on  ·  VRoid  ·  rigged models', bahn(26, 'SemiLight'), GREY)
pill(d, (1262, 18), 'Render', bahn(26, 'SemiBold'))
for i, s_ in enumerate(['Render of Pro output on free VRoid avatars (CC0).', 'Colors for illustration.']):
    text(d, (52, 666 + 24 * i), s_, bahn(19, 'Regular'), (175, 170, 164), anchor='ls')
im.save(os.path.join(OUT, 'hoofdbeeld-pro-1280x720.jpg'), quality=90)
im.resize((390, 219), Image.LANCZOS).save(os.path.join(OUT, 'proef-390.png'))

# ---------- vierkant: BOOTH (ja) en Gumroad-kaart (en) ----------
sq = Image.open(os.path.join(SRC, 'square.png')).convert('RGB')

def square(lang, size):
    im = shade_top(sq.resize((1240, 1240), Image.LANCZOS), 0.42, 215)
    d = ImageDraw.Draw(im)
    if lang == 'ja':
        fy = lambda s: ImageFont.truetype(YU, s)
        text(d, (620, 70), 'Click Joints Pro', bahn(58, 'Bold'), MINT, anchor='ma')
        text(d, (620, 148), 'あなたのアバターを', fy(92), WHITE, anchor='ma')
        text(d, (620, 262), '可動フィギュアに', fy(118), WHITE, anchor='ma')
        pill(d, (1216, 22), 'レンダー', fy(34))
        text(d, (620, 1214), 'Blenderレンダー ・ 無料VRoidサンプル (CC0) ・ 色はイメージです', fy(30), (185, 180, 174), anchor='ms')
    else:
        text(d, (620, 64), 'CLICK JOINTS PRO', bahn(70, 'Bold'), MINT, anchor='ma')
        text(d, (620, 140), 'YOUR AVATAR', bahn(190), WHITE, anchor='ma')
        text(d, (620, 330), 'AS AN ACTION FIGURE', bahn(118), WHITE, anchor='ma')
        pill(d, (1216, 22), 'Render', bahn(40, 'SemiBold'))
        text(d, (620, 1214), 'Blender render · free VRoid sample avatars (CC0) · colors for illustration', bahn(30, 'Regular'),
             (185, 180, 174), anchor='ms')
    return im.resize((size, size), Image.LANCZOS)

square('ja', 620).save(os.path.join(OUT, 'hoofdbeeld-pro-ja-620x620.jpg'), quality=92)
t = square('en', 1200); t.save(os.path.join(OUT, 'thumb-pro-1200x1200.jpg'), quality=90)
t.resize((120, 120), Image.LANCZOS).save(os.path.join(OUT, 'proef-thumb-120.png'))
print('klaar')
