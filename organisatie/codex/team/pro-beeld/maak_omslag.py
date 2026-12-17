"""Zet de drie Blender-renders (render_pro.py) in een omslag van 1280x720 en maakt de mobiele verkleining van 390 breed.
Gebruik: python maak_omslag.py <map met pose.png, delen.png, kogel.png> <uitmap>"""
import sys, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

SRC, OUT = sys.argv[1], sys.argv[2]
W, H = 1280, 720
F = 'C:/Windows/Fonts/'
def font(n, s): return ImageFont.truetype(F + n, s)

bg = Image.new('RGB', (W, H))
d = ImageDraw.Draw(bg)
for y in range(H):
    t = y / H
    d.line([(0, y), (W, y)], fill=(int(22 + 14 * t), int(26 + 16 * t), int(42 + 22 * t)))
# zachte gloed achter de figuren
glow = Image.new('L', (W, H), 0)
ImageDraw.Draw(glow).ellipse((560, 120, 1280, 760), fill=70)
glow = glow.filter(ImageFilter.GaussianBlur(90))
bg = Image.composite(Image.new('RGB', (W, H), (70, 84, 120)), bg, glow)

def crop(fn):
    im = Image.open(os.path.join(SRC, fn)).convert('RGBA')
    return im.crop(im.getchannel('A').getbbox())
def fit(im, bw, bh):
    s = min(bw / im.width, bh / im.height)
    return im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
def shadow(dst, x, y, w):
    sh = Image.new('L', (W, H), 0)
    ImageDraw.Draw(sh).ellipse((x - w // 2, y - 10, x + w // 2, y + 10), fill=120)
    sh = sh.filter(ImageFilter.GaussianBlur(8))
    return Image.composite(Image.new('RGB', (W, H), (10, 12, 20)), dst, sh)

# geposeerde figuur
pose = fit(crop('pose.png'), 300, 575)
px = 735 - pose.width // 2; py = 620 - pose.height
bg = shadow(bg, 735, 618, 150)
bg.paste(pose, (px, py), pose)
# dezelfde delen uit elkaar
delen = fit(crop('delen.png'), 400, 400)
dx = 1075 - delen.width // 2; dy = 590 - delen.height
bg.paste(delen, (dx, dy), delen)

d = ImageDraw.Draw(bg)
# uitsnede kogel en kom
bx0, by0, bx1, by1 = 40, 262, 560, 612
d.rounded_rectangle((bx0, by0, bx1, by1), 18, fill=(12, 14, 24), outline=(245, 150, 60), width=4)
kog = Image.open(os.path.join(SRC, 'kogel.png')).convert('RGBA')
iw, ih = bx1 - bx0 - 8, by1 - by0 - 52
s = max(iw / kog.width, ih / kog.height)
kog = kog.resize((round(kog.width * s), round(kog.height * s)), Image.LANCZOS)
kog = kog.crop(((kog.width - iw) // 2, (kog.height - ih) // 2, (kog.width - iw) // 2 + iw, (kog.height - ih) // 2 + ih))
bg.paste(kog, (bx0 + 4, by0 + 48), kog)
d.text((bx0 + 18, by0 + 8), 'Ball joint, close-up', font=font('segoeuib.ttf', 30), fill=(245, 150, 60))

# kop
d.text((40, 28), 'Your avatar,', font=font('segoeuib.ttf', 56), fill=(255, 255, 255))
d.text((40, 96), 'as jointed STL parts', font=font('segoeuib.ttf', 56), fill=(255, 255, 255))
d.text((42, 176), 'Click Joints Pro  ·  Blender add-on', font=font('segoeuisl.ttf', 34), fill=(190, 205, 235))
# labels bij de figuren
lab = font('segoeuib.ttf', 30)
def mid(text, cx, y, f=lab, fill=(225, 232, 250)):
    w = d.textlength(text, font=f); d.text((cx - w / 2, y), text, font=f, fill=fill)
mid('Same figure, posed', 735, 622)
mid('9 STL parts', 1075, 600)
# onderbalk met rendervermelding
d.rectangle((0, 668, W, H), fill=(8, 9, 16))
mid('Blender render  ·  colors and character for illustration', W // 2, 669,
    font('segoeuib.ttf', 38), (235, 235, 240))

os.makedirs(OUT, exist_ok=True)
bg.save(os.path.join(OUT, 'pro-omslag-1280x720.png'))
bg.resize((390, round(390 * H / W)), Image.LANCZOS).save(os.path.join(OUT, 'pro-omslag-390.png'))
print('KLAAR')
