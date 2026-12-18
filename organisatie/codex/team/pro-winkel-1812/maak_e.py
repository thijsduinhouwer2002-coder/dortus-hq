# Proef E (PRO-BEELDEN, 622e4aa1f4): proef D plus het bijschrift "Same avatar" rechts naast het label.
# Tekent rechtstreeks op de bestaande proef D (390 en 780), zodat alleen het vak 256,440 tot 386,480 verandert.
import os
from PIL import Image, ImageDraw
import maak

HIER = os.path.dirname(os.path.abspath(__file__))
for S, naam in ((1, '390'), (2, '780x976')):
    im = Image.open(os.path.join(HIER, f'proef-d-gelijk-{naam}.png')).convert('RGB')
    d = ImageDraw.Draw(im)
    maak.pil(d, 266 * S, 446 * S, 'Same avatar', maak.font('seguisb.ttf', 13 * S), S)
    im.save(os.path.join(HIER, f'proef-e-bijschrift-{naam}.png'))
print('klaar')
