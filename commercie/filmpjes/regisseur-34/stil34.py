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
    (0.0, 1.2),    # 1 hook: Got an STL with no rig? (draai naar voren, klik op de figuur)
    (1.2, 4.4),    # 2 hook blijft staan; de hand schuift de knie naar het midden en zoomt in (r3, Daan #486)
    (4.6, 6.4),    # 3 Shift + rechtsklik op de knie (ingezoomd)
    (6.7, 8.5),    # 4 klik Knee
    (8.8, 10.6),   # 5 muis op "Bends 0° to ...", daarna uitzoomen, elleboog naar het midden, inzoomen
    (13.4, 16.6),  # 6 klik arm, Shift + rechtsklik elleboog, Elbow (ingezoomd)
    (16.9, 18.7),  # 7 muis op Fit test: hinge
    (19.0, 31.0),  # 8 uitzoomen, knie schuin van voren en ingezoomd, +6,0 s echte klik op Exploded view, dan stil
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
