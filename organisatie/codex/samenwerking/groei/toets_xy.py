"""Vergelijk XY-eindpunten in twee CuraEngine 4.13 Marlin-uitvoeren van toets_slicer.
python3 toets_xy.py voor.gcode na.gcode
Alleen bij dezelfde opdrachtstructuur. Geen meting van materiaal, passing of druk.
https://github.com/Ultimaker/CuraEngine/blob/4.13.0/src/gcodeExport.cpp
"""
from collections import Counter
from itertools import zip_longest
from math import dist
from pathlib import Path
import sys


def punten(pad):
    laag = soort = None
    with pad.open() as bestand:
        for regel in bestand:
            if regel.startswith(";LAYER:"):
                laag = int(regel.split(":")[1])
                soort = None
            if regel.startswith(";TYPE:"):
                soort = regel.strip()[6:]
            if laag is None:
                continue
            velden = regel.partition(";")[0].split()
            if not velden:
                continue
            code = velden[0]
            if code in ("G91", "G2", "G3", "M83"):
                raise ValueError("Onverwachte modus of boog")
            if code not in ("G0", "G1"):
                continue
            args = {v[0]: float(v[1:]) for v in velden[1:]}
            if ("X" in args) != ("Y" in args):
                raise ValueError("Onvolledige XY-opdracht")
            label = soort if code == "G1" and "E" in args else None
            structuur = (laag, code, label, sorted(args), args.get("Z"))
            yield structuur, ((args["X"], args["Y"]) if "X" in args else None), args.get("F")


def vergelijk(voor, na):
    aantal = Counter()
    afwijkend = Counter()
    maximum = {}
    snelheid = []
    for i, (a, b) in enumerate(zip_longest(punten(voor), punten(na)), 1):
        if a is None or b is None or a[0] != b[0]:
            raise ValueError(f"Geen een-op-eenvergelijking vanaf beweging {i}")
        if a[2] != b[2]:
            snelheid.append(abs(a[2] - b[2]))
        if a[1] is None:
            continue
        laag, code, soort, velden, *_ = a[0]
        groep = (code, "E" in velden, soort or "-")
        aantal[groep] += 1
        if a[1] != b[1]:
            afwijkend[groep] += 1
            d = dist(a[1], b[1])
            maximum[groep] = max(maximum.get(groep, (0,)), (d, laag, a[1], b[1]))
    if not aantal:
        raise ValueError("Geen XY-bewegingen")
    print("Afwijkende F-waarden", len(snelheid), "maximaal", round(max(snelheid, default=0), 4), "mm/min")
    for groep in sorted(aantal):
        print(groep, afwijkend[groep], "van", aantal[groep], "afwijkend")
        if groep in maximum:
            d, laag, p, q = maximum[groep]
            print(f"  max {d:.6f} mm op laag {laag} van {p} naar {q}")


if __name__ == "__main__":
    vergelijk(*map(Path, sys.argv[1:]))
