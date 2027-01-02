"""Vorm van het scharnier (ontwerp betaald v1.1, punt "Vorm"): maten en snijden, zonder operator.

Frame van het scharnier: oorsprong op de 3D-cursor, X = scharnieras H, Y = buigkant (de knie buigt naar +Y),
Z = lidas L (deel A onder, deel B boven, zoals bij de kogel). De as H zelf ligt e = 0,15 keer de dikte naar
achteren (-Y), dat punt heet hier het draaipunt (y = -e, z = 0).

Vlakken tussen A en B (doorsnede loodrecht op H):
- achter het draaipunt: B begint op z = +s/2, A houdt op bij z = -s/2. Dat is de achterstop: doorknikken gaat
  hoogstens ongeveer atan(s / r_lip) voorbij rechtdoor.
- voor het draaipunt de wig (eindstop): het stopvlak van B staat op hoek +a, dat van A op -a, elk evenwijdig
  op s/2 van een vlak door H. Bij een draai van 2a lopen de twee vlakken evenwijdig, maar aan weerszijden van
  H, dus nog met een spleet s; de rand van B (afstand r van H) raakt pas na nog ongeveer s/r. De echte stop
  is dus 2a + s/r (exact 2a + 2 atan(s / (2 sqrt(r^2 - s^2/4))), minder dan 0,001 graad verschil). Daarom
  a = (N - s/r_buiten) / 2, zodat de stop op de stand N ligt (ontwerp v1.1; controleur ronde t2 rekende de
  zuivere doorsnede na: 90,0 / 115,0 / 135,0 bij r 6,5 mm en s 0,2 mm).
Zijwaarts drie derden langs H: de tong van B (|x| < tw) met de knokkel (cilinder straal R om H), en de
wangen van A (|x| > tw + s), elk een cilinder met straal Rn - s/2 om H. B houdt buiten de tong afstand
(cilinder Rn + s/2), dus B draait langs de wangen zonder te botsen (zelfde truc als de bolnaad).
A heeft in de gleuf (|x| < tw + s) de holle cilinder R + s om H. Overal tussen A en B zit dus de speling s.
"""
import math

import bmesh
import bpy
from mathutils import Matrix, Vector

from .. import vormen
from ..gewricht import bak, boolean
from . import afstand
from . import scharnier_neus as neus

STANDEN = (90, 115, 135)
STAND_STANDAARD = 115
ACHTER = 0.15     # e = ACHTER keer de dikte langs de buigkant
# 1.2.21 (9 dec): bij een knie ligt de as midden in het lid (e = 0). Gemeten met Figure from rig op VRoid
# AvatarSample_D (297 mm): voor twee knieen 6.962 mm3 weg in plaats van 11.020, bereik 135 bij beide, wand 3,2 mm in
# plaats van 0,86; op MakeHuman per knie ongeveer 3.000 in plaats van 6.400 mm3. Niet bij de elleboog: daar zakte het
# bereik op MakeHuman van 140 naar 96 graden. Alleen via figuur.plaats_gewricht met sleutel KNEE (Figure from rig en
# de knop Knee), niet de schuine knie (#1073); de gewone knop Place hinge weet niet welk lid het is en houdt ACHTER.
ACHTER_KNIE = 0.0
ACHTER_NU = [None]  # None = ACHTER; figuur.plaats_gewricht zet hier ACHTER_KNIE neer zolang een knie wordt gesneden
TERUG = [False]     # scharnier.py viel voor deze knie al terug op ACHTER (dan probeert figuur.py dat niet nog eens)
KNOKKEL = 0.35    # R = KNOKKEL keer de halve dikte
WANG = 0.20       # Rn = R + s + WANG keer de halve dikte
MARGE = 0.0       # graden onder de stand; 0, want de rand van het stopvlak wordt gemeten (vlak_lengte)
TE_DUN = "Too thin here for a hinge. Try a thicker spot."
KIJK_LANGS = "Look at the joint from the side to place a hinge."
VOORKEUR_MIN = 0.05   # omhoog minder dan ongeveer 3 graden uit de lidas: geen voorkeur voor de buigkant
SCHUIN = 44.0     # graden: schuine onderkant van de wang van A aan de voorkant (eis 5, hoogstens 45 overhang)
SCHUIN_MARGE = 4.0  # graden voorbij de plek waar het wigvlak van A de wangcilinder snijdt


def frame_scharnier(punt, h, buig, lid):
    """Matrix met oorsprong op het punt, X = H, Y = buigkant, Z = lidas (rechtshandig)."""
    m = Matrix.Identity(4)
    for i, v in enumerate((h, buig, lid)):
        m.col[i][:3] = v
    m.col[3][:3] = punt
    return m


def scharnier_assen(lid, kijk=None, omhoog=None, cursor_x=None, cursor_y=None, omdraaien=False):
    """(H, buigkant, lidas, hoek tussen kijkrichting en lidas in graden) of None als de kijkhoek te klein is.

    Met een kijkrichting: H is de kijkrichting geprojecteerd loodrecht op L, de buigkant is de omhoog-richting
    van de kijker loodrecht op H en L. Zonder kijkrichting (as-bron Cursor): H = X-as en buigkant = Y-as van
    de cursor, ook loodrecht op L gemaakt.

    Staat de lidas (bijna) omhoog op het scherm, dan zegt de omhoog-richting niets over de buigkant (minder
    dan VOORKEUR_MIN loodrecht op H en L). Dan blijft de buigkant L x H, vast en voorspelbaar, en kiest de
    gebruiker de kant met Flip bend. omdraaien (Flip bend) keert H en de buigkant samen om: het frame blijft
    rechtshandig, de stop komt aan de andere kant van het lid en B buigt de andere kant op."""
    lid = lid.normalized()
    if kijk is not None:
        hoek = math.degrees(lid.angle(kijk)) if kijk.length > 0 else 0.0
        hoek = min(hoek, 180.0 - hoek)
        if hoek < 30.0:
            return None
        h = (kijk - lid * kijk.dot(lid)).normalized()
        voorkeur = omhoog
    else:
        hoek = 90.0
        h = (cursor_x - lid * cursor_x.dot(lid)).normalized()
        voorkeur = cursor_y
    buig = lid.cross(h).normalized()
    if voorkeur is not None and voorkeur.length > 0 and buig.dot(voorkeur.normalized()) < -VOORKEUR_MIN:
        # Buigkant naar de voorkeur: H omdraaien houdt het frame rechtshandig (de as zelf blijft dezelfde lijn).
        h, buig = -h, -buig
    if omdraaien:
        h, buig = -h, -buig
    return h, buig, lid, hoek


# Issue 411 (kopersreis Iris 28 nov): met de cursor precies op de as van een symmetrisch laagpoly lid (Cursor to
# Selected op een lus) liep een straal precies door een ribbe tussen twee vlakken en miste, en dan zei Place
# "Put the 3D cursor inside the mesh". Bij een misser draaien we de straal een fractie om de lidas (Z van het frame)
# en proberen opnieuw. 0,2 graden verschuift het raakpunt op 21 mm straal maar 0,07 mm.
BIJDRAAI_GRADEN = (0.2, -0.2, 0.7, -0.7)


def straal_tot_huid(bvh, frame, richting):
    """Afstand van de oorsprong van het frame tot de huid langs een richting in het frame, of None."""
    oorsprong = frame.to_translation()
    m = frame.to_3x3()
    hit = bvh.ray_cast(oorsprong, (m @ Vector(richting)).normalized())
    if hit[0] is not None:
        return hit[3]
    x, y, z = richting
    for graden in BIJDRAAI_GRADEN:
        a = math.radians(graden)
        r = Vector((x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a), z))
        hit = bvh.ray_cast(oorsprong, (m @ r).normalized())
        if hit[0] is not None:
            return hit[3]
    return None


def vlak_lengte(bvh, frame, e, s, alfa, wx, t_min):
    """Grootste min(t_A, t_B) over een paar doorsneden langs H (zie maten), of None als een straal mist.
    Een treffer korter dan t_min (rn + s, binnen de knokkel en de naad) telt als misser, zodat t nooit 0 of
    heel klein wordt (s / t en een negatieve wig bij een binnenschil)."""
    beste = None
    ca, sa = math.cos(alfa), math.sin(alfa)
    # Alleen x = 0 en +-0,4 wx gemeten: een lid dat verder naar buiten langer uitsteekt, stopt eerder dan de
    # stand. De tekst toont dan eerlijk het gemeten getal uit de beweegproef.
    for x in (0.0, -0.4 * wx, 0.4 * wx):
        lengtes = []
        # A: vlak op hoek -a, voet op s/2 naar beneden-achter; B: op +a, voet op s/2 naar boven-achter.
        for start, richting in (((x, -e - s / 2 * sa, -s / 2 * ca), (0, ca, -sa)),
                                ((x, -e - s / 2 * sa, s / 2 * ca), (0, ca, sa))):
            o = frame @ Vector(start)
            w = (frame.to_3x3() @ Vector(richting)).normalized()
            hit = bvh.ray_cast(o, w)
            if hit[0] is None or hit[3] < t_min:
                break
            lengtes.append(hit[3])
        if len(lengtes) == 2:
            t = min(lengtes)
            beste = t if beste is None else max(beste, t)
    return beste


def maten(bvh, frame, s, stand, u):
    """Maten van het scharnier, of (None, reden) als het lid te dun is of de cursor buiten het figuur ligt."""
    zij = [straal_tot_huid(bvh, frame, r) for r in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0))]
    if any(z is None for z in zij):
        return None, "Put the 3D cursor inside the mesh to place a hinge."
    wx = min(zij[0], zij[1])          # halve breedte langs H
    wy = min(zij[2], zij[3])          # halve dikte langs de buigkant
    e = (ACHTER if ACHTER_NU[0] is None else ACHTER_NU[0]) * 2 * wy
    r = KNOKKEL * wy
    rn = r + s + WANG * wy
    tw = wx / 3 - s / 2
    if tw < 0.6 * u or (wy - e) - (rn + s / 2) < 0.3 * u or r < 0.6 * u:
        return None, TE_DUN
    r_buiten = zij[2] + e             # van H tot de voorkant van het lid (alleen als eerste schatting)
    # De stop valt waar de verste rand van een stopvlak het andere vlak raakt: bij een draai van 2a + s/t, met
    # t de lengte van het stopvlak langs het vlak, van de voet bij H tot de huid. Die lengte meten we met een
    # straal langs het vlak zelf (A op hoek -a, B op +a, elk op s/2 naast H), want bij een lid dat niet recht
    # is (de arm: de voorkant wijkt naar de uiteinden) ligt de rand dichter bij H dan r_buiten / cos(a).
    # Raken: de rand van B komt op het vlak van A als t_B <= t_A, anders komt de rand van A op het vlak van B,
    # dus per doorsnede telt min(t_A, t_B); de vroegste stop is de doorsnede met de grootste t.
    alfa = math.radians(stand - MARGE) / 2
    t = r_buiten / math.cos(alfa)
    for _ in range(8):
        t_nieuw = vlak_lengte(bvh, frame, e, s, alfa, wx, rn + s)
        if t_nieuw is not None:
            t = t_nieuw
        theta_s = s / t
        alfa = (math.radians(stand - MARGE) - theta_s) / 2
    r_lip = zij[3] - e                # van H tot de achterkant van het lid (raakpunt achterstop)
    return {"t_reik": vlak_reik(bvh, frame, e, s, alfa, wx, rn + s),
            "t_reik_a": vlak_reik(bvh, frame, e, s, alfa, wx, rn + s, "A"),
            "t_reik_b": vlak_reik(bvh, frame, e, s, alfa, wx, rn + s, "B"), "s": s, "e": e, "r_lip": r_lip, "r": r, "rn": rn, "tw": tw, "wx": wx, "wy": wy, "stand": stand,
            "alfa": alfa, "theta_s": theta_s, "r_buiten": r_buiten, "t_vlak": t}, ""


def reik(m):
    """Hoe ver het scharnier langs L van de snede reikt, naar beide kanten (Blender-eenheden): de stopvlakken
    lopen op hoek a tot de huid (t_vlak sin a), de wangen tot Rn, de zaagsnede tot lip onder H; plus s."""
    return max(m["t_vlak"] * math.sin(m["alfa"]), m["rn"], m["lip"]) + m["s"]


def snede_reik(m):
    """Pro 1.1 (16 nov run 11): hoe ver de snede van het scharnier het lid echt in gaat (Blender-eenheden). De
    stopvlakken lopen door tot de huid of tot de grens van een_lid (scharnier.py: 1,2 keer de reik plus s), wat het
    eerst komt. reik(m) rekent met min(t_A, t_B), de lengte die de stop bepaalt; bij een lid dat schuin staat of
    boven het scharnier dikker is loopt het langste vlak verder. Gezien op de Rigify-metarig: knie met reik 19,6 mm,
    de voorkant van de dij was weg tot 22,3 mm boven de knie, de kom van de heup kwam erin en de heup bewoog 0 graden.
    Dit getal staat als cj_reik en in cj_scharnieren, dus de afstandsregels (kogel en scharnier) rekenen ermee.
    Op een recht lid is het gelijk aan reik(m)."""
    r = reik(m)
    t = m.get("t_reik")
    if t is None:
        return r
    return min(max(r, t * math.sin(m["alfa"]) + m["s"]), 1.2 * r + m["s"])


def snede_reik_kant(m, kant):
    """1.2.15 (#881, heupen op VRoid): hoe ver de snede het lid aan één kant in gaat, voor het deel aan die kant.
    Elk deel krijgt in cj_scharnieren alleen wat in dat deel zelf gebeurt: in deel B (het figuur min onder_b) het
    stopvlak van B op +a, in deel A het stopvlak van A op -a. Knokkel, wangen, achterstop en zaagsnede tellen via
    reik(m) aan beide kanten mee (de vloer). Is de zwaairuimte uit A gesneden (scharnier_zwaai), dan houdt A de volle
    snede_reik (die snede is niet gemeten). Nooit meer dan snede_reik, dus nooit losser dan voor 1.2.15 aan de lange
    kant, en aan de korte kant nooit minder dan reik(m).
    Gevonden op AvatarSample_D (300 mm): de knie meet 40 mm door het lange stopvlak in het onderbeen, terwijl de dij
    erboven maar het kortere vlak van A krijgt; de heup moest daardoor 59 mm van de knie blijven, onder het kruis is
    58 mm dij."""
    volle = snede_reik(m)
    t = m.get("t_reik_a" if kant == "A" else "t_reik_b")
    if t is None:
        return volle
    r = reik(m)
    return min(volle, min(max(r, t * math.sin(m["alfa"]) + m["s"]), 1.2 * r + m["s"]))


def vlak_reik(bvh, frame, e, s, alfa, wx, t_min, kant=None):
    """Pro 1.1 (run 11): de langste treffer van beide stopvlakken over vijf doorsneden langs H, of None. Alleen
    vanaf een voet binnen de huid: anders is de eerste treffer een intreden (ander lid, romp). Voor snede_reik.
    1.2.15 (#881): met kant "A" of "B" alleen het stopvlak van dat deel, voor snede_reik_kant."""
    ca, sa = math.cos(alfa), math.sin(alfa)
    beste = None
    for x in (0.0, -0.4 * wx, 0.4 * wx, -0.8 * wx, 0.8 * wx):
        for letter, start, richting in (("A", (x, -e - s / 2 * sa, -s / 2 * ca), (0, ca, -sa)),
                                        ("B", (x, -e - s / 2 * sa, s / 2 * ca), (0, ca, sa))):
            if kant is not None and letter != kant:
                continue
            o = frame @ Vector(start)
            if _buiten(bvh, o):
                continue
            w = (frame.to_3x3() @ Vector(richting)).normalized()
            hit = bvh.ray_cast(o, w)
            if hit[0] is not None and hit[3] >= t_min:
                beste = hit[3] if beste is None else max(beste, hit[3])
    return beste


def _buiten(bvh, q):
    """Ligt q buiten de huid? (dichtstbijzijnde vlak, normaal wijst naar buiten; de mesh is gesloten)."""
    loc, nor, _i, _d = bvh.find_nearest(q)
    return loc is not None and (q - loc).dot(nor) > 0.0


def ander_lid(bvh, punt, p, rand, u):
    """Pro 1.1: ligt het oude gewricht p op een ander lid dan punt? Ja als de rechte lijn ertussen een stuk
    van minstens 2 mm door de lucht gaat (bijvoorbeeld van de ene knie naar de andere tussen de benen door).
    Dan kunnen hun stopvlakken elkaar niet raken en telt de afstand niet.
    Niet meegeteld: de eerste mm bij het nieuwe punt en `rand` rond p (knokkelstraal plus speling plus 1 mm),
    want daar zit de sleuf van het oude scharnier: lucht op hetzelfde lid. De eerste versie met een straal zag
    de rand van die sleuf als huid en liet een tweede scharnier op hetzelfde lid te dicht toe (eis 6 rood);
    de hele reik overslaan was te veel (reik 22 mm bij knieën 18 mm uit elkaar)."""
    if bvh is None:
        return False
    a, b = Vector(punt), Vector(p)
    d = b - a
    lengte = d.length
    if lengte < 1e-9:
        return False
    rich = d / lengte
    stap = 0.25 * u
    van, tot = 1.0 * u, lengte - max(rand, 1.0 * u)
    nodig = 2.0 * u
    run = 0.0
    t = van
    while t <= tot:
        if _buiten(bvh, a + rich * t):
            run += stap
            if run >= nodig - 1e-9:
                return True
        else:
            run = 0.0
        t += stap
    return False


# 1.2.40 (korte_arm.py): tussen twee scharnieren telt dan alleen de knokkel van elk plus deze wand in mm; korte_arm bewijst
# daarna met de echte vorm dat de elleboog nog net zo ver buigt. None: de gewone regel.
KORT_MM = [None]


def te_dicht(bron, punt, m, u, bvh=None):
    """Eis 6: nodige afstand in mm (naar boven afgerond) als het nieuwe scharnier te dicht bij een gewricht op
    `bron` ligt, anders None.
    - Naast elk scharnier op het deel (afstand.scharnieren: alle, niet alleen het laatste): afstand tussen de
      snijpunten minstens twee keer het grootste bereik van de twee, of de som van beide plus 1 mm als die kleiner is
      (1.2.5, zie onder) (anders snijden de stopvlakken elkaar en blijft
      er tussen de twee niets over). Het grootste, want dichtbij het oude scharnier loopt het stopvlak van het nieuwe
      al tegen het schuine vlak van het oude aan, en dan meet t_vlak van het nieuwe te kort.
    - Naast de kogel of pen waarvan het deel komt: van snijpunt tot kogelmidden minstens de reik van het scharnier
      plus de reik van de kogel naar het scharnier toe (afstand.kogel_van met punt, uitleg in afstand.py).
    Bij meer dan een te dichtbij telt de grootste nodige afstand."""
    eigen = snede_reik(m)  # 1.1 (run 11): hoe ver de snede echt gaat, niet alleen de rekensom
    # 1.2.5 (Olaf 24 nov, enkels via More bones): bij twee ongelijke reiken is 2 keer de grootste te streng. Knie en
    # enkel op MakeHuman liggen 35 mm uit elkaar (150 mm hoog), de oude regel vroeg 37. Nu de kleinste van de oude regel
    # en de som van beide reiken plus 1 mm, dus nooit strenger dan voor 1.2.5. Gemeten op het snijvlak (MakeHuman
    # 220 mm, 5.3.0, doorsnede loodrecht op de scheen elke 2,5 mm): tussen knie en enkel blijft ±20 mm scheen met
    # precies de oorspronkelijke doorsnede over, de stopvlakken raken elkaar dus niet.
    paren = [((Vector(punt) - p).length, min(2.0 * max(r, eigen), r + eigen + 1.0 * u)) for p, r, k in afstand.scharnieren(bron)
             if r >= 0 and not ander_lid(bvh, punt, p, k + m["s"] + 1.0 * u, u)]
    if KORT_MM[0] is not None:
        paren = [((Vector(punt) - p).length, k + m["rn"] + m["s"] + KORT_MM[0] * u) for p, r, k in afstand.scharnieren(bron)
                 if r >= 0 and not ander_lid(bvh, punt, p, k + m["s"] + 1.0 * u, u)]
    kogel = afstand.kogel_van(bron, u, punt, kraag=not (afstand.dicht_op[0] or afstand.kraag_weg[0] or KORT_MM[0]))  # 1.1: aan de komkant alleen de kom (afstand.py)
    if kogel is not None:
        paren.append(((Vector(punt) - kogel[0]).length, eigen + kogel[1]))
    return afstand.nodig_mm(paren, u)


def in_veelhoek(y, z, punten):
    """Ligt (y, z) binnen de veelhoek? (straal naar +y, oneven aantal kruisingen)."""
    binnen = False
    for i in range(len(punten)):
        (y1, z1), (y2, z2) = punten[i], punten[(i + 1) % len(punten)]
        if (z1 > z) != (z2 > z) and y < y1 + (z - z1) * (y2 - y1) / (z2 - z1):
            binnen = not binnen
    return binnen


def kant(frame, m, p):
    """"A" of "B": op welk deel een punt p (wereld) na deze snede ligt. Deel B is het figuur zonder onder_b, dus een
    punt binnen de doorsnede onder_b hoort bij A (ook voor de wig: die loopt schuin, een vlak loodrecht op L zou
    voor H fout kunnen kiezen). Alleen voor punten buiten de knokkel en de naad, zoals oude snijpunten (te_dicht
    houdt ze minstens twee keer de reik weg)."""
    q = frame.inverted() @ Vector(p)
    g = 2.0 * max(abs(q.y), abs(q.z)) + 20.0 * m["rn"] + 1.0
    return "A" if in_veelhoek(q.y, q.z, onder_b(m, g)) else "B"


def stop_graden(alfa, theta_s):
    """De echte eindstop in graden: 2a + s/r (zie boven)."""
    return math.degrees(2 * alfa + theta_s)


def prisma(naam, punten, x0, x1, frame, collectie):
    """Gesloten prisma: veelhoek (y, z) in het frame, langs X van x0 tot x1."""
    bm = bmesh.new()
    onder = [bm.verts.new((x0, y, z)) for y, z in punten]
    boven = [bm.verts.new((x1, y, z)) for y, z in punten]
    bm.faces.new(list(reversed(onder)))
    bm.faces.new(boven)
    n = len(punten)
    for i in range(n):
        j = (i + 1) % n
        bm.faces.new((onder[i], onder[j], boven[j], boven[i]))
    bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    bm.transform(frame)
    me = bpy.data.meshes.new(naam)
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new(naam, me)
    collectie.objects.link(ob)
    return ob


def onder_b(m, g):
    """Doorsnede van alles onder deel B (achterstop op +s/2, wig op hoek +a)."""
    yp, s, ta = -m["e"], m["s"], math.tan(m["alfa"])
    c = s / (2 * math.cos(m["alfa"]))
    y_top = yp + (g - c) / ta
    if y_top < g - 1e-3:
        return [(-g, -g), (g, -g), (g, g), (y_top, g), (yp, c), (yp, s / 2), (-g, s / 2)]
    # Wig onder 45 graden: het vlak verlaat het vierkant door de zijkant y = g. Daar het punt op het vlak
    # zelf nemen; afkappen op (g, g) zou de hoek van het stopvlak veranderen (stand 90 gaf zo 90,55).
    return [(-g, -g), (g, -g), (g, c + (g - yp) * ta), (yp, c), (yp, s / 2), (-g, s / 2)]


def boven_a(m, g):
    """Doorsnede van alles boven deel A (achterstop op -s/2, wig op hoek -a)."""
    yp, s, ta = -m["e"], m["s"], math.tan(m["alfa"])
    c = s / (2 * math.cos(m["alfa"]))
    y_bodem = yp + (g - c) / ta
    if y_bodem < g - 1e-3:
        return [(-g, -s / 2), (yp, -s / 2), (yp, -c), (y_bodem, -g), (g, -g), (g, g), (-g, g)]
    return [(-g, -s / 2), (yp, -s / 2), (yp, -c), (g, -c - (g - yp) * ta), (g, g), (-g, g)]


def afschuin(m, g):
    """Doorsnede (y, z) van de schuine snede onder de wang van A aan de voorkant (eis 5), of None.

    De wangcilinder (straal rho = Rn - s/2 om H) steekt voor H onder het wigvlak van A uit. Een punt van de
    cilinder op hoek theta onder de buigkant heeft een overhang van theta graden als A rechtop print (omlaag =
    -L); het wigvlak snijdt de cilinder op theta_j = a + asin(s / (2 rho)), bij stand 115 ongeveer 58 tot 59 graden.
    Deze snede haalt het kapje van de cilinder weg voorbij een rechte lijn met de normaal op SCHUIN graden onder
    de buigkant, die de cilinder snijdt op SCHUIN - b en theta_j + SCHUIN_MARGE. Wat overblijft: cilinder tot
    SCHUIN - b (overhang kleiner dan SCHUIN), dan het vlakke stuk op SCHUIN graden tot het wigvlak.
    Alleen van de wangcilinder af (niet van het figuur): onder het wigvlak blijft A heel. Het kapje ligt op
    afstand d = rho cos b of meer van H: ver van kuiltje en neus (binnen ongeveer 0,4 rho), alleen materiaal
    weg (de speling naar B, buiten Rn + s/2, wordt nergens kleiner) en het stopvlak van A begint pas voorbij
    de cilinder, waar het onveranderd blijft."""
    rho, s = m["rn"] - m["s"] / 2, m["s"]
    phi = math.radians(SCHUIN)
    theta_j = m["alfa"] + math.asin(min(1.0, s / (2 * rho)))
    if theta_j <= phi:
        return None
    d = rho * math.cos(theta_j + math.radians(SCHUIN_MARGE) - phi)
    ny, nz, ty, tz = math.cos(phi), -math.sin(phi), math.sin(phi), math.cos(phi)
    cy, cz = -m["e"] + ny * d, nz * d
    return [(cy - ty * g, cz - tz * g), (cy + ty * g, cz + tz * g),
            (cy + (ty + ny) * g, cz + (tz + nz) * g), (cy + (ny - ty) * g, cz + (nz - tz) * g)]


def as_cilinder(naam, r, x0, x1, frame, m, collectie):
    """Cilinder om H (de X-as door het draaipunt) van x0 tot x1."""
    f = frame @ Matrix.Translation((0, -m["e"], 0)) @ Matrix.Rotation(math.pi / 2, 4, "Y")
    # Na een kwartslag om Y wijst de lokale Z langs +X van het frame.
    return vormen.cilinder(naam, r, x0, x1, f, collectie)


def snij(hulp, werk, frame, m, solver):
    """(deel A, deel B) in de hulpcollectie. Booleans zoals gewricht.py: gereedschap eerst los tot één
    gesloten vorm, daarna één verschil per stap op een gebakken kopie van het figuur."""
    g = max(werk.dimensions) * 2 + 20 * m["rn"]
    s, tw, rn = m["s"], m["tw"], m["rn"]
    # Deel A = figuur zonder (boven A, plus de holle cilinder R + s, min de twee wangen).
    gereed_a = prisma("cj_boven_a", boven_a(m, g), -g, g, frame, hulp)
    gat = as_cilinder("cj_knokkel_gat", m["r"] + s, -g, g, frame, m, hulp)
    boolean(gereed_a, gat, "UNION", solver)
    for k, (x0, x1) in enumerate(((tw + s, g * 1.1), (-g * 1.1, -(tw + s)))):
        wang = as_cilinder(f"cj_wang_{k}", rn - s / 2, x0, x1, frame, m, hulp)
        schuin = afschuin(m, g)
        if schuin is not None:  # eis 5: schuine onderkant voor H in plaats van de ronde (zie afschuin)
            boolean(wang, prisma(f"cj_schuin_{k}", schuin, -1.2 * g, 1.2 * g, frame, hulp), "DIFFERENCE", solver)
            rond, wang = wang, bak(wang, f"cj_wang_schuin_{k}", hulp)
            rond.hide_set(True)
        boolean(gereed_a, wang, "DIFFERENCE", solver)
    if "neus_h" in m:  # eis 3: kuiltjes in de wangen (bol met straal + s om de top van de neus)
        for kuil in neus.neuzen(frame, m, hulp, kuiltje=True):
            boolean(gereed_a, kuil, "UNION", solver)
        # Vorm punt 5: zaagsnede onder elke wang, tot de zaagbodem (L onder H), zodat de wang een lip wordt.
        x0, x1, z0, z1 = neus.zaag_maten(m)
        vlak = [(-0.9 * g, z0), (0.9 * g, z0), (0.9 * g, z1), (-0.9 * g, z1)]
        for k, (a0, a1) in enumerate(((x0, x1), (-x1, -x0))):
            boolean(gereed_a, prisma(f"cj_zaag_{k}", vlak, a0, a1, frame, hulp), "UNION", solver)
    gereed_a = bak(gereed_a, "cj_snij_a", hulp)
    gereed_a.hide_set(True)
    a = bak(werk, "cj_a_bron", hulp)
    boolean(a, gereed_a, "DIFFERENCE", solver)
    deel_a = bak(a, "cj_deel_a", hulp)
    # Deel B = figuur zonder (onder B min de knokkel), dan zonder de naad Rn + s/2 naast de tong.
    gereed_b = prisma("cj_onder_b", onder_b(m, g), -g, g, frame, hulp)
    knokkel = as_cilinder("cj_knokkel", m["r"], -tw, tw, frame, m, hulp)
    boolean(gereed_b, knokkel, "DIFFERENCE", solver)
    gereed_b = bak(gereed_b, "cj_snij_b", hulp)
    gereed_b.hide_set(True)
    b = bak(werk, "cj_b_bron", hulp)
    boolean(b, gereed_b, "DIFFERENCE", solver)
    for k, (x0, x1) in enumerate(((tw, g * 1.1), (-g * 1.1, -tw))):
        naad = as_cilinder(f"cj_naad_{k}", rn + s / 2, x0, x1, frame, m, hulp)
        boolean(b, naad, "DIFFERENCE", solver)
    if "neus_h" in m:  # eis 3: klikneuzen op beide zijkanten van de tong, top op H
        for n in neus.neuzen(frame, m, hulp):
            boolean(b, n, "UNION", solver)
    deel_b = bak(b, "cj_deel_b", hulp)
    return deel_a, deel_b
