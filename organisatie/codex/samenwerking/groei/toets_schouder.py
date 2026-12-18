"""Onafhankelijke controle van de waarschuwing in een gepatchte kopie.

Geef het pad naar kern/botten.py van de proefversie. Deze proef beoordeelt
uitsluitend de herkenningslijst, geen geometrie of zichtbaarheid in Blender.
"""
import importlib.util
import sys
from itertools import product
from pathlib import Path

PAREN = [(kant + " " + a, kant + " " + b)
         for kant in ("Left", "Right")
         for a, b in (("shoulder", "elbow"), ("hip", "knee"))]
BOTTEN = ["Neck", "UpperArm.L", "Forearm.L", "Thigh.L", "Shin.L",
          "UpperArm.R", "Forearm.R", "Thigh.R", "Shin.R"]


def toets(kern):
    volledig = kern.gewrichten(BOTTEN)
    namen = {n for _, _, n in volledig}
    if namen != {"Neck"}.union(*PAREN) or len(volledig) != 9:
        raise ValueError(volledig)
    totaal = 0
    for keuzes in product((False, True), repeat=len(BOTTEN)):
        selectie = [bot for bot, aan in zip(BOTTEN, keuzes) if aan]
        lijst = kern.gewrichten(selectie)
        aanwezig = {n for _, _, n in lijst}
        verwacht = {n for paar in PAREN if aanwezig.intersection(paar)
                    for n in paar if n not in aanwezig}
        for volgorde in (lijst, lijst[::-1]):
            gemeld = kern.ontbrekend(volgorde)
            if set(gemeld) != verwacht or len(gemeld) != len(verwacht):
                raise ValueError((selectie, verwacht, gemeld))
            totaal += 1
    print(totaal, "controles op melding per paar geslaagd")
    for weglaten in ({"Neck"}, {"UpperArm.L", "Forearm.L"}, {"UpperArm.L"}):
        lijst = kern.gewrichten([bot for bot in BOTTEN if bot not in weglaten])
        print(sorted(weglaten), "weggelaten, melding:", kern.ontbrekend(lijst))


if __name__ == "__main__":
    spec = importlib.util.spec_from_file_location("proef", Path(sys.argv[1]))
    kern = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(kern)
    toets(kern)
