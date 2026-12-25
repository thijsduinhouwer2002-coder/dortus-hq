"""Proef (voorstel, 23 dec): heup en schouder hoger, met een schuin snijvlak langs de lies of de oksel.

Waarom: rig.kogel_schuif houdt het vlak haaks op het bot. Bij een heup loopt zo'n vlak al snel door het hele bekken,
dus schuift hij de kogel een stuk de dij in (taken.md R13: op 300 mm 16,5 mm naast het bot). Kantelt het vlak naar
buiten, dan loopt het langs de lies omhoog en blijft de doorsnede ook hoog alleen van het been. De snede zelf (kogel,
kom, steel, kraag) blijft gelijk: alleen het gewrichtsframe draait.

plekken() geeft kandidaten die op papier goed zijn: Good fit, steel dik genoeg, kogel niet te klein. Ze gaan voor de
gewone plekken; weigert de snede of buigt hij te weinig, dan telt de gewone plek, precies zoals voorheen."""
import math
from contextlib import contextmanager

import bpy
from mathutils import Matrix, Vector

from .. import maat as maatmod
from .. import gewricht, passing

HOEKEN = (45, 35, 25, 15, 0)   # graden kantelen, van de botas naar buiten (weg van het andere been of de andere arm)
DOORSNEDE_MAX = 1.45           # groter dan zo veel keer de doorsnede halverwege het bot: het vlak pakt de romp mee
RUIMTE = (0.03, 0.07, 0.12)    # zo ver onder de hoogste plek met alleen het lid (deel van de botlengte)
WINST_MIN = 0.05               # minder winst dan dit deel van de botlengte: laat het gewricht staan waar het stond
BEREIK_DEEL = 0.75             # stand op papier minstens dit deel van die van de gewone plek
BEREIK_MIN = 15.0              # gemeten: in de slechtste van de 8 richtingen (been naar binnen) minstens zo veel graden
BEREIK_GEMIDDELD = 22.0        # en gemiddeld minstens zo veel; de gewone heup haalt meestal 20 tot 25 rondom
MIDDEN_MM = 1.2                # zo ver blijft de bolnaad (kom, steel) van het vlak midden tussen links en rechts
SPLEET_OVER_MM = 0.2           # de spleet zelf mag net over dat midden, anders blijft er een flinter in het kruis staan
NEK_STERK_MM = 4.0             # is de steel zo dik, dan liever meer graden dan een nog dikkere steel
KOGEL_DEEL = 0.3               # kogel minstens dit deel van de smalste breedte in het snijvlak
SPLEET_MAX = 1.8               # de spleet loopt hooguit zo veel keer verder dan de gewone kraag
HOOGSTE = 5                    # hooguit zo veel plekken echt proberen, elke snede kost seconden

STRALEN = tuple(Vector(r).normalized() for r in ((1, 1, 1), (-0.7, 0.1, -0.7), (0.13, -0.98, 0.17)))


@contextmanager
def naad_in_vlak(aan=True, bol=None, wijd=False):
    """Zolang dit loopt meet maat.zet_naad de naad alleen in het vlak door het kogelmidden. De gewone meting kijkt ook
    ter hoogte van de cursor; die ligt bij een hoge schuine kogel in de romp, en dan werd de spleet zo wijd als de
    romp (GEZIEN, MakeHuman-man 200 mm: straal 99 mm bij een schouder van 10 mm, de halve taille weg).
    bol: lijstje dat de laatste straal van de bolnaad plus speling krijgt (een_lid_diep.BOL). wijd: de spleet
    tot door de huid laten lopen (spleet_straal). Alleen bij de heup; bij de schouder sneed dat een hap uit de flank."""
    from . import een_lid_diep
    oud = maatmod.zet_naad, gewricht.kraag_profielen, passing.binnen

    def zet_naad(maat, bvh, frame, u):
        straal = passing.grootste_straal(bvh, frame, (maat["midden_z"],))
        if straal is None:
            return maat
        maat["naad_r"] = max(straal + maatmod.NAAD_MARGE_MM * u + maat["s"], maat["r"] + maat["s"] + 1.0 * u)
        maatmod.zet_kraag(maat, u, bvh, frame)
        if bol is not None:
            if "kraag_r" in maat:
                r = spleet_straal(maat, bvh, frame, een_lid_diep.HELFT[0]) if wijd else maat["kraag_r"]
                bol[0] = (r + maat["s"], r * math.tan(math.radians(maat["kraag_a_graden"])) + maat["s"])
            else:
                bol[0] = (maat["naad_r"] + maat["s"], None)
        maat["onder_z"] = min(maat["onder_z"], maat["midden_z"] - maat["naad_r"] - 0.4 * maat["r"])
        return maat
    def binnen(bvh, p):
        # De kern kijkt alleen naar de normaal van de dichtstbijzijnde plek. Bij een scherpe rand is dat soms het verkeerde
        # vlak: na de linkerheup leek een punt midden in de romp erbuiten te liggen, en dan kreeg de rechterheup een
        # andere kogel dan links (GEZIEN, MakeHuman 200 mm). Drie stralen die alle drie "binnen" zeggen gaan voor.
        from .rig import _snijpunten
        return oud[2](bvh, p) or all(_snijpunten(bvh, p, r) % 2 for r in STRALEN)

    def kraag_profielen(maat, groot, *a):
        if "kraag_r" in maat and bol is not None and bol[0] is not None:
            maat = dict(maat, kraag_r=max(maat["kraag_r"], bol[0][0] - maat["s"]))
        return oud[1](maat, groot, *a)
    if aan:
        maatmod.zet_naad, gewricht.kraag_profielen, passing.binnen = zet_naad, kraag_profielen, binnen
    try:
        yield
    finally:
        maatmod.zet_naad, gewricht.kraag_profielen, passing.binnen = oud


def spleet_straal(maat, bvh, frame, helft, n=48):
    """Hoe ver de kegelvormige spleet moet lopen om overal door de huid te komen. De kern stopt bij kraag_r, de grootste
    straal in het vlak zelf. Bij een schuin vlak is de romp daarboven breder (heupbot, billen) en dan bleef buiten
    kraag_r een scherp puntje staan. Richtingen die eerst de andere lichaamshelft in gaan tellen niet."""
    rot, c = frame.to_3x3(), frame @ Vector((0, 0, maat["midden_z"]))
    r = maat["kraag_r"]
    for graden in (-maat["kraag_a_graden"], maat["kraag_b_graden"]):
        f = math.radians(graden)
        for i in range(n):
            a = 2 * math.pi * i / n
            d = (rot @ Vector((math.cos(a) * math.cos(f), math.sin(a) * math.cos(f), math.sin(f)))).normalized()
            hit = passing.straal(bvh, c, d)
            if hit[0] is None or (helft is not None and (c + d * hit[3] - helft[0]).dot(helft[1]) < 0):
                continue
            r = max(r, hit[3] * math.cos(f) + maat["s"])
    return min(r, SPLEET_MAX * maat["kraag_r"])


def gekanteld(m, uit, graden):
    """Matrix m met de lidas (kolom 2) zo veel graden naar de richting uit gedraaid; oorsprong blijft."""
    if not graden:
        return m.copy()
    d = m.col[2].to_3d().normalized()
    q = Matrix.Rotation(math.radians(graden), 3, d.cross(uit).normalized())
    k = m.copy()
    for i in range(3):
        k.col[i][:3] = q @ m.col[i].to_3d().normalized()
    return k


def op_punt(k, punt):
    """Matrix k met de oorsprong op punt."""
    uit = k.copy()
    uit.col[3][:3] = punt
    return uit


def _straal(bvh, k, punt, u):
    """(grootste straal, midden van de doorsnede) van het vlak k door punt; (None, None) buiten de mesh."""
    from .rig import midden_doorsnede
    c = midden_doorsnede(bvh, punt, k, u)
    if c is None:
        return None, None
    return passing.grootste_straal(bvh, op_punt(k, c), (0.0,), n=24), c


def hoogste_vrij(bvh, k, kop, d, lengte, u):
    """Kleinste afstand t vanaf de botkop waar het vlak k nog alleen het lid snijdt, of None. Zoekt van 0,45 keer het
    bot terug naar de kop, want van boven af begin je in de romp en weet je niet wat het lid is."""
    t = 0.45 * lengte
    ref, _c = _straal(bvh, k, kop + d * t, u)
    if ref is None:
        return None
    beste, stap = t, max(0.5 * u, 0.01 * lengte)
    while t > 0:
        t -= stap
        r, _c = _straal(bvh, k, kop + d * t, u)
        if r is None or r > DOORSNEDE_MAX * ref:
            break
        beste = t
    return beste


def _keur(inst, u, bvh, k, midden, vast_mm=None):
    """(frame, maat, kleur, wand): frame waarvan het kogelmidden op `midden` valt, met de kogel die Auto daar kiest.
    De cursor ligt een stuk voor het kogelmidden en dat stuk hangt aan de kogelmaat, dus een paar keer rekenen."""
    from .. import vormen
    as_ = k.col[2].to_3d().normalized()
    voor = 0.0
    uit = None
    for _ in range(3):
        f = vormen.frame_voor(midden - as_ * voor, as_)
        breedte = passing.smalste_breedte(bvh, f)
        if breedte is None:
            return None
        mm = vast_mm or (maatmod.kies_auto(inst, u, bvh, f, breedte / u)[0] if inst.kogel_auto else inst.kogel_mm)
        m, kleur, wand, _t = maatmod.beste_maat(inst, u, bvh, f, mm)
        uit = (op_punt(k, midden - as_ * voor), m, kleur, wand, mm)
        if abs(m["midden_z"] - voor) < 0.25 * u:
            return uit
        voor = m["midden_z"]
    return uit


@contextmanager
def vaste_stand(graden):
    """maat.beste_maat en kies_auto rekenen zolang dit loopt alleen met deze hoekstand (30, 25 of 20)."""
    oud = maatmod.HOEKEN
    maatmod.HOEKEN = (graden,)
    try:
        yield
    finally:
        maatmod.HOEKEN = oud


@contextmanager
def snijregels(kant=None, gegevens=None, aan=True, wijd=False):
    """Regels tijdens een schuine snede: naad in het vlak, altijd binnen het omhulsel van dit lid, en binnen de eigen
    helft van het lichaam. Daardoor hoeft de vaste afstand tussen twee kogels (afstand.kk_uit) niet te tellen; rig.py
    meet daarna of de andere kogels nog even ver buigen. kant: (punt midden tussen links en rechts, richting naar dit lid).
    gegevens: stand en kogelmaat uit plekken(); vast, anders kiest Auto rechts een andere kogel dan links, omdat links
    dan al gesneden is (GEZIEN, Mixamo X Bot: 8 en 11 mm)."""
    from . import afstand, een_lid_diep
    if not aan:
        yield
        return
    inst = bpy.context.scene.click_joints
    oud = een_lid_diep.ALTIJD_H[0], een_lid_diep.HELFT[0], afstand.kk_uit[0], een_lid_diep.BOL[0]
    oud_kogel = inst.kogel_auto, inst.kogel_mm
    een_lid_diep.ALTIJD_H[0], afstand.kk_uit[0] = True, True
    if kant is not None:
        punt, richting = kant
        een_lid_diep.HELFT[0] = (punt - richting * SPLEET_OVER_MM * _eenheid(), richting)
    try:
        inst.kogel_mm = gegevens["kogel_mm"]  # zet Auto uit (eigenschappen.py)
        with naad_in_vlak(bol=een_lid_diep.BOL, wijd=wijd), vaste_stand(gegevens["stand"]):
            yield
    finally:
        inst.kogel_mm = oud_kogel[1]
        inst.kogel_auto = oud_kogel[0]
        een_lid_diep.ALTIJD_H[0], een_lid_diep.HELFT[0], afstand.kk_uit[0], een_lid_diep.BOL[0] = oud


def _eenheid():
    from ..eigenschappen import eenheid_per_mm
    return eenheid_per_mm(bpy.context.scene)


def _in_helft(inst, u, bvh, k, c, midden, uit, vast_mm=None):
    """(uitslag van _keur, kogelmidden): schuift het midden iets naar buiten als de bolnaad (kom en steel) anders over het
    midden tussen links en rechts komt. (None, None) als dat in drie keer niet lukt."""
    for _ in range(4):
        g = _keur(inst, u, bvh, k, c, vast_mm)
        if g is None:
            break
        tekort = g[1]["naad_r"] + MIDDEN_MM * u - (c - midden).dot(uit)
        if tekort <= 1e-3 * u:
            return g, c
        c = c + uit * (tekort + 0.1 * u)
    return None, None


def eigen_kandidaat(context, doel, m, midden, uit):
    """Kandidaat voor een voorbeeldschijf die de gebruiker zelf verzette (snede_vooraf.py): precies zijn vlak en zijn
    midden, met de grootste stand die daar Good fit geeft. None als er geen kogel past."""
    from .rig import bvh_van
    u = _eenheid()
    inst = context.scene.click_joints
    bvh = bvh_van(doel, context.evaluated_depsgraph_get())
    for stand in maatmod.HOEKEN:
        with naad_in_vlak(), vaste_stand(stand):
            g = _keur(inst, u, bvh, m, m.to_translation())
        if g is not None and g[2] == "groen" and 2 * g[1]["nek_r"] >= maatmod.NEK_ONDER_MM * u:
            return g[0], 0.0, {"graden": None, "ruimte": None, "stand": stand, "nek": 2 * g[1]["nek_r"] / u, "wand": g[3],
                               "kogel_mm": g[4], "midden": m.to_translation()}
    return None


def plekken(context, doel, m, uit, lengte, gewoon, midden, eerst=None, bvh=None):
    """Kandidaten [(matrix, mm, gegevens)] voor een schuine kogel, hoogste plek eerst.
    gewoon: de eerste plek van kogel_schuif; alleen wat op papier niet slechter is (steel, stand) telt mee.
    midden: punt midden tussen links en rechts. eerst: (graden, ruimte, kogel in mm) die aan de andere kant van het
    lichaam lukte, zodat links en rechts gelijk worden. bvh: van het lijf voor de eerste snede, om dezelfde reden."""
    from .rig import bvh_van
    from ..eigenschappen import eenheid_per_mm
    from .. import vormen
    u = eenheid_per_mm(context.scene)
    inst = context.scene.click_joints
    if bvh is None:
        bvh = bvh_van(doel, context.evaluated_depsgraph_get())
    kop, d = m.to_translation(), m.col[2].to_3d().normalized()
    uit = uit.normalized()
    ruim = math.degrees(d.angle(uit))
    f0 = vormen.frame_voor(gewoon.to_translation(), gewoon.col[2].to_3d().normalized())
    b0 = passing.smalste_breedte(bvh, f0)
    m0 = None
    if b0 is not None:
        mm = maatmod.kies_auto(inst, u, bvh, f0, b0 / u)[0] if inst.kogel_auto else inst.kogel_mm
        m0, kleur0, _w, _t = maatmod.beste_maat(inst, u, bvh, f0, mm)
        t0 = (f0.translation + d * m0["midden_z"] - kop).dot(d)
        if kleur0 != "groen":
            m0 = None
    lijst = []
    for graden in HOEKEN:
        if graden and graden > ruim + 1:
            continue
        k = gekanteld(m, uit, graden)
        top = hoogste_vrij(bvh, k, kop, d, lengte, u)
        if top is None:
            continue
        for ruimte in RUIMTE:
            _r, c = _straal(bvh, k, kop + d * (top + ruimte * lengte), u)
            if c is None:
                continue
            g = None
            for stand in maatmod.HOEKEN:  # grootste stand eerst; een kleinere alleen als de steel daar te dun is
                with naad_in_vlak(), vaste_stand(stand):
                    p, plek = None, None
                    if eerst is not None and (graden, ruimte) == eerst[:2]:  # zelfde kogel als de andere kant, als het past
                        p, plek = _in_helft(inst, u, bvh, k, c, midden, uit, eerst[2])
                    if p is None or p[2] != "groen":
                        p, plek = _in_helft(inst, u, bvh, k, c, midden, uit)
                if p is None or p[2] != "groen":
                    continue
                if g is None or p[1]["nek_r"] > g[1]["nek_r"]:
                    g, plek_g = p, plek
                if 2 * g[1]["nek_r"] >= NEK_STERK_MM * u:
                    break
            if g is None:
                continue
            c = plek_g
            f, maat, _kl, wand, kogel_mm = g
            nek = 2 * maat["nek_r"] / u
            t = (c - kop).dot(d)
            breed = passing.smalste_breedte(bvh, op_punt(k, c))
            if nek < maatmod.NEK_ONDER_MM or breed is None or 2 * maat["r"] < KOGEL_DEEL * breed:
                continue
            with snijregels(None, {"stand": maat["hoek"], "kogel_mm": kogel_mm}):  # te dicht op elleboog of knie
                if gewricht.te_dicht(doel, c, f.col[2].to_3d().normalized(), maat, u) is not None:
                    continue
            if m0 is not None and (t > t0 - WINST_MIN * lengte or maat["hoek"] < BEREIK_DEEL * m0["hoek"]
                                   or nek < min(maatmod.NEK_MIN_MM, 2 * m0["nek_r"] / u)):
                continue
            lijst.append((f, t / u, {"graden": graden, "ruimte": ruimte, "stand": maat["hoek"], "nek": nek,
                                     "wand": wand, "kogel_mm": kogel_mm, "midden": c.copy()}))
    lijst.sort(key=lambda x: ((x[2]["graden"], x[2]["ruimte"]) != (eerst or ())[:2], x[1]))
    return lijst[:HOOGSTE]


def bereik_ok(nieuw):
    """Buigt de geplaatste kogel ver genoeg volgens de beweegproef (8 richtingen)?"""
    for d in nieuw or []:
        g = d.get("cj_buig_graden") if d.get("cj_deel") else None
        if g:
            nodig = min(BEREIK_GEMIDDELD, 0.95 * d.get("cj_hoek", BEREIK_GEMIDDELD))  # stand 20 haalt er 20 rondom
            return min(g) >= BEREIK_MIN and sum(g) / len(g) >= nodig
    return True
