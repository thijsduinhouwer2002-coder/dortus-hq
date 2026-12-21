"""Interne proef met echte meldingen en fictieve dragers, zonder Blender.
python3 toets_nek_zichtbaar.py /pad/naar/organisatie/actions-logs
Zie toets_reis_nek voor de twee logbestanden. Alle objecten in één view layer.
"""
import json
from pathlib import Path
import re
import sys

from toets_reis_nek import RUNS, toets

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "team/pro-melding"))
import terugvinden as t


def controle(delen):
    # Bewaar alle meldingen uit rig.py:1394, ook die op het verborgen origineel.
    rapport = t.terugvinden(delen, "D")
    nek, = rapport["gewrichten"]
    if nek["naam"] != "Neck" or rapport["aantal_rapporten"] != 1:
        raise ValueError(rapport)
    # exporteer.py:32 beperkt de selectie tot zichtbare delen.
    selectie = [o for o in delen if o["visible"] and o["cj_deel"]]
    records, kapot = t.ruwe_records(selectie, "D")
    zichtbaar, _ = t.plaatsing("NECK", None, records)
    status = nek["plaatsing_records"]
    verschil = zichtbaar != status
    verwacht = t.ONZEKER if verschil else zichtbaar
    if (kapot or nek["plaatsing_export"] != zichtbaar
            or nek["plaatsing"] != verwacht
            or rapport["nog_open"] != (["Neck"] if verwacht == t.OPEN else [])
            or rapport["niet_in_export"] != (["Neck"] if verschil else [])):
        raise ValueError(rapport)
    if verschil and not any(nek["redenen"][0] in w for w in rapport["waarschuwingen"]):
        raise ValueError("Reden ontbreekt in de waarschuwing")
    return status, nek["plaatsing"]


def proef(melding):
    record = json.dumps([{"naam": "Neck", "preset": "NECK", "punt": [0, 0, 1]}])
    basis = [dict(name=str(i), type="MESH", cj_figuur="D", cj_deel=True,
                  visible=True, cj_rig_overgeslagen=melding) for i in range(9)]
    extra = dict(basis[0], name="kopie", cj_gewrichten=record)
    for naam, dragers, verwacht in [
        ("zonder", [], (t.OPEN, t.OPEN)),
        ("andere figuur", [dict(extra, cj_figuur="E")], (t.OPEN, t.OPEN)),
        ("verborgen", [dict(extra, visible=False)], (t.GEPLAATST, t.ONZEKER)),
        ("geen deel", [dict(extra, cj_deel=False)], (t.GEPLAATST, t.ONZEKER)),
        ("zichtbaar", [extra], (t.GEPLAATST, t.GEPLAATST)),
        ("beide", [extra, dict(extra, name="oud", visible=False)], (t.GEPLAATST, t.GEPLAATST)),
    ]:
        for delen in (basis + dragers, dragers + basis):
            uit = controle(delen)
            if uit != verwacht:
                raise ValueError((naam, verwacht, uit))
            yield 1


if __name__ == "__main__":
    aantal = 0
    for bestand, versies in RUNS.items():
        tekst = (Path(sys.argv[1]) / bestand).read_text()
        runs = list(toets(tekst, versies))
        meldingen = re.findall(r"^\[cj-reis\] Figure from rig .*overgeslagen (Neck \(.*\)), \d+ s$", tekst, re.M)
        if len(meldingen) != len(runs):
            raise ValueError(bestand)
        for melding in meldingen:
            aantal += sum(proef(melding))
    print(aantal, "controles akkoord. Een zichtbaar record bewijst geen fysieke verbinding.")
