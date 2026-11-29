#!/usr/bin/env python3
"""regisseur-38 (issue #543, Short Pro: figuur met Mixamo-rig naar printbare actiefiguur), zonder stem: vaste tijdlijn
met tekstkaarten. Zelfde vorm als tijden.json van regisseur-34, zodat mixamo.py (CJ_TIJDEN) elke echte klik op zijn
kaart laat wachten. Leestijd per kaart ±2,5 s. De kaarten zelf staan in montage38.py (ZINNEN).
    python3 stil38.py <map>   -> <map>/tijden.json"""
import json
import os
import sys

STAPPEN = [   # ronde 2 na Daan #563
    (0.0, 3.0),    # 1 hook; dubbelklik op robot.fbx in de bestandskiezer op 0,35 s, de hand draait naar de figuur
    (3.0, 5.6),    # 2 botnamen mixamorig: in beeld, de muis wijst schouder en knie aan
    (5.6, 8.4),    # 3 klik op de figuur, klik Figure from rig (kaart onderin, de knop bovenin blijft vrij)
    (8.4, 12.3),   # 4 snel naar de lijst (montage snijdt hem 1 s groot uit), snel terug (C2)
    (12.3, 17.6),  # 5 heup naar het midden, wiel dichtbij, dan klik Exploded view: het been komt los (C3, C4)
    (17.6, 21.2),  # 6 N: zijbalk weg, weergave vult de breedte, de hand draait om de heup (C1)
    (21.2, 24.2),  # 7 eerlijkheid: Fit test eerst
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
