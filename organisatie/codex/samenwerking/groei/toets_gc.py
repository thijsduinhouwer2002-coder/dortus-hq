"""Vergelijk alleen proef Gc met G-na. Geen slicer-, passing- of printkeuring.

Zonder argumenten zelftest. Met één argument het pad naar het echte Gc-rapport.
"""
import re
import sys
from pathlib import Path

from gewrichten import controle
from toets_kit import lees, vergelijk

MAP = Path(__file__).resolve().parents[2] / "team/pro-schouder/uitslag"


def toets(basis, proef):
    if vergelijk("G", basis):
        raise ValueError("G-na wijkt af van de referentie")
    uit = controle(proef)
    if uit["stil"] or uit["overgeslagen"] != ["neck"] or uit["geplaatst"] != 8:
        raise ValueError("Verwacht acht gewrichten en alleen de nek gemeld")
    if basis["blender"] != proef["blender"]:
        raise ValueError("Andere Blender-versie")
    rest = set(proef["gewrichten"]) - set(basis["gewrichten"])
    if len(rest) != 1:
        raise ValueError("Bestaand gewricht of bereik gewijzigd")
    match = re.fullmatch(r"Left shoulder · Ball · ±([0-9]+(?:[.][0-9]+)?)°", rest.pop())
    if not match or not 0 < float(match[1]) <= 180:
        raise ValueError("Geen positieve hoek voor de linkerschouder")
    for veld in ("delen", "stl"):
        if type(proef[veld]) is not int or proef[veld] != 9:
            raise ValueError(veld)
    for veld in ("open", "fouten", "gelijmd", "vast", "verlies"):
        if proef[veld] != []:
            raise ValueError(veld)
    if proef["dijen_samen"] != basis["dijen_samen"]:
        raise ValueError("Andere dijstatus")


def zelftest(basis):
    regels = basis["gewrichten"] + ["Left shoulder · Ball · ±20°"]
    goed = dict(basis, gewrichten=regels, delen=9, stl=9,
                overgeslagen=basis["overgeslagen"].split("; Left shoulder")[0])
    toets(basis, goed)
    toets(basis, dict(goed, gewrichten=regels[::-1]))
    fouten = [basis, dict(goed, overgeslagen=None), dict(goed, stl=8),
              dict(goed, gewrichten=regels[:-1] + ["Left shoulder · Ball · ±0°"]),
              dict(goed, gewrichten=[regels[0].replace("135", "90")] + regels[1:])]
    fouten.extend(dict(goed, **{k: ["test"]}) for k in ("open", "fouten", "gelijmd", "vast", "verlies"))
    for i, fout in enumerate(fouten):
        try:
            toets(basis, fout)
        except ValueError:
            continue
        raise AssertionError(f"Afwijking {i} gemist")
    print(f"Simulatie op G-na: 2 geldige varianten en {len(fouten)} afwijkingen herkend")


if __name__ == "__main__":
    basis = lees(MAP / "G-na.json")
    if len(sys.argv) == 1:
        zelftest(basis)
    elif len(sys.argv) == 2:
        toets(basis, lees(sys.argv[1]))
        print("Rapport conform. Controleer snede, passing en beweging afzonderlijk.")
    else:
        sys.exit(__doc__)
