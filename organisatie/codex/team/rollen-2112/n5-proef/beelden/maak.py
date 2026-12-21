"""N5 beelden (TIEN-2112): A1-tekst uit twee beelden, verder niets veranderd.

1. Gumroad Free cover (2026-12-12-gratis-16x9-en-1920x1080.jpg): zelfde recept als live
   (commercie/filmpjes/recept/opmaak_winkels.py, daarna opmaak_gratis_pro.py voor "Made with Pro"),
   met alleen de regel "Pro: the whole figure in one click" vervangen.
2. Perskit click-joints-free-vs-pro-1920.jpg: effen donkere achtergrond, dus de kop rechts wordt
   overgeschilderd met de achtergrondkleur en opnieuw gezet.

    python maak.py <map met bgA/bgB/bgC p0000.png> <press-jpg> <uitmap>
De achtergrondrenders staan bij Thijs (dortus-uitgaven/recept-video/vervang/bgA, bgB, bgC).
Geen AI-beelden: alleen tekst op bestaande renders en een Blender-opname.
"""
import os
import subprocess
import sys

from PIL import Image, ImageDraw, ImageFont, JpegImagePlugin

BG, PERS, U = sys.argv[1:4]
HIER = os.path.dirname(os.path.abspath(__file__))
RECEPT = os.path.abspath(os.path.join(HIER, "../../../../../../commercie/filmpjes/recept"))
OUD, NIEUW = '"Pro: the whole figure in one click"', '"Pro: joints from your rig in one click"'

# 1. Gumroad Free cover
src = open(os.path.join(RECEPT, "opmaak_winkels.py"), encoding="utf-8").read()
# ook de itch-cover (gratis) en het BOOTH-vierkant (gratis): de nieuwe Pro-tekst is te lang voor één regel, dus twee regels in dezelfde stijl
EXTRA = {
    'tekst(dr, 400, y, "Pro: the whole figure", F(SBF, 62), GEEL, 7)':
        'y = tekst(dr, 400, y, "Pro: joints from your rig", F(SBF, 62), GEEL, 7) + 22\ntekst(dr, 400, y, "in one click", F(SBF, 62), GEEL, 7)',
    'tekst(dr, 330, y, "Pro：全身をワンクリック", F(JF, 50), GEEL, 7)':
        'y = tekst(dr, 330, y, "Pro：リグから関節を", F(JF, 50), GEEL, 7) + 18\ntekst(dr, 330, y, "ワンクリックで配置", F(JF, 50), GEEL, 7)',
}
assert src.count(OUD) == 1
for a, b in EXTRA.items():
    assert src.count(a) == 1, a
    src = src.replace(a, b)
winkels = os.path.join(U, "winkels"); gratis = os.path.join(U, "gratis-pro")
sys.argv = ["opmaak_winkels.py", *(os.path.join(BG, k, "p0000.png") for k in ("bgA", "bgB", "bgC")), winkels]
exec(compile(src.replace(OUD, NIEUW), "opmaak_winkels.py", "exec"), {"__name__": "__main__"})
subprocess.run([sys.executable, "-I", os.path.join(RECEPT, "opmaak_gratis_pro.py"), winkels, gratis], check=True)

# 2. Perskit vergelijkingsbeeld
bron = Image.open(PERS); im = bron.convert("RGB"); d = ImageDraw.Draw(im)
bg = im.getpixel((1000, 200))
d.rectangle((975, 18, 1919, 108), fill=bg)  # oude kop rechts, boven de ondertitel (die begint rond y 120)
# zelfde letter en maat als de oude kop: kies de grootte waarbij "Pro: the whole figure" 626 px breed is (gemeten x 1128 tot 1754, inkt y 34 tot 97)
LETTER = "C:/Windows/Fonts/segoeuib.ttf"  # vet, zoals de linkerkop
g = min(range(50, 90), key=lambda n: abs(d.textbbox((0, 0), "Pro: the whole figure", font=ImageFont.truetype(LETTER, n))[2] - d.textbbox((0, 0), "Pro: the whole figure", font=ImageFont.truetype(LETTER, n))[0] - 626))
f = ImageFont.truetype(LETTER, g)
s = "Pro: joints from your rig"
l, t, r, b = d.textbbox((0, 0), s, font=f)
cx = (1128 + 1754) / 2
d.text((cx - (r - l) / 2 - l, 34 - t), s, font=f, fill=(158, 233, 195))
print("lettergrootte", g)
im.save(os.path.join(U, "click-joints-free-vs-pro-1920.jpg"), qtables=bron.quantization, subsampling=JpegImagePlugin.get_sampling(bron))  # zelfde JPEG-tabellen als het origineel, dus zelfde kwaliteit en ongeveer zelfde grootte
print("pers", im.size, "achtergrond", bg)
