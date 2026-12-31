"""Pro (#900, 5 dec): naden van VRoid-haar dichtnaaien voordat Make watertight de gaten dicht.

Stond eerst in het gratis deel (gesloten.dicht_gaten); Daan #914 moet 3: het gratis deel blijft gelijk aan de gekeurde
stand (toets_zips.py). Pro zet `gesloten.dicht_gaten` bij het registreren op `dicht_gaten` hieronder; samen_mesh en
dicht_mesh zoeken die naam pas bij het aanroepen op, dus Make watertight en Figure from rig in Pro naaien eerst.
"""
import bmesh
import numpy as np

from .. import gesloten as _g
from . import dubbel, dun

_oud = [None]
_oud_kopie = [None]
# #900 (Daan #914 moet 2, GEZIEN 5 dec 5.3.0): na Make watertight met haar en kleren had Body_gesloten 718 eilanden:
# één figuur (322.342 punten) en 717 snippers van de rok (hooguit 232 punten, 0,07%), los van het lijf omdat de rok
# dunner is dan de voxel. De eerste snede (linkerelleboog) haalde ze allemaal weg en telde dat als "changed the mesh
# away from the joint" (1349 van 19.756 punten weg). Pro haalt zulke snippers nu meteen na de remesh weg: elk eiland
# met minder dan dit deel van de punten. Het grootste eiland blijft altijd.
SNIPPER_DEEL = 0.002


# #979 (6 dec, GEZIEN 5.2.3, AvatarSample_D op 300 mm): de rok van een VRoid-avatar is een rij losse panelen stof zonder
# dikte (Bottoms: 700 vlakken, 662 open randen). De voxel remesh maakte er flarden en sliertjes van onder het lijf, en
# rafels bij de snede van de heup. Eerst geprobeerd de panelen dikte te geven: dan wordt de rok een dichte schil om de
# dijen en vinden de heupen geen plek meer (7 van 9, beide dijen in één deel, GEZIEN). Daarom nu: een eiland dat een vel
# is (dit deel van zijn punten ligt op een open rand) en vrij hangt (het meeste ervan ligt verder dan VEL_AFSTAND van de
# rest), gaat er vóór de remesh uit. Bijna dichte lichamen zijn geen vel: op D hebben benen, armen en romp 0,17 tot 0,21,
# schoenen 0,33; rokpanelen, kraag, strik en oogdelen 0,42 tot 1,0. Vellen die op het lijf liggen (kraag, ogen, top)
# blijven zoals ze waren. R9 (12 dec): weghalen gaf een figuur zonder rok (92% van de rok weg in de STL's, GEZIEN);
# nu krijgen deze vellen standaard een dunne schil (dun.py, 0,75 mm op 300 mm: 9 van 9) en gaan ze alleen bij
# "Leave it out" weg.
VEL_RAND = 0.75
# Een klein vel (langste maat onder dit deel van de langste zijde, ±9 mm op 300 mm) mag al vanaf VEL_RAND_KLEIN weg.
# Waarom twee drempels (GEZIEN 6 dec, 5.2.3, op 300 mm): met alleen 0,4 gingen op E en F ook de schoenzolen (0,50) en de
# lokken achter op het hoofd (0,69) weg, en op E sloeg daardoor de linkerelleboog over; rokpanelen zitten op 0,81 tot 1,0.
# Kleine vellen met minder rand zijn het oogvlies voor de ogen (EyeExtra, 0,64, ±6 mm) en losse mondstukjes in het hoofd.
VEL_RAND_KLEIN = 0.4
VEL_KLEIN = 0.03
# Afstand tot de rest, als deel van de langste zijde (300 mm hoog in T-houding: ±300 mm breed, dus ±3 mm).
VEL_AFSTAND = 0.01
# Een vel hangt vrij als minder dan dit deel van zijn punten dichtbij de rest ligt. Met 0,5 bleven de rokpanelen van D
# staan (hun bovenkant ligt tegen de heup) en daarmee de flarden (GEZIEN 6 dec); een vel dat echt op het lijf ligt
# (ogen, top) ligt er bijna helemaal tegenaan.
VEL_VAST = 0.9


def eilanden(bm):
    """Eilandnummer per punt (index) en het aantal eilanden, verbonden via randen."""
    bm.verts.index_update()
    eiland = [-1] * len(bm.verts)
    n = 0
    for v in bm.verts:
        if eiland[v.index] >= 0:
            continue
        eiland[v.index] = n
        stapel = [v]
        while stapel:
            x = stapel.pop()
            for e in x.link_edges:
                y = e.other_vert(x)
                if eiland[y.index] < 0:
                    eiland[y.index] = n
                    stapel.append(y)
        n += 1
    return eiland, n


def vrije_vellen_weg(bm):
    """Vellen die vrij hangen (zie VEL_RAND) dikte geven, of weghalen bij "Leave it out" (dun.py). Aantal vellen."""
    if not any(e.is_boundary for e in bm.edges):
        return 0
    from mathutils.bvhtree import BVHTree
    eiland, n = eilanden(bm)
    rand, alle = [0] * n, [0] * n
    for v in bm.verts:
        alle[eiland[v.index]] += 1
        if v.is_boundary:
            rand[eiland[v.index]] += 1
    co = np.array([v.co for v in bm.verts], dtype=np.float64)
    lang = float((co.max(axis=0) - co.min(axis=0)).max()) or 1.0
    ei = np.array(eiland)
    vel = set()
    for i in range(n):
        if rand[i] > VEL_RAND * alle[i]:
            vel.add(i)
        elif rand[i] > VEL_RAND_KLEIN * alle[i]:
            c = co[ei == i]
            if float((c.max(axis=0) - c.min(axis=0)).max()) < VEL_KLEIN * lang:
                vel.add(i)
    rest = [f for f in bm.faces if eiland[f.verts[0].index] not in vel]
    if not vel or not rest:
        return 0
    bm.verts.index_update()
    punten = [tuple(v.co) for v in bm.verts]
    boom = BVHTree.FromPolygons(punten, [[v.index for v in f.verts] for f in rest])
    d = lang * VEL_AFSTAND
    dicht = [0] * n
    for v in bm.verts:
        i = eiland[v.index]
        if i in vel and boom.find_nearest(v.co, d)[0] is not None:
            dicht[i] += 1
    weg = {i for i in vel if dicht[i] < VEL_VAST * alle[i]}
    if not weg:
        return 0
    # R9 (12 dec): standaard krijgen deze vellen dikte en blijven ze (dun.py); alleen bij "Leave it out" weg.
    # Kleine vellen (onder VEL_KLEIN, ±9 mm op 300 mm) gaan altijd weg, zoals voor 1.2.25: op D liggen er 4 tot 6 mm
    # grote stukjes achter in de nek; met dikte sloeg Figure from rig de nek over ("only a tiny ball fits here",
    # CI 48974493866 en lokaal GEZIEN 12 dec). Rokpanelen zijn ±51 mm, schoenvellen 17 tot 25 mm.
    dik = set()
    if dun.houden():
        for i in weg:
            c = co[ei == i]
            if float((c.max(axis=0) - c.min(axis=0)).max()) >= VEL_KLEIN * lang:
                dik.add(i)
    klein = weg - dik
    t = dun.dikte(lang) if dik else 0.0
    if dik:
        dun.dik_maken(bm, [f for f in bm.faces if eiland[f.verts[0].index] in dik], t)
    if klein:
        bmesh.ops.delete(bm, geom=[v for v in bm.verts if eiland[v.index] in klein], context="VERTS")
    dun.tel(len(dik), 0 if dun.houden() else len(klein), t)
    return len(weg)


# #1071 (7 dec, GEZIEN 5.2.3, AvatarSample_E op 300 mm): de jurk van E en F is één open kegel stof zonder dikte (E: 299
# punten, rand 0,23), boven tegen het lijf, onder een vrije zoom ver van de benen. holes_fill gaf de zoom een deksel,
# maar de voxel remesh (0,5 mm) van een vel dunner dan een voxel gaf een zaagrand aan de zoom en kamtanden in de
# voorkant. Nu: een eiland met een open rand die vrij hangt (meer dan ZOOM_VRIJ van de randpunten verder dan
# VEL_AFSTAND van de rest, en de rand groter dan VEL_KLEIN) krijgt eerst dikte (ZOOM_DIK van de langste zijde, ±1,2 mm
# op 300 mm, ruim twee voxels). Halsranden, polsen en de bovenkant van schoenen liggen tegen een ander deel en blijven
# zoals ze waren (holes_fill). De rokpanelen van D zijn al weg als vel (vrije_vellen_weg).
ZOOM_DIK = 0.004
ZOOM_VRIJ = 0.5
# Een zoom hangt vrij als zijn punten verder dan dit deel van de langste zijde van de rest liggen (±9 mm op 300 mm).
# Met VEL_AFSTAND (±3 mm) kregen op E ook de mouwen dikte; dan vielen beide ellebogen en de linkerschouder af (5 van 9,
# GEZIEN 7 dec). De jurkzoom van E ligt verder dan 9 mm van de benen.
ZOOM_AFSTAND = 0.03


def zomen_dik(bm):
    """Eilanden met een vrij hangende open rand (een zoom) dikte geven. Aantal eilanden met dikte."""
    if not any(e.is_boundary for e in bm.edges):
        return 0
    from mathutils.bvhtree import BVHTree
    eiland, n = eilanden(bm)
    co = np.array([v.co for v in bm.verts], dtype=np.float64)
    lang = float((co.max(axis=0) - co.min(axis=0)).max()) or 1.0
    d = lang * ZOOM_AFSTAND
    # randlussen: open randpunten die via open randen verbonden zijn
    lus, k = {}, -1
    for v in bm.verts:
        if not v.is_boundary or v.index in lus:
            continue
        k += 1
        lus[v.index] = k
        stapel = [v]
        while stapel:
            x = stapel.pop()
            for e in x.link_edges:
                if e.is_boundary:
                    y = e.other_vert(x)
                    if y.index not in lus:
                        lus[y.index] = k
                        stapel.append(y)
    per_lus = {}
    for i, k in lus.items():
        per_lus.setdefault(k, []).append(i)
    kandidaat = {}
    for k, punten in per_lus.items():
        c = co[punten]
        if len(punten) >= 8 and float((c.max(axis=0) - c.min(axis=0)).max()) > VEL_KLEIN * lang:
            kandidaat.setdefault(eiland[punten[0]], []).append(punten)
    if not kandidaat:
        return 0
    bm.verts.index_update()
    pts = [tuple(v.co) for v in bm.verts]
    dik = []
    for i, lussen in kandidaat.items():
        rest = [[v.index for v in f.verts] for f in bm.faces if eiland[f.verts[0].index] != i]
        if not rest:
            continue
        boom = BVHTree.FromPolygons(pts, rest)
        for punten in lussen:
            vrij = sum(1 for p in punten if boom.find_nearest(pts[p], d)[0] is None)
            if vrij > ZOOM_VRIJ * len(punten):
                dik.append(i)
                break
    if not dik:
        return 0
    dik = set(dik)
    vlakken = [f for f in bm.faces if eiland[f.verts[0].index] in dik]
    bmesh.ops.solidify(bm, geom=vlakken, thickness=ZOOM_DIK * lang)
    return len(dik)


def dicht_gaten(bm):
    """Naden dichtnaaien, vrij hangende vellen weghalen, vrije zomen dikte geven en elk overgebleven gat (rand met maar
    één vlak) dichten met nieuwe driehoeken. Aantal gedichte randen plus samengevoegde punten plus weggehaalde vellen
    plus zomen (0: niets veranderd)."""
    naden = naden_dicht(bm)
    naden += vrije_vellen_weg(bm)
    naden += zomen_dik(bm)
    for _ in range(3):
        n = vliezen_naaien(bm)
        if not n:
            break
        naden += n
    gaten = [e for e in bm.edges if e.is_boundary]
    if gaten:
        vlakken = bmesh.ops.holes_fill(bm, edges=gaten, sides=0)["faces"]
        bmesh.ops.triangulate(bm, faces=vlakken)
    return len(gaten) + naden  # ook alleen genaaid telt: dan is de mesh veranderd


# #900 (5 dec, GEZIEN 5.3.0, AvatarSample_D op 300 mm): elke haarlok van een VRoid-avatar is een voorschil en een
# achterschil die alleen aan de rand samenkomen, met losse punten op precies dezelfde plek (184 eilanden, 10.444 open
# randen, 10.444 punten met een tweeling). holes_fill zag elke schil als een open kap met een eigen deksel: twee halve
# volumes door elkaar. Met haar liep Figure from rig daarna vol (gedood bij 5,8 GB na 3 gewrichten). Nu eerst de
# naden dichtnaaien: dan is elke lok één dicht dun lichaam (Hair001: 0 open randen), piek 4,2 GB en klaar.
# Alleen eilanden waarvan ELK open randpunt een tweeling heeft (een echte naad, nergens een gat). Alles naaien
# (ook Body, 3.593 naar 181 open randen) brak de heupen: de overgebleven zomen werden grote deksels tussen de benen.
NAAD_REL = 1e-5
# Deel open randpunten zonder tweeling dat een eiland mag hebben en toch genaaid wordt. 0: alleen pure naden.
# Proef 5 dec (GEZIEN 5.3.0, met haar): 0 liep vol bij 5,8 GB zoals voorheen; 0,2 en alles naaien kwamen klaar
# (4,3 GB, 223 s) maar dan vallen heupen en nek af. Daar zit het volgende werk (#900).
NAAD_LOS = 0.0


# 28 dec (Draconic Sorceress van Sketchfab, GEZIEN op het plaatje): een lijf dat langs zijn UV-naden in lappen ligt en ook
# een echt gat heeft, wordt hieronder niet genaaid (NAAD_LOS). Zo'n lap kreeg dan een deksel van zijn gezicht tot zijn
# hand: een vlies door de lucht dat meegeprint zou worden. Alleen de lussen waarvan het deksel buiten het figuur hangt en
# die echt een naad zijn, worden alsnog genaaid. Een deksel binnen in het lijf blijft zoals het was (AvatarSample_D).
VLIES_LANG = 0.1  # driehoek met een zijde langer dan dit deel van het figuur
VLIES_DEEL = 0.02  # oppervlak van zulke driehoeken in de open lucht, als deel van de langste zijde in het kwadraat
VLIES_NAAD = 0.5  # minstens dit deel van de punten van de lus heeft een tweeling


def vliezen_naaien(bm):
    """Naai de naden waar holes_fill een vlies in de open lucht van zou maken. Aantal samengevoegde punten."""
    from mathutils.bvhtree import BVHTree
    bm.verts.index_update()
    rand = list({v for e in bm.edges if e.is_boundary for v in e.verts})
    if len(rand) < 4:
        return 0
    co = np.array([v.co for v in bm.verts], dtype=np.float64)
    lang = float((co.max(axis=0) - co.min(axis=0)).max()) or 1.0
    paren = bmesh.ops.find_doubles(bm, verts=rand, dist=lang * NAAD_REL)["targetmap"]
    if not paren:
        return 0
    tweeling = {v.index for kt in paren.items() for v in kt}
    proef = bm.copy()
    try:
        boom = BVHTree.FromBMesh(proef)
        deksels = bmesh.ops.holes_fill(proef, edges=[e for e in proef.edges if e.is_boundary], sides=0)["faces"]
        fout = set()
        for f in deksels:
            lus = {v.index for v in f.verts}
            if len(lus & tweeling) < VLIES_NAAD * len(lus):
                continue
            vrij = 0.0
            for d in bmesh.ops.triangulate(proef, faces=[f])["faces"]:
                if max(e.calc_length() for e in d.edges) < VLIES_LANG * lang:
                    continue
                d.normal_update()
                m, n = d.calc_center_median(), d.normal
                if all(boom.ray_cast(m + k * 1e-4 * lang * n, k * n)[0] is None for k in (1, -1)):
                    vrij += d.calc_area()
            if vrij > VLIES_DEEL * lang * lang:
                fout |= lus
    finally:
        proef.free()
    goed = {k: t for k, t in paren.items() if k.index in fout or t.index in fout}
    if not goed:
        return 0
    print(f"[cj-naden] {len(goed)} seam points sewn: the lid would hang outside the figure", flush=True)
    bmesh.ops.weld_verts(bm, targetmap=goed)
    return len(goed)


def naden_dicht(bm):
    """Eilanden die alleen open zijn langs een naad (elk open randpunt heeft een tweeling op dezelfde plek in een
    ander of hetzelfde eiland, ook alleen naad) dichtnaaien. Aantal samengevoegde punten."""
    rand = list({v for e in bm.edges if e.is_boundary for v in e.verts})
    if len(rand) < 2:
        return 0
    co = np.array([v.co for v in bm.verts], dtype=np.float64)
    lang = float((co.max(axis=0) - co.min(axis=0)).max()) or 1.0
    paren = bmesh.ops.find_doubles(bm, verts=rand, dist=lang * NAAD_REL)["targetmap"]
    if not paren:
        return 0
    tweeling = set(paren.keys()) | set(paren.values())
    bm.verts.index_update()
    eiland = [-1] * len(bm.verts)
    n = 0
    for v in bm.verts:  # eilanden zoals ze nu zijn (verbonden via randen)
        if eiland[v.index] >= 0:
            continue
        eiland[v.index] = n
        stapel = [v]
        while stapel:
            x = stapel.pop()
            for e in x.link_edges:
                y = e.other_vert(x)
                if eiland[y.index] < 0:
                    eiland[y.index] = n
                    stapel.append(y)
        n += 1
    los, alle = [0] * n, [0] * n  # per eiland: open randpunten zonder tweeling, en alle open randpunten
    for v in rand:
        alle[eiland[v.index]] += 1
        if v not in tweeling:
            los[eiland[v.index]] += 1
    gat = {i for i in range(n) if los[i] > alle[i] * NAAD_LOS}  # vooral gat of zoom: niet naaien
    goed = {k: t for k, t in paren.items() if eiland[k.index] not in gat and eiland[t.index] not in gat}
    if not goed:
        return 0
    bmesh.ops.weld_verts(bm, targetmap=goed)
    return len(goed)


def zonder_snippers(me):
    """Eilanden van me met minder dan SNIPPER_DEEL van de punten weg (het grootste blijft). Aantal weggehaalde."""
    bm = bmesh.new()
    bm.from_mesh(me)
    bm.verts.index_update()
    eiland = [-1] * len(bm.verts)
    maat = []
    for v in bm.verts:
        if eiland[v.index] >= 0:
            continue
        n = len(maat)
        eiland[v.index] = n
        stapel, tel = [v], 0
        while stapel:
            x = stapel.pop()
            tel += 1
            for e in x.link_edges:
                y = e.other_vert(x)
                if eiland[y.index] < 0:
                    eiland[y.index] = n
                    stapel.append(y)
        maat.append(tel)
    grootste = max(range(len(maat)), key=maat.__getitem__) if maat else -1
    weg = {i for i, t in enumerate(maat) if i != grootste and t < SNIPPER_DEEL * len(bm.verts)}
    if weg:
        bmesh.ops.delete(bm, geom=[v for v in bm.verts if eiland[v.index] in weg], context="VERTS")
        bm.to_mesh(me)
    bm.free()
    return len(weg)


def dichte_kopie(context, delen, voxel, naam):
    """Vervangt `gesloten.dichte_kopie`: dezelfde kopie, daarna zonder snippers (zie SNIPPER_DEEL).

    Eerst stond dit in `_remesh`, dus vóór de maatcontrole (MIN_MAAT) van dichte_kopie. Dan weigerde Make watertight
    op AvatarSample_D zonder haar met "much smaller" (GEZIEN 5 dec, e2e 47514715150 in 4.2, 5.2 en 5.3, en lokaal
    5.3.0); GOK waarom: zonder haar bepalen de rokflarden de breedte. Nu pas na die controle: lokaal 5.3.0 zonder
    haar 9 van 9 (piek 2,9 GB, 231 s) en met haar 9 van 9 (piek 2,9 GB, 293 s), GEZIEN."""
    from ..uit_elkaar import echte_matrix
    from ..eigenschappen import eenheid_per_mm
    schaal_obj = max(abs(x) for x in echte_matrix(delen[0]).to_scale()) or 1.0  # zoals gesloten.dichte_kopie
    dun.begin(voxel / schaal_obj)
    delen, overgeslagen = dubbel.dubbel_weg(context, delen) if len(delen) > 1 else (delen, [])
    kopie, fout = _oud_kopie[0](context, delen, voxel, naam)
    dubbel.zet(overgeslagen if kopie is not None else [])  # R10: alleen voor de melding direct hierna
    if kopie is not None:
        kopie["cj_dubbel"] = overgeslagen
        kopie["cj_snippers_weg"] = zonder_snippers(kopie.data)
        kopie["cj_vlakken"] = len(kopie.data.polygons)
        kopie["cj_vellen_dik"], kopie["cj_vellen_weg"] = dun.STAND["dik"], dun.STAND["weg"]
        kopie["cj_vel_dikte_mm"] = round(dun.STAND["dikte"] * schaal_obj / (eenheid_per_mm(context.scene) or 1.0), 3)
    return kopie, fout


def register():
    dubbel.register()
    if _oud[0] is None:
        _oud[0] = _g.dicht_gaten
        _g.dicht_gaten = dicht_gaten
    if _oud_kopie[0] is None:
        _oud_kopie[0] = _g.dichte_kopie
        _g.dichte_kopie = dichte_kopie


def unregister():
    dubbel.unregister()
    if _oud[0] is not None:
        if _g.dicht_gaten is dicht_gaten:
            _g.dicht_gaten = _oud[0]
        _oud[0] = None
    if _oud_kopie[0] is not None:
        if _g.dichte_kopie is dichte_kopie:
            _g.dichte_kopie = _oud_kopie[0]
        _oud_kopie[0] = None
