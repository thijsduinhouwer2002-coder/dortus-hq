"""YouTube-plaatje uit een banaanrender: plaatje.py <render.jpg> <map met InterDisplay-*.otf> <uit.jpg> [render|kaart|schuif] [schermopname.png]
schuif: het echte paneel uit de schermopname staat onder de kop."""
import os
import sys
from PIL import Image, ImageDraw, ImageFont

bron, letters, uit = sys.argv[1:4]
soort = sys.argv[4] if len(sys.argv) > 4 else "render"


def letter(maat, dikte="ExtraBold"):
    return ImageFont.truetype(os.path.join(letters, f"InterDisplay-{dikte}.otf"), maat)


im = Image.open(bron).convert("RGB")
schuif = 430                                                         # banaan naar rechts, links aangevuld met gespiegelde lucht
g = Image.new("RGB", (1920, 1080))
g.paste(im.crop((0, 0, schuif, 1080)).transpose(Image.FLIP_LEFT_RIGHT), (0, 0))
g.paste(im, (schuif, 0))
g = g.crop((60, 0, 1920, 1046)).resize((1280, 720), Image.LANCZOS)
d = ImageDraw.Draw(g)
kop = 60 if soort == "schuif" else 196
d.rectangle((52, kop, 62, kop + 350), fill="#F7B52C")
for i, regel in enumerate(["A banana.", "With a", "zipper."]):
    d.text((92, kop - 10 + i * 118), regel, font=letter(112), fill="#FFFFFF")
klein = letter(24, "SemiBold")
if soort == "render":
    d.text((56, 650), "3D render, made in Blender", font=letter(26, "SemiBold"), fill="#17292C")
elif soort == "kaart":
    kaart = letter(44)
    d.rectangle((52, 590, 52 + 48 + int(kaart.getlength("Blender add-on")), 662), fill="#17292C")
    d.text((76, 598), "Blender add-on", font=kaart, fill="#F7B52C")
    d.text((54, 676), "3D render", font=klein, fill="#17292C")
else:
    paneel = Image.open(sys.argv[5]).convert("RGB").crop((1232, 100, 1536, 200)).resize((608, 200), Image.LANCZOS)
    d.rectangle((49, 447, 49 + 613, 447 + 205), fill="#17292C")
    g.paste(paneel, (52, 450))
    d.text((54, 670), "Blender add-on. 3D render", font=letter(30, "SemiBold"), fill="#17292C")
g.save(uit, quality=93)
