import sys
from PIL import Image, ImageDraw, ImageFont
src, uit = sys.argv[1], sys.argv[2]
FONT = r"C:/Users/thijs/Projects/dortus-hq/commercie/filmpjes/regisseur-31/fonts/Poppins-ExtraBold.ttf"
im = Image.open(src).convert("RGB").resize((800, 1000), Image.LANCZOS)
d = ImageDraw.Draw(im); f = ImageFont.truetype(FONT, 22)
l, tp, r, bt = d.textbbox((0, 0), "Render", font=f)
x, y = 26, 1000 - 26 - (bt - tp) - 20
d.rounded_rectangle((x, y, x + (r - l) + 26, y + (bt - tp) + 20), 9, fill=(24, 24, 28))
d.text((x + 13 - l, y + 10 - tp), "Render", font=f, fill=(255, 255, 255))
im.save(uit, quality=84, optimize=True, progressive=True)
