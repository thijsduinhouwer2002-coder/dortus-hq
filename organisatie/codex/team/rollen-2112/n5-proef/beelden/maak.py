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
GIF = sys.argv[4] if len(sys.argv) > 4 else None  # vóór stap 1: die zet sys.argv om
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

# 3. Gumroad Free, GIF in de beschrijving (gratis-vs-pro, 960x540, 145 frames): zelfde kop rechts als het perskitbeeld.
#    Alleen als vierde argument een GIF is meegegeven:  python maak.py <bg> <pers> <uit> <gif>
if GIF:
    from PIL import ImageSequence
    bron = Image.open(GIF)
    LETTER = "C:/Windows/Fonts/segoeuib.ttf"
    meet = ImageDraw.Draw(Image.new("RGB", (8, 8)))
    breed = lambda s, n: (lambda b: b[2] - b[0])(meet.textbbox((0, 0), s, font=ImageFont.truetype(LETTER, n)))  # noqa: E731
    g = min(range(24, 40), key=lambda n: abs(breed("Pro: the whole figure", n) - (877 - 564)))  # oude kop: inkt x 564 tot 877, y 17 tot 48
    f = ImageFont.truetype(LETTER, g)
    s = "Pro: joints from your rig"
    l, t, r, b = meet.textbbox((0, 0), s, font=f)
    frames, duren = [], []
    for fr in ImageSequence.Iterator(bron):
        duren.append(fr.info.get("duration", 80))
        rgb = fr.convert("RGB"); d = ImageDraw.Draw(rgb)
        d.rectangle((485, 8, 959, 56), fill=(18, 19, 27))  # kopband rechts (ondertitel begint op y 62)
        d.text((720.5 - (r - l) / 2 - l, 17 - t), s, font=f, fill=(169, 220, 187))
        frames.append(rgb)
    # GIF maken met ffmpeg (één palet, alleen veranderde delen per frame), zoals de originele GIF; ffmpeg rondt de frametijden af op 10 ms (totaal 12,04 s tegen 12,08 s), niet zichtbaar
    import tempfile
    tmp = tempfile.mkdtemp(prefix="n5gif_")
    lijst = os.path.join(tmp, "lijst.txt")
    with open(lijst, "w", encoding="utf-8") as fl:
        for i, (fr, ms) in enumerate(zip(frames, duren)):
            naam = os.path.join(tmp, f"f{i:04d}.png"); fr.save(naam)
            fl.write(f"file '{naam.replace(os.sep, '/')}'\nduration {ms / 1000:.3f}\n")
        fl.write(f"file '{naam.replace(os.sep, '/')}'\n")
    uit = os.path.join(U, "gratis-vs-pro.gif")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lijst, "-vf",
                    "split[a][b];[a]palettegen=stats_mode=diff[p];[b][p]paletteuse=dither=bayer:bayer_scale=5:diff_mode=rectangle",
                    "-frames:v", str(len(frames)), "-loop", "0", uit], check=True)
    print("gif", len(frames), "frames, letter", g, os.path.getsize(uit), "bytes")
