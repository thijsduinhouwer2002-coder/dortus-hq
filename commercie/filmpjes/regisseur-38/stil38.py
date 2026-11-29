#!/usr/bin/env python3
"""regisseur-38 (issue #543, Short Pro: figuur met Mixamo-rig naar printbare actiefiguur), zonder stem: vaste tijdlijn
met tekstkaarten. Zelfde vorm als tijden.json van regisseur-34, zodat mixamo.py (CJ_TIJDEN) elke echte klik op zijn
kaart laat wachten. Leestijd per kaart ±2,5 s. De kaarten zelf staan in montage38.py (ZINNEN).
    python3 stil38.py <map>   -> <map>/tijden.json"""
import json
import os
import sys

STAPPEN = [
    (0.0, 3.0),    # 1 hook; dubbelklik op robot.fbx in de bestandskiezer op 0,35 s, de hand draait naar de figuur
    (3.0, 5.6),    # 2 botnamen mixamorig: in beeld, de muis wijst schouder en knie aan
    (5.6, 8.6),    # 3 klik op de figuur, klik Figure from rig
    (8.6, 11.6),   # 4 muis langs de lijst met gewrichten
    (11.6, 14.6),  # 5 klik Exploded view, de hand draait rond
    (14.6, 18.6),  # 6 heup naar het midden en inzoomen op kogel
    (18.6, 21.6),  # 7 eerlijkheid: Fit test eerst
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
