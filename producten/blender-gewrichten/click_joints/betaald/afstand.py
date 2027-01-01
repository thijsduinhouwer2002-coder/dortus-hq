"""Afstand tussen gewrichten op één deel (eis 6, twee kan-punten van de controleur na eis 8).

(b) Alle scharnieren van een deel. Elk deel draagt cj_scharnieren: een platte lijst getallen, per scharnier STAP = 5
    (snijpunt x, y, z in wereldcoordinaten, reik, knokkel_r), in Blender-eenheden. Plat, want een lijst getallen
    bewaart Blender zeker als eigenschap (ook in een .blend). Een deel van voor deze lijst heeft alleen cj_snijpunt,
    cj_reik en cj_knokkel_r; dat telt als een lijst van één (terugwaartse werking, de oude sleutels blijven ook staan).
    Na een snede krijgt elk deel de oude punten die op dat deel liggen, plus het nieuwe scharnier (zie
    scharnier_vorm.kant voor een scharnier en markeer_kogel voor een kogel).
(a) Kogel naast scharnier. Nodige afstand tussen het snijpunt van het scharnier en het kogelmidden:
        reik van het scharnier + reik van de kogel.
    Reik van het scharnier (scharnier_vorm.reik): hoe ver stopvlakken, wangen en zaagsnede langs L van de snede
    reiken, plus s. Reik van de kogel: naad_r + 0,4 r, de bolnaad met de nek eronder; hetzelfde getal dat de kern
    voor een nieuw gewricht neemt (maat.te_dicht). Bewust ook aan de komkant naad_r + 0,4 r en niet r + s zoals de
    kern voor een oud gewricht aan de komkant doet: de zaagsnede en de stopvlakken van een scharnier lopen over de
    hele doorsnede van het lid, en zo is de grens in beide volgordes (eerst scharnier of eerst kogel) dezelfde.
    Nooit minder dan r + s (de kom).
    Pro 1.1 (16 nov, Ruben): wel per kant. Aan de komkant (boven het kogelmidden langs de as van de kogel) ligt
    alleen de kom, r + s: daar is deel A al door het vlak door het kogelmidden afgesneden en de bolnaad loopt
    alleen onder dat vlak (gewricht.py: A zonder alles boven het midden en de bol). Een scharnier aan de komkant
    hoeft dus alleen buiten r + s plus 0,5 mm wand te blijven; zijn eigen reik dekt al de hele doorsnede van zijn lid. Aan de
    snijvlakkant blijft het naad_r + 0,4 r. Ook dit is in beide volgordes gelijk: beide kijken naar de kant van
    het scharnier ten opzichte van de kogel. Gevonden met de proef met armen: de schouder lag 26 mm van de
    elleboog, de oude regel vroeg 30 mm, de nieuwe 26 mm. Bij een pen (geen bolnaad): 1,5 r + s, de pen reikt 0,4 r onder het snijvlak
    en het midden ligt op 1,1 r, het gat r + s eromheen.

De kogel zelf zit in het gratis deel, dat niet verandert. Daarom omhult betaald/__init__.py in register() aan het eind
gewricht.te_dicht (te_dicht_kogel: ook de scharnieren van het deel tellen mee) en gewricht.markeer (markeer_kogel:
de delen van een kogel erven de scharnieren die op hun kant liggen), en zet ze in unregister() alleen terug als ze
nog van ons zijn."""
import math

import bpy
from mathutils import Vector

from ..maat import grote_naad, spleet_afstand, spleet_van

STAP = 5
# Pro 1.1 (run 21): tijdens de tweede poging van "Figure from rig" staat de kernregel kogel naast kogel uit; daarna
# bewijst de beweegproef van de andere kogels dat niets stuk ging (rig.kogel_heel).
kk_uit = [False]
# 1 jan 2027 (proef met tien nieuwe figuren: op 4 van de 10 past op een korte dij of bovenarm geen kogel naast de knie of
# elleboog). reik rekent met een bol om het scharnier waar de hele buigruimte in zit, maar die ligt aan één kant. In een
# extra poging van "Figure from rig" telt alleen wat echt heel moet blijven: de knokkel plus DICHT_WAND_MM. Daarna bewijst
# scharnier_heel.py dat knie of elleboog nog net zo ver buigt en zijn eindstop houdt; anders terug.
dicht_op = [False]
# 1.2.39: True zolang "Figure from rig" bezig is met een figuur waar het hoofdbot de nek is (KayKit). Daar gaat de nek er
# als eerste af, en de kraag van die snede is zo breed als het hoofd (90 mm): anders mag geen elleboog of knie meer.
kraag_weg = [False]
# 1.2.39: kleinste kogel (diameter) als deel van de breedte van het lid, gezet door "Figure from rig" (rig.kogel_te_klein), of
# None. Zo'n kogel valt na de snede altijd af. Nu al voor de snede: op dikke, korte leden (KayKit) scheelt dat per plek een
# hele snede, en de rondes met een nog kleinere kogel vervallen.
klein_deel = [None]
KLEIN_TEKST = "only a tiny ball fits here (the bone sits near the skin), place it by hand"
DICHT_WAND_MM = 2.0  # GOK: wand tussen knokkel en kogel, niet geprint

_oud_te_dicht = [None]
_oud_markeer = [None]


def scharnieren(ob):
    """[(snijpunt, reik, knokkel_r)] van alle scharnieren op het deel (reik -1 als die niet bekend is)."""
    if "cj_scharnieren" in ob:
        v = [float(x) for x in ob["cj_scharnieren"]]
        return [(Vector(v[i:i + 3]), v[i + 3], v[i + 4]) for i in range(0, len(v) - STAP + 1, STAP)]
    if ob.get("cj_soort") == "SCHARNIER" and "cj_snijpunt" in ob:
        return [(Vector(ob["cj_snijpunt"]), float(ob.get("cj_reik", -1.0)), float(ob.get("cj_knokkel_r", 0.0)))]
    return []


def plat(lijst):
    """De lijst van scharnieren als platte lijst getallen voor cj_scharnieren."""
    return [float(c) for p, reik, k in lijst for c in (p[0], p[1], p[2], reik, k)]


def kogel_reik(naad_r, r, s):
    """Reik van een kogel of pen vanaf het midden (zie boven), in Blender-eenheden."""
    if naad_r > 0:
        return max(naad_r + 0.4 * r, r + s)
    return 1.5 * r + s


def kom_reik(r, s, u=1.0):
    """Reik van een kogel aan de komkant (boven het kogelmidden langs de as): de kom, plus 0,5 mm wand (zelfde marge
    als de bolnaad, maat.NAAD_MARGE_MM), zodat de
    zaagsnede van het scharnier de kom niet net raakt."""
    return r + s + 0.5 * u


def reik_naar(punt, centrum, as_, naad_r, r, s, u=1.0, spleet=None):
    """Reik van de kogel in de richting van punt: aan de komkant r + s, aan de snijvlakkant kogel_reik.
    Een pen (geen bolnaad) houdt overal 1,5 r + s, want zijn pen en gat liggen aan beide kanten.
    Kraag-naad (keuring 14 dec, moet 4; spleet = (kraag_r, a, b) uit maat.spleet_van): naad_r is dan al kraag_r
    (grote_naad), en aan de komkant ligt ook de kegel van B boven het vlak. Daar is de reik naar punt minstens
    |punt - centrum| min de afstand van punt tot de spleet: dan geldt "afstand >= reik + reik van het scharnier"
    precies als het scharnier met zijn reik buiten de spleet blijft."""
    if naad_r > 0 and as_ is not None and (Vector(punt) - Vector(centrum)).dot(Vector(as_)) > 0:
        reik = kom_reik(r, s, u)
        if spleet is not None:
            reik = max(reik, (Vector(punt) - Vector(centrum)).length - spleet_afstand(punt, centrum, as_, *spleet))
        return reik
    return kogel_reik(naad_r, r, s)


def kogel_van(ob, u, punt=None, kraag=True):
    """(kogelmidden, reik) van de kogel of pen waarvan dit deel komt, of None. Met punt: de reik naar dat punt.
    kraag False: alleen de kogel met zijn bolnaad (zie dicht_op)."""
    if ob.get("cj_soort", "") not in ("KOGEL", "PEN") or "cj_centrum" not in ob:
        return None
    s = float(ob.get("cj_speling_mm", 0.2)) * u
    naad, r = float(ob.get("cj_naad_r", -1.0)), float(ob.get("cj_kogel_r", 0.0))
    spleet = spleet_van(ob) if naad > 0 and kraag else None
    naad = grote_naad(naad, ob) if naad > 0 and kraag else naad
    if punt is None or ob.get("cj_soort") != "KOGEL":
        return Vector(ob["cj_centrum"]), kogel_reik(naad, r, s)
    return Vector(ob["cj_centrum"]), reik_naar(punt, ob["cj_centrum"], ob.get("cj_as"), naad, r, s, u, spleet)


def nodig_mm(paren, u):
    """paren: [(afstand, nodige afstand)] in Blender-eenheden. De grootste nodige afstand die niet gehaald wordt, in
    mm naar boven afgerond (zoals de kern), of None als alles ver genoeg is."""
    te = [n / u for d, n in paren if d / u < n / u]
    return math.ceil(max(te) - 1e-9) if te else None


def _te_klein(bron, centrum, richting, maat, u):
    """Valt deze kogel straks af als te klein voor het lid (rig.kogel_te_klein)? Zelfde breedte als gewricht.py meet."""
    if klein_deel[0] is None or "naad_r" not in maat:
        return False
    from .. import passing, vormen
    from .rig import bvh_van
    as_ = Vector(richting).normalized()
    bvh = bvh_van(bron, bpy.context.evaluated_depsgraph_get())
    b = passing.smalste_breedte(bvh, vormen.frame_voor(Vector(centrum) - as_ * maat["midden_z"], as_))
    return bool(b) and 2 * maat["r"] < klein_deel[0] * b * 0.99  # 1% marge: de echte controle blijft na de snede


def te_dicht_kogel(bron, centrum, richting, maat, u):
    """Omhulsel van gewricht.te_dicht: eerst de kern (kogel naast kogel), dan elk scharnier op het deel."""
    kern = None if kk_uit[0] else _oud_te_dicht[0](bron, centrum, richting, maat, u)
    naad = maat.get("naad_r", -1.0)
    spleet = spleet_van(maat) if naad > 0 else None
    naad = grote_naad(naad, maat) if naad > 0 else naad
    lijst = scharnieren(bron)
    if dicht_op[0]:
        # 1.2.39 (tien nieuwe figuren, 5 met een groot hoofd en korte armen): kraag_r is de verste rand van de doorsnede.
        # Loopt het vlak bij de nek of schouder door hoofd of romp, dan was dat 70 tot 140 mm (Carol North, GEZIEN) en telde
        # zelfs de andere arm als "te dicht". De snede zelf blijft binnen het eigen lid (een_lid). Hier telt alleen de kogel
        # met zijn bolnaad; of de spleet een scharnier raakt, meet scharnier_heel.py daarna echt.
        naad, spleet = maat.get("naad_r", -1.0), None
        lijst = [(p, min(reik, k + DICHT_WAND_MM * u) if k > 0 else reik, k) for p, reik, k in lijst]
    paren = [((Vector(centrum) - p).length,
              reik + reik_naar(p, centrum, richting, naad, maat["r"], maat["s"], u, spleet))
             for p, reik, _k in lijst if reik >= 0]
    eigen = nodig_mm(paren, u)
    uit = [n for n in (kern, eigen) if n is not None]
    if uit:
        return max(uit)
    # Pas na de afstand, net als bij de echte controle na de snede: op Bitmoji hangt de ronde met krappe ellebogen aan de
    # reden "too close", en zonder die ronde verloor hij beide schouders (GEZIEN, 1 jan).
    if _te_klein(bron, centrum, richting, maat, u):
        bron["cj_weigering"] = KLEIN_TEKST
        return 1
    return None


def markeer_kogel(ob, kleur, gegevens, maat=None, u=1.0):
    """Omhulsel van gewricht.markeer: na de kern krijgt een deel van de kogel de scharnieren van de bron die aan zijn
    kant van het snijvlak liggen (deel A onder het vlak langs de as, deel B erboven). De snede van de kogel is buiten
    de bolnaad vlak, en elk scharnier ligt verder dan zijn reik plus die van de kogel, dus het teken van de afstand
    tot het vlak is genoeg."""
    _oud_markeer[0](ob, kleur, gegevens, maat, u)
    if maat is None or "cj_snijpunt" not in gegevens or ob.get("cj_deel") not in ("A", "B"):
        return
    bron = bpy.data.objects.get(gegevens.get("cj_bron", ""))
    lijst = scharnieren(bron) if bron is not None else []
    vlak, as_ = Vector(gegevens["cj_snijpunt"]), Vector(gegevens["cj_as"])
    boven = ob.get("cj_deel") == "B"
    bij = _bij_deel(ob, u)
    # Pro 1.1 (run 9): bij een figuur liggen scharnieren op andere ledematen (rechterknie bij de linkerheup). Het
    # teken alleen gaf die aan het verkeerde deel (de rechterknie ging met het linkerbeen mee), dus zag de rechterheup
    # daarna de rechterknie niet meer. Nu: een scharnier hoort bij dit deel als het er vlak bij ligt; zonder
    # mesh het oude teken.
    eigen = [e for e in lijst if (bij(e) if bij is not None else ((e[0] - vlak).dot(as_) >= 0) == boven)]
    if eigen:
        ob["cj_scharnieren"] = plat(eigen)


def register(gewricht):
    if _oud_te_dicht[0] is None:
        _oud_te_dicht[0] = gewricht.te_dicht
        gewricht.te_dicht = te_dicht_kogel
    if _oud_markeer[0] is None:
        _oud_markeer[0] = gewricht.markeer
        gewricht.markeer = markeer_kogel


def unregister(gewricht):
    if _oud_te_dicht[0] is not None:
        if gewricht.te_dicht is te_dicht_kogel:  # alleen terugzetten als het nog ons omhulsel is
            gewricht.te_dicht = _oud_te_dicht[0]
        _oud_te_dicht[0] = None
    if _oud_markeer[0] is not None:
        if gewricht.markeer is markeer_kogel:
            gewricht.markeer = _oud_markeer[0]
        _oud_markeer[0] = None


def _bij_deel(ob, u):
    """Functie (punt, reik, knokkel_r) -> ligt het snijpunt binnen knokkel_r + 1 mm van de huid van het deel? Rond de as
    zit altijd een spleet of de huid van de pin zelf, dus een eigen scharnier ligt nooit dieper. 1.2.37 (Meebit): het
    teken van de normaal telt niet meer mee; bij een ver punt was dat vals (de elleboog "lag" in de dij).
    None als het deel geen vlakken heeft."""
    from mathutils.bvhtree import BVHTree
    from ..uit_elkaar import echte_matrix
    me = ob.data
    if me is None or not len(me.polygons):
        return None
    mw = echte_matrix(ob)
    bvh = BVHTree.FromPolygons([mw @ v.co for v in me.vertices], [tuple(p.vertices) for p in me.polygons])

    def bij(e):
        punt, _reik, k = e
        plek, _normaal, _i, afst = bvh.find_nearest(punt)
        return plek is not None and afst <= k + 1.0 * u
    return bij


def verdeel(lijst, deel_a, deel_b, kant, u):
    """1.2.37: de oude scharnieren over de twee delen van een nieuwe scharniersnede: {"A": [...], "B": [...]}. Een
    scharnier hoort bij het deel waar het echt aan zit (_bij_deel). Zegt dat niets (bij beide of geen van beide), dan
    kant(punt), zoals voorheen. Alleen kant gaf op Meebit de linkerknie aan het rechterscheenbeen: die liggen even
    hoog, dus aan dezelfde kant van het vlak. De linkerheup zag zijn eigen knie daarna niet."""
    bij = {"A": _bij_deel(deel_a, u), "B": _bij_deel(deel_b, u)}
    uit = {"A": [], "B": []}
    for e in lijst:
        raak = [k for k, f in bij.items() if f is not None and f(e)]
        uit[raak[0] if len(raak) == 1 else kant(e[0])].append(e)
    return uit
