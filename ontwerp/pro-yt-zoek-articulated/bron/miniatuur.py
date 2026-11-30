"""YouTube-miniatuur zoekvideo Click Joints Pro "How to make articulated 3D prints in Blender" (#558).
Bron: de Blender-renders van de tekenpop-covers (release tekenpop-1, Blender, Cycles): de houten tekenpop van
Dortus (eigen werk) met de 9 gewrichten en 10 delen die de echte knop Figure from rig van Pro maakte (b-dyn169.json).
    a: render-b-pop169.png (pop heel, in looppose)    b: render-b-dyn169.png (zelfde pop uit elkaar)
    python3 miniatuur.py <render.png> <uit.jpg> <a|b>
Geen AI-beeld, geen foto van een print. Letters: Poppins ExtraBold (OFL 1.1, commercie/filmpjes/regisseur-31/fonts)."""
import sys

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

HIER = __file__.rsplit("/", 1)[0]
FONT = HIER + "/../../../commercie/filmpjes/regisseur-31/fonts/Poppins-ExtraBold.ttf"
bron, uit, variant = sys.argv[1], sys.argv[2], sys.argv[3]
W, H = 1280, 720
GOUD = (255, 201, 74)
ZWART = (10, 8, 14)

r = Image.open(bron).convert("RGB")  # 2560x1440
r = ImageEnhance.Brightness(r).enhance(1.25)
r = ImageEnhance.Contrast(r).enhance(1.08)
# de pop staat rechts in de render; schuif en vergroot zodat hij de rechterhelft vult
if variant == "a":
    vak, schaal, x, y = (1380, 0, 2560, 1440), 0.545, 637, -24
else:
    vak, schaal, x, y = (1080, 0, 2560, 1440), 0.545, 500, 0
bg = Image.new("RGB", (W, H))
dg = ImageDraw.Draw(bg)
for yy in range(H):
    t = yy / H
    dg.line([(0, yy), (W, yy)], fill=(int(8 + 22 * t), int(6 + 12 * t), int(14 + 20 * t)))
stuk = r.crop(vak)
stuk = stuk.resize((int(stuk.width * schaal), int(stuk.height * schaal)), Image.LANCZOS)
m = Image.new("L", stuk.size, 255)
dm = ImageDraw.Draw(m)
rand = 90
for i in range(rand):
    dm.line([(i, 0), (i, stuk.height)], fill=int(255 * i / rand))
bg.paste(stuk, (x, y), m.filter(ImageFilter.GaussianBlur(4)))

d = ImageDraw.Draw(bg, "RGBA")
f = lambda n: ImageFont.truetype(FONT, n)
L = 46
d.text((L, 64), "ARTICULATED", font=f(104), fill=(255, 255, 255), stroke_width=6, stroke_fill=ZWART)
d.text((L, 186), "3D PRINTS", font=f(132), fill=GOUD, stroke_width=6, stroke_fill=ZWART)
fb = f(78)
bb = d.textbbox((0, 0), "IN BLENDER", font=fb)
pw, ph = bb[2] - bb[0] + 48, bb[3] - bb[1] + 34
py = 362
d.rounded_rectangle((L, py, L + pw, py + ph), radius=18, fill=(234, 118, 0, 255), outline=ZWART, width=4)
d.text((L + 24 - bb[0], py + 17 - bb[1]), "IN BLENDER", font=fb, fill=(255, 255, 255))
# feit uit b-dyn169.json (GEZIEN): 9 gewrichten, 10 delen, gemaakt door Figure from rig
fs = f(44)
d.text((L + 2, py + ph + 44), "9 JOINTS · 10 PARTS", font=fs, fill=(235, 228, 245), stroke_width=3, stroke_fill=ZWART)
d.text((L + 2, py + ph + 104), "ONE CLICK", font=fs, fill=GOUD, stroke_width=3, stroke_fill=ZWART)
bg = bg.filter(ImageFilter.UnsharpMask(radius=2, percent=25, threshold=2))
bg.save(uit, quality=93)
bg.resize((168, 94), Image.LANCZOS).save(uit.replace(".jpg", "-168.jpg"), quality=93)
print(uit, bg.size)
