"""Place hinge weigerde op de gewone weg (8 dec, melding koper; MakeHuman-mens, View direction, cursor zonder
rotatie op de knie): de lidas L is dan de Z van de cursor (omhoog), deel A ligt onder H en de sleuf van de klikneus
zaagt in A langs -L. Het onderbeen loopt schuin van die rechte lijn weg, dus de stralen langs -L verlaten de scheen
al na 9 mm en maten_neus gaf "Tight: too little limb past this joint", terwijl er 80 mm scheen onder zit.

Hier: geeft het frame (H, buigkant, L) TIGHT_KORT, dan proberen we hetzelfde scharnier gespiegeld, (-H, buigkant,
-L): zelfde punt, zelfde as-lijn, zelfde buigkant (het frame blijft rechtshandig, zoals lid_naar_buiten en Flip
bend), alleen wisselen deel A en deel B. Dan zaagt de sleuf in het lid aan de andere kant. Alleen bij as-bron
View direction en niet bij een figuurpreset (daar moet B het eind van het lid blijven, lid_naar_buiten) of
Figure from rig (dat zet as-bron Cursor en heeft een eigen volgende plek)."""
from mathutils import Vector

from . import scharnier_neus as neus
from . import scharnier_vorm as vorm

MELDING = "Placed mirrored: the limb was too short on the other side, so parts A and B are swapped."


def gespiegeld(bvh, punt, h, buig, lid, s, stand, u):
    """(H, buigkant, L, frame, maat) van het gespiegelde scharnier, of None als dat ook geweigerd wordt."""
    h2, lid2 = -Vector(h), -Vector(lid)
    frame = vorm.frame_scharnier(punt, h2, Vector(buig), lid2)
    maat, reden = vorm.maten(bvh, frame, s, stand, u)
    if maat is None:
        return None
    if neus.maten_neus(maat, u, neus.zaag_diepte(bvh, frame, maat, u)):
        return None
    return h2, Vector(buig), lid2, frame, maat
