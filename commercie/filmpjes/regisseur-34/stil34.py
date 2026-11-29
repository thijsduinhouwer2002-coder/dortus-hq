#!/usr/bin/env python3
"""regisseur-34 zonder stem (hoofdmanager 29 nov 03:45 in #457): vaste tijdlijn in plaats van de stem van Max.
Zelfde vorm als tijden.json van tijden34.py, zodat pro_stl.py (CJ_TIJDEN) elke echte klik op zijn tekstkaart laat
wachten. Leestijd per kaart ±2 s (hooguit 6 woorden). De kaarten zelf staan in montage34stil.py (KAARTEN).
    python3 stil34.py <map>   -> <map>/tijden.json"""
import json
import os
import sys

# (begin, eind) per stap, zelfde nummers als de 8 zinnen van voorlees.md versie 2
STAPPEN = [
    (0.0, 1.3),    # 1 hook: Got an STL with no rig? (draai naar voren)
    (1.3, 3.2),    # 2 hook blijft staan
    (3.6, 5.6),    # 3 Shift + rechtsklik op de knie
    (5.9, 7.8),    # 4 klik Knee
    (8.1, 10.0),   # 5 muis op "Bends 0° to ..." en schuiven
    (10.4, 13.6),  # 6 klik arm, Shift + rechtsklik elleboog, Elbow
    (14.0, 16.0),  # 7 muis op Fit test: hinge
    (16.3, 23.8),  # 8 vanaf +2,0 s echte klik op Exploded view (CJ_UITEEN=1), rondkijken, eindtekst
    # Een stap 9 (echte sleep op de schuif Bend, pro_stl.py) kan hier achteraan, maar niet nu: bij een figuur draait Bend
    # het grote deel (het hele lijf om de elleboog), wat op een fout lijkt (proef 29 nov, gemeld aan Bram).
]


def main():
    uit = sys.argv[1]
    os.makedirs(uit, exist_ok=True)
    t = {"bron": "stil", "zinnen": [{"nr": i + 1, "begin": b, "eind": e} for i, (b, e) in enumerate(STAPPEN)],
         "lengte": max(e for _, e in STAPPEN)}
    with open(os.path.join(uit, "tijden.json"), "w") as f:
        json.dump(t, f, indent=1)
    print(json.dumps(t)[:300])


if __name__ == "__main__":
    main()
