"""Alleen Marlin G-code uit toets_slicer.py (CuraEngine 4.13, 0,20 mm).
python3 toets_wand.py Body_right_thigh.gcode Body_right_upper_arm.gcode Body_torso.gcode
https://github.com/Ultimaker/CuraEngine/blob/4.13.0/src/gcodeExport.cpp
https://marlinfw.org/docs/gcode/M082.html
Een gesloten pad kan een compleet ontbrekende lus of slicerfout missen.
"""
from collections import Counter, defaultdict
from pathlib import Path
import sys


def wanden(regels):
    lagen = defaultdict(list)
    zonder = defaultdict(list)
    laag = aantal = xy = soort = None
    absoluut = False
    e = 0
    for regel in regels:
        if regel.startswith(";LAYER_COUNT:"):
            aantal = int(regel.split(":")[1])
        elif regel.startswith(";LAYER:"):
            laag = int(regel.split(":")[1])
            soort = None
        elif regel.startswith(";TYPE:"):
            soort = regel.strip()[6:]
        velden = regel.partition(";")[0].split()
        if not velden:
            continue
        code = velden[0]
        if code in ("M83", "G91", "G2", "G3"):
            raise ValueError(code)
        if code == "M82":
            absoluut = True
        if code not in ("G0", "G1", "G92"):
            continue
        v = {s[0]: float(s[1:]) for s in velden[1:] if s[0] in "XYE"}
        if ("X" in v) != ("Y" in v):
            raise ValueError("Onvolledige XY")
        doel = (v["X"], v["Y"]) if "X" in v else xy
        nieuw = v.get("E", e)
        if soort == "WALL-OUTER" and code == "G1" and doel != xy:
            if not absoluut or xy is None or laag is None:
                raise ValueError("Onbekende start")
            if nieuw > e:
                lagen[laag].append((xy, doel))
            elif nieuw == e:
                zonder[laag].append((xy, doel))
        xy, e = doel, nieuw
    if not aantal or aantal < 1 or not set(lagen) <= set(range(aantal)):
        raise ValueError("Laagnummer")
    return aantal, lagen, zonder


def controle(lijnen):
    balans = Counter()
    for a, b in lijnen:
        balans[a] += 1
        balans[b] -= 1
    return {p: n for p, n in balans.items() if n}


def toets(pad):
    with pad.open() as bron:
        n, lagen, zonder = wanden(bron)
    leeg = sorted(set(range(n)) - set(lagen))
    open_lagen = [i for i, lijnen in lagen.items() if controle(lijnen)]
    # Controleer alleen of de ontbrekende stap in de instructies staat.
    # Ook een beweging zonder materiaal kan langs een andere wand lopen.
    rest = [i for i in open_lagen if controle(lagen[i] + zonder[i])]
    getest = 0
    for lijnen in lagen.values():
        if not controle(lijnen):
            if not controle(lijnen[1:]):
                raise ValueError("Verwijderd segment niet ontdekt")
            getest += 1
    print(pad.name, n, "leeg", leeg[:10], "onbalans", len(open_lagen),
          open_lagen[:10], "rest", rest, "tegenproeven", getest)
    return bool(leeg or open_lagen)


if __name__ == "__main__":
    if not sys.argv[1:]:
        sys.exit(__doc__)
    sys.exit(any([toets(Path(p)) for p in sys.argv[1:]]))
