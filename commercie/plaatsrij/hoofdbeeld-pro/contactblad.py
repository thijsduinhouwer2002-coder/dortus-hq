"""Contactblad: ons hoofdbeeld naast het live beeld van Cleave, op 1200 breed en op 390 (mobiel).
Gebruik: python contactblad.py <ons.jpg> <cleave.jpg> <uit.jpg>"""
import sys
from PIL import Image, ImageDraw, ImageFont
ons, cl, uit = sys.argv[1:4]
f = ImageFont.truetype('C:/Windows/Fonts/segoeuib.ttf', 22)
a = Image.open(ons).convert('RGB'); b = Image.open(cl).convert('RGB')
def h(im, H): return im.resize((round(im.width * H / im.height), H), Image.LANCZOS)
A, B = h(a, 600), h(b, 600); As, Bs = h(a, 219), h(b, 219)
W = max(A.width + B.width, 1200) + 60
c = Image.new('RGB', (W, 600 + 219 + 140), (30, 30, 34)); d = ImageDraw.Draw(c)
d.text((20, 8), 'Ons (nieuw)', font=f, fill='white'); d.text((40 + A.width, 8), 'Vergelijkbeeld', font=f, fill='white')
c.paste(A, (20, 40)); c.paste(B, (40 + A.width, 40))
d.text((20, 660), 'Op mobiel (219 px hoog)', font=f, fill='white')
c.paste(As, (20, 700)); c.paste(Bs, (40 + As.width, 700))
c.save(uit, quality=88)
