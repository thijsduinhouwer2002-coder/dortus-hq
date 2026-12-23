"""Proef: een snelle rekenkern voor botgewichten. Alleen numpy, geen Blender, eigen idee en eigen code.

Hoe het werkt:
  1. Elk bot krijgt lijnstukken naar zijn kinderen (een heup dus drie, geen losse staart). Een eindbot loopt door in de
     richting van zijn ouder tot het lijf ophoudt.
  2. Het figuur wordt grof in blokjes gevuld. Een blokje is binnen als het in 5 van de 6 richtingen tegen het oppervlak
     stuit; het model hoeft dus niet dicht te zijn.
  3. Vanaf alle botten tegelijk loopt de afstand door het lijf. Een bot stopt zodra een ander bot ergens duidelijk
     dichterbij is; dat scheelt bijna al het rekenwerk en verandert de uitkomst niet.
  4. Per punt telt de rechte afstand tot het bot, behalve als de weg door het lijf veel langer is (hand naast heup).
  5. Een los stuk dat als enige bepaalde botten bevat (arm van een KayKit-figuur) volgt alleen die botten en hun buren.
  6. Zachte grens tussen botten, even breed bij dun en dik, kleine losse stukjes star, gladstrijken, 4 botten.
"""
import re

import numpy as np

STUUR = re.compile(r"(?i:(^|[^a-z])(ik|ctrl|control|pole|target|mch|root|socket|(hand)?slot[lr]?|prop|weapon|attach|holder)([^a-z]|$))|[a-z]IK|(?i:pole.?target)")
OOG = re.compile(r"(?i)eye(?!brow)|oog")
STD = dict(blokjes=90, marge=6.0, zacht=0.2, extra=1.0, omweg=1.3, glad=4, sigma=0.035, klein=0.05, tak=0.15, keten=0.0,
           zij=1.0, delen=True, volgen=True, poort=True, los=True, naad=0.5)


def _lassen(P, T, H):
    s = np.round((P - P.min(axis=0)) / (H * 1e-5)).astype(np.int64)
    k = (s[:, 0] * 2000003 + s[:, 1]) * 2000003 + s[:, 2]
    _, eerste, inv = np.unique(k, return_index=True, return_inverse=True)
    T = inv[T]
    T = T[(T[:, 0] != T[:, 1]) & (T[:, 1] != T[:, 2]) & (T[:, 0] != T[:, 2])]
    return P[eerste], T, inv


def _stukken(n, e):
    """Label per punt: samenhangend stuk."""
    lab = np.arange(n)
    while len(e):
        a, b = lab[e[:, 0]], lab[e[:, 1]]
        if (a == b).all():
            break
        lo, hi = np.minimum(a, b), np.maximum(a, b)
        np.minimum.at(lab, hi, lo)
        while True:
            l2 = lab[lab]
            if (l2 == lab).all():
                break
            lab = l2
    return np.unique(lab, return_inverse=True)[1]


def _oppervlak_monsters(P, T, stap):
    """Punten op alle driehoeken, dicht genoeg om geen blokje over te slaan."""
    A, B, C = P[T[:, 0]], P[T[:, 1]], P[T[:, 2]]
    lang = np.sqrt(np.maximum(np.maximum(((A - B) ** 2).sum(1), ((B - C) ** 2).sum(1)), ((A - C) ** 2).sum(1)))
    n = np.maximum(np.ceil(lang / stap).astype(int), 1)
    n = np.where(n > 3, np.exp2(np.ceil(np.log2(n))).astype(int), n)  # weinig verschillende roosters
    uit = [P]
    for k in np.unique(n):
        if k == 1:
            continue
        i, j = np.meshgrid(np.arange(k + 1), np.arange(k + 1), indexing="ij")
        m = i + j <= k
        u, v = (i[m] / k)[None, :, None], (j[m] / k)[None, :, None]
        s = n == k
        uit.append((A[s][:, None] * (1 - u - v) + B[s][:, None] * u + C[s][:, None] * v).reshape(-1, 3))
    return np.concatenate(uit)


def _vullen(S):
    tel = np.zeros(S.shape, dtype=np.int8)
    for ax in range(3):
        tel += np.logical_or.accumulate(S, axis=ax)
        tel += np.flip(np.logical_or.accumulate(np.flip(S, ax), axis=ax), ax)
    return S | (tel >= 5)


def _segaf(P, a, b):
    ab = b - a
    t = np.clip(((P - a) @ ab) / max(float(ab @ ab), 1e-20), 0, 1)
    return np.linalg.norm(P - a - t[:, None] * ab, axis=1)


def _segaf2(P, a, b, extra):
    """Rechte afstand, en dezelfde afstand waarbij uitsteken voorbij het eind van het bot zwaarder telt. Zonder dat laatste
    zijn twee botten bij een geknikt gewricht (hiel, elleboog) aan de buitenkant precies even ver en wint er een bij toeval."""
    ab = b - a
    L2 = max(float(ab @ ab), 1e-20)
    t = ((P - a) @ ab) / L2
    over = np.maximum(np.maximum(-t, t - 1), 0)
    q = P - a - np.clip(t, 0, 1)[:, None] * ab
    d2 = np.einsum("ij,ij->i", q, q)
    return np.sqrt(d2), np.sqrt(d2 + extra * over * over * L2)


def overslaan(kop, ouder, namen):
    """Stuurbotten en wortels op de vloer dragen geen huid."""
    weg = np.array([bool(STUUR.search(n)) for n in namen])
    z = kop[:, 2]
    lo, h = z[~weg].min(), max(np.ptp(z[~weg]), 1e-9)
    for i in np.argsort([_diepte(ouder, i) for i in range(len(ouder))]):
        if (ouder[i] < 0 or weg[ouder[i]]) and z[i] < lo + 0.1 * h and (ouder == i).any():
            weg[i] = True
    return weg


def _diepte(ouder, i):
    d = 0
    while ouder[i] >= 0:
        i, d = ouder[i], d + 1
    return d


def _segmenten(kop, ouder, weg, binnen, H, tak, keten, zij):
    """[(bot, begin, eind)]; binnen(punten) zegt of een punt in het lijf ligt."""
    seg = []
    for i in range(len(kop)):
        if weg[i]:
            continue
        kids = [k for k in np.flatnonzero(ouder == i) if not weg[k] and np.linalg.norm(kop[k] - kop[i]) > 1e-4 * H]
        o = ouder[i]
        # een zijtak (been uit heup, schouder uit borst) begint iets later: het lijf hoort bij de stam
        broers = [k for k in np.flatnonzero(ouder == o) if not weg[k]] if o >= 0 else []
        f = tak if len(broers) > 1 else keten
        # het kind dat het rechtst doorloopt krijgt het hele stuk, een zijtak maar een deel
        recht = kop[i] - kop[o] if o >= 0 else np.array([0, 0, 1.0])
        cos = [float(recht @ (kop[k] - kop[i])) / max(np.linalg.norm(kop[k] - kop[i]), 1e-12) for k in kids]
        for k, c in zip(kids, cos):
            g = 1.0 if c == max(cos) else zij
            if g > 0:
                seg.append((i, kop[i] + f * (kop[k] - kop[i]), kop[i] + max(g, f) * (kop[k] - kop[i])))
        if kids:
            continue
        d = kop[i] - kop[o] if o >= 0 and not weg[o] else np.array([0, 0, 1e-3 * H])
        lengte = np.linalg.norm(d)
        r = d / max(lengte, 1e-12)
        t = np.linspace(0, 0.25 * H, 60)
        b = binnen(kop[i] + t[:, None] * r)
        uit = np.flatnonzero(~b[1:])
        ver = t[uit[0]] if len(uit) else t[-1]
        seg.append((i, kop[i], kop[i] + r * max(0.8 * ver, 0.0)))
    return seg


def _wegen(vol, seg, oor, cel, nb, marge):
    """Afstand door het lijf van elk blokje tot de botten die daar meetellen. Geeft (nummers, D blokje x bot)."""
    nr = np.full(vol.shape, -1, dtype=np.int32)
    bron = []
    for b, a, e in seg:
        n = int(np.linalg.norm(e - a) / (0.5 * cel)) + 2
        q = np.floor((a + np.linspace(0, 1, n)[:, None] * (e - a) - oor) / cel).astype(int)
        q = np.unique(np.clip(q, 1, np.array(vol.shape) - 2), axis=0)
        vol[q[:, 0], q[:, 1], q[:, 2]] = True
        bron.append(q)
    waar = np.argwhere(vol)
    n = len(waar)
    nr[vol] = np.arange(n)
    r = np.array([(x, y, z) for x in (-1, 0, 1) for y in (-1, 0, 1) for z in (-1, 0, 1) if (x, y, z) != (0, 0, 0)])
    L = (np.linalg.norm(r, axis=1) * cel).astype(np.float32)
    plat = nr.ravel()
    stap = r @ np.array([vol.shape[1] * vol.shape[2], vol.shape[2], 1])
    idx = np.flatnonzero(vol.ravel())
    buur = plat[idx[:, None] + stap]  # rand van het rooster is altijd leeg
    buur[buur < 0] = n
    D = np.full((n + 1, nb), np.inf, dtype=np.float32)
    mid = oor + (waar + 0.5) * cel
    for (b, a, e), q in zip(seg, bron):
        i = nr[q[:, 0], q[:, 1], q[:, 2]]
        D[i, b] = np.minimum(D[i, b], _segaf(mid[i], a, e))
    D[n] = -1  # het lege vak neemt nooit iets aan
    dmin = D.min(axis=1)
    vlak = D.ravel()
    front = np.flatnonzero(np.isfinite(vlak[: n * nb]))
    m = marge * cel
    while len(front):
        fv, fb = np.divmod(front, nb)
        fd = vlak[front]
        ok = fd <= dmin[fv] + m
        fv, fb, fd = fv[ok], fb[ok], fd[ok]
        doel = (buur[fv].astype(np.int64) * nb + fb[:, None]).ravel()
        nd = (fd[:, None] + L).ravel()
        ok = nd < vlak[doel] - 1e-3 * cel
        doel, nd = doel[ok], nd[ok]
        ok = nd <= dmin[doel // nb] + m
        doel, nd = doel[ok], nd[ok]
        np.minimum.at(vlak, doel, nd)
        np.minimum.at(dmin, doel // nb, nd)
        front = np.unique(doel)
    return nr, D[:n], mid


def _randen(T):
    e = np.concatenate([T[:, [0, 1]], T[:, [1, 2]], T[:, [2, 0]]])
    n = int(T.max()) + 1 if len(T) else 1
    k = np.unique(np.concatenate([e[:, 0] * n + e[:, 1], e[:, 1] * n + e[:, 0]]))
    return np.stack([k // n, k % n], axis=1)


def _gladstrijken(W, P, e, keer, sigma):
    """Gemiddelde met de buren op het oppervlak. Een verre buur telt nauwelijks, dus een grof model wordt geen brij."""
    if not keer or not len(e):
        return W
    begin = np.flatnonzero(np.r_[True, e[1:, 0] != e[:-1, 0]])
    wie = e[begin, 0]
    g = np.exp(-((P[e[:, 0]] - P[e[:, 1]]) ** 2).sum(axis=1) / sigma ** 2).astype(np.float32)
    som = np.add.reduceat(g, begin)
    deel = (som / (som + np.diff(np.r_[begin, len(e)]).clip(1) * 0.5))[:, None]  # hoogstens twee derde van de buren
    g = g[:, None] / np.repeat(np.maximum(som, 1e-20), np.diff(np.r_[begin, len(e)]))[:, None]
    kol = np.flatnonzero(W.max(axis=0) > 0)
    S = W[:, kol]
    for _ in range(keer):
        S[wie] = (1 - deel) * S[wie] + deel * np.add.reduceat(S[e[:, 1]] * g, begin, axis=0)
    uit = np.zeros_like(W)
    uit[:, kol] = S
    return uit


def _los_van_eigen(af, e, stuk, telt, keer=3):
    """Een hand tegen de heup: het stukje heup dat de hand kreeg, hangt langs het oppervlak niet aan de hand vast.
    Per los stuk houdt een bot alleen het gebied dat het dichtst bij het bot ligt."""
    n, nb = af.shape
    weg = np.zeros(af.shape, dtype=bool)
    for _ in range(keer):
        lab = af.argmin(axis=1)
        d = af[np.arange(n), lab]
        geb = _stukken(n, e[lab[e[:, 0]] == lab[e[:, 1]]])
        ng = geb.max() + 1
        dg = np.bincount(geb, weights=d) / np.bincount(geb) / np.sqrt(np.bincount(geb))  # dichtbij en groot wint
        eerste = np.unique(geb, return_index=True)[1]
        groep = np.unique(stuk[eerste].astype(np.int64) * nb + lab[eerste], return_inverse=True)[1]
        beste = np.full(groep.max() + 1, np.inf)
        np.minimum.at(beste, groep, dg)
        fout = (dg > beste[groep])[geb] & telt
        if not fout.any():
            break
        i = np.flatnonzero(fout)
        weg[i, lab[i]] = True
        af[i, lab[i]] = np.inf
        yield i, weg


def _eigen_botten(P, T, stuk, groot, seg, cel, nb):
    """Deel van elk bot dat binnen elk groot los stuk ligt: {stuk: rij met een getal per bot}."""
    uit, tstuk = {}, stuk[T[:, 0]]
    orde = np.argsort(tstuk, kind="stable")
    grens = np.searchsorted(tstuk[orde], np.arange(stuk.max() + 2))
    X = np.concatenate([a + np.linspace(0.1, 0.9, 7)[:, None] * (e - a) for _, a, e in seg])
    wie = np.repeat([b for b, _, _ in seg], 7)
    tel = np.maximum(np.bincount(wie, minlength=nb), 1)
    for s in groot:
        t = T[orde[grens[s]:grens[s + 1]]]
        p = P[np.unique(t)]
        lo, hi = p.min(axis=0), p.max(axis=0)
        k = np.flatnonzero(((X > lo) & (X < hi)).all(axis=1))
        if not len(k):
            continue
        c = max(cel, float((hi - lo).max()) / 48)
        oor = lo - 1.5 * c
        S = np.zeros(np.ceil((hi - oor) / c).astype(int) + 2, dtype=bool)
        q = np.floor((_oppervlak_monsters(P, t, 0.8 * c)[len(P):] - oor) / c).astype(int)
        S[q[:, 0], q[:, 1], q[:, 2]] = True
        q = np.floor((p - oor) / c).astype(int)
        S[q[:, 0], q[:, 1], q[:, 2]] = True
        q = np.floor((X[k] - oor) / c).astype(int)
        in_ = _vullen(S)[q[:, 0], q[:, 1], q[:, 2]]
        uit[s] = np.bincount(wie[k][in_], minlength=nb) / tel
    return uit


def bind(P, T, kop, ouder, namen, **opt):
    o = dict(STD, **opt)
    P0 = np.asarray(P, dtype=np.float64)
    H = float(np.ptp(P0, axis=0).max())
    P, T, inv = _lassen(P0, T, H)
    kop = np.asarray(kop, dtype=np.float64)
    nb = len(kop)
    weg = overslaan(kop, ouder, namen)
    oog = np.array([bool(OOG.search(n)) for n in namen])

    # vullen
    cel = H / o["blokjes"]
    oor = P.min(axis=0) - 3 * cel
    maat = np.ceil((P.max(axis=0) - oor) / cel).astype(int) + 3
    S = np.zeros(maat, dtype=bool)
    q = np.floor((_oppervlak_monsters(P, T, 0.8 * cel) - oor) / cel).astype(int)
    S[q[:, 0], q[:, 1], q[:, 2]] = True
    vol = _vullen(S)

    def binnen(X):
        q = np.floor((X - oor) / cel).astype(int)
        ok = ((q >= 0) & (q < maat)).all(axis=1)
        q = np.clip(q, 0, maat - 1)
        return ok & vol[q[:, 0], q[:, 1], q[:, 2]]
    seg = _segmenten(kop, ouder, weg, binnen, H, o["tak"], o["keten"], o["zij"])
    lengte = np.zeros(nb)
    for b, a, e in seg:
        lengte[b] = max(lengte[b], np.linalg.norm(e - a))
    nr, D, mid = _wegen(vol, seg, oor, cel, nb, o["marge"])

    # losse stukken
    stuk = _stukken(len(P), np.concatenate([T[:, :2], T[:, 1:]]))
    ns = stuk.max() + 1
    lo, hi = np.full((ns, 3), np.inf), np.full((ns, 3), -np.inf)
    np.minimum.at(lo, stuk, P)
    np.maximum.at(hi, stuk, P)
    star = (hi - lo).max(axis=1) < o["klein"] * H

    # per punt de afstand
    q = np.floor((P - oor) / cel).astype(int)
    G = D[nr[q[:, 0], q[:, 1], q[:, 2]]]
    E = np.full((len(P), nb), np.inf, dtype=np.float32)
    af = E.copy()
    for b, a, e in seg:
        i = np.flatnonzero(np.isfinite(G[:, b]))
        d, d2 = _segaf2(P[i], a, e, o["extra"])
        E[i, b] = np.minimum(E[i, b], d)
        af[i, b] = np.minimum(af[i, b], d2)
    af = np.where(G > o["omweg"] * E + 2 * cel, np.maximum(G, af), af)
    af[:, oog] = np.where(star[stuk][:, None], af[:, oog], np.inf)

    # een groot los stuk dat als enige bepaalde botten bevat, volgt alleen die botten en, bij het gewricht, hun buren
    vreemd = np.zeros(af.shape, dtype=bool)
    vrij = np.ones(ns, dtype=bool)
    if ns > 1 and o["delen"]:
        inh = _eigen_botten(P, T, stuk, np.flatnonzero(~star), seg, cel, nb)
        eigen = {}
        if inh:
            X = np.stack(list(inh.values()))
            for s, x in inh.items():
                heeft = (x >= 0.5) & (x >= X.max(axis=0) - 0.2)
                if heeft.any() and not ((X >= 0.5) & (X >= X.max(axis=0) - 0.2))[:, heeft].sum(axis=0).max() > 1:
                    eigen[s] = heeft
        deel = np.isin(stuk, list(eigen)).mean() if eigen else 0.0
        if len(eigen) >= 3 and deel > 0.5 and o["volgen"]:  # opgebouwd uit losse delen: riem, helm en oor volgen het deel dat ze raken
            bron = np.flatnonzero(np.isin(stuk, list(eigen)))
            bron = bron[:: max(1, len(bron) // 3000)]
            for s in range(ns):
                if s in eigen or (s in inh and (inh[s] >= 0.5).any()):
                    continue
                i = np.flatnonzero(stuk == s)
                i = i[:: max(1, len(i) // 30)]
                d = ((P[i][:, None] - P[bron][None]) ** 2).sum(axis=2)
                eigen[s] = eigen[np.bincount(stuk[bron][d.argmin(axis=1)]).argmax()]
        if o["poort"] and not (len(eigen) >= 3 and deel > 0.5):
            eigen = {}
        for s, heeft in eigen.items():
            vrij[s] = False
            i = np.flatnonzero(stuk == s)
            buren = np.zeros(nb, dtype=bool)
            for b in np.flatnonzero(heeft):
                if ouder[b] >= 0:
                    buren[ouder[b]] = True
                buren |= ouder == b
            buren &= ~heeft & ~weg
            af[np.ix_(i, np.flatnonzero(~heeft & ~buren))] = np.inf
            vreemd[np.ix_(i, np.flatnonzero(buren))] = True
            for b, a, e in seg:
                if heeft[b] or buren[b]:
                    af[i, b] = np.minimum(af[i, b], _segaf2(P[i], a, e, o["extra"])[1])

    def vul(i, verbod=None):
        for b, a, e in seg:
            if not oog[b]:
                d = _segaf2(P[i], a, e, o["extra"])[1]
                af[i, b] = np.minimum(af[i, b], d if verbod is None else np.where(verbod[i, b], np.inf, d))
    leeg = np.flatnonzero(~np.isfinite(af).any(axis=1))
    if len(leeg):
        vul(leeg)
    rand = _randen(T)
    if o["los"]:
        for i, verbod in _los_van_eigen(af, rand, stuk, vrij[stuk]):
            vul(i, verbod)
            nog = i[~np.isfinite(af[i]).any(axis=1)]
            if len(nog):
                vul(nog)

    # Pythagoras: voorbij een gewricht is het verschil van de kwadraten precies de afstand langs het bot in het kwadraat.
    # De overgang is dus even breed bij een dun en een dik lijf, en hangt alleen af van de lengte van de botten.
    eerste = np.where(vreemd, np.inf, af).argmin(axis=1)
    L = np.clip(lengte, 0.02 * H, 0.25 * H)
    s2 = (o["zacht"] ** 2 * L[None, :] * L[eerste][:, None]).astype(np.float32)
    dmin = af[np.arange(len(P)), eerste][:, None]
    af[~np.isfinite(af)] = 1e9
    W = np.exp(-np.clip((af.astype(np.float64) ** 2 - dmin.astype(np.float64) ** 2) / s2, 0, 80)).astype(np.float32)
    for b in np.flatnonzero(vreemd.any(axis=0)):
        i = np.flatnonzero(vreemd[:, b])
        # het gewricht waarmee dit vreemde bot aan het deel vastzit: zijn eigen kop, of die van zijn kind in het deel
        d = np.linalg.norm(P[i] - kop[b], axis=1)
        kids = np.flatnonzero(ouder == b)
        for k in kids:
            m = vreemd[i, b] & ~vreemd[i, k]
            d = np.where(m, np.minimum(d, np.linalg.norm(P[i] - kop[k], axis=1)), d)
        W[i, b] *= np.clip(1 - d / (o["naad"] * L[eerste[i]]), 0, 1)
    W /= W.sum(axis=1, keepdims=True)

    W = _gladstrijken(W, P, rand, o["glad"], o["sigma"] * H)
    m = star[stuk]
    if m.any():  # kleine losse stukjes blijven star
        som = np.zeros((ns, nb), dtype=np.float32)
        np.add.at(som, stuk[m], W[m])
        W[m] = (som / np.maximum(som.sum(axis=1, keepdims=True), 1e-9))[stuk[m]]
    if nb > 4:
        g = -np.partition(-W, 3, axis=1)[:, 3:4]
        W[W < g] = 0
    W[W < 0.01] = 0
    W /= np.maximum(W.sum(axis=1, keepdims=True), 1e-9)
    return W[inv], {"blokjes": int(len(D)), "stukken": int(ns)}
