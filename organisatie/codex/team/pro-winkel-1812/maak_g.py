# Proef G (PRO-BEELDEN, 6f87769283): proef F met alleen "Render" van 13 naar 16 px, grijs, gecentreerd in het vak.
# Tekent op proef E (zonder de oude pil), zodat G tegen F alleen in het vak 300,10 tot 388,44 verschilt. F blijft ongewijzigd.
import os
from PIL import Image, ImageDraw
import maak

HIER = os.path.dirname(os.path.abspath(__file__))
VAK = (300, 10, 388, 44)
for S, naam in ((1, '390'), (2, '780x976')):
    im = Image.open(os.path.join(HIER, f'proef-e-bijschrift-{naam}.png')).convert('RGB')
    d = ImageDraw.Draw(im)
    f = maak.font('seguisb.ttf', 16 * S)
    t = 'Render'
    p = 6 * S
    bb = f.getbbox(t)
    w = d.textlength(t, font=f) + 2 * p
    h = (bb[3] - bb[1]) + 2 * p - S
    x = round((VAK[0] + VAK[2]) / 2 * S - w / 2)
    y = round((VAK[1] + VAK[3]) / 2 * S - h / 2)
    maak.pil(d, x, y, t, f, S, rand=maak.GRIJS, tekst=maak.GRIJS)
    im.save(os.path.join(HIER, f'proef-g-render16-{naam}.png'))
    print(naam, 'pil', x, y, round(x + w), round(y + h))
