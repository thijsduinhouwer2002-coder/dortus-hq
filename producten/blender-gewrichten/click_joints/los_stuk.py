"""Nakijken na de snede (23 dec): liggen er losse stukken in de delen, en steekt de kogel in deel B?

Een gewricht maakt van elk doorgesneden stuk van het figuur er twee. Komen er meer, dan sneed de spleet of het
omhulsel (een_lid) een brok los dat nergens aan vastzit. Elk deel is dan nog steeds een gesloten mesh, dus is_gesloten
ziet het niet. Een kruimel gaat weg; een groter brok is een reden om niet te snijden (gewricht.py)."""
import math

import bmesh
import bpy
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree

LATER = [False]    # een knop die zelf nakijkt zet dit aan, en noemt eerst een te kleine kogel
KRUIMEL_MM3 = 2.0  # kleiner dan ongeveer 1,3 x 1,3 x 1,3 mm: niet te printen, niet te missen
DUN_MM = 0.15      # volume / oppervlak: een plaatje dunner dan ongeveer 0,3 mm 
MELD_LOS = ("The cut would leave a loose piece here, so nothing was cut. Try a spot a little further along the limb, "
            "or a smaller ball.")
MELD_PEN = ("The hole for the pin could not be cut free here, so nothing was cut. Try a spot a little further along the "
            "limb, or a smaller pin.")
MELD_VAST = ("The ball would be stuck in the other part here, so nothing was cut. Try a spot a little further along "
             "the limb, or a smaller ball.")


def _labels(me):
    """Per hoekpunt het laagste hoekpunt van zijn stuk (randen volgen, met numpy: ook snel bij 400.000 vlakken)."""
    e = np.empty(len(me.edges) * 2, dtype=np.int32)
    me.edges.foreach_get("vertices", e)
    a, b = e[0::2], e[1::2]
    lab = np.arange(len(me.vertices))
    while True:
        la, lb = lab[a], lab[b]
        if (la == lb).all():
            return lab
        laag = np.minimum(la, lb)
        np.minimum.at(lab, la, laag)
        np.minimum.at(lab, lb, laag)
        while True:
            hoger = lab[lab]
            if (hoger == lab).all():
                break
            lab = hoger


def _stukken(me):
    """[(label, volume, oppervlak, midden)] per los stuk, in de maat van de mesh, en de labels."""
    lab = _labels(me)
    me.calc_loop_triangles()
    p = np.empty(len(me.vertices) * 3)
    me.vertices.foreach_get("co", p)
    p = p.reshape(-1, 3)
    t = np.empty(len(me.loop_triangles) * 3, dtype=np.int32)
    me.loop_triangles.foreach_get("vertices", t)
    t = t.reshape(-1, 3)
    wie, plek = np.unique(lab[t[:, 0]], return_inverse=True)
    aantal = np.bincount(plek)
    nul = np.stack([np.bincount(plek, weights=p[t[:, 0]][:, i]) for i in range(3)], 1) / aantal[:, None]
    q = p[t] - nul[plek][:, None, :]  # vanaf het stuk zelf: ver van de oorsprong gaat float32 mis
    kruis = np.cross(q[:, 1] - q[:, 0], q[:, 2] - q[:, 0])
    vol = np.abs(np.bincount(plek, weights=np.einsum("ij,ij->i", q[:, 0], kruis) / 6))
    opp = np.bincount(plek, weights=np.linalg.norm(kruis, axis=1) / 2)
    # Het kader van elk stuk in een keer. 24 dec (keuring): vanaf 200 stukken stond hier het middelpunt; dat schoof bij
    # een ander aantal en dan werd geen stuk herkend: 220 losse knoopjes van 1 mm verdwenen zonder melding.
    volg = np.argsort(lab, kind="stable")
    begin = np.searchsorted(lab[volg], wie)
    if len(wie):
        eind = np.searchsorted(lab[volg], wie, side="right")
        paar = np.stack([begin, eind], 1).ravel()
        grens = np.vstack([p[volg], p[volg][-1:]])  # reduceat wil een index na het laatste punt
        laag, hoog = np.minimum.reduceat(grens, paar)[::2], np.maximum.reduceat(grens, paar)[::2]
        kader = list(zip(laag, hoog))
    else:
        kader = []
    return [(int(w), float(v), float(o), k) for w, v, o, k in zip(wie, vol, opp, kader)], lab


def _zelfde(x, y, tol):
    return abs(x[1] - y[1]) <= 1e-3 * max(x[1], y[1]) and all(np.abs(a - b).max() <= tol for a, b in zip(x[3], y[3]))


def ruim(werk, deel_a, deel_b, u):
    """Haalt kruimels van de snede weg. Geeft (aantal weg, volumes in mm3 van grotere losse stukken)."""
    bron, _ = _stukken(werk.data)
    tol = 1e-4 * max(werk.dimensions)
    nieuw, over, labels = [], list(bron), {}
    for deel in (deel_a, deel_b):
        st, lab = _stukken(deel.data)
        labels[deel.name] = lab
        for s in st:
            gelijk = next((b for b in over if _zelfde(s, b, tol)), None)
            if gelijk is not None:
                over.remove(gelijk)  # een eigen los onderdeel van het figuur dat de snede niet raakt
            else:
                nieuw.append((s, deel))
    # Een kruimel uit het model zelf die in de snede verdween, is geen doorgesneden lichaam (24 dec: Seed-san hield
    # daardoor een los brok van 13 mm3 met Good fit).
    lijven = sum(1 for b in over if b[1] > KRUIMEL_MM3 * u ** 3)
    nieuw.sort(key=lambda x: x[0][1])
    weg, heel = {}, []
    for s, deel in nieuw:
        # Kruimels altijd weg, niet pas boven het toegestane aantal: Exact (4.2) smelt de ogen soms met het hoofd samen,
        # dan leken die ogen doorgesneden en bleven vier snippers aan de tenen liggen (25 dec).
        if s[1] <= KRUIMEL_MM3 * u ** 3 or (s[2] > 0 and s[1] / s[2] < DUN_MM * u and s[1] <= 10 * KRUIMEL_MM3 * u ** 3):
            weg.setdefault(deel.name, (deel, []))[1].append(s[0])
        else:
            heel.append(round(s[1] / u ** 3, 1))
    te_veel = len(heel) - 2 * max(lijven, 1)
    if te_veel > 0:
        return 0, heel[:te_veel]
    if len(heel) < 2:  # het gewricht zelf is kruimelklein: niets weggooien
        return 0, []
    for deel, lijst in weg.values():
        bm = bmesh.new()
        bm.from_mesh(deel.data)
        masker = np.isin(labels[deel.name], lijst)
        bmesh.ops.delete(bm, geom=[v for v, m in zip(bm.verts, masker) if m], context="VERTS")
        bm.to_mesh(deel.data)
        bm.free()
    return sum(len(lijst) for _, lijst in weg.values()), []


def nieuwe_brokken(me_bron, mes, u, grens_mm3=5.0):
    """Hoeveel losse brokken boven grens_mm3 er meer zijn dan de snede mag maken: twee per doorgesneden stuk. Telt niet
    alleen, maar vergelijkt de stukken (25 dec, keuring): verdween een los stukje van het model in de snede, dan bleef
    een even groot aantal losgesneden brokken ongemerkt zitten. Alle meshes in dezelfde coordinaten."""
    over, nieuw = _stukken(me_bron)[0], 0
    laag, hoog = np.min([b[3][0] for b in over], axis=0), np.max([b[3][1] for b in over], axis=0)
    tol = 1e-4 * float((hoog - laag).max())
    for me in mes:
        for s in _stukken(me)[0]:
            gelijk = next((b for b in over if _zelfde(s, b, tol)), None)
            if gelijk is not None:
                over.remove(gelijk)
            elif s[1] > grens_mm3 * u ** 3:
                nieuw += 1
    return max(0, nieuw - 2 * max(1, sum(1 for b in over if b[1] > KRUIMEL_MM3 * u ** 3)))


def pen_in_b(bvh_b, frame, maat, vlak_z, u):
    """True als een punt van de pen boven het snijvlak in deel B ligt: het gat is daar niet uitgesneden."""
    for i in range(1, 6):
        z = vlak_z + (maat["top_z"] - vlak_z) * i / 6
        for k in range(24):
            h = (k + 0.38) * math.pi / 12
            p = frame @ Vector((maat["r"] * math.cos(h), maat["r"] * math.sin(h), z))
            plek, normaal, _i, afstand = bvh_b.find_nearest(p)
            if plek is not None and afstand > 0.02 * u and (p - plek).dot(normaal) < 0:
                return True
    return False


def kogel_in_b(bvh_b, centrum, r, as_, u):
    """True als een punt van de kogel in het lijf van deel B ligt: de kom is daar niet uitgesneden."""
    from . import passing
    for d in passing.richtingen(120):
        if d.dot(Vector(as_)) < -0.4:
            continue  # de kant van de nek
        p = centrum + d * r
        plek, normaal, _i, afstand = bvh_b.find_nearest(p)
        if plek is not None and afstand > 0.02 * u and (p - plek).dot(normaal) < 0:
            return True
    return False


MELD_KWIJT = ("Part of the model would disappear with a cut here, so nothing was cut. Try a spot a little further along "
              "the limb.")
# Zo ver mag een punt van de huid buiten beide delen liggen. 25 dec (keuring): op een gladde staaf van 300 mm legt de
# boolean lange smalle vlakken 0,10 tot 0,3 mm naast de oude huid; met een grens van 0,1 mm werd dat "verdwenen".
HUID_MM, HUID_DEEL = 0.2, 7e-4  # mm, of dit deel van de grootste maat als dat meer is
ONDIEP_MM, ONDIEP_DEEL = 0.5, 0.01  # tot zo diep weg is het pas een gat als het om dit deel van de hele huid gaat
KWIJT_MM2 = 15.0  # zoveel oppervlak mag er ongemerkt weg
SNIPPER_MM = (0.5, 2.0)  # een snipper op de rand van de snede is geen verlies: tot 0,5 mm diep, binnen 2 mm van een snijvorm


def _in_vorm(bvh, p, marge):
    """True als p in de vorm ligt, of minder dan marge erbuiten."""
    plek, normaal, _i, afstand = bvh.find_nearest(p)
    return plek is not None and (afstand <= marge or (p - plek).dot(normaal) < 0)


def _bvh(ob):
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    uit = BVHTree.FromBMesh(bm)
    bm.free()
    return uit


def kwijt(hulp, werk, deel_a, deel_b, u, n=4000):
    """Oppervlak van het figuur (mm2) dat in geen van beide delen zit en ook niet door de snijvormen hoort te gaan.

    24 dec: Exact zonder Self Intersection liet in Blender 4.2 en 4.4 soms het grootste deel van een figuur weg, met
    "Good fit" (vis: 81 procent, GEZIEN 24 dec). De delen waren gesloten, dus daar viel het niet op."""
    me = werk.data
    me.calc_loop_triangles()
    p = np.empty(len(me.vertices) * 3)
    me.vertices.foreach_get("co", p)
    t = np.empty(len(me.loop_triangles) * 3, dtype=np.int32)
    me.loop_triangles.foreach_get("vertices", t)
    q = p.reshape(-1, 3)[t.reshape(-1, 3)]
    opp = np.linalg.norm(np.cross(q[:, 1] - q[:, 0], q[:, 2] - q[:, 0]), axis=1) / 2
    totaal = float(opp.sum())
    if totaal <= 0:
        return 0.0
    toeval = np.random.default_rng(1)
    k = np.minimum(np.searchsorted(np.cumsum(opp), toeval.random(n) * totaal), len(opp) - 1)
    r1, r2 = np.sqrt(toeval.random((n, 1))), toeval.random((n, 1))
    punten = (1 - r1) * q[k, 0] + r1 * (1 - r2) * q[k, 1] + r1 * r2 * q[k, 2]
    delen = [_bvh(deel_a), _bvh(deel_b)]
    vormen = {o.name.split(".")[0]: o for o in hulp.objects}
    van_a = [_bvh(vormen[x]) for x in ("cj_boven", "cj_naad_a") if x in vormen]
    van_b = [_bvh(vormen[x]) for x in ("cj_snij_b" if "cj_snij_b" in vormen else "cj_onder", "cj_snijvorm", "cj_gat")
             if x in vormen]
    huid = max(HUID_MM * u, HUID_DEEL * max(werk.dimensions))
    weg = ondiep = 0
    for co in punten:
        co = Vector(co)
        if any(_in_vorm(b, co, huid) for b in delen):
            continue
        if any(_in_vorm(b, co, 0.1 * u) for b in van_a) and any(_in_vorm(b, co, 0.1 * u) for b in van_b):
            continue  # de spleet en de kom horen weg
        if (any(_in_vorm(b, co, SNIPPER_MM[0] * u) for b in delen)
                and any((b.find_nearest(co, SNIPPER_MM[1] * u) or (None,))[0] is not None for b in van_a + van_b)):
            continue
        if any(_in_vorm(b, co, ONDIEP_MM * u) for b in delen):
            ondiep += 1
        else:
            weg += 1
    if ondiep > ONDIEP_DEEL * n:
        weg += ondiep
    return weg / n * totaal / u ** 2 if weg >= 3 else 0.0
