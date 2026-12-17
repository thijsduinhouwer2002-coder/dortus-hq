import sys, glob
from PIL import Image
d = sys.argv[1]; sub = sys.argv[2] if len(sys.argv) > 2 else 'proef'
fs = sorted(glob.glob(f'{d}/{sub}/*.png'))
if len(sys.argv) > 3:
    st = int(sys.argv[3]); fs = fs[::st]
ims = [Image.open(f).convert('RGB').resize((293, 521)) for f in fs]
c = 8; r = (len(ims) + c - 1) // c
out = Image.new('RGB', (293 * c, 521 * r), 'white')
for i, im in enumerate(ims):
    out.paste(im, ((i % c) * 293, (i // c) * 521))
out.save(f'{d}/{sub}-blad.jpg', quality=85)
