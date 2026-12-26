"""X61: Gumroad- en itch-beelden Click Together, alleen Pillow, uit goedgekeurde renders.
python beelden.py <x46g-map> <NotoSansJP.ttf> <uitmap>"""
import sys, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
G, FT, U = sys.argv[1:4]
CREME, INKT, ROOD, GROEN, GEEL = (255, 248, 238), (24, 33, 52), (178, 52, 42), (22, 110, 66), (255, 214, 92)
def F(g):
    f = ImageFont.truetype(FT, g); f.set_variation_by_axes([800]); return f
def O(p): return Image.open(f"{G}/{p}").convert("RGB")
def snij(i, x, y, b, maat):
    """vak van b breed vanaf x,y, in de verhouding van maat"""
    w, h = maat; vh = round(b * h / w); assert x >= 0 and y >= 0 and x + b <= i.width and y + vh <= i.height, (x, y, b, vh, i.size)
    r = i.crop((x, y, x + b, y + vh)).resize(maat, Image.LANCZOS)
    return r.filter(ImageFilter.UnsharpMask(1.4, 60, 2)) if w / b > 1.2 else r
def tekst(d, xy, t, g, vul, an="mm", rand=0): d.text(xy, t, font=F(g), fill=vul, anchor=an, stroke_width=rand, stroke_fill=INKT)
def render(d, x, y, g=20, t="3D render"): tekst(d, (x, y), t, g, "white", "rs", 3)
def bewaar(b, n, q=88):
    os.makedirs(U, exist_ok=True); b.save(f"{U}/{n}", quality=q, optimize=True, progressive=True); print(n, b.size, os.path.getsize(f"{U}/{n}") // 1024, "kB")

hf = O("keuze/high-five-1280x720.jpg"); p = O("site/touch/six-poses.jpg"); s = O("site/touch/start-and-result.jpg"); z = O("site/touch/floating-and-touching.jpg")

def ruim(boven):
    """extra lucht boven de figuren: bovenste rij pixels doorgetrokken"""
    r = Image.new("RGB", (1280, 720 + boven)); r.paste(hf.crop((0, 0, 1280, 6)).resize((1280, boven + 1), Image.BICUBIC), (0, 0)); r.paste(hf, (0, boven)); return r

KOP = ("Hands that", "really meet")
# omslag Gumroad 1280x720
b = ruim(50).crop((0, 0, 1280, 720)); d = ImageDraw.Draw(b)
tekst(d, (915, 60), KOP[0], 92, CREME, rand=7); tekst(d, (915, 150), KOP[1], 92, CREME, rand=7)
d.rectangle((0, 622, 1280, 720), fill=INKT); tekst(d, (640, 669), "Free Blender add-on", 64, GEEL); render(d, 1268, 610); bewaar(b, "gumroad-omslag-1280x720.jpg")

# vierkante miniatuur 600x600 en omslag itch 630x500
def klein(maat, x, y, br, kx, y1, g, band, gb, n):
    b = snij(hf, x, y, br, maat); d = ImageDraw.Draw(b); w, h = maat
    for k, t in enumerate(KOP): tekst(d, (kx, y1 + k * round(g * .98)), t, g, CREME, rand=6)
    d.rectangle((0, h - band, w, h), fill=INKT)
    tekst(d, (w / 2, h - band / 2 - 3), "Free Blender add-on", gb, GEEL); render(d, w - 8, h - band - 10, 17); bewaar(b, n, 90)
hf = ruim(80)
klein((600, 600), 232, 0, 790, 410, 42, 60, 92, 54, "gumroad-miniatuur-600x600.jpg")
klein((630, 500), 175, 0, 900, 436, 42, 62, 84, 54, "itch-omslag-630x500.jpg")

W, H = 1280, 720
def doek(t):
    b = Image.new("RGB", (W, H), CREME); d = ImageDraw.Draw(b); tekst(d, (W / 2, 44), t, 58, INKT); return b, d
def onder(d, x, t, kl): tekst(d, (x, 684), t, 42, kl)

# 1 start en resultaat: rechts het onbewerkte resultaat uit het zesvlak
b, d = doek("Two characters in. A high five out."); h = 560
b.paste(snij(s, 0, 0, 1090, (794, h)), (0, 88)); b.paste(snij(p, 1262, 4, 498, (478, h)), (802, 88))
onder(d, 397, "Before", INKT); onder(d, 1041, "After", GROEN); render(d, 1270, 638); bewaar(b, "1-before-and-after.jpg")

# 2 zweven en raken
b, d = doek("From floating to holding hands"); m = (636, h)
b.paste(snij(z, 0, 60, 796, m), (0, 88)); b.paste(snij(z, 804, 60, 796, m), (644, 88))
onder(d, 318, "Floating (recreated)", ROOD); onder(d, 962, "Hands meet", GROEN); render(d, 1270, 638); bewaar(b, "2-floating-and-touching.jpg")

# 3 handdruk en opgevangen vuist
b, d = doek("Friends or rivals")
b.paste(snij(p, 660, 30, 480, m), (0, 88)); b.paste(snij(p, 45, 725, 500, m), (644, 88))
onder(d, 318, "Handshake", INKT); onder(d, 962, "Caught punch", INKT); render(d, 1270, 638); bewaar(b, "3-handshake-and-caught-punch.jpg")

# 4 zes houdingen met uitslag
b, d = doek("All six poses, misses included"); cw, ch = 422, 268
V = [("Holding hands", INKT), ("Handshake", INKT), ("High five", INKT), ("Caught punch", INKT), ("Hug: hit and miss", ROOD), ("Arm on shoulder: goes wrong", ROOD)]
for k, (t, kl) in enumerate(V):
    x0 = (4, 604, 1204)[k % 3]; y0 = (30, 710)[k // 3]; x = k % 3 * 429; y = 86 + k // 3 * (ch + 49)
    b.paste(snij(p, x0 + (0, 25, 0, 0, 10, 0)[k], y0, (560, 540, 588, 588, 560, 588)[k], (cw, ch)), (x, y)); tekst(d, (x + cw / 2, y + ch + 22), t, 27, kl)
render(d, 1270, 346, 18); bewaar(b, "4-six-poses.jpg")
