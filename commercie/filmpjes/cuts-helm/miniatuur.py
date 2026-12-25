"""Miniatuur 1280x720 uit de 3D-shots. Onder y=615 geen tekst: daar zet YouTube de tijdsduur overheen. python3 miniatuur.py <map met f/> <uit.jpg>"""
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W, U = sys.argv[1:3]; F = "/usr/share/fonts/opentype/inter/Inter-Black.otf"
a = Image.open(f"{W}/f/bed_0000.jpg").convert("RGB"); b = Image.open(f"{W}/f/haak_0100.jpg").convert("RGB")
z = Image.new("L", (1280, 720), 0); ImageDraw.Draw(z).rectangle((0, 0, 530, 720), fill=255); z = z.filter(ImageFilter.GaussianBlur(28))
rr = Image.new("RGB", (1280, 720)); rr.paste(b.crop((250, 20, 1430, 1080)).resize((944, 848)).crop((0, 64, 944, 784)), (336, 0)); ll = Image.new("RGB", (1280, 720)); ll.paste(a.crop((560, 0, 1520, 1080)).resize((640, 720)), (-20, 0)); k = Image.composite(ll, rr, z)
d = ImageDraw.Draw(k)
def t(x, y, s, g, kl, an="la"): d.text((x, y), s, font=ImageFont.truetype(F, g), fill=kl, anchor=an, stroke_width=10, stroke_fill=(8, 12, 22))
t(36, 600, "TOO BIG?", 104, "white", "ls"); t(1236, 600, "12 PARTS", 104, (255, 199, 71), "rs")
d.polygon([(560, 330), (640, 330), (640, 295), (715, 362), (640, 429), (640, 394), (560, 394)], fill=(255, 199, 71), outline=(8, 12, 22), width=6)
k.save(U, quality=93)
