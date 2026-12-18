"""Waarschuwingsproef zonder plaatsingswijziging. Gebruik: python3 toets_kit.py D.json E.json G.json
Volledige preset, verse rapporten met delen, stl, gewrichten en overgeslagen.
Zonder argumenten alleen zelftest met historische gegevens. Geen slicerkeuring.
"""
import json
import sys
from pathlib import Path
from gewrichten import VERWACHT, controle

ROOT = Path(__file__).resolve().parents[4]
MISSEND = {"D": set(), "E": {"right shoulder"}, "G": {"left shoulder", "neck"}}


def vergelijk(model, rapport):
    uitslag = controle(rapport)
    ontbreekt = MISSEND[model]
    aantal = len(VERWACHT) - len(ontbreekt) + 1
    problemen = []
    if uitslag["stil"] or set(uitslag["overgeslagen"]) != ontbreekt:
        problemen.append(f"verwacht gemist {sorted(ontbreekt)}, gevonden {uitslag}")
    for veld in ("delen", "stl"):
        if type(rapport.get(veld)) is not int or rapport[veld] != aantal:
            problemen.append(f"{veld} verwacht {aantal}, gevonden {rapport.get(veld)}")
    return problemen


def zelftest():
    d = lees(ROOT / "ontwerp/pro-avatar-kit-d/beelden/kit-d.json")
    if len(d["gewrichten"]) != 9 or {x.lower() for x in d["gewrichten"]} != VERWACHT or d["delen"] != 10:
        raise ValueError("Referentie D gewijzigd")
    print("D alleen namen en delen uit beeldrapport. Geen STL-controle.")
    for model in "EG":
        r = lees(ROOT / f"organisatie/codex/team/kits-eg-opnieuw/{model}-uitslag.json")
        if vergelijk(model, r):
            raise ValueError(model)

        def spiegel(x):
            if "Left shoulder" in x:
                return x.replace("Left shoulder", "Right shoulder")
            return x.replace("Right shoulder", "Left shoulder")

        fout = dict(r, gewrichten=list(map(spiegel, r["gewrichten"])),
                    overgeslagen=spiegel(r["overgeslagen"]))
        for proef in (fout, dict(r, stl=r["stl"]-1), dict(r, overgeslagen="")):
            if not vergelijk(model, proef):
                raise ValueError("Fout gemist bij " + model)
        print(model, "referentie herkend, kantwissel, STL-tekort en stilte gedetecteerd")


def lees(pad):
    return json.loads(Path(pad).read_text(encoding="utf-8-sig"))


if __name__ == "__main__":
    if len(sys.argv) == 1:
        zelftest()
    elif len(sys.argv) == 4:
        stop = False
        for model, pad in zip("DEG", sys.argv[1:]):
            fouten = vergelijk(model, lees(pad))
            print(model, fouten or "aantallen en uitval conform referentie")
            stop |= bool(fouten)
        sys.exit(int(stop))
    else:
        sys.exit(__doc__)
