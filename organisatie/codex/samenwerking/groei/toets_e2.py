"""Vergelijk de tweede run van E met E-na, los van de historische E-voor.

python3 toets_e2.py E2.json E2-log.txt
Zonder argumenten draait de zelftest. Vergelijkt alleen gerapporteerde waarden.
Een gelijk rapport bewijst geen gelijke invoer, geometrie of fysieke passing.
"""
import sys
from pathlib import Path

from toets_kit import lees

MAP = Path(__file__).resolve().parents[2] / "team/pro-schouder/uitslag"
REGELS = ("[cj-kit] avatar ", "[cj-diag] Right shoulder: bot ",
          "[cj-diag] Right shoulder: plek ", "cj-maat Right shoulder:",
          "[cj-diag] Right shoulder: eind ")


def kenmerken(rapport, log):
    velden = ("blender", "delen", "stl", "overgeslagen", "open", "fouten",
              "gelijmd", "dijen_samen", "vast", "verlies", "snippers_weg", "fit_test")
    uit = {k: rapport[k] for k in velden}
    uit["gewrichten"] = sorted(rapport["gewrichten"])
    for prefix in REGELS:
        uit[prefix] = [r.strip() for r in log.splitlines() if r.startswith(prefix)]
    return uit


def bron(naam):
    return lees(MAP / (naam + ".json")), (MAP / (naam + "-log.txt")).read_text(encoding="utf-8-sig")


def verschil(ref, rapport, log):
    nieuw = kenmerken(rapport, log)
    return [k for k in ref if ref[k] != nieuw[k]]


def zelftest(ref):
    r, log = bron("E-na")
    if verschil(ref, dict(r, seconden=0, gewrichten=r["gewrichten"][::-1]), log):
        raise AssertionError("Tijd of volgorde leidde tot vals alarm")
    for naam in ("E-voor", "D-na"):
        delta = verschil(ref, *bron(naam))
        print(naam, delta)
        if "gewrichten" not in delta or REGELS[1] not in delta:
            raise AssertionError(naam)
    for prefix in REGELS:
        zonder = "\n".join(x for x in log.splitlines() if not x.startswith(prefix))
        if verschil(ref, r, zonder) != [prefix]:
            raise AssertionError(prefix)
    print("Zelftest geslaagd. Geen E2-meting.")


if __name__ == "__main__":
    ref = kenmerken(*bron("E-na"))
    if not all(ref[k] for k in REGELS):
        raise ValueError("Onvolledige referentie")
    if len(sys.argv) == 1:
        zelftest(ref)
    elif len(sys.argv) == 3:
        delta = verschil(ref, lees(sys.argv[1]), Path(sys.argv[2]).read_text(encoding="utf-8-sig"))
        print("Afwijkende velden of loggroepen:", delta)
        sys.exit(int(bool(delta)))
    else:
        sys.exit(__doc__)
