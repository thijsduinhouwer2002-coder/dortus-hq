"""Click Bind: the fast method. Weights straight from the distance between skin and bones, numpy only.

  1. Vertices at the same position count as one, only for the calculation. The mesh itself is never changed.
  2. Each bone gets line pieces to its children. A bone without children runs on until it leaves the body.
  3. The character is filled with coarse blocks. A block is inside if the surface lies in 5 of the 6 directions,
     so the mesh does not have to be closed.
  4. From all bones at once, the distance runs through the body. A vertex uses the straight line to a bone, unless the
     way through the body is much longer (a hand next to the hip).
  5. A vertex that faces a bone from the outside counts that bone as further away (an arm resting against the back).
  6. A separate part that is the only one to contain some bones (a modular arm) follows those bones and their neighbours.
  7. Soft borders between bones, small loose pieces stay rigid, smoothing along the surface.
  8. The bones of a small loose piece are joined in the rig. On a character of hard pieces, each piece follows one bone.

It raises KanNiet if the model does not fit this method; kern.py then uses the classic method.
"""
import re

import numpy as np

OOG = re.compile(r"(?i)eye(?!brow)|oog")
MAX_CELLEN = 100_000_000   # vertices x bones; above this the matrices do not fit in normal memory
MAX_BLOKJES = 40_000_000   # blocks x bones; above this the blocks get larger
NAAST = 0.015               # a bone this close to the line of another bone (share of the size) lies on the same limb
SPLEET = 10                 # steps along a last bone (each 0.4% of the size) in which it may still enter the body
STD = dict(blokjes=90, marge=6.0, zacht=0.2, extra=1.0, omweg=1.3, glad=4, sigma=0.035, klein=0.05, tak=0.15,
           buiten=3.0, eens=0.85, delen="AUTO", naad=0.5,
           samenhang=0.4, mee=0.01, wint=0.5,                                   # loose pieces and joined bones
           stukken=16, stijf=0.58, los=0.9, kleinstuk=0.45, stuk1=0.2, bal=0.2, lang=0.12, twee=0.9)  # hard pieces


class KanNiet(Exception):
    """This model does not fit the fast method."""


def _lassen(P, T, E, H):
    """One vertex per position. inv gives the new number of each original vertex."""
    s = np.round((P - P.min(axis=0)) / (H * 1e-5)).astype(np.int64)
    k = (s[:, 0] * 2000003 + s[:, 1]) * 2000003 + s[:, 2]
    _, eerste, inv = np.unique(k, return_index=True, return_inverse=True)
    inv = inv.reshape(-1)
    T, E = inv[T], inv[E]
    T = T[(T[:, 0] != T[:, 1]) & (T[:, 1] != T[:, 2]) & (T[:, 0] != T[:, 2])]
    return P[eerste], T, E[E[:, 0] != E[:, 1]], inv


def _stukken(n, e):
    """Label per vertex: which connected piece it belongs to."""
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
    return np.unique(lab, return_inverse=True)[1].reshape(-1)


def _oppervlak_monsters(P, T, stap):
    """Points on all triangles, close enough to hit every block."""
    A, B, C = P[T[:, 0]], P[T[:, 1]], P[T[:, 2]]
    lang = np.sqrt(np.maximum(np.maximum(((A - B) ** 2).sum(1), ((B - C) ** 2).sum(1)), ((A - C) ** 2).sum(1)))
    n = np.maximum(np.ceil(lang / stap).astype(int), 1)
    n = np.where(n > 3, np.exp2(np.ceil(np.log2(n))).astype(int), n)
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


def _naar_bot(P, a, b):
    """Vector from each point to the nearest point of the line piece, and how far past the end it lies (0 to ...)."""
    ab = b - a
    t = ((P - a) @ ab) / max(float(ab @ ab), 1e-20)
    return a + np.clip(t, 0, 1)[:, None] * ab - P, np.maximum(np.maximum(-t, t - 1), 0)


def _segaf(P, a, b):
    return np.linalg.norm(_naar_bot(P, a, b)[0], axis=1)


def _segaf2(P, a, b, extra):
    """Straight distance, and the same distance where sticking out past the end of the bone counts extra. Without that,
    two bones at a bent joint (heel, elbow) are equally far from the outside and chance decides."""
    q, over = _naar_bot(P, a, b)
    d2 = np.einsum("ij,ij->i", q, q)
    return np.sqrt(d2), np.sqrt(d2 + extra * over * over * float((b - a) @ (b - a)))


def _segmenten(kop, ouder, binnen, H, tak):
    """[(bone, start, end)]; binnen(points) tells whether a point lies in the body. The tails in the rig are not used:
    many importers make them up."""
    seg = []

    def tot_huid(i, r):
        """Along direction r until just before the skin. A bone may start in the gap between two loose pieces."""
        t = np.linspace(0, 0.25 * H, 60)
        in_lijf = binnen(kop[i] + t[:, None] * r)
        in_lijf[:int(in_lijf[:SPLEET].argmax())] = True
        uit = np.flatnonzero(~in_lijf[1:])
        ver = 0.8 * (t[uit[0]] if len(uit) else t[-1])
        langs = (kop - kop[i]) @ r  # a twist bone ends where the next bone of the limb starts
        naast = np.linalg.norm(kop - kop[i] - langs[:, None] * r, axis=1)
        volgend = langs[(langs > 0.01 * H) & (naast < NAAST * H)]
        return kop[i] + r * min(ver, volgend.min() if len(volgend) else ver)
    for i in range(len(kop)):
        kids = [k for k in np.flatnonzero(ouder == i) if np.linalg.norm(kop[k] - kop[i]) > 1e-4 * H]
        o = ouder[i]
        # a side branch (leg from the hips, shoulder from the chest) starts a little later: the body belongs to the trunk
        f = tak if o >= 0 and (ouder == o).sum() > 1 else 0.0
        for k in kids:
            seg.append((i, kop[i] + f * (kop[k] - kop[i]), kop[k]))
        if kids:
            continue
        s = kop[i] - kop[o] if o >= 0 else np.array([0, 0, 1.0])
        seg.append((i, kop[i], tot_huid(i, s / max(np.linalg.norm(s), 1e-12))))
    return seg


def _wegen(vol, seg, oor, cel, nb, marge):
    """Distance through the body from each block to the bones that matter there. Gives (numbers, D blocks x bones).
    A bone stops where another bone is clearly nearer."""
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
    buur = plat[idx[:, None] + stap]  # the border of the grid is always empty
    buur[buur < 0] = n
    D = np.full((n + 1, nb), np.inf, dtype=np.float32)
    mid = oor + (waar + 0.5) * cel
    for (b, a, e), q in zip(seg, bron):
        i = nr[q[:, 0], q[:, 1], q[:, 2]]
        D[i, b] = np.minimum(D[i, b], _segaf(mid[i], a, e))
    D[n] = -1  # the empty block never takes a value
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
    return nr, D[:n]


def _buren(T, E):
    """All edges in both directions, sorted by their first vertex."""
    e = np.concatenate([T[:, [0, 1]], T[:, [1, 2]], T[:, [2, 0]], E])
    n = int(e.max()) + 1 if len(e) else 1
    k = np.unique(np.concatenate([e[:, 0] * n + e[:, 1], e[:, 1] * n + e[:, 0]]))
    return np.stack([k // n, k % n], axis=1)


def _gladstrijken(W, P, e, keer, sigma):
    """Average with the neighbours on the surface. A far neighbour hardly counts, so a coarse model keeps its joints."""
    if keer <= 0 or not len(e):
        return W
    begin = np.flatnonzero(np.r_[True, e[1:, 0] != e[:-1, 0]])
    wie = e[begin, 0]
    aantal = np.diff(np.r_[begin, len(e)])
    g = np.exp(-((P[e[:, 0]] - P[e[:, 1]]) ** 2).sum(axis=1) / sigma ** 2).astype(np.float32)
    som = np.add.reduceat(g, begin)
    deel = (som / (som + aantal * 0.5))[:, None]  # at most two thirds from the neighbours
    g = g[:, None] / np.repeat(np.maximum(som, 1e-20), aantal)[:, None]
    kol = np.flatnonzero(W.max(axis=0) > 0)
    S = W[:, kol]
    for _ in range(keer):
        S[wie] = (1 - deel) * S[wie] + deel * np.add.reduceat(S[e[:, 1]] * g, begin, axis=0)
    uit = np.zeros_like(W)
    uit[:, kol] = S
    return uit


def _normalen(P, T, stuk, binnen, stap, eens):
    """Outward normal per vertex. Zero on pieces without a clear inside, such as hair and thin cloth."""
    f = np.cross(P[T[:, 1]] - P[T[:, 0]], P[T[:, 2]] - P[T[:, 0]])
    N = np.stack([sum(np.bincount(T[:, k], weights=f[:, a], minlength=len(P)) for k in range(3)) for a in range(3)], axis=1)
    N /= np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-20)
    v = binnen(P - stap * N).astype(float) - binnen(P + stap * N)
    som, tel, n = np.bincount(stuk, weights=v), np.bincount(stuk, weights=np.abs(v)), np.bincount(stuk)
    s = np.where((np.abs(som) >= eens * tel) & (tel >= 0.25 * n), np.sign(som), 0)
    return N * s[stuk][:, None]


def _los_van_eigen(af, e, stuk, telt, keer=3):
    """A hand against the hip: the bit of hip that went to the hand is not joined to the hand along the surface.
    On each separate piece, a bone keeps only the area nearest to it."""
    n, nb = af.shape
    weg = np.zeros(af.shape, dtype=bool)
    for _ in range(keer):
        lab = af.argmin(axis=1)
        d = af[np.arange(n), lab]
        geb = _stukken(n, e[lab[e[:, 0]] == lab[e[:, 1]]])
        dg = np.bincount(geb, weights=d) / np.bincount(geb) / np.sqrt(np.bincount(geb))  # near and large wins
        eerste = np.unique(geb, return_index=True)[1]
        groep = np.unique(stuk[eerste].astype(np.int64) * nb + lab[eerste], return_inverse=True)[1].reshape(-1)
        beste = np.full(groep.max() + 1, np.inf)
        np.minimum.at(beste, groep, dg)
        i = np.flatnonzero((dg > beste[groep])[geb] & telt)
        if not len(i):
            break
        weg[i, lab[i]] = True
        af[i, lab[i]] = np.inf
        yield i, weg


def _eigen_botten(P, T, stuk, groot, seg, cel, nb):
    """Share of each bone inside each large separate piece: {piece: one number per bone}."""
    uit, tstuk = {}, stuk[T[:, 0]]
    orde = np.argsort(tstuk, kind="stable")
    grens = np.searchsorted(tstuk[orde], np.arange(stuk.max() + 2))
    X = np.concatenate([a + np.linspace(0.1, 0.9, 7)[:, None] * (e - a) for _, a, e in seg])
    wie = np.repeat([b for b, _, _ in seg], 7)
    tel = np.maximum(np.bincount(wie, minlength=nb), 1)
    for s in groot:
        t = T[orde[grens[s]:grens[s + 1]]]
        if not len(t):
            continue
        p = P[np.unique(t)]
        lo, hi = p.min(axis=0), p.max(axis=0)
        k = np.flatnonzero(((X > lo) & (X < hi)).all(axis=1))
        if not len(k):
            continue
        c = max(cel, float((hi - lo).max()) / 48)
        oor = lo - 1.5 * c
        S = np.zeros(np.ceil((hi - oor) / c).astype(int) + 2, dtype=bool)
        for x in (_oppervlak_monsters(P, t, 0.8 * c)[len(P):], p):
            q = np.floor((x - oor) / c).astype(int)
            S[q[:, 0], q[:, 1], q[:, 2]] = True
        q = np.floor((X[k] - oor) / c).astype(int)
        uit[s] = np.bincount(wie[k][_vullen(S)[q[:, 0], q[:, 1], q[:, 2]]], minlength=nb) / tel
    return uit


def _wie_volgt_wat(P, T, stuk, star, seg, cel, nb, delen):
    """({separate piece: its own bones}, open clothes). Empty if the character is not built from separate parts."""
    ns = len(star)
    if ns < 2 or delen == "OFF":
        return {}, []
    inh = _eigen_botten(P, T, stuk, np.flatnonzero(~star), seg, cel, nb)
    if not inh:
        return {}, []
    X = np.stack(list(inh.values()))
    ruim = (X >= 0.5) & (X >= X.max(axis=0) - 0.2)
    eigen = {}
    for s, heeft in zip(inh, ruim):
        if heeft.any() and ruim[:, heeft].sum(axis=0).max() == 1:
            eigen[s] = heeft
    if not eigen:
        return {}, []
    opgebouwd = len(eigen) >= 3 and np.isin(stuk, list(eigen)).mean() > 0.5
    if not opgebouwd and delen != "ON":
        return {}, []
    # an open shirt or trousers holds no closed space, but the bones that nobody owns run through its box: leave it free
    X = np.stack([p for _, a, e in seg for p in a + np.linspace(0.1, 0.9, 7)[:, None] * (e - a)])
    wie = np.repeat([b for b, _, _ in seg], 7)
    kleding, wees = [], ~np.stack(list(eigen.values())).any(axis=0)
    # a belt, helmet or ear without its own bones follows the part it touches
    bron = np.flatnonzero(np.isin(stuk, list(eigen)))
    bron = bron[:: max(1, len(bron) // 3000)]
    orde = np.argsort(stuk, kind="stable")
    grens = np.searchsorted(stuk[orde], np.arange(ns + 1))
    for s in range(ns):
        if s in eigen or (s in inh and (inh[s] >= 0.5).any()):
            continue
        i = orde[grens[s]:grens[s + 1]]
        in_doos = ((X > P[i].min(axis=0)) & (X < P[i].max(axis=0))).all(axis=1)
        if (np.bincount(wie[in_doos], minlength=len(wees))[wees] >= 0.5 * np.bincount(wie, minlength=len(wees))[wees]).any():
            kleding.append(s)
            continue
        i = i[:: max(1, len(i) // 30)]
        d = ((P[i][:, None] - P[bron][None]) ** 2).sum(axis=2)
        eigen[s] = eigen[np.bincount(stuk[bron][d.argmin(axis=1)]).argmax()]
    return eigen, kleding


def _oppervlakken(P, T, n):
    """Area that belongs to each vertex."""
    a = np.linalg.norm(np.cross(P[T[:, 1]] - P[T[:, 0]], P[T[:, 2]] - P[T[:, 0]]), axis=1) / 6
    return sum(np.bincount(T[:, k], weights=a, minlength=n) for k in range(3))


def _per_stuk(P, W, stuk, ns):
    """Per loose piece: the box around it, its number of vertices and the share of each bone in its weight."""
    lo, hi = np.full((ns, 3), np.inf), np.full((ns, 3), -np.inf)
    np.minimum.at(lo, stuk, P)
    np.maximum.at(hi, stuk, P)
    S = np.zeros((ns, W.shape[1]))
    np.add.at(S, stuk, W)
    return lo, hi, np.bincount(stuk, minlength=ns), S / np.maximum(S.sum(axis=1), 1e-12)[:, None]


def _samenhang(W, P, stuk, ns, ouder, o):
    """The bones of a small loose piece should be joined in the rig. A lock of hair that hangs over the shoulder follows
    the head, and the arm next to it does not pull at it."""
    lo, hi, _n, S = _per_stuk(P, W, stuk, ns)
    H = float(np.ptp(P, axis=0).max())
    ok = np.ones(S.shape, dtype=bool)
    for s in np.flatnonzero((hi - lo).max(axis=1) < o["samenhang"] * H):
        b = np.flatnonzero(S[s] > o["mee"])
        if len(b) < 2:
            continue
        groep = {int(j): int(j) for j in b}
        for _ in b:
            for j in b:
                p = int(ouder[j])
                if p in groep:
                    groep[int(j)] = groep[p] = min(groep[int(j)], groep[p])
        som = {}
        for j, g in groep.items():
            som[g] = som.get(g, 0) + S[s, j]
        beste = max(som, key=som.get)
        if len(som) > 1 and som[beste] >= o["wint"]:
            for j, g in groep.items():
                ok[s, j] = g == beste
    V = np.where(ok[stuk], W, 0)
    t = V.sum(axis=1, keepdims=True)
    gem = np.zeros(S.shape, dtype=np.float32)
    np.add.at(gem, stuk, V)
    gem /= np.maximum(gem.sum(axis=1, keepdims=True), 1e-9)
    return np.where(t > 0.02, V / np.maximum(t, 1e-9), gem[stuk])


def _voorouders(b, ouder):
    uit, b = [], int(ouder[b])
    while b >= 0:
        uit.append(b)
        b = int(ouder[b])
    return uit


def _om_wie(inh):
    """{piece: the bones that it is wrapped around}. If a shin reaches into the foot, both pieces hold the foot bone. The
    shin is the only one around its own bone, so the foot bone is left for the foot."""
    if not inh:
        return {}
    X = np.stack(list(inh.values()))
    om = (X >= 0.5) & (X >= X.max(axis=0) - 0.2)
    for _ in range(len(om)):
        alleen = om & (om.sum(axis=0) == 1)
        nieuw = np.where(alleen.any(axis=1)[:, None], alleen, om)
        if (nieuw == om).all():
            break
        om = nieuw
    return {s: b for s, b, a in zip(inh, om, alleen) if a.any()}


def _verstijf(W, P, T, stuk, ns, seg, cel, kop, ouder, lengte, kleding, o):
    """Is the character built from hard pieces (a robot, a toy, armour plates)? Then every piece follows one bone, so it
    turns but never bends. Yes if there are enough pieces, hardly any large one, and most of each piece already hangs on
    one bone."""
    lo, hi, n, S = _per_stuk(P, W, stuk, ns)
    H = float(np.ptp(P, axis=0).max())
    deel = float((S.max(axis=1) * n).sum() / n.sum())
    klein = (hi - lo).max(axis=1) < o["kleinstuk"] * H
    mid = np.array([(x + e) / 2 for _, x, e in seg])
    wie = np.array([b for b, _, _ in seg])
    for s in np.flatnonzero(~klein):  # a wide head or hat is no skin: only a few bones run through its box
        klein[s] = len(set(wie[((mid > lo[s]) & (mid < hi[s])).all(axis=1)])) <= 3
    los = float(n[klein].sum() / n.sum())
    info = {"stijf_deel": round(deel, 3), "los": round(los, 2), "stijve_stukken": 0}
    if ns < o["stukken"] or deel < o["stijf"] or los < o["los"]:
        return W, info
    doel = S.argmax(axis=1)
    zeker = np.zeros(ns, dtype=bool)
    for s in range(ns):
        a = int(doel[s])
        b = int(np.argsort(-S[s])[1]) if S.shape[1] > 1 else a
        zeker[s] = S[s, a] + (S[s, b] if ouder[a] == b or ouder[b] == a else 0) >= o["stuk1"]
        kids = np.flatnonzero((ouder == a) & (S[s] > 0.05))
        if len(kids):  # a ball around a joint (shoulder, knee) turns with the bone below it
            r = np.linalg.norm(kop[kids] - (lo[s] + hi[s]) / 2, axis=1)
            k, maat = int(kids[r.argmin()]), float((hi[s] - lo[s]).max())
            if r.min() < o["bal"] * maat and maat < 1.2 * lengte[k]:
                doel[s] = k
    groot = np.flatnonzero((hi - lo).max(axis=1) >= o["klein"] * H)
    inh = _eigen_botten(P, T, stuk, groot, seg, cel, len(kop))
    boven = [{b, *_voorouders(b, ouder)} for b in range(len(kop))]  # every bone with the bones above it
    om = _om_wie(inh)
    for s in range(ns):
        # a belt or a collar that lies between two arms follows the trunk, not one of the arms
        a, b = np.argsort(-S[s])[:2] if S.shape[1] > 1 else (doel[s], doel[s])
        if s not in om and S[s, b] > o["twee"] * S[s, a] and a not in boven[b] and b not in boven[a]:
            stam = boven[a] & boven[b]
            if stam:
                mid = (lo[s] + hi[s]) / 2
                doel[s] = min(((float(_segaf(mid[None], x, e)[0]), k) for k, x, e in seg if k in stam))[1]
    for s, in_stuk in om.items():
        if not in_stuk[doel[s]]:
            top = [b for b in np.flatnonzero(in_stuk) if not any(in_stuk[v] for v in boven[b] - {b})]
            doel[s], zeker[s] = top[int(S[s, top].argmax())], True
        # a body around the spine and both shoulders follows the spine: go up until every bone in it hangs on one line
        while ouder[doel[s]] >= 0 and any(b not in boven[doel[s]] and doel[s] not in boven[b] for b in np.flatnonzero(in_stuk)):
            doel[s] = ouder[doel[s]]
        lang = in_stuk & (lengte > o["lang"] * H)
        if any(lang[ouder[b]] for b in np.flatnonzero(lang) if ouder[b] >= 0):  # a whole arm or leg in one piece bends
            zeker[s] = False
    zeker[kleding] = False
    i = np.flatnonzero(zeker[stuk])
    W = W.copy()
    W[i] = 0
    W[i, doel[stuk[i]]] = 1
    info["stijve_stukken"] = int(zeker.sum())
    return W, info


def _dichtstbij(A, B):
    """For each point of A the number of the nearest point of B."""
    b2 = (B ** 2).sum(axis=1)
    stap = max(1, 20_000_000 // max(len(B), 1))
    return np.concatenate([(b2 - 2 * (A[i:i + stap] @ B.T)).argmin(axis=1) for i in range(0, len(A), stap)])


def gewichten(P, T, kop, ouder, namen, E=None, **opt):
    """P: vertices in world space, T: triangles, E: edges, kop: head per bone, ouder: parent number per bone or -1.
    Gives (weights vertices x bones, info). Every vertex gets weight and the rows add up to 1.
    Loose vertices without a face do not count for the size of the character. They follow the nearest vertex with a face."""
    P, T = np.asarray(P, dtype=np.float64), np.asarray(T, dtype=np.int64).reshape(-1, 3)
    vlak = np.zeros(len(P), dtype=bool)
    vlak[T] = True
    if vlak.all() or not vlak.any():
        return _gewichten(P, T, kop, ouder, namen, E, **opt)
    nr, i = np.cumsum(vlak) - 1, np.flatnonzero(vlak)
    E = np.zeros((0, 2), dtype=np.int64) if E is None else np.asarray(E, dtype=np.int64).reshape(-1, 2)
    W0, info = _gewichten(P[i], nr[T], kop, ouder, namen, nr[E[vlak[E].all(axis=1)]], **opt)
    los = np.flatnonzero(~vlak)
    W = np.zeros((len(P), W0.shape[1]), dtype=W0.dtype)
    W[i] = W0
    W[los] = W0[_dichtstbij(np.nan_to_num(P[los]) - P[i[0]], P[i] - P[i[0]])]
    return W, dict(info, losse_punten=len(los))


def _gewichten(P, T, kop, ouder, namen, E, **opt):
    o = dict(STD, **opt)
    P0 = np.asarray(P, dtype=np.float64)
    T = np.asarray(T, dtype=np.int64).reshape(-1, 3)
    E = np.zeros((0, 2), dtype=np.int64) if E is None else np.asarray(E, dtype=np.int64).reshape(-1, 2)
    kop, ouder = np.asarray(kop, dtype=np.float64), np.asarray(ouder, dtype=np.int64)
    nb = len(kop)
    if not nb or not len(P0) or not len(T):
        raise KanNiet("the mesh has no faces")
    if not (np.isfinite(P0).all() and np.isfinite(kop).all()):
        raise KanNiet("the mesh or the rig has invalid coordinates")
    H = float(np.ptp(P0, axis=0).max())
    if H <= 1e-9:
        raise KanNiet("the mesh has no size")
    P, T, E, inv = _lassen(P0, T, E, H)
    if not len(T):
        raise KanNiet("the mesh has no faces")
    if len(P) * nb > MAX_CELLEN:
        raise KanNiet("the mesh is too large")
    oog = np.array([bool(OOG.search(n)) for n in namen])
    if oog.all():
        oog[:] = False

    # fill the body with blocks
    cel = H / o["blokjes"]
    while True:
        oor = P.min(axis=0) - 3 * cel
        maat = np.ceil((P.max(axis=0) - oor) / cel).astype(int) + 3
        S = np.zeros(maat, dtype=bool)
        q = np.floor((_oppervlak_monsters(P, T, 0.8 * cel) - oor) / cel).astype(int)
        S[q[:, 0], q[:, 1], q[:, 2]] = True
        vol = _vullen(S)
        if int(vol.sum()) * nb <= MAX_BLOKJES:
            break
        cel *= 1.25

    def binnen(X):
        q = np.floor((X - oor) / cel).astype(int)
        ok = ((q >= 0) & (q < maat)).all(axis=1)
        q = np.clip(q, 0, maat - 1)
        return ok & vol[q[:, 0], q[:, 1], q[:, 2]]
    seg = _segmenten(kop, ouder, binnen, H, o["tak"])
    lengte = np.zeros(nb)
    for b, a, e in seg:
        lengte[b] = max(lengte[b], np.linalg.norm(e - a))
    lijf = vol.copy()
    nr, D = _wegen(vol, seg, oor, cel, nb, o["marge"])

    # separate pieces
    rand = _buren(T, E)
    stuk = _stukken(len(P), rand[rand[:, 0] < rand[:, 1]])
    ns = int(stuk.max()) + 1
    lo, hi = np.full((ns, 3), np.inf), np.full((ns, 3), -np.inf)
    np.minimum.at(lo, stuk, P)
    np.maximum.at(hi, stuk, P)
    star = (hi - lo).max(axis=1) < o["klein"] * H

    # distance per vertex and bone
    vol = lijf
    N = _normalen(P, T, stuk, binnen, 2 * cel, o["eens"]) if o["buiten"] else None
    q = np.floor((P - oor) / cel).astype(int)
    G = D[nr[q[:, 0], q[:, 1], q[:, 2]]]
    recht = np.full((len(P), nb), np.inf, dtype=np.float32)
    af = recht.copy()
    buiten = np.full(af.shape, np.inf, dtype=np.float32)
    for b, a, e in seg:
        i = np.flatnonzero(np.isfinite(G[:, b]))
        d, d2 = _segaf2(P[i], a, e, o["extra"])
        if N is not None:
            c = np.einsum("ij,ij->i", _naar_bot(P[i], a, e)[0], N[i]) / np.maximum(d, 1e-9 * H)
            buiten[i, b] = np.minimum(buiten[i, b], np.maximum(c, 0))
        recht[i, b] = np.minimum(recht[i, b], d)
        af[i, b] = np.minimum(af[i, b], d2)
    af = np.where(G > o["omweg"] * recht + 2 * cel, np.maximum(G, af), af)
    if N is not None:
        af *= 1 + o["buiten"] * np.where(np.isfinite(buiten), buiten, 0)
    del recht, G, D, buiten
    af[:, oog] = np.where(star[stuk][:, None], af[:, oog], np.inf)

    # a separate part follows its own bones and, near the joint, their neighbours
    vreemd = np.zeros(af.shape, dtype=bool)
    vrij = np.ones(ns, dtype=bool)
    eigen, kleding = _wie_volgt_wat(P, T, stuk, star, seg, cel, nb, o["delen"])
    for s, heeft in eigen.items():
        vrij[s] = False
        i = np.flatnonzero(stuk == s)
        buren = np.zeros(nb, dtype=bool)
        for b in np.flatnonzero(heeft):
            if ouder[b] >= 0:
                buren[ouder[b]] = True
            buren |= ouder == b
        buren &= ~heeft
        af[np.ix_(i, np.flatnonzero(~heeft & ~buren))] = np.inf
        vreemd[np.ix_(i, np.flatnonzero(buren))] = True
        # neighbours lie outside the part, so they count in a straight line; its own bones only where the body has no way
        # to any of them. Otherwise one trouser leg would pull on the other
        zonder = i[~np.isfinite(af[np.ix_(i, np.flatnonzero(heeft))]).any(axis=1)]
        for b, a, e in seg:
            k = i if buren[b] else zonder if heeft[b] else i[:0]
            if len(k):
                af[k, b] = np.minimum(af[k, b], _segaf2(P[k], a, e, o["extra"])[1])

    def vul(i, verbod=None):
        """Straight distance for vertices that no bone reached through the body."""
        for b, a, e in seg:
            if not oog[b]:
                d = _segaf2(P[i], a, e, o["extra"])[1]
                af[i, b] = np.minimum(af[i, b], d if verbod is None else np.where(verbod[i, b], np.inf, d))
    leeg = np.flatnonzero(~np.isfinite(af).any(axis=1))
    if len(leeg):
        vul(leeg)
    for i, verbod in _los_van_eigen(af, rand, stuk, vrij[stuk]):
        vul(i, verbod)
        nog = i[~np.isfinite(af[i]).any(axis=1)]
        if len(nog):
            vul(nog)

    # Past a joint, the difference of the squares is the distance along the bone squared. So the soft border is equally
    # wide on a thin and a thick body, and only depends on the length of the bones.
    eerste = np.where(vreemd, np.inf, af).argmin(axis=1)
    L = np.clip(lengte, 0.02 * H, 0.25 * H)
    s2 = (o["zacht"] ** 2 * L[None, :] * L[eerste][:, None]).astype(np.float32)
    dmin = af[np.arange(len(P)), eerste][:, None]
    af[~np.isfinite(af)] = 1e9 * H
    W = np.exp(-np.clip((af.astype(np.float64) ** 2 - dmin.astype(np.float64) ** 2) / s2, 0, 80)).astype(np.float32)
    del af, s2
    for b in np.flatnonzero(vreemd.any(axis=0)):
        i = np.flatnonzero(vreemd[:, b])
        # the joint between this neighbour and the part: its own head, or the head of its child in the part
        d = np.linalg.norm(P[i] - kop[b], axis=1)
        for k in np.flatnonzero(ouder == b):
            d = np.where(~vreemd[i, k], np.minimum(d, np.linalg.norm(P[i] - kop[k], axis=1)), d)
        W[i, b] *= np.clip(1 - d / (o["naad"] * L[eerste[i]]), 0, 1)
    W /= W.sum(axis=1, keepdims=True)

    W = _gladstrijken(W, P, rand, o["glad"], o["sigma"] * H)
    m = star[stuk]
    if m.any():  # small loose pieces (buttons, buckles) stay rigid
        som = np.zeros((ns, nb), dtype=np.float32)
        np.add.at(som, stuk[m], W[m])
        W[m] = (som / np.maximum(som.sum(axis=1, keepdims=True), 1e-9))[stuk[m]]
    W = _samenhang(W, P, stuk, ns, ouder, o)
    W, st = _verstijf(W, P, T, stuk, ns, seg, cel, kop, ouder, lengte, kleding, o)
    W[W < 0.01] = 0
    W /= np.maximum(W.sum(axis=1, keepdims=True), 1e-9)
    if not np.isfinite(W).all() or (W.sum(axis=1) < 0.99).any():
        raise KanNiet("some vertices got no weight")
    return W[inv], {"stukken": ns, "delen": len(eigen), "blokmaat": round(float(cel), 4), **st}
