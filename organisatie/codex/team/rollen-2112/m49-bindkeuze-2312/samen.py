"""M49: twee bindingen samenvoegen. Alleen numpy, dus te testen zonder Blender.

W0 = Click Bind 0.2.3 zoals het nu is (Global en Position doen mee), W1 = dezelfde binding zonder die twee (M22, "na").
  1. poort: hangen de punten onder de enkel in W0 gemiddeld voor minstens POORT aan de vloerbotten? Zo nee: W0 blijft.
  2. rok = elk los eiland dat de benen onder het kruis overbrugt: W0, met het vloergewicht op de heup. Zo ook losse
     eilanden die helemaal boven die grens liggen (strik, bloes, haar): daar verandert niets.
  3. al het andere (huid, kousen, schoenen): W1.
  4. onder de knie: geen gewicht van het andere been (bij VRoid D raken de zolen elkaar in de grove huid).
Rok en been zijn losse eilanden, dus er loopt geen rand van W0 naar W1. Daar ging schoen-kort (17 dec) op stuk.
"""
import numpy as np

POORT = 0.05      # gemiddeld vloergewicht onder de enkel
GRENS = 0.75      # overbrugt het midden lager dan dit deel van knie naar heup: rok


def eilanden(R, F, stuk, hoogte):
    """Label per punt; punten op dezelfde plek binnen een object horen bij elkaar. F = driehoeken, stuk = objectnummer."""
    sleutel = np.c_[np.round(R / (1e-5 * hoogte)).astype(np.int64), stuk]
    _, inv = np.unique(sleutel, axis=0, return_inverse=True)
    inv = inv.reshape(-1)
    G = inv[F]
    a, b = np.r_[G[:, 0], G[:, 1]], np.r_[G[:, 1], G[:, 2]]
    lab = np.arange(inv.max() + 1)
    while True:
        oud = lab.copy()
        np.minimum.at(lab, a, lab[b])
        np.minimum.at(lab, b, lab[a])
        lab = lab[lab]
        if (lab == oud).all():
            return lab[inv]


def rokpunten(R, E, lab, zij, z_knie, z_heup, hoogte):
    """zij = afstand tot het middenvlak (+ = been a). Geeft (rok, hoog): punten op een eiland dat onder het kruis
    oversteekt, en punten op een eiland dat helemaal boven die grens ligt."""
    grens = z_knie + GRENS * (z_heup - z_knie)
    eps = 1e-3 * hoogte
    s, z = zij[E], R[:, 2][E]
    over = (s.min(axis=1) < eps) & (s.max(axis=1) > -eps) & (z.min(axis=1) < grens)
    laagste = np.full(lab.max() + 1, np.inf)
    np.minimum.at(laagste, lab, R[:, 2])
    return np.isin(lab, np.unique(lab[E[over, 0]])), laagste[lab] >= grens


def voeg_samen(W0, W1, R, zij, houd, z, kol):
    """houd = rok of hoog. z: {'enkel','knie'}; kol: {'vloer': [..], 'heup': j, 'a': {'boom': [..], 'knie': j, 'voet': j}, 'b': idem}."""
    onder = (R[:, 2] < z["enkel"]) & ~houd
    vloer = float(W0[onder][:, kol["vloer"]].sum(axis=1).mean()) if onder.any() and kol["vloer"] else 0.0
    info = {"vloer_onder_enkel": round(vloer, 4), "poort": vloer >= POORT, "punten_W0": int(houd.sum()), "ander_been": 0}
    if not info["poort"]:
        return W0.copy(), info
    W = W1.copy()
    Wr = W0[houd].copy()
    Wr[:, kol["heup"]] += Wr[:, kol["vloer"]].sum(axis=1)
    Wr[:, kol["vloer"]] = 0
    W[houd] = Wr
    laag = (R[:, 2] < z["knie"]) & ~houd
    for ik, ander, teken in (("a", "b", 1), ("b", "a", -1)):
        sel = np.flatnonzero(laag & (zij * teken > 0))
        weg = W[np.ix_(sel, kol[ander]["boom"])].sum(axis=1)
        info["ander_been"] += int((weg > 0.01).sum())
        W[np.ix_(sel, kol[ander]["boom"])] = 0
        doel = np.where(R[sel, 2] < z["enkel"], kol[ik]["voet"], kol[ik]["knie"])
        W[sel, doel] += weg
    return W, info
