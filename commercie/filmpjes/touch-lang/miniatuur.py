"""Miniatuur 1280x720: paar in beeld, de handen groot in een cirkel. python miniatuur.py uit.jpg"""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
R = "/tmp/film/beelden/render/"; F = "/usr/share/fonts/opentype/inter/Inter-Black.otf"; Z = 2
W, H = 1280 * Z, 720 * Z
a = Image.open(R + "slot.jpg"); b = a.resize((W, H), Image.LANCZOS, box=(145, 0, 1765, 911))
def rond(bron, box, mid, r, kl):
    d = 2 * r; im = Image.open(R + bron).resize((d, d), Image.LANCZOS, box=box); m = Image.new("L", (d * 2, d * 2)); ImageDraw.Draw(m).ellipse((0, 0, 2 * d, 2 * d), fill=255); m = m.resize((d, d))
    s = Image.new("L", (W, H)); ImageDraw.Draw(s).ellipse((mid[0] - r - 20, mid[1] - r - 5, mid[0] + r + 20, mid[1] + r + 40), fill=170); s = s.filter(ImageFilter.GaussianBlur(28)); b.paste((8, 12, 28), (0, 0), s)
    ImageDraw.Draw(b).ellipse((mid[0] - r - 16, mid[1] - r - 16, mid[0] + r + 16, mid[1] + r + 16), fill=kl); b.paste(im, (mid[0] - r, mid[1] - r), m)
rond("zweven.jpg", (660, 420, 1320, 1080), (200 * Z, 330 * Z), 168 * Z, (255, 92, 84))
rond("goed/000000.jpg", (560, 420, 1220, 1080), (1060 * Z, 400 * Z), 200 * Z, (74, 222, 128))
d = ImageDraw.Draw(b)
def t(x, y, s, g, kl="white", an="mm"): d.text((x * Z, y * Z), s, font=ImageFont.truetype(F, g * Z), fill=kl, anchor=an, stroke_width=7 * Z, stroke_fill=(10, 14, 32))
t(200, 105, "FLOATING", 58, (255, 150, 140)); t(1060, 120, "TOUCHING", 70, (150, 255, 185))
b.resize((1280, 720), Image.LANCZOS).save(sys.argv[1], quality=92)
