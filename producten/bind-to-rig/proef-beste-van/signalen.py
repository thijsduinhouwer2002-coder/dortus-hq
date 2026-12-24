"""E47: vijf signalen die niet het goede antwoord nodig hebben, uit de gewichten zelf. Alleen numpy, eigen code.
P punten x 3, e randen (met naden), W punten x botten, kop/staart botten x 3 (wereld), namen, H hoogte."""
import re

import numpy as np


def afstand(P, a, b):
    d = b - a
    t = np.clip(((P - a) @ d) / max(float(d @ d), 1e-12), 0, 1)
    return np.linalg.norm(P - a - t[:, None] * d, axis=1)


def afstanden(P, kop, staart):
    return np.stack([afstand(P, a, b) for a, b in zip(kop, staart)], axis=1)


def ander(n):
    """Naam van hetzelfde bot aan de andere kant."""
    for a, b in (("Left", "Right"), ("left", "right"), ("_L_", "_R_")):
        if a in n:
            return n.replace(a, b)
        if b in n:
            return n.replace(b, a)
    m = re.search(r"([._ ])([lLrR])$", n)
    return n[:m.start(2)] + dict(zip("lLrR", "rRlL"))[m[2]] if m else None


def signalen(P, e, W, D, namen, H):
    som = W.sum(1, keepdims=True)
    N = np.where(som > 1e-6, W / np.maximum(som, 1e-12), 0)
    af = D / H
    # 1 gewicht ver van het bot: hoeveel verder dan het dichtstbijzijnde bot, gewogen
    ver = float((N * (af - af.min(1, keepdims=True))).sum(1).mean())
    # 2 sprongen: verschil van alle gewichten over een rand (0 tot 1), gemiddeld van de ergste 1%
    s = 0.5 * np.abs(N[e[:, 0]] - N[e[:, 1]]).sum(1)
    k = max(len(s) // 100, 1)
    sprong = float(np.partition(s, -k)[-k:].mean())
    # 3 links en rechts: het totale gewicht van elk paar botten hoort ongeveer gelijk te zijn
    t, ix = N.sum(0), {n: i for i, n in enumerate(namen)}
    p = [(i, ix[ander(n)]) for n, i in ix.items() if ander(n) in ix and i < ix[ander(n)]]
    scheef = float(sum(abs(t[i] - t[j]) for i, j in p) / max(sum(t[i] + t[j] for i, j in p), 1e-9)) if p else 0.0
    # 4 punten zonder gewicht
    return dict(ver=ver, sprong=sprong, scheef=scheef, leeg=float((som <= 1e-6).mean()))
