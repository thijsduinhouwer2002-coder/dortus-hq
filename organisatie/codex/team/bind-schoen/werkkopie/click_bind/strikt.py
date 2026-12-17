"""Click Bind, proef "strikt" (standaard uit): lekken tussen ledematen tegengaan met de zicht-regel van
Blender's heat weighting op het origineel, en onzekere punten invullen vanuit hun buren
(idee uit Robust Skin Weights Transfer via Weight Inpainting, Abdrashitov e.a. 2023).
Op ons eigen figuur in A-pose 58 tegen 62 lekkende punten, op VRoid slechter: daarom uit."""
import numpy as np

INVUL_RONDES = 150


def invullen(W, onzeker, randen, stukken, rondes=INVUL_RONDES):
    """Onzekere punten krijgen het gemiddelde van hun buren; zekere punten liggen vast. Een stuk van het
    model zonder enig zeker punt houdt zijn eigen gewichten (daar is niets beters om uit te putten)."""
    if not onzeker.any() or len(randen) == 0:
        return W
    lab = stukken(len(W), randen)
    zeker_stuk = np.unique(lab[~onzeker])
    onzeker = onzeker & np.isin(lab, zeker_stuk)
    if not onzeker.any():
        return W
    a, b = randen[:, 0], randen[:, 1]
    doel = np.concatenate([a, b])
    bron = np.concatenate([b, a])
    houd = onzeker[doel]
    doel, bron = doel[houd], bron[houd]
    orde = np.argsort(doel, kind="stable")
    doel, bron = doel[orde], bron[orde]
    knopen, start, tel = np.unique(doel, return_index=True, return_counts=True)
    kol = np.flatnonzero(W.max(axis=0) > 0)
    S = W[:, kol].copy()
    for _ in range(rondes):
        S[knopen] = np.add.reduceat(S[bron], start, axis=0) / tel[:, None]
    W = W.copy()
    W[:, kol] = S
    return W


def zicht(punten, Wo, botten_w, boom, eps, drempel=0.5):
    """Heat-regel van Blender, op het origineel: een bot telt alleen als je het vanaf het punt kunt zien
    (de lijn naar het dichtstbijzijnde punt op het bot gaat door geen ander oppervlak). True voor punten
    waar botten die je niet kunt zien samen meer dan drempel van het gewicht hebben: daar is gewicht
    overgelekt, bijvoorbeeld van een arm die in de huid aan het lijf vastgroeide."""
    uit = np.zeros(len(punten), dtype=bool)
    tot = Wo.sum(axis=1)
    verstopt = np.zeros(len(punten), dtype=np.float32)
    rij, kol = np.nonzero(Wo > 0.05)
    for i, j in zip(rij.tolist(), kol.tolist()):
        p = punten[i]
        k, s = botten_w[j]
        ks = s - k
        t = 0.0 if ks.length_squared == 0 else max(0.0, min(1.0, (p - k).dot(ks) / ks.length_squared))
        d = k + t * ks - p
        lengte = d.length
        if lengte <= 2 * eps:
            continue
        d /= lengte
        if boom.ray_cast(p + d * eps, d, lengte - 2 * eps)[0] is not None:
            verstopt[i] += Wo[i, j]
    uit = verstopt > drempel * np.maximum(tot, 1e-8)
    return uit
