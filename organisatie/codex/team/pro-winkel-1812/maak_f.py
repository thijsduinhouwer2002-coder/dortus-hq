# Proef F (PRO-BEELDEN, 037a29dae8): proef E plus alleen de vermelding "Render" rechtsboven in vrije ruimte.
# Tekent rechtstreeks op de bestaande proef E (390 en 780); proef E blijft ongewijzigd.
# Vak op 390: 300,10 tot 388,44 (op 780 dubbel); daar staat in proef E alleen achtergrond (GEZIEN, afwijking 0).
import os
from PIL import Image, ImageDraw
import maak

HIER = os.path.dirname(os.path.abspath(__file__))
for S, naam in ((1, '390'), (2, '780x976')):
    im = Image.open(os.path.join(HIER, f'proef-e-bijschrift-{naam}.png')).convert('RGB')
    d = ImageDraw.Draw(im)
    maak.pil(d, 316 * S, 18 * S, 'Render', maak.font('seguisb.ttf', 13 * S), S, rand=maak.GRIJS, tekst=maak.GRIJS)
    im.save(os.path.join(HIER, f'proef-f-render-{naam}.png'))
print('klaar')
