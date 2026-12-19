"""Vergelijk het B2a-rapport met de ridderreferenties zonder Blender te starten.
python3 toets_ridderrapport.py PAD/NAAR/Knight0-240.json
Een tekstmatch bewijst geen veroorzaker. Controleer die onafhankelijk per kant.
"""
import json
from pathlib import Path
import sys


def lees(pad):
    return json.loads(pad.read_text(encoding="utf-8-sig"))


def vergelijk(mapnaam, proef):
    basis = lees(mapnaam / "ridder-B.json")
    neutraal = lees(mapnaam / "ridder-diag.json")
    if (basis["model"], basis["hoogte_mm"], basis["gewrichten"], basis["delen"],
            basis["stukken"]) != ("Knight0", 240, 4, 5, [1] * 5):
        raise ValueError("Onverwachte referentie")

    def kern(r):
        return json.dumps({k: v for k, v in r.items() if k != "overgeslagen"}, sort_keys=True)

    if kern(basis) != kern(neutraal) or kern(proef) != kern(basis):
        raise ValueError("Afwijking buiten de meldingen, controleer model, maat, gewrichten en delen")
    b, n, p = [r["overgeslagen"].split("; ") for r in (basis, neutraal, proef)]
    if not len(b) == len(n) == len(p) == 5 or b[:3] != n[:3] or b[:3] != p[:3]:
        raise ValueError("Aantal of volgorde van meldingen, knieën of nek gewijzigd")
    uitslag = {}
    for i, kant in enumerate(("Left", "Right"), 3):
        naam = kant + " shoulder"
        if not b[i].startswith(naam + " (too close to the elbow:") or not n[i].startswith(
                naam + " (too close to another joint,"):
            raise ValueError("Onverwachte referentiemelding")
        if p[i] not in (b[i], n[i]):
            raise ValueError(naam + " heeft een afwijkende melding")
        uitslag[naam] = "elleboog genoemd" if p[i] == b[i] else "neutraal"
    return uitslag


if __name__ == "__main__":
    mapnaam = Path(__file__).resolve().parents[2] / "team/pro-schouder/uitslag"
    for naam, tekst in vergelijk(mapnaam, lees(Path(sys.argv[1]))).items():
        print(naam, tekst)
    print("Open per kant: bewijs van de oorzaak tijdens de schouderstap. Geen vrijgave.")
