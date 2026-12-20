"""Vergelijk het B2a-rapport met de ridderreferenties zonder Blender te starten.
python3 toets_ridderrapport.py PAD/NAAR/Knight0-240.json [serielog]
Een tekstmatch bewijst geen veroorzaker. Controleer die onafhankelijk per kant.
"""
import json
import math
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


def oorzaak(r):
    """Onafhankelijke afstandstoets volgens team/pro-schouder/schouder-b2.patch en schouder-b2a.patch."""
    def getal(x):
        return type(x) in (int, float) and math.isfinite(x)

    grens, rig, punten = r["grens"], r["rig"], r["scharnieren"]
    if not getal(grens) or grens <= 0 or not isinstance(rig, dict) or not isinstance(punten, list):
        raise ValueError("Ongeldige grens of coördinatenlijst")
    for p in [*rig.values(), *punten]:
        if not isinstance(p, list) or len(p) != 3 or not all(map(getal, p)):
            raise ValueError("Geen eindig 3D-punt")
    # Een kandidaat moet voor ELK scharnier binnen de grens liggen en
    # minstens tweemaal zo dichtbij zijn als iedere andere kandidaat.
    opties = set(rig)
    for p in punten:
        d = {naam: math.dist(p, q) for naam, q in rig.items()}
        opties &= {naam for naam, a in d.items() if a <= grens and
                   all(b > 0 and b >= 2 * a for ander, b in d.items() if ander != naam)}
    return next(iter(opties)) if punten and len(opties) == 1 else None


def controleer_log(rapport, regels):
    prefix = "[cj-b2a] "
    gezien = set()
    for regel in regels:
        if prefix not in regel:
            continue
        r = json.loads(regel.split(prefix, 1)[1])
        naam = r["naam"]
        if naam not in rapport or naam in gezien:
            raise ValueError("Onbekende of dubbele schouder")
        gezien.add(naam)
        n = r["kogels"]
        if type(n) is not int or n < 0:
            raise ValueError("Ongeldig aantal kogels")
        # Knight0 heeft vier scharnierposities in de rig, ook als een knie
        # buiten de mesh valt. Zonder concurrent kan de verkeerde buur winnen.
        vereist = {"Left elbow", "Right elbow", "Left knee", "Right knee"}
        if not isinstance(r.get("rig"), dict) or not vereist.issubset(r["rig"]):
            raise ValueError(naam + " mist rigposities van de ridder")
        buur = oorzaak(r)
        specifiek = n == 0 and buur == naam.replace(" shoulder", " elbow")
        if r["oorzaak"] != buur or r["specifiek"] is not specifiek or (
                rapport[naam] == "elleboog genoemd") != specifiek:
            raise ValueError(naam + " heeft tegenstrijdig bewijs")
    if gezien != set(rapport):
        raise ValueError("Ontbrekend schouderbewijs")


if __name__ == "__main__":
    mapnaam = Path(__file__).resolve().parents[2] / "team/pro-schouder/uitslag"
    rapport = vergelijk(mapnaam, lees(Path(sys.argv[1])))
    for naam, tekst in rapport.items():
        print(naam, tekst)
    if len(sys.argv) == 3:
        with open(sys.argv[2], encoding="utf-8-sig") as log:
            controleer_log(rapport, log)
        print("Beide meldingen passen bij de gelogde waarden. Onafhankelijke keuring blijft nodig.")
    else:
        print("Open per kant: bewijs van de oorzaak tijdens de schouderstap. Geen vrijgave.")
