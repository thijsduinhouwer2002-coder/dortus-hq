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


def controle(pad):
    data = pad.read_bytes()
    n = int.from_bytes(data[80:84], "little")
    if not n or len(data) != 84 + 50 * n:
        raise ValueError(f"Geen volledige binaire STL: {pad.name}")
    xyz = np.ndarray((n, 3, 3), "<f4", data, 84 + 12, (50, 12, 4)).copy()
    if not np.isfinite(xyz).all():
        raise ValueError("Niet-eindige coördinaat")
    xyz[xyz == 0] = 0  # normaliseer het teken van nul
    _, ids = np.unique(xyz.view("V12"), return_inverse=True)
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
    return (pad.name, n, *randen(f), n - len(schoon), len(schoon) - len(uniek),
            *randen(schoon[uniek]), int(paar.sum()), *randen(schoon[~paar[groep]]),
            hashlib.sha256(data).hexdigest()[:12])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("map", nargs="+", type=Path)
    print("kit bestand driehoeken open raak herhaald_punt dubbel open_na raak_na tegengesteld open_zonder_paar raak_zonder_paar sha_prefix")
    for mapnaam in parser.parse_args().map:
        bestanden = sorted(p for p in mapnaam.rglob("*") if p.suffix.lower() == ".stl")
        if not bestanden:
            parser.error(f"Geen STL in {mapnaam}")
        for pad in bestanden:
            print(mapnaam.name, *controle(pad))
