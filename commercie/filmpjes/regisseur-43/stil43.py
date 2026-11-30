#!/usr/bin/env python3
"""regisseur-43 (issue #628, Short Pro: van rig naar printbaar figuur in één knop), zonder stem: vaste tijdlijn met
tekstkaarten, zelfde vorm als tijden.json van regisseur-38, zodat rig43.py (CJ_TIJDEN) elke echte klik op zijn kaart
laat wachten. De kaarten zelf staan in montage43.py (ZINNEN).
    python3 stil43.py <map>   -> <map>/tijden.json"""
import json
import os
import sys

STAPPEN = [
    (0.0, 2.8),    # 1 hook; de hand draait de weergave rustig, botnamen van de rig in beeld
    (2.8, 5.4),    # 2 de muis wijst upper_arm.L en shin.L aan
    (5.4, 8.2),    # 3 klik op de figuur, klik Figure from rig (kaart onderin, de knop bovenin blijft vrij)
    (8.2, 12.2),   # 4 snel naar de lijst (montage snijdt hem groot uit), terug
    (12.2, 17.6),  # 5 heup naar het midden, wiel dichtbij, klik Exploded view, rustig draaien
    (17.6, 24.0),  # 6 naar Export STL, klik; File > Import > STL: map click_joints, één STL per deel, Esc
    (24.0, 27.0),  # 7 eerlijkheid: Fit test eerst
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
