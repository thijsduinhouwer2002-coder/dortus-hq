"""Click Bind: losse delen beschermen.

Een figuur uit losse harde delen (helm, arm, tuniek, schedel) gaat door de gezamenlijke voxelhuid als één klomp:
een hand naast een groot hoofd krijgt dan gewicht van het hoofd, een riem van de dij. Hier:
  1. per object de delen zoeken: punten op dezelfde plek samenvoegen (naden van UV en harde randen), dan
     aaneengesloten stukken;
  2. elk vervormend bot hoort bij het deel waar het grootste stuk van het bot binnen ligt;
  3. een deel met eigen botten krijgt alleen gewicht van die botten, plus een smalle overgang bij de gewrichten
     waar het deel aan een ander deel vastzit (het ouderbot bij de wortel, een kindbot dat het deel verlaat);
  4. wat er wegvalt, vullen we aan uit de afstand tot de toegestane botten.
Een deel zonder eigen bot (riem, mantel, haarlok) blijft zoals de huid het gaf.
"""
import re

import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree

from .huid import stukken

# stuurbotten (IK, control, pole, target, MCH) liggen vaak precies in een voet of hand, maar sturen alleen
# andere botten. Ze tellen niet als eigen bot van een deel (dus een beschermd deel krijgt er geen gewicht van).
from .hulp import STUUR  # noqa: E402,F401  (een bron voor de naamregel)
from .botten import staart as _staart
BINNEN_DEEL = 0.6      # een bot hoort bij een deel als minstens dit deel van zijn lengte erbinnen ligt
BINNEN_LEEG = 0.25     # ... of minstens dit deel, als dat deel verder geen enkel bot heeft (v0.2.2)
OVERGANG = 0.35        # straal van de overgang bij een gewricht, als deel van de botlengte
MIN_PUNTEN = 8         # kleinere delen krijgen geen eigen bot, maar volgen wel het deel waar ze tegenaan zitten
LOS = 0.12            # een bot verder dan dit (deel van de hoogte) van zijn ouder is een los stuurbot
BOOM = 0.3             # een tweede boom in een deel telt mee vanaf dit deel van de botlengte van de grootste
KLEIN = 0.08          # een los stuk kleiner dan dit (deel van de hoogte) is een gewrichtje, geen mantel
AANSLUIT = 0.03        # tegen een ander deel aan: binnen dit deel van de modelhoogte


def _delen(obj, hoogte):
    """Label per punt: welk los deel van dit object (punten op dezelfde plek tellen als één)."""
    me = obj.data
    n = len(me.vertices)
    co = np.zeros(n * 3, dtype=np.float64)
    me.vertices.foreach_get("co", co)
    co = co.reshape(-1, 3)
    mw = np.array(obj.matrix_world)
    w = co @ mw[:3, :3].T + mw[:3, 3]
    sleutel = np.round(w / max(hoogte * 1e-5, 1e-7)).astype(np.int64)
    _, eerste = np.unique(sleutel, axis=0, return_inverse=True)
    eerste = eerste.reshape(-1)
    e = np.zeros(len(me.edges) * 2, dtype=np.int32)
    me.edges.foreach_get("vertices", e)
    e = e.reshape(-1, 2)
    # zelfde plek: verbind elk punt met het eerste punt op die plek
    vertegenw = np.full(eerste.max() + 1, -1, dtype=np.int64)
    for i, k in enumerate(eerste.tolist()):
        if vertegenw[k] < 0:
            vertegenw[k] = i
    extra = np.stack([np.arange(n), vertegenw[eerste]], axis=1)
    extra = extra[extra[:, 0] != extra[:, 1]]
    randen = np.concatenate([e, extra]) if len(extra) else e
    return stukken(n, randen), w


RICHTINGEN = [Vector(v) for v in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))]


def _binnen(boom, p, maxd):
    """Binnen een deel: het dichtstbijzijnde vlak kijkt van het punt weg, en in minstens 5 van de 6 richtingen
    ligt het deel om het punt heen (een open kaart haar of een lap stof omsluit niets; een arm die bij de
    schouder open is wel)."""
    loc, nrm, _i, d = boom.find_nearest(p, maxd)
    if loc is None or (p - loc).dot(nrm) >= 0:
        return False
    raak = sum(boom.ray_cast(p, r, maxd)[0] is not None for r in RICHTINGEN)
    return raak >= 5


def bescherm(objs, arm, botten, Ws, hoogte, auto=False):
    """Ws: lijst (N x B) gewichten per object, in de volgorde van botten. Geeft (nieuwe Ws, rapport)."""
    mw = arm.matrix_world
    bones = [arm.data.bones[nm] for nm in botten]
    kop = [mw @ b.head_local for b in bones]
    staart = [mw @ _staart(b) for b in bones]
    lengte = np.array([max((s - k).length, 1e-6) for k, s in zip(kop, staart)])
    monsters = [[k.lerp(s, t) for t in (0.1, 0.3, 0.5, 0.7, 0.9)] for k, s in zip(kop, staart)]

    delen = []  # (obj_index, punt-indices, boom)
    labels = []
    for oi, obj in enumerate(objs):
        lab, w = _delen(obj, hoogte)
        labels.append((lab, w))
        me = obj.data
        for k in np.unique(lab):
            idx = np.flatnonzero(lab == k)
            ins = set(idx.tolist())
            tris = [tuple(p.vertices) for p in me.polygons if p.vertices[0] in ins]
            if not tris:
                continue
            delen.append((oi, idx, BVHTree.FromPolygons([Vector(x) for x in w], tris, all_triangles=False),
                          w[idx].min(axis=0), w[idx].max(axis=0)))

    # elk bot bij het deel waar het het meest binnen ligt. Behalve een los bot: een bot ver van zijn ouder
    # (IK- en stuurbotten die aan de wortel hangen maar in de hand of knie liggen) hoort bij geen deel.
    naam_j = {nm: j for j, nm in enumerate(botten)}
    ouder_van = lambda j: naam_j.get(bones[j].parent.name) if bones[j].parent else None  # noqa: E731
    eigen = {}  # deel-index -> set botindices
    twijfel = []  # (bot, deel) voor botten tussen BINNEN_LEEG en BINNEN_DEEL
    for j in range(len(botten)):
        if STUUR.search(botten[j]):
            continue
        p = bones[j].parent
        los = False
        if p is not None:
            ph, pt = np.array((mw @ p.head_local)[:]), np.array((mw @ _staart(p))[:])
            los = _segafstand(np.array([kop[j][:]]), ph, pt)[0] > LOS * hoogte
        beste, bf = None, 0.0
        for di, (_oi, idx, boom, lo, hi) in enumerate(delen):
            if len(idx) < MIN_PUNTEN:
                continue
            f = sum(bool(np.all(np.array(p[:]) >= lo) and np.all(np.array(p[:]) <= hi)) and _binnen(boom, p, hoogte)
                    for p in monsters[j]) / len(monsters[j])
            if f > bf:
                beste, bf = di, f
        if los:
            # los bot (ver van zijn ouder): alleen een deel waar verder geen bot in ligt (een IK-voet met een eigen
            # voetstuk, v0.2.3); een los bot in een hand of knie naast de echte botten telt niet
            if beste is not None and bf >= BINNEN_DEEL:
                twijfel.append((j, beste))
        elif beste is not None and bf >= BINNEN_DEEL:
            eigen.setdefault(beste, set()).add(j)
        elif beste is not None and bf >= BINNEN_LEEG:
            twijfel.append((j, beste))
    # tweede ronde: een bot dat nergens genoeg in ligt, krijgt een deel waar nog geen enkel bot in zit (een
    # onderarmstuk waar het bot maar half in ligt), anders volgt dat stuk de bovenarm en buigt de elleboog niet
    # AUTO beslist alleen op de strenge toewijzing hierboven: een mouwstuk waar een armbot maar half in ligt, maakt
    # van een VRoid-figuur geen figuur uit losse delen (0.2.2 deed dat bij import met de standaard botrichting)
    streng = {di: set(B) for di, B in eigen.items()}
    for j, di in twijfel:
        if di not in eigen:
            eigen[di] = {j}
    # derde ronde (v0.2.3): een deel zonder bot waar de kop van een nog vrij bot in ligt, krijgt dat bot (een
    # IK-voet aan de wortel die omhoog door de enkel wijst: alleen zijn kop zit in het voetstuk)
    vrij = set(range(len(botten))) - {j for B in eigen.values() for j in B}
    for j in sorted(vrij):
        if STUUR.search(botten[j]):
            continue
        p = kop[j]
        for di, (_oi, idx, boom, lo, hi) in enumerate(delen):
            if di in eigen or len(idx) < MIN_PUNTEN:
                continue
            if np.all(np.array(p[:]) >= lo) and np.all(np.array(p[:]) <= hi) and _binnen(boom, p, hoogte):
                eigen[di] = {j}
                break

    modulair = _modulair(arm, botten, {j: di for di, B in streng.items() for j in B}, hoogte)
    if auto and not modulair:  # Auto laat dit model toch met rust: niet verder rekenen
        return [W.copy() for W in Ws], {"delen": len(delen), "delen_met_botten": len(eigen), "modulair": False,
                                        "delen_aangesloten": 0, "punten_beperkt": 0, "indeling": []}

    # per deel alleen de hoofdboom(en): botten die via hun ouders in dit deel samenhangen. Een tweede, veel
    # kleinere boom in hetzelfde deel (stuurbotten voor voet of knie naast het echte been) valt af.
    for di in list(eigen):
        B = eigen[di]
        boom_van = {}
        for j in B:
            w0 = j
            while ouder_van(w0) in B:
                w0 = ouder_van(w0)
            boom_van[j] = w0
        totaal = {}
        for j, w0 in boom_van.items():
            totaal[w0] = totaal.get(w0, 0) + lengte[j]
        grens = BOOM * max(totaal.values())
        eigen[di] = {j for j in B if totaal[boom_van[j]] >= grens}


    # een deel zonder eigen bot (vinger, riem, gesp) dat tegen een deel met botten in hetzelfde object zit,
    # volgt dat deel
    rapport_aan = 0
    met = list(eigen)
    eigen_rest = {}
    diepte = []
    for b in bones:
        d, x = 0, b.parent
        while x is not None:
            d, x = d + 1, x.parent
        diepte.append(d)
    for di, (oi, idx, _boom, _lo, _hi) in enumerate(delen):
        if di in eigen:
            continue
        _lab, w = labels[oi]
        steek = w[idx[:: max(1, len(idx) // 40)]]
        raak = AANSLUIT * hoogte
        eigen_obj, ander_obj = [], []
        for dj in met:
            boom = delen[dj][2]
            # het deel waar de meeste punten tegenaan liggen, niet het ene punt dat ergens tegenaan komt: een jas die
            # bij de schouder de arm raakt maar overal langs de romp ligt, hoort bij de romp
            ds = [boom.find_nearest(Vector(p), 4 * raak)[3] for p in steek]
            ds = np.array([4 * raak if x is None else x for x in ds])
            n = int((ds < raak).sum())
            if n > 0:
                (eigen_obj if delen[dj][0] == oi else ander_obj).append((n, -float(ds.mean()), dj))
        beste = None
        if eigen_obj:                      # een deel in hetzelfde object gaat voor
            beste = max(eigen_obj)[2]
        elif ander_obj:
            # een los object zonder botten (cape, mantel) dat tegen romp en armen ligt, hangt aan de romp: alleen het
            # gezamenlijke ouderbot van alle delen die het raakt, en de botten daarboven
            paden = []
            for _n, _d, dj in ander_obj:
                for j in eigen[dj]:
                    pad, x = [], bones[j]
                    while x is not None:
                        if x.name in naam_j:
                            pad.append(naam_j[x.name])
                        x = x.parent
                    paden.append(pad)
            samen = set(paden[0]).intersection(*paden[1:])
            pts = w[idx]
            geraakt = [dj for _n, _d, dj in ander_obj]
            gewricht = any(ouder_van(j) in eigen[dk] for dj in geraakt for dk in geraakt if dj != dk for j in eigen[dj])
            if gewricht and float(np.max(np.ptp(pts, axis=0))) < KLEIN * hoogte:
                # een klein los stuk tussen een deel en zijn kinddeel (kogelgewricht bij een knie of elleboog) buigt
                # mee met beide; een knoop of embleem tegen borst en arm niet
                eigen_rest[di] = set().union(*(eigen[dj] for _n, _d, dj in ander_obj))
                rapport_aan += 1
            elif samen:
                stam = max(samen, key=lambda j: diepte[j])
                eigen_rest[di] = {j for j in samen if diepte[j] <= diepte[stam] and not STUUR.search(botten[j])}
                rapport_aan += 1
            continue
        if beste is not None:
            eigen[di] = eigen[beste]
            rapport_aan += 1

    eigen.update({di: B for di, B in eigen_rest.items() if B})
    ouder = [naam_j.get(b.parent.name) if b.parent else None for b in bones]
    uit = [W.copy() for W in Ws]
    rapport = {"delen": len(delen), "delen_met_botten": len(met), "modulair": modulair, "delen_aangesloten": rapport_aan,
               "punten_beperkt": 0, "indeling": [sorted(botten[j] for j in eigen[d])[:6] for d in met][:12]}
    for di, B in eigen.items():
        oi, idx = delen[di][:2]
        _lab, w = labels[oi]
        P = w[idx]
        A = np.zeros((len(idx), len(botten)), dtype=np.float32)
        A[:, sorted(B)] = 1
        for j in range(len(botten)):
            if j in B:
                o = ouder[j]
                if o is not None and o not in B:       # wortel van het deel: het ouderbot vlak bij het gewricht
                    d = np.linalg.norm(P - np.array(kop[j][:]), axis=1)
                    A[:, o] = np.maximum(A[:, o], np.clip(1 - d / (OVERGANG * lengte[j]), 0, 1))
            elif ouder[j] in B:                         # een kindbot dat het deel verlaat (arm uit het lijf)
                d = np.linalg.norm(P - np.array(kop[j][:]), axis=1)
                A[:, j] = np.maximum(A[:, j], np.clip(1 - d / (OVERGANG * lengte[j]), 0, 1))
        Wd = uit[oi][idx] * A
        som = Wd.sum(axis=1)
        tekort = np.clip(1 - som, 0, 1)
        if (tekort > 1e-4).any():
            Bl = sorted(B)
            D = np.stack([_segafstand(P, np.array(kop[j][:]), np.array(staart[j][:])) for j in Bl], axis=1)
            G = 1.0 / np.maximum(D, 1e-4 * hoogte) ** 4
            G /= G.sum(axis=1, keepdims=True)
            Wd[:, Bl] += tekort[:, None] * G
        verschil = np.abs(Wd - uit[oi][idx]).sum(axis=1) > 1e-3
        rapport["punten_beperkt"] += int(verschil.sum())
        uit[oi][idx] = Wd
    return uit, rapport


def _modulair(arm, botten, deel_van, hoogte):
    """Is het figuur uit losse delen gebouwd? Ja als een arm in een ander deel zit dan de romp waar hij aan hangt
    (KayKit: losse armen naast een tuniek). Een doorlopende huid (VRoid, Cesium) heeft arm en borst in één deel."""
    from .posecontrole import ledematen
    idx = {n: j for j, n in enumerate(botten)}
    for _s, kt in ledematen(arm, botten, hoogte)["arm"]:
        b0 = kt[0]
        armdeel = next((deel_van[idx[b.name]] for b in [b0] + sorted(b0.children_recursive, key=lambda x: len(x.parent_recursive))
                        if b.name in idx and idx[b.name] in deel_van), None)
        romp = next((deel_van[idx[b.name]] for b in b0.parent_recursive if b.name in idx and idx[b.name] in deel_van), None)
        if armdeel is not None and romp is not None and armdeel != romp:
            return True
    return False


def _segafstand(P, a, b):
    ab = b - a
    t = np.clip(((P - a) @ ab) / max(ab @ ab, 1e-12), 0, 1)
    return np.linalg.norm(P - (a + t[:, None] * ab), axis=1)
