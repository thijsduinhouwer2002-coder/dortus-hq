"""Lees binaire STL's per uitgepakte kit. Geen reparatie of schrijfactie."""
import argparse
import hashlib
from pathlib import Path

import numpy as np


def randen(f):
    a, b = f.ravel(), np.roll(f, -1, axis=1).ravel()
    k = (np.minimum(a, b) << 32) | np.maximum(a, b)
    _, aantal = np.unique(k, return_counts=True)
    return int((aantal == 1).sum()), int((aantal > 2).sum())


def restpunten(punten, vlakken):
    """Meet de overgebleven driehoeken rechtstreeks in STL-eenheden."""
    lijnen = np.concatenate([vlakken[:, [a, b, c]] for a, b, c in
                             [(0, 1, 2), (1, 2, 0), (2, 0, 1)]])
    a, b, c = lijnen.T
    sleutel = (np.minimum(a, b) << 32) | np.maximum(a, b)
    volgorde = np.argsort(sleutel)
    _, start, aantal = np.unique(sleutel[volgorde], return_index=True, return_counts=True)
    for j in np.flatnonzero(aantal > 2):
        ids = volgorde[start[j]:start[j] + aantal[j]]
        u, v = punten[[a[ids[0]], b[ids[0]]]].astype(float)
        lengte = np.linalg.norm(u - v)
        derde = punten[c[ids]].astype(float)
        hoogtes = np.linalg.norm(np.cross(derde - u, v - u), axis=1) / lengte
        yield dict(midden=((u + v) / 2).round(6).tolist(), lengte=round(float(lengte), 8),
                   vlakken=len(ids), heen=int((a[ids] < b[ids]).sum()),
                   hoogtes=np.sort(hoogtes).round(8).tolist(), derde=derde.round(6).tolist())


def controle(pad, details=False):
    data = pad.read_bytes()
    n = int.from_bytes(data[80:84], "little")
    if not n or len(data) != 84 + 50 * n:
        raise ValueError(f"Geen volledige binaire STL: {pad.name}")
    xyz = np.ndarray((n, 3, 3), "<f4", data, 84 + 12, (50, 12, 4)).copy()
    if not np.isfinite(xyz).all():
        raise ValueError("Niet-eindige coördinaat")
    xyz[xyz == 0] = 0  # normaliseer het teken van nul
    punten, ids = np.unique(xyz.view("V12"), return_inverse=True)
    f = ids.astype(np.uint64).reshape(n, 3)
    geldig = (f != np.roll(f, -1, axis=1)).all(axis=1)
    schoon = f[geldig]
    _, uniek, groep, aantal = np.unique(np.sort(schoon, axis=1).copy().view("V24"), return_index=True, return_inverse=True,
                                    return_counts=True)
    # Alleen twee samenvallende vlakken met tegengestelde winding wegdenken.
    a, b, c = schoon.T
    omgekeerd = (a > b) ^ (b > c) ^ (a > c)
    groep = groep.ravel()
    paar = (aantal == 2) & (np.bincount(groep, weights=omgekeerd) == 1)
    if details:
        over = schoon[~paar[groep]]
        for info in restpunten(punten.view("<f4").reshape(-1, 3), over):
            print("#", pad.parent.name, pad.name, info)
    return (pad.name, n, *randen(f), n - len(schoon), len(schoon) - len(uniek),
            *randen(schoon[uniek]), int(paar.sum()), *randen(schoon[~paar[groep]]),
            hashlib.sha256(data).hexdigest()[:12])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--details", action="store_true", help="Lokaliseer de resterende raakranden")
    parser.add_argument("map", nargs="+", type=Path)
    print("kit bestand driehoeken open raak herhaald_punt dubbel open_na raak_na tegengesteld open_zonder_paar raak_zonder_paar sha_prefix")
    args = parser.parse_args()
    for mapnaam in args.map:
        bestanden = sorted(p for p in mapnaam.rglob("*") if p.suffix.lower() == ".stl")
        if not bestanden:
            parser.error(f"Geen STL in {mapnaam}")
        for pad in bestanden:
            print(mapnaam.name, *controle(pad, args.details))
