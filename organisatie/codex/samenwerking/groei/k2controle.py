"""Geometrische doorsneden K2. Geen G-code, slicercontrole of printbewijs.
Gebruik python3 k2controle.py BESTAND.stl met numpy, trimesh, scipy,
networkx en shapely. Voor de genummerde strip of een los A/B-paar.
"""
from hashlib import sha256
from pathlib import Path
import sys

import numpy as np
import trimesh
from shapely.geometry import LineString, Polygon


def snede(deel, asnr, positie):
    normaal = np.eye(3)[asnr]
    vlak = deel.section(normaal, positie * normaal)
    if vlak is None or not vlak.is_closed:
        raise ValueError("Geen gesloten snede")
    vorm = Polygon()
    for rand in vlak.discrete:
        vorm = vorm.symmetric_difference(Polygon(np.delete(rand, asnr, axis=1)).buffer(0))
    if vorm.is_empty:
        raise ValueError("Geen gevulde snede")
    return vorm


def lagen(deel):
    if not deel.is_volume or abs(deel.bounds[0, 2]) > 0.001:
        raise ValueError("Geen gesloten volume op het bed")
    vorige = None
    hoogten = np.arange(0.1, deel.bounds[1, 2], 0.2)
    for z in hoogten:
        vorm = snede(deel, 2, z)
        if vorige is not None:
            for stuk in getattr(vorm, "geoms", [vorm]):
                if stuk.intersection(vorige).area < 1e-7:
                    raise ValueError(f"Nieuwe losse doorsnede bij Z {z}")
        vorige = vorm
    return len(hoogten)


def middelpunt(deel, kogel):
    # Top van de kogel en binnenwand van de kom zijn bolvormig.
    v = deel.vertices
    if kogel:
        w = v[v[:, 2] > v[:, 2].max() - 4]
    else:
        r = np.linalg.norm(v[:, :2] - deel.bounds.mean(0)[:2], axis=1)
        w = v[(v[:, 2] > 14) & (v[:, 2] < 20) & (r < 6.6)]
    if len(w) < 30:
        raise ValueError("Te weinig meetpunten")
    q = np.linalg.lstsq(np.c_[2*w, np.ones(len(w))], (w*w).sum(axis=1), rcond=None)[0]
    radii = np.linalg.norm(w-q[:3],axis=1)
    if np.ptp(radii) > 0.005:
        raise ValueError(f"Geen bolpassing: {radii.min()} tot {radii.max()}")
    return q[:3], radii.mean()


def toets(bestand):
    print(sha256(Path(bestand).read_bytes()).hexdigest())
    delen = trimesh.load(bestand).split(repair=False, only_watertight=False)
    delen = sorted(delen, key=lambda d: (round(d.bounds[0,0]), d.bounds[0,1]))
    if len(delen) not in (2, 10):
        raise ValueError("Onverwacht aantal delen")
    totaal = 0
    for a, b in zip(delen[::2], delen[1::2]):
        n = lagen(a) + lagen(b)
        totaal += n
        ca, ra = middelpunt(a, True)
        cb, rb = middelpunt(b, False)
        b.apply_translation(-cb)
        b.apply_transform(trimesh.transformations.rotation_matrix(np.pi,[1,0,0]))
        b.apply_translation(ca)
        gaten = []
        for y in np.arange(0.01, 20, 1):
            va, vb = snede(a,1,y), snede(b,1,y)
            gaten.append(va.distance(vb))
            if abs(y-10.01) < 0.001:
                x = a.bounds[0,0] + 19
                lijn = LineString([(x,0),(x,80)])
                spleet = vb.intersection(lijn).bounds[1] - va.intersection(lijn).bounds[3]
                if not spleet > 0:
                    raise ValueError("Kraagspleet ontbreekt")
        if min(gaten) <= 0:
            raise ValueError("Contact bij montage")
        print(f"Speling {rb-ra:.3f} mm, {n} horizontaal, {len(gaten)} verticaal, "
              f"kleinste afstand in sneden {min(gaten):.3f} mm, lokale kraagspleet op Z-as {spleet:.2f} mm")
    print(f"{totaal} horizontale doorsneden")


if __name__ == "__main__":
    toets(sys.argv[1])
