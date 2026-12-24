"""YouTube-plaatje uit een banaanrender: plaatje.py <render.jpg> <map met InterDisplay-*.otf> <uit.jpg>"""
import os
import sys
from PIL import Image, ImageDraw, ImageFont

bron, letters, uit = sys.argv[1:4]


def letter(maat, dikte="ExtraBold"):
    return ImageFont.truetype(os.path.join(letters, f"InterDisplay-{dikte}.otf"), maat)


im = Image.open(bron).convert("RGB")
schuif = 430                                                         # banaan naar rechts, links aangevuld met gespiegelde lucht
g = Image.new("RGB", (1920, 1080))
g.paste(im.crop((0, 0, schuif, 1080)).transpose(Image.FLIP_LEFT_RIGHT), (0, 0))
g.paste(im, (schuif, 0))
g = g.crop((60, 0, 1920, 1046)).resize((1280, 720), Image.LANCZOS)
d = ImageDraw.Draw(g)
d.rectangle((52, 196, 62, 546), fill="#F7B52C")
for i, regel in enumerate(["A banana.", "With a", "zipper."]):
    d.text((92, 186 + i * 118), regel, font=letter(112), fill="#FFFFFF")
kaart, klein = letter(44), letter(24, "SemiBold")
d.rectangle((52, 590, 52 + 48 + int(kaart.getlength("Blender add-on")), 662), fill="#17292C")
d.text((76, 598), "Blender add-on", font=kaart, fill="#F7B52C")
d.text((54, 676), "3D render", font=klein, fill="#17292C")
g.save(uit, quality=93)
