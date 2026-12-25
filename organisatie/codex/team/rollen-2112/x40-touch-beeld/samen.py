"""Voor en na naast elkaar met woorden. python3 samen.py <zweven.jpg> <raken.jpg> <lettertype.ttf> <uit.jpg> ["Floating" "Touching"]   Pillow nodig."""
import sys
from PIL import Image, ImageDraw, ImageFont
a, b, F, uit, *w = sys.argv[1:]; w = w or ["Floating", "Touching"]; I = [Image.open(p).convert("RGB") for p in (a, b)]; s = I[0].width; g = max(4, s // 80); H = s + s // 7
im = Image.new("RGB", (2 * s + g, H), (255, 247, 238)); d = ImageDraw.Draw(im); f = ImageFont.truetype(F, s // 13)
for i, (x, t, kl) in enumerate(((0, w[0], (190, 60, 48)), (s + g, w[1], (30, 122, 74)))):
    im.paste(I[i], (x, 0)); d.text((x + s / 2, s + s / 14), t, font=f, fill=kl, anchor="mm")
im.save(uit, quality=92)
