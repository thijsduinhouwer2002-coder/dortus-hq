"""Vergelijk Knight0 vóór en na de tekstwijziging B. Geen bewijs van passing of UI."""
from collections import Counter
import json
import re
import sys
from pathlib import Path


def toets(mapnaam):
    def lees(naam):
        return (mapnaam / naam).read_text(encoding="utf-8-sig")

    oud, nieuw = [json.loads(lees(f"ridder-{versie}.json")) for versie in ("diag", "B")]
    log = lees("ridder-diag-log.txt").splitlines()
    melding = oud.pop("overgeslagen")
    resultaat = nieuw.pop("overgeslagen")
    if oud != nieuw or (oud["model"], oud["gewrichten"], oud["delen"]) != ("Knight0", 4, 5):
        raise ValueError("Meer gewijzigd dan de melding of verkeerde referentie")
    for kant in ("Left", "Right"):
        naam = kant + " shoulder"
        regels = [r for r in log if r.startswith(f"[cj-diag] {naam}: plek ")]
        pogingen = [r for r in regels if re.search(r"plek \d+/10 ", r)]
        afstanden = [int(m[1]) for r in pogingen
                     if (m := re.search(r"too close to another joint, keep (\d+) mm apart", r))]
        terug = sum("teruggedraaid: only a tiny ball" in r for r in regels)
        if (len(pogingen), len(afstanden), terug) != (30, 28, 2):
            raise ValueError(f"{naam} afwijkend aantal pogingen of redenen")
        reden = f"{naam} (too close to another joint, keep {afstanden[0]} mm apart)"
        vervanging = f"{naam} (too close to the elbow: on this 37 mm bone a ball joint needs " \
                      f"{afstanden[0]} mm from the elbow, place it by hand or give the elbow a smaller range)"
        if melding.count(reden) != 1:
            raise ValueError(naam)
        melding = melding.replace(reden, vervanging)
        # rig.py bewaart eerste_kand. De afstand geldt voor die poging.
        eerste = re.search(r"plek 1/10 .*ok=False melding='([^']+)'", pogingen[0])
        eind = [r for r in log if r.startswith(f"[cj-diag] {naam}: eind ")]
        if (not eerste or reden != f"{naam} ({eerste[1]})" or len(eind) != 1 or
                f"eerste_kand='{eerste[1]}'" not in eind[0]):
            raise ValueError(f"{naam} eerste poging niet bevestigd")
        if Counter(afstanden) != {26: 20, 27: 4, 28: 4}:
            raise ValueError(f"{naam} afwijkende verdeling bij deze referentie")
        # Alleen een tekstproef op de neutrale diagnose, zonder een buur aan te wijzen.
        voorstel = f"{naam} (too close: first try needed {afstanden[0]} mm spacing)"
        if len(voorstel) > len(reden):
            raise ValueError("Langere melding")
        print(naam, dict(Counter(afstanden)), "mm,", terug, "te klein")
        print(voorstel)
    if melding != resultaat:
        raise ValueError("Onverwachte wijziging in de lijst met overgeslagen gewrichten")


if __name__ == "__main__":
    toets(Path(sys.argv[1]) if len(sys.argv) > 1 else
          Path(__file__).resolve().parents[2] / "team/pro-schouder/uitslag")
