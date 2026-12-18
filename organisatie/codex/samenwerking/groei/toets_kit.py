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
    # Alleen de vaste D/E/G-proef. Een andere preset vraagt een eigen referentie.
    regels = rapport.get("regels", rapport["gewrichten"])
    for regel in regels:
        naam, soort, *_ = [x.strip().lower() for x in regel.split("·")]
        verwacht = "ball" if naam in {"neck", "left shoulder", "right shoulder"} else "hinge"
        if soort != verwacht:
            problemen.append(f"{naam} verwacht {verwacht}, gevonden {soort}")
    for veld in ("delen", "stl"):
        if type(rapport.get(veld)) is not int or rapport[veld] != aantal:
            problemen.append(f"{veld} verwacht {aantal}, gevonden {rapport.get(veld)}")
    return problemen


def zelftest():
    d = lees(ROOT / "ontwerp/pro-avatar-kit-d/beelden/kit-d.json")
    if len(d["gewrichten"]) != 9 or {x.lower() for x in d["gewrichten"]} != VERWACHT or d["delen"] != 10:
        raise ValueError("Referentie D gewijzigd")
    print("D alleen namen en delen uit beeldrapport. Geen STL-controle.")
    # Gesimuleerde rapporten in beide uitvoerformaten. Geen export van D.
    kogels = set(d["kogels"])
    if kogels != {"Left shoulder", "Right shoulder", "Neck"}:
        raise ValueError("Referentie kogels D gewijzigd")
    for fout in (set(), {"Left shoulder"}, {"Left shoulder", "Right shoulder"}, {"Neck"}):
        regels = [naam + (" · Ball" if naam in kogels ^ fout else " · Hinge")
                  for naam in d["gewrichten"]]
        for velden in (dict(gewrichten=regels), dict(gewrichten=9, regels=regels)):
            for tekst in ("", None):
                melding = vergelijk("D", dict(velden, delen=10, stl=10, overgeslagen=tekst))
                if len(melding) != len(fout):
                    raise ValueError((fout, melding))
    for extra in ({}, {"overgeslagen": False}, {"overgeslagen": []}):
        try:
            controle(dict(gewrichten=regels, **extra))
        except ValueError:
            continue
        raise ValueError("Ontbrekende of ongeldige melding geaccepteerd")
    print("D simulatie in twee formaten: drie typefouten per formaat gedetecteerd")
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
        stil = controle(dict(r, overgeslagen=None))["stil"]
        if set(stil) != MISSEND[model]:
            raise ValueError("Stille uitval bij null gemist voor " + model)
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
            print(model, fouten or "aantallen, typen en uitval conform referentie")
            stop |= bool(fouten)
        sys.exit(int(stop))
    else:
        sys.exit(__doc__)
