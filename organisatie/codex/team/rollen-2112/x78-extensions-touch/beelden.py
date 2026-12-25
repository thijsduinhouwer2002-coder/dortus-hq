"""X78: beelden 1920x1080 voor Blender Extensions, alleen Pillow, uit goedgekeurde renders (X55, X65).
python beelden.py <x46g-map> <NotoSansJP.ttf> <uitmap>
Alleen de vier houdingen die in de zip zitten: geen knuffel, geen arm om de schouder (regel 6.2)."""
import sys, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
G, FT, U = sys.argv[1:4]
CREME, INKT, ROOD, GROEN, GEEL = (255, 248, 238), (24, 33, 52), (178, 52, 42), (22, 110, 66), (255, 214, 92)
W, H = 1920, 1080
def F(g):
    f = ImageFont.truetype(FT, g); f.set_variation_by_axes([800]); return f
def O(p): return Image.open(f"{G}/{p}").convert("RGB")
def snij(i, x, y, b, maat):
    w, h = maat; vh = round(b * h / w); assert x >= 0 and y >= 0 and x + b <= i.width and y + vh <= i.height, (x, y, b, vh, i.size)
    r = i.crop((x, y, x + b, y + vh)).resize(maat, Image.LANCZOS)
    return r.filter(ImageFilter.UnsharpMask(1.8, 60, 2)) if w / b > 1.2 else r
def tekst(d, xy, t, g, vul, an="mm", rand=0): d.text(xy, t, font=F(g), fill=vul, anchor=an, stroke_width=rand, stroke_fill=INKT)
def render(d, x, y, g=28): tekst(d, (x, y), "3D render", g, "white", "rs", 4)
def bewaar(b, n):
    os.makedirs(U, exist_ok=True); b.save(f"{U}/{n}", quality=92, optimize=True, progressive=True); print(n, b.size, os.path.getsize(f"{U}/{n}") // 1024, "kB")
hf = O("keuze/high-five-1280x720.jpg"); p = O("site/touch/six-poses.jpg"); s = O("site/touch/start-and-result.jpg"); z = O("site/touch/floating-and-touching.jpg")
# omslag
r = Image.new("RGB", (1280, 770)); r.paste(hf.crop((0, 0, 1280, 6)).resize((1280, 51), Image.BICUBIC), (0, 0)); r.paste(hf, (0, 50))
b = snij(r, 0, 0, 1280, (W, H)); d = ImageDraw.Draw(b)
tekst(d, (1372, 90), "Hands that", 138, CREME, rand=10); tekst(d, (1372, 225), "really meet", 138, CREME, rand=10)
d.rectangle((0, 933, W, H), fill=INKT); tekst(d, (W / 2, 1002), "Pose two characters together in Blender", 78, GEEL); render(d, 1902, 915); bewaar(b, "1-featured-1920x1080.jpg")
def doek(t):
    b = Image.new("RGB", (W, H), CREME); d = ImageDraw.Draw(b); tekst(d, (W / 2, 66), t, 87, INKT); return b, d
def onder(d, x, t, kl): tekst(d, (x, 1026), t, 63, kl)
h = 840
b, d = doek("Two characters in. A high five out.")
b.paste(snij(s, 0, 0, 1090, (1191, h)), (0, 132)); b.paste(snij(p, 1262, 4, 498, (717, h)), (1203, 132))
onder(d, 595, "Before", INKT); onder(d, 1561, "After", GROEN); render(d, 1905, 957); bewaar(b, "2-before-and-after.jpg")
m = (954, h)
b, d = doek("From floating to holding hands")
b.paste(snij(z, 0, 60, 796, m), (0, 132)); b.paste(snij(z, 804, 60, 796, m), (966, 132))
onder(d, 477, "Floating (recreated)", ROOD); onder(d, 1443, "Hands meet", GROEN); render(d, 1905, 957); bewaar(b, "3-floating-and-meeting.jpg")
b, d = doek("Friends or rivals")
b.paste(snij(p, 660, 30, 480, m), (0, 132)); b.paste(snij(p, 45, 725, 500, m), (966, 132))
onder(d, 477, "Handshake", INKT); onder(d, 1443, "Caught punch", INKT); render(d, 1905, 957); bewaar(b, "4-handshake-and-caught-punch.jpg")
