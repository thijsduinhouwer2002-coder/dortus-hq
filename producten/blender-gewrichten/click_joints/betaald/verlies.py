"""Pro 1.2.12 (melding Beeldmaker 29 nov): een snede mag ver van het gewricht niets van het figuur weghalen.

Gevonden op de Knight-STL (250 mm): Elbow met de 3D-cursor zo gedraaid dat de arm omhoog buigt (scharnieras
langs het lijf). Het snijvlak bij de elleboog raakt alleen de arm (één lus), dus een_lid maakt geen omhulsel H, en
de wangen en het gat van het scharnier lopen langs de scharnieras over het hele object. Zo verdween het hoofd: deel A
was 213 x 57 x 202 mm in plaats van 250 hoog, en de knop zei toch Hinge placed (GEZIEN, lokaal 5.3.0).

Controle: elk punt van de bron dat verder dan `straal` van het snijpunt ligt, moet nog op de huid van deel A of
deel B liggen (daar snijdt geen vorm). `kwijt` telt de punten die weg zijn. Een paar mag: de boolean voegt soms ver
van de snede een punt op een rechte rand of plat vlak samen (Knight, knie en gewone elleboog: 3 van 1446, GEZIEN).
Het hoofd van de Knight was 113 van 1446 (7,8%, GEZIEN). `te_veel` trekt de grens op 1% en minstens 6 punten.
"""
from mathutils import Vector
from mathutils.bvhtree import BVHTree

MAX_PROEF = 20000   # hooguit zoveel punten van de bron nakijken (elk k-de punt), ook op een figuur van 266K vlakken
GRENS = 0.01       # meer dan dit deel van de nagekeken punten weg: een stuk van het figuur is kwijt
TOL_MM = 0.05       # zo dicht moet een punt bij de huid van A of B liggen (herstel.na_exact voegt tot 0,01 mm samen)


def straal(maat, snede_reik):
    """Tot hier mag het scharnier de huid veranderen (Blender-eenheden): de bol van de beweegproef (scharnier.py)
    of de diepte van een_lid (1,2 keer de reik plus s), de grootste, met een vijfde ruimte."""
    bol = 1.5 * (maat["wx"] ** 2 + maat["wy"] ** 2) ** 0.5 + maat["rn"]
    return 1.2 * max(bol, 1.2 * snede_reik + maat["s"])


def kwijt(deel_a, deel_b, me_bron, punt, r, u):
    """(weg, nagekeken): punten van de bron verder dan r van punt die op geen van beide delen meer liggen, en hoeveel
    van zulke punten er nagekeken zijn.
    De delen staan nog in wereldcoordinaten (net als me_bron), dus zonder matrix."""
    bomen = [BVHTree.FromPolygons([v.co for v in d.data.vertices], [p.vertices for p in d.data.polygons])
             for d in (deel_a, deel_b)]
    p0 = Vector(punt)
    vs = me_bron.vertices
    stap = max(1, len(vs) // MAX_PROEF)
    tol = TOL_MM * u
    weg = n = 0
    for i in range(0, len(vs), stap):
        co = vs[i].co
        if (co - p0).length <= r:
            continue
        n += 1
        if not any((b.find_nearest(co, tol) or (None,))[0] is not None for b in bomen):
            weg += 1
    return weg, n


def te_veel(weg, nagekeken):
    """True als de snede ver van het gewricht echt een stuk van het figuur weghaalde (zie de grens bovenaan)."""
    return weg > max(5, GRENS * nagekeken)
