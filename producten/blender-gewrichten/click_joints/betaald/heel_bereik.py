"""Eerlijk aantal graden (28 dec, Pro na 1.2.33): hoe ver buigt een scharnier met de hele delen eraan.

De beweegproef van het scharnier (scharnier_beweeg.py) kijkt alleen in een bol rond het draaipunt. Een stijve jas of rok
verderop telt daar niet mee: op VRoid AvatarSample_B (300 mm) beloofde de lijst een knie van 0 tot 135 graden, en raakte
het onderbeen al op 45 graden de jas (GEZIEN, eigen meting). Daarom na Figure from rig nog een keer, nu met elk deel in
zijn geheel tegen alle andere delen in rechte stand. Raakt het eerder, dan staat dat als eigen regel onder het gewricht in
de lijst ("touches another part at 44 degrees") en in het bericht. Het bereik van het scharnier zelf blijft staan (CI 29 dec):
een elleboog die op 98 graden de romp raakt, buigt verder zodra de koper de arm optilt. De vorm verandert niet."""
import math

from mathutils import Matrix, Vector
from mathutils.bvhtree import BVHTree

GROF = 2.5  # graden
FIJN = 0.5
SPELING = 1.0  # graden: zoveel minder dan beloofd melden we niet
MELDEN = 10.0  # graden: vanaf zoveel verschil ook in het bericht; kleiner staat alleen in de lijst
MEER = 3  # vlakparen die er in rechte stand nog niet waren; een los paar is rekenruis


# Wat er aan een lid vastzit en dus mee beweegt. Zonder dit "raakte" de heup van AvatarSample_D op 0 graden zijn eigen
# onderbeen (GEZIEN 29 dec).
ERONDER = {"thigh": ("shin", "foot"), "shin": ("foot",), "upper arm": ("forearm", "hand"), "forearm": ("hand",)}


def _mee(b, delen):
    kant, _, lid = b.get("cj_lid", "").partition(" ")
    onder = {f"{kant} {x}" for x in ERONDER.get(lid, ())}
    return [o.name for o in delen if o is not b and o.get("cj_lid") in onder]


def _vorm(ob):
    from ..uit_elkaar import echte_matrix
    m = echte_matrix(ob)
    return [m @ v.co for v in ob.data.vertices], [tuple(p.vertices) for p in ob.data.polygons]


def meet(b, vormen, bomen, mee=()):
    """mee: namen van de delen die eronder hangen. (graden, naam van het deel dat raakt) voor scharnierdeel b, of None als het zijn beloofde bereik haalt."""
    c = Vector(b["cj_scharnier_punt"])
    as_ = Vector(b["cj_as"]).cross(Vector(b["cj_buigkant"])).normalized()
    top = float(b["cj_bereik_graden"])
    punten, vlakken = list(vormen[b.name][0]), list(vormen[b.name][1])
    for n in mee:
        begin = len(punten)
        punten += vormen[n][0]
        vlakken += [tuple(i + begin for i in f) for f in vormen[n][1]]
    ander = [n for n in bomen if n != b.name and n not in mee]
    recht = BVHTree.FromPolygons(punten, vlakken)
    nul = {n: len(bomen[n].overlap(recht)) for n in ander}

    def raakt(g):
        m = Matrix.Translation(c) @ Matrix.Rotation(math.radians(g), 4, as_) @ Matrix.Translation(-c)
        boom = BVHTree.FromPolygons([m @ p for p in punten], vlakken)
        return next((n for n in ander if len(bomen[n].overlap(boom)) > nul[n] + MEER), None)

    laag, hoog, wie = 0.0, None, None
    while laag < top - SPELING:
        g = min(laag + GROF, top - SPELING)
        wie = raakt(g)
        if wie:
            hoog = g
            break
        laag = g
    if hoog is None:
        return None
    while hoog - laag > FIJN:
        mid = (hoog + laag) / 2
        nu = raakt(mid)
        if nu:
            hoog, wie = mid, nu
        else:
            laag = mid
    return laag, wie


def bijwerken(context, fig):
    """Zet bij elk scharnier van dit figuur in de lijst waar het in deze stand een ander deel raakt. {naam: graden} van wat
    minstens MELDEN eerder raakt dan het eigen bereik van het scharnier."""
    from . import figuur
    delen = [o for o in context.scene.objects if o.type == "MESH" and o.visible_get() and o.get("cj_figuur") == fig
             and (o.get("cj_deel") or o.get("cj_lid"))]
    # Ook de verborgen tussendelen (..._gesloten_A): de lijst leest het getal daar soms vandaan (nakeuring
    # 29 dec: het bericht zei 113 graden, de lijst nog 135).
    alle = [o for o in context.scene.objects if o.get("cj_figuur") == fig]
    vormen = {o.name: _vorm(o) for o in delen}
    bomen = {n: BVHTree.FromPolygons(*v) for n, v in vormen.items()}
    minder = {}
    for b in delen:
        if b.get("cj_deel") != "B" or b.get("cj_soort") != "SCHARNIER" or "cj_scharnier_punt" not in b:
            continue
        was = float(b["cj_bereik_graden"])
        uit = meet(b, vormen, bomen, _mee(b, delen))
        if uit is None:
            continue
        graden, wie = round(uit[0], 1), context.scene.objects[uit[1]].get("cj_lid") or uit[1]
        punt = [round(c, 4) for c in b["cj_snijpunt"]]
        naam = figuur.zet_raakt(alle, punt, graden)
        if naam:
            if was - graden >= MELDEN:
                minder[naam] = graden
            print(f"[cj-rig] {naam}: touches {wie} at {graden:.0f} in this pose", flush=True)
    return minder


def tekst(minder):
    if not minder:
        return ""
    lijst = ", ".join(f"{n} at {g:.0f}\u00b0" for n, g in minder.items())
    return f"In this pose these touch another part before their end stop: {lijst}"
