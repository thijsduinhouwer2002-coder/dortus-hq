"""Place hinge op een lid dat al gebogen staat (9 dec, elleboog MakeHuman 300 mm, 47 graden gebogen in rust).

Met View direction en een cursor zonder rotatie is de lidas L de Z van de cursor (omhoog). Op een gebogen
elleboog loopt de bovenarm 47 graden schuin van die lijn weg: de stralen langs -L verlaten de arm al na 8,5 mm,
maten_neus geeft TIGHT_KORT ("Try a spot further from the end"), ook gespiegeld (scharnier_om.py), terwijl er
40 mm onderarm en 40 mm bovenarm zit. Die raad stuurt de koper de verkeerde kant op.

Hier: blijft het TIGHT_KORT na het spiegelen, dan schatten we de lidas uit de vorm in het schermvlak
(cursor_lid.lid_uit_vorm: de smalste doorsnede door het cursorpunt; op een gebogen gewricht ligt die dwars op
de bissectrice van de twee lidstukken) en proberen hetzelfde scharnier (zelfde punt, zelfde kijkrichting) met die
lidas, en daarna nog eens gespiegeld. Alleen als de vorm een duidelijke as geeft (breedste tegen smalste doorsnede
minstens ROND, anders kijk je langs het lid of is het rond) en die as minstens AFWIJKING_MIN graden van de
oude L ligt (anders levert het niets nieuws op). Lukt dat niet, dan zegt de weigering wat wel helpt (MELDING_BUIG)
in plaats van "further from the end". Alleen bij as-bron View direction en niet bij een figuurpreset."""
import math

from mathutils import Vector

from . import kogel_lid as cursor_lid
from . import scharnier_neus as neus
from . import scharnier_om
from . import scharnier_vorm as vorm

ROND = cursor_lid.ROND
AFWIJKING_MIN = 15.0
MELDING = "Limb axis taken from the mesh. Check the hinge direction; Undo if it is wrong."
TIP = "If the limb is already bent here, look at the joint along the axis it bends around."
# Keuring 9 dec (moet 1): de code weet niet zeker dat het lid gebogen is (alleen dat de vorm een andere as geeft),
# dus de weigering zegt "if", en houdt het oude advies (verder het lid in) voor een recht lid.
MELDING_BUIG = ("Tight here. If the limb is bent, look at the joint along the axis it bends around and put the 3D "
                "cursor in the middle of the joint; if not, move the cursor further into the limb.")


def as_uit_vorm(bvh, punt, lid, kijk):
    """Lidas uit de vorm (zelfde kant op als lid), of None als de vorm geen duidelijke, andere as geeft."""
    uit = cursor_lid.lid_uit_vorm(bvh, Vector(punt), Vector(kijk))
    if uit is None:
        return None
    nieuw, smal = uit
    b_smal, b_lang = cursor_lid._breedte(bvh, Vector(punt), smal), cursor_lid._breedte(bvh, Vector(punt), nieuw)
    if b_smal is None or b_lang is None or b_lang[0] < ROND * b_smal[0]:
        return None
    lid = Vector(lid).normalized()
    if nieuw.dot(lid) < 0:
        nieuw = -nieuw
    if math.degrees(nieuw.angle(lid)) < AFWIJKING_MIN:
        return None
    return nieuw


# 9 dec (CI 4.2.23, Linux): de eerste kandidaat paste in maten, maar na de Exact-snede overlapten de delen. Dan
# probeert scharnier.py de volgende kandidaat (OVERSLAAN telt hoeveel er al geprobeerd zijn), net als de
# Exact-pogingen met een verschoven snijvlak. Hooguit KANDIDATEN_MAX keer. OVERSLAAN telt kandidaten die in maten
# slagen, niet alle pogingen; dat klopt omdat de herstart precies dezelfde berekening doet (zelfde bron en kijkrichting).
OVERSLAAN = [0]
KANDIDATEN_MAX = 4


def _probeer(bvh, punt, nieuw, kijk, omhoog, omdraaien, s, stand, u):
    """De geslaagde kandidaten op dit punt, in volgorde: eerst gewoon, dan gespiegeld."""
    assen = vorm.scharnier_assen(nieuw, kijk=Vector(kijk), omhoog=Vector(omhoog), omdraaien=omdraaien)
    if assen is None:
        return
    h, buig, l2 = assen[:3]
    frame = vorm.frame_scharnier(punt, h, buig, l2)
    maat, reden = vorm.maten(bvh, frame, s, stand, u)
    if maat is not None and not neus.maten_neus(maat, u, neus.zaag_diepte(bvh, frame, maat, u)):
        yield punt, h, buig, l2, frame, maat, False
    om = scharnier_om.gespiegeld(bvh, punt, h, buig, l2, s, stand, u)
    if om is not None:
        yield (punt,) + om + (True,)


def opnieuw(bvh, punt, lid, kijk, omhoog, omdraaien, s, stand, u, overslaan=0):
    """(punt, H, buigkant, L, frame, maat, gespiegeld) met de lidas uit de vorm; None als er geen duidelijke
    andere as is; False als die as er wel is maar geen (volgende) kandidaat past (dan MELDING_BUIG).
    Kandidaten: op het punt van de cursor (gewoon, gespiegeld), dan met het punt in het midden van de doorsnede
    loodrecht op die as (cursor_lid.naar_midden, zoals bij Shift + rechtsklik). overslaan: zoveel geslaagde
    kandidaten overslaan (na een overlap bij de beweegproef). Gemeten 9 dec op de MakeHuman-elleboog: op het
    midden-punt lukt het zonder verschuiven; eerst verschuiven brak het."""
    nieuw = as_uit_vorm(bvh, punt, lid, kijk)
    if nieuw is None:
        return None
    punt = Vector(punt)
    n = 0
    for k in _probeer(bvh, punt, nieuw, kijk, omhoog, omdraaien, s, stand, u):
        if n == overslaan:
            return k
        n += 1
    p2 = cursor_lid.naar_midden(bvh, punt, nieuw, Vector(kijk), u)
    if (p2 - punt).length > 1e-6:
        for k in _probeer(bvh, p2, as_uit_vorm(bvh, p2, lid, kijk) or nieuw, kijk, omhoog, omdraaien, s, stand, u):
            if n == overslaan:
                return k
            n += 1
    return False
