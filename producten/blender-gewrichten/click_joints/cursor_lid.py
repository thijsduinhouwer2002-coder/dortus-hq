"""Cursor op de huid naar het midden van het lid (Shift + rechtsklik).

Shift + rechtsklik zet de 3D-cursor op de huid, met de standaard keymap gedraaid naar de kijker (orientation VIEW):
de Z-as van de cursor wijst dan langs de kijkrichting. Op de huid is het lid voor een gewricht bijna 0 mm breed
("Too thin here"), en een lidas langs de kijkrichting snijdt het figuur van voor naar achter.

Hier twee stappen, alleen voor die gevallen:
1. lid_uit_vorm: ligt de lidas binnen 30 graden van de kijkrichting, dan schatten we de lidas uit het figuur.
   In het vlak van het scherm door het punt meten we de breedte in 36 richtingen; het lid loopt dwars op de
   smalste. De smalste richting is plaatselijk (de doorsnede van de knie); de langste kan een voet of romp raken.
   Daarna kantel: de echte lidas ligt in het vlak van die schermas en de kijkrichting (dwars op de smalste), maar
   kijk je schuin, dan steekt hij uit het schermvlak. We kantelen de as naar de kijkrichting (-85 tot +90 graden,
   per 5 en dan per 1) en kiezen de stand met de kleinste gemiddelde breedte in het snijvlak: loodrecht op een lid
   is de doorsnede het kleinst (keuring Daan #614, moet 1).
2. naar_midden: ligt het punt op de huid (binnen RAND_MM), dan schuift het naar het midden van de doorsnede
   loodrecht op het lid: eerst langs de kijkrichting (voorkant en achterkant), dan dwars daarop.
Alleen als het punt op de huid ligt (het kenmerk van Shift + rechtsklik). Een cursor binnen het figuur blijft zoals
hij was: scripts en de e2e zetten de cursor zelf binnen het lid. Zonder kijkrichting verandert er niets.
Gebruikt door gewricht.py (Place joint, sinds 0.1.4)."""
import math

from mathutils import Vector

RAND_MM = 0.5     # dichter bij de huid dan dit: het punt telt als "op de huid"
STAPPEN = 36      # richtingen in het schermvlak (elke 5 graden over 180)
KIJK_MIN = 30.0   # zelfde grens als scharnier_vorm.scharnier_assen


def _straal(bvh, oorsprong, richting):
    hit = bvh.ray_cast(oorsprong, richting)
    return None if hit[0] is None else hit[3]


def _breedte(bvh, punt, d):
    """(breedte, verschuiving naar het midden) langs richting d vanuit punt, of None."""
    a, b = _straal(bvh, punt, d), _straal(bvh, punt, -d)
    if a is None or b is None:
        return None
    return a + b, (a - b) / 2.0


def _basis(n):
    """Twee eenheidsvectoren loodrecht op n en op elkaar."""
    hulp = Vector((0, 0, 1)) if abs(n.z) < 0.9 else Vector((1, 0, 0))
    e1 = n.cross(hulp).normalized()
    return e1, n.cross(e1).normalized()


def langs_kijk(lid, kijk):
    """True als de lidas binnen KIJK_MIN graden van de kijkrichting ligt (dan weigert scharnier_assen)."""
    hoek = math.degrees(lid.angle(kijk)) if lid.length > 0 and kijk.length > 0 else 0.0
    return min(hoek, 180.0 - hoek) < KIJK_MIN


def op_huid(bvh, punt, u):
    near = bvh.find_nearest(punt)
    return near[0] is not None and near[3] <= RAND_MM * u


def diepte_midden(bvh, punt, kijk, u):
    """Midden tussen voorkant en achterkant van het figuur langs de kijkrichting, door punt. None bij mis."""
    k = kijk.normalized()
    start = punt - k * (2.0 * RAND_MM * u)
    voor = _straal(bvh, start, k)
    if voor is None:
        return None
    p_voor = start + k * voor
    achter = _straal(bvh, p_voor + k * (0.01 * u), k)
    if achter is None:
        return None
    return p_voor + k * ((achter + 0.01 * u) / 2.0)


def lid_uit_vorm(bvh, punt, kijk):
    """(lidas, smalste richting) in het vlak loodrecht op de kijkrichting, of None als stralen missen."""
    k = kijk.normalized()
    e1, e2 = _basis(k)
    beste = None
    for i in range(STAPPEN):
        a = math.pi * i / STAPPEN
        d = (e1 * math.cos(a) + e2 * math.sin(a)).normalized()
        b = _breedte(bvh, punt, d)
        if b is not None and (beste is None or b[0] < beste[0]):
            beste = (b[0], d)
    if beste is None:
        return None
    return k.cross(beste[1]).normalized(), beste[1]


def _gemiddelde_breedte(bvh, punt, as_):
    """Gemiddelde breedte in het vlak loodrecht op as_ door punt (STAPPEN richtingen), of None als te veel stralen
    missen. Gemiddelde en niet de grootste: bij een knie is de grootste breedte over 35 graden kanteling bijna gelijk
    (knieschijf, dij erboven), zodat een toevallig minimum de as 31 graden scheef zette (robot schuin van boven,
    e2e 46372464832). Het gemiddelde daalt wel netjes naar loodrecht op het lid (lokaal 5.3.0: 8 kijkrichtingen
    binnen 5 graden, GEZIEN)."""
    e1, e2 = _basis(as_)
    som, geldig = 0.0, 0
    for i in range(STAPPEN):
        a = math.pi * i / STAPPEN
        b = _breedte(bvh, punt, (e1 * math.cos(a) + e2 * math.sin(a)).normalized())
        if b is not None:
            geldig += 1
            som += b[0]
    return som / geldig if geldig >= STAPPEN // 2 else None


def kantel(bvh, punt, lid0, kijk):
    """Lidas uit het schermvlak gekanteld naar de kijkrichting: de stand met de kleinste gemiddelde breedte. lid0 staat
    loodrecht op de kijkrichting (uit lid_uit_vorm); bij +90 graden is de as de kijkrichting zelf (je kijkt langs
    het lid). Eerst per 5 graden, dan per graad rond de beste. Geeft lid0 terug als geen stand meetbaar is."""
    l0, k = lid0.normalized(), kijk.normalized()

    def as_bij(graden):
        t = math.radians(graden)
        return (l0 * math.cos(t) + k * math.sin(t)).normalized()

    beste = None
    for graden in list(range(-85, 91, 5)):
        g = _gemiddelde_breedte(bvh, punt, as_bij(graden))
        if g is not None and (beste is None or g < beste[0] - 1e-9):
            beste = (g, graden)
    if beste is None:
        return l0
    midden = beste[1]
    for graden in range(midden - 4, midden + 5):
        if graden == midden or graden < -90 or graden > 90:
            continue
        g = _gemiddelde_breedte(bvh, punt, as_bij(graden))
        if g is not None and g < beste[0] - 1e-9:
            beste = (g, graden)
    return as_bij(beste[1])


def naar_midden(bvh, punt, lid, kijk, u):
    """Punt naar het midden van de doorsnede loodrecht op lid: langs de kijkrichting (op het lid geprojecteerd),
    dan dwars daarop in het snijvlak. Geeft het oude punt terug als een straal mist."""
    l = lid.normalized()
    h = kijk - l * kijk.dot(l)
    if h.length < 1e-6:
        return punt
    h.normalize()
    p = diepte_midden(bvh, punt, h, u)
    if p is None:
        return punt
    dwars = l.cross(h).normalized()
    for _ in range(2):
        b = _breedte(bvh, p, dwars)
        if b is None:
            break
        p = p + dwars * b[1]
        b = _breedte(bvh, p, h)
        if b is None:
            break
        p = p + h * b[1]
    return p


def bijstellen(bvh, punt, lid, kijk, u):
    """(punt, lid, wat) na Shift + rechtsklik. wat: lege tekst als er niets veranderde, anders een korte uitleg
    voor de melding. kijk None (geen 3D-weergave en geen kijk_richting): niets aanpassen. Bij Place joint komt
    bij beide as-bronnen een kijkrichting mee, dus ook bij 3D cursor wordt bijgesteld."""
    if kijk is None:
        return punt, lid, ""
    punt, lid, kijk = Vector(punt), Vector(lid).normalized(), Vector(kijk).normalized()
    if not op_huid(bvh, punt, u):
        return punt, lid, ""
    wat = []
    if langs_kijk(lid, kijk):
        start = diepte_midden(bvh, punt, kijk, u)
        if start is None:
            return punt, lid, ""
        uit = lid_uit_vorm(bvh, start, kijk)
        if uit is None:
            return punt, lid, ""
        lid = kantel(bvh, start, uit[0], kijk)
        wat.append("limb axis from the mesh")
    nieuw = naar_midden(bvh, punt, lid, kijk, u)
    if (nieuw - punt).length > 1e-9:
        punt = nieuw
        wat.append("centred in the limb")
    return punt, lid, " and ".join(wat)


ROND = 1.5  # breedste / smalste doorsnede in het schermvlak onder dit getal: je kijkt langs het lid


def kogel_bijstellen(bvh, punt, kijk, u, centrum=None, preset=False):
    """Issue 410 (kopersreis Iris 28 nov): (punt, as, wat) voor een kogel met as-bron View direction na Shift + rechtsklik.

    Shift + rechtsklik zet de cursor op de huid. De kogelpresets (Shoulder, Hip, Neck) zeiden daar "Too thin" op een
    arm van 36 mm. Erger: met de cursor midden in de arm en een vooraanzicht liep de as van de kogel langs de
    kijkrichting, dus dwars door de arm, en sneed hij het hele figuur in een voor- en achterhelft (GEZIEN, delen
    238 x 65 x 238 en 238 x 49 x 238 mm, toch Good fit). Een kogel hoort dwars op het lid te staan.
    Daarom, alleen als het punt op de huid ligt:
    1. naar het midden tussen voorkant en achterkant langs de kijkrichting;
    2. ligt het lid in het schermvlak (breedste doorsnede minstens ROND keer de smalste), dan wordt de as de lidas
       uit het figuur, gericht van centrum (midden van het figuur) naar het punt, zodat deel B het lid is (arm, been,
       hoofd) en de kogel aan de kant van het lijf zit; anders (je kijkt langs het lid) blijft de kijkrichting;
    3. dwars op het lid naar het midden van de doorsnede.
    Een cursor binnen het figuur blijft zoals hij was, behalve bij een preset (preset=True, issue 419): zie
    _binnen_lid. wat: lege tekst als er niets veranderde."""
    if kijk is None:
        return punt, kijk, ""
    punt, kijk = Vector(punt), Vector(kijk).normalized()
    if not op_huid(bvh, punt, u):
        if preset:
            return _binnen_lid(bvh, punt, kijk, centrum)
        return punt, kijk, ""
    start = diepte_midden(bvh, punt, kijk, u)
    if start is None:
        return punt, kijk, ""
    e1, e2 = _basis(kijk)
    breedtes = []
    for i in range(STAPPEN):
        a = math.pi * i / STAPPEN
        d = (e1 * math.cos(a) + e2 * math.sin(a)).normalized()
        b = _breedte(bvh, start, d)
        if b is not None:
            breedtes.append((b[0], d))
    if not breedtes:
        return punt, kijk, ""
    smal, breed = min(breedtes, key=lambda b: b[0]), max(breedtes, key=lambda b: b[0])
    wat = []
    if breed[0] >= ROND * smal[0]:
        lid = kijk.cross(smal[1]).normalized()
        if centrum is not None and lid.dot(start - Vector(centrum)) < 0:
            lid = -lid
        nieuw = naar_midden(bvh, punt, lid, kijk, u)
        wat.append("joint axis along the limb")
        as_ = lid
    else:
        nieuw = start
        for d in (e1, e2):
            b = _breedte(bvh, nieuw, d)
            if b is not None:
                nieuw = nieuw + d * b[1]
        as_ = kijk
    if (nieuw - punt).length > 1e-9:
        punt = nieuw
        wat.append("centred in the limb")
    return punt, as_, " and ".join(wat)


BINNEN_TEKST = "Axis turned along the limb (you look at it from the side)"


def _binnen_lid(bvh, punt, kijk, centrum):
    """Issue 419: preset Shoulder, Hip of Neck met de cursor midden in het lid en een vooraanzicht. De kern zette de
    as langs de kijkrichting, dus dwars door de arm, en sneed het hele figuur in een voor- en achterhelft (GEZIEN,
    238 x 65 x 238 en 238 x 49 x 238 mm, toch Good fit). Ligt het lid in het schermvlak (breedste doorsnede door het
    punt minstens ROND keer de smalste), dan wordt de as de lidas, gericht van het midden van het figuur naar het punt
    (deel B is het lid). Het punt zelf blijft waar de maker het zette. Kijk je langs het lid, of mist een straal
    (cursor buiten het figuur), dan verandert er niets. Place joint zelf blijft de kern volgen ("Axis along the view
    direction"), en Figure from rig roept deze weg niet aan (die zet de cursor langs het bot)."""
    e1, e2 = _basis(kijk)
    breedtes = []
    for i in range(STAPPEN):
        a = math.pi * i / STAPPEN
        d = (e1 * math.cos(a) + e2 * math.sin(a)).normalized()
        b = _breedte(bvh, punt, d)
        if b is not None:
            breedtes.append((b[0], d))
    if len(breedtes) < STAPPEN // 2:
        return punt, kijk, ""
    smal, breed = min(breedtes, key=lambda b: b[0]), max(breedtes, key=lambda b: b[0])
    if breed[0] < ROND * smal[0]:
        return punt, kijk, ""
    lid = kijk.cross(smal[1]).normalized()
    if centrum is not None and lid.dot(punt - Vector(centrum)) < 0:
        lid = -lid
    return punt, lid, BINNEN_TEKST
