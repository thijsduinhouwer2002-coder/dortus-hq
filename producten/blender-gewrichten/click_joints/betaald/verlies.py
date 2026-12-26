"""Pro 1.2.12 (melding Beeldmaker 29 nov): een snede mag ver van het gewricht niets van het figuur weghalen.

Gevonden op de Knight-STL (250 mm): Elbow met de 3D-cursor zo gedraaid dat de arm omhoog buigt (scharnieras
langs het lijf). Het snijvlak bij de elleboog raakt alleen de arm (één lus), dus een_lid maakt geen omhulsel H, en
de wangen en het gat van het scharnier lopen langs de scharnieras over het hele object. Zo verdween het hoofd: deel A
was 213 x 57 x 202 mm in plaats van 250 hoog, en de knop zei toch Hinge placed (GEZIEN, lokaal 5.3.0).

Controle: elk punt van de bron dat verder dan `straal` van het snijpunt ligt, moet nog op de huid van deel A of
deel B liggen (daar snijdt geen vorm). `kwijt` telt de punten die weg zijn. Een paar mag: de boolean voegt soms ver
van de snede een punt op een rechte rand of plat vlak samen (Knight, knie en gewone elleboog: 3 van 1446, GEZIEN).
Het hoofd van de Knight was 113 van 1446 (7,8%, GEZIEN). `te_veel` trekt de grens op 1% en minstens 6 punten.
Te veel weg: `opnieuw` probeert het met omhulsel H; lukt dat niet, dan de oude snede. Alleen met Manifold (5.x): in
4.2 (alleen Exact) neemt scharnier.py de gratis bereid zonder H, dus daar verandert niets.
"""
from mathutils import Vector
from mathutils.bvhtree import BVHTree

MET_H = [False]     # True tijdens de tweede poging met omhulsel H (opnieuw)
ZONDER = [False]    # True: geen controle, de snede zoals voor 1.2.12 (laatste terugval van opnieuw)
# Tijdens Figure from rig: de straal (Blender-eenheden) waarbuiten een scharnier niets mag weghalen, anders None. Is daar
# iets weg, dan nooit terug naar de oude snede: die knop heeft nog andere plekken. De straal is die van
# rig.verloren_stuk: een enkel die 90 graden buigt haalt op een blokvoet terecht verder iets weg dan `straal` (robot).
STRENG = [None]
BEREIK = [0.0]      # straal() van het laatste scharnier: tot daar haalt het buigen terecht iets weg (een kuit, een hiel)
VER = [False]       # haalde de laatste snede met te veel verlies ook buiten STRENG iets weg
MELD_STRENG = "the cut lost part of the model here, place it by hand"
LAATST = [(0, 0)]   # (weg, nagekeken) van de eerste snede, voor de melding en cj_verlies na de terugval
# Keuring Daan #506: de terugval op de oude snede is nooit stil. WARNING, geen ERROR (dan geeft bpy.ops een RuntimeError).
MELD_TERUG = ("But the cut also changed the mesh away from the joint. Check the figure, or Undo and turn the 3D "
              "cursor so the hinge axis does not run along the body.")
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


def opnieuw(op, context):
    """Tweede poging van Place hinge met omhulsel H ook bij één lus (een_lid_diep.ALTIJD_H). Lukt die niet (geen
    scharnier, of ook met H een stuk kwijt), dan de snede zoals voor 1.2.12: niet slechter dan wat nu live staat. Op
    de toets van 493 (draaivorm, lijf straal 45 dicht bij de knie) neemt de stop een rand van het lijf mee en geeft
    H "parts overlap"; daar blijft het oude scharnier (GEZIEN 29 nov, lokaal 5.3.0), met MELD_TERUG als WARNING."""
    from . import een_lid_diep
    al_h = een_lid_diep.ALTIJD_H[0]  # het vangnet van rig.py zet H zelf al aan: dan alleen de oude snede
    if not al_h:
        een_lid_diep.ALTIJD_H[0] = MET_H[0] = True
        stil = _Stil(op)
        try:
            uit = type(op).execute(stil, context)
        finally:
            een_lid_diep.ALTIJD_H[0], MET_H[0] = al_h, False
        if uit == {"FINISHED"}:
            for soort, tekst in stil.berichten:
                op.report(soort, tekst)
            return uit
    if STRENG[0] is not None and VER[0]:
        op_ob = context.active_object
        if op_ob is not None:
            op_ob["cj_weigering"] = MELD_STRENG
        return {"CANCELLED"}
    ZONDER[0] = True
    try:
        return op.execute(context)
    finally:
        ZONDER[0] = False


class _Stil:
    """De operator voor de tweede poging, zonder meldingen: een ERROR-melding van een mislukte poging laat bpy.ops
    een RuntimeError geven, ook als de oude snede daarna wel lukt (toets van 493, GEZIEN). Na een geslaagde poging
    geeft opnieuw de meldingen alsnog door."""

    def __init__(self, op):
        if not hasattr(op, "properties"):
            # 14 dec (e2e 49389342115, 4.2.23, toetsen_place_buig): op is zelf al een _Stil, want de redding in het
            # eigen frame (scharnier._eigen_frame_opnieuw) draait binnen een stille poging. Dan de waarden overnemen.
            self.__dict__.update({k: v for k, v in vars(op).items() if k != "berichten"})
            self.berichten = []
            return
        for p in op.properties.bl_rna.properties:  # kan-punt Daan #506: alle eigenschappen, ook een die er later bij komt
            if p.identifier != "rna_type":
                setattr(self, p.identifier, getattr(op, p.identifier))
        self.berichten = []

    def report(self, soort, tekst):
        self.berichten.append((soort, tekst))
