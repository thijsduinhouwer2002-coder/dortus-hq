"""M27: de maten en de beslisgrens. Alleen numpy, geen Blender, zodat het los te testen is.

De grenzen hieronder zijn vastgelegd op 23 dec 2026, voor de eerste meting. Niet aanpassen na het zien van een uitslag.
"""
import math

import numpy as np

# ---- vaste houding (graden)
ARM_OMHOOG, DIJ_VOOR, KNIE_TERUG = 65, 40, 80
# ---- grenzen per figuur
VERPLAATST = 0.02        # een punt staat fout als het meer dan 2% van de hoogte naast de plek van de maker komt
LEEG_MISLUKT = 0.01      # meer dan 1% punten zonder gewicht: deze manier is mislukt
MAKER_LEEG = 0.05        # heeft de maker zelf meer dan 5% lege punten: figuur ongeldig
VERSCHIL_FOUT = 5.0      # zoveel procentpunt minder foute punten is een echt verschil
VERSCHIL_REK = 2.0       # zoveel procent van de hoogte minder rek is een echt verschil
BRUIKBAAR_REK = 10.0     # meer extra rek dan dit: niet bruikbaar (zelfde grens als de posecontrole van Click Bind)
BRUIKBAAR_FOUT = 25.0    # meer foute punten dan dit: niet bruikbaar
# ---- grenzen over de hele lijst
DOEL = 20                # zoveel geldige figuren horen erin
MIN_GELDIG = 16          # minder: geen oordeel
DEEL_WINST = 0.60        # 12 van 20, het getal van M15
DEEL_VERLIES = 0.15      # hooguit 3 van 20
DEEL_WINST_NIEUW = 0.50  # ook op figuren waarop nooit is bijgesteld: de helft


# ------------------------------------------------------------------ houding
def draai(kop, eind, doel, graden):
    """4x4 in de wereld: draai om kop, zo dat de richting kop-eind naar doel gaat."""
    kop, eind, doel = (np.asarray(x, dtype=float) for x in (kop, eind, doel))
    d = eind - kop
    d = d / max(np.linalg.norm(d), 1e-12)
    as_ = np.cross(d, doel)
    n = np.linalg.norm(as_)
    M = np.eye(4)
    if n < 1e-6:
        return M
    x, y, z = as_ / n
    c, s = math.cos(math.radians(graden)), math.sin(math.radians(graden))
    R = np.array([[c + x * x * (1 - c), x * y * (1 - c) - z * s, x * z * (1 - c) + y * s],
                  [y * x * (1 - c) + z * s, c + y * y * (1 - c), y * z * (1 - c) - x * s],
                  [z * x * (1 - c) - y * s, z * y * (1 - c) + x * s, c + z * z * (1 - c)]])
    M[:3, :3] = R
    M[:3, 3] = kop - R @ kop
    return M


def houding(kop, staart, ouder, fig):
    """kop/staart: {bot: wereldpunt in rust}, ouder: {bot: bot of None}. Geeft {bot: 4x4}, overal dezelfde pose."""
    ouder = dict(ouder)
    ouder.update(fig.get("ouders", {}))  # IK-voeten die los aan de wortel hangen lopen mee met het onderbeen
    if fig.get("voor"):
        voor = np.array(fig["voor"], dtype=float)
    else:
        punt = kop[fig["teen"]] if fig.get("teen") else staart[fig["voet"]]
        voor = np.asarray(punt, dtype=float) - np.asarray(kop[fig["voet"]], dtype=float)
    voor[2] = 0
    if np.linalg.norm(voor) < 1e-6:
        raise ValueError("geen voorkant te bepalen uit voet en teen")
    voor = voor / np.linalg.norm(voor)
    b, o, d, k, v = (fig[x] for x in ("bovenarm", "onderarm", "dij", "knie", "voet"))
    eigen = {b: draai(kop[b], kop[o], (0, 0, 1), ARM_OMHOOG), d: draai(kop[d], kop[k], voor, DIJ_VOOR),
             k: draai(kop[k], kop[v], -voor, KNIE_TERUG)}
    M = {}

    def m(n):
        if n not in M:
            M[n] = (m(ouder[n]) if ouder.get(n) else np.eye(4)) @ eigen.get(n, np.eye(4))
        return M[n]
    for n in kop:
        m(n)
    return M


def beweeg(P, W, M):
    """Zelfde rekensom als de Armature-modifier: gewogen gemiddelde. Een punt zonder gewicht blijft staan."""
    H = np.concatenate([P, np.ones((len(P), 1))], axis=1)
    Q = np.zeros_like(P)
    for j in np.flatnonzero(W.max(axis=0, initial=0) > 0):
        Q += W[:, j:j + 1] * (H @ M[j].T)[:, :3]
    s = W.sum(axis=1, keepdims=True)
    return np.where(s > 1e-6, Q / np.maximum(s, 1e-12), P)


# ------------------------------------------------------------------ meten
def naden(P, hoogte):
    """Punten die in rust op dezelfde plek liggen horen bij elkaar te blijven: anders gaat een naad open."""
    sleutel = np.round(P / (hoogte * 1e-5)).astype(np.int64)
    orde = np.lexsort(sleutel.T)
    s = sleutel[orde]
    zelfde = (s[1:] == s[:-1]).all(axis=1)
    return np.stack([orde[:-1][zelfde], orde[1:][zelfde]], axis=1)


def _norm(W):
    s = W.sum(axis=1, keepdims=True)
    return np.where(s > 1e-6, W / np.maximum(s, 1e-12), 0)


def meet(P, randen, W_maker, W, M, hoogte):
    """P: alle punten, randen: mesh-randen plus naden, W: punten x botten, M: matrix per bot."""
    telt = W_maker.sum(axis=1) > 1e-6
    Qm, Q = beweeg(P, W_maker, M), beweeg(P, W, M)
    af = np.linalg.norm(Q - Qm, axis=1) / hoogte
    beweegt = telt & (np.linalg.norm(Qm - P, axis=1) / hoogte > VERPLAATST)
    fout = telt & (af > VERPLAATST)
    r = randen[telt[randen].all(axis=1)] if len(randen) else np.zeros((0, 2), dtype=np.int64)
    lengte = lambda X: np.linalg.norm(X[r[:, 0]] - X[r[:, 1]], axis=1) / hoogte  # noqa: E731
    l0, lm, lr = lengte(P), lengte(Qm), lengte(Q)
    A, B = _norm(W_maker)[telt], _norm(W)[telt]
    leeg = telt & (W.sum(axis=1) <= 1e-6)
    return {"leeg": int(leeg.sum()), "leeg_deel": round(float(leeg.sum() / max(telt.sum(), 1)), 5),
            "fout_pct": round(100 * float(fout.sum() / max(beweegt.sum(), 1)), 2),
            "rek_max_pct": round(100 * float((lr - l0).max(initial=0)), 2),
            "rek_extra_pct": round(100 * float((lr - np.maximum(l0, lm)).max(initial=0)), 2),
            "afwijking_gem_pct": round(100 * float(af[telt].mean()), 3),
            "afwijking_max_pct": round(100 * float(af[telt].max(initial=0)), 2),
            # zelfde maten als de meting van Adaptive Auto Skinning (pp en tv); tellen niet mee voor winst
            "pp": round(100 * float(((A.argmax(1) == B.argmax(1)) & (B.sum(1) > 0)).mean()), 1),
            "tv": round(100 * float((1 - 0.5 * np.abs(A - B).sum(axis=1)).mean()), 1)}


# ------------------------------------------------------------------ oordeel per figuur
def mislukt(r):
    return bool(r.get("geweigerd")) or r.get("leeg_deel", 1.0) > LEEG_MISLUKT


def vergelijk(a, b):
    """1: a beter, -1: b beter, 0: gelijk. Eerst foute punten, dan pas rek (wie stilstaat rekt niet)."""
    ma, mb = mislukt(a), mislukt(b)
    if ma or mb:
        return 0 if ma and mb else (-1 if ma else 1)
    for sleutel, grens in (("fout_pct", VERSCHIL_FOUT), ("rek_extra_pct", VERSCHIL_REK)):
        d = b[sleutel] - a[sleutel]
        if abs(d) >= grens:
            return 1 if d > 0 else -1
    return 0


def bruikbaar(r):
    return not mislukt(r) and r["rek_extra_pct"] <= BRUIKBAAR_REK and r["fout_pct"] <= BRUIKBAAR_FOUT


GRATIS = ("automatisch", "splitsen", "surface_heat")


def beste_gratis(routes):
    """De klant kiest zelf de beste gratis uitkomst, dus wij vergelijken met de beste, niet met de zwakste."""
    namen = [n for n in GRATIS if n in routes]
    beste = namen[0]
    for n in namen[1:]:
        if vergelijk(routes[n], routes[beste]) > 0:
            beste = n
    return beste


def oordeel_figuur(routes):
    """Geeft (WINST/GELIJK/VERLIES, naam van de beste gratis manier)."""
    vrij = beste_gratis(routes)
    v = vergelijk(routes["click_bind"], routes[vrij])
    if v > 0 and not bruikbaar(routes["click_bind"]):
        v = 0  # beter dan niets, maar niet bruikbaar: geen winst
    return {1: "WINST", 0: "GELIJK", -1: "VERLIES"}[v], vrij


def oordeel_lijst(rijen):
    """rijen: [(groep 'bekend' of 'nieuw', uitslag)], alleen geldige figuren."""
    n = len(rijen)
    nieuw = [u for g, u in rijen if g == "nieuw"]
    w, v = (sum(u == x for _, u in rijen) for x in ("WINST", "VERLIES"))
    wn = sum(u == "WINST" for u in nieuw)
    telling = f"{w} winst, {n - w - v} gelijk, {v} verlies van {n}; nieuw: {wn} winst van {len(nieuw)}"
    if n < MIN_GELDIG or not nieuw:
        return "GEEN OORDEEL", telling
    goed = w >= DEEL_WINST * n - 1e-9 and v <= DEEL_VERLIES * n + 1e-9 and wn >= DEEL_WINST_NIEUW * len(nieuw) - 1e-9
    return ("DOORGAAN" if goed else "STOPPEN"), telling
