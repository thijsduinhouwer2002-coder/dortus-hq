"""Controleer botnamen los van geometrie en tel ontbrekende gewrichten in bewaarde rapporten.
python3 organisatie/codex/samenwerking/groei/toets_rigbereik.py
Alleen voor een vertrouwde checkout met numpy. Geen Blender of productwijziging.
"""
import hashlib
import json
import re
import runpy
import sys
from pathlib import Path


def namen(kies):
    # Controlelijst uit team/pro-schouder/mens_namen.py. Geen import van een model.
    tabel = {"Hips": "センター", "Spine": "上半身", "Spine1": "上半身2",
             "Spine2": "上半身3", "Neck": "首", "Head": "頭"}
    verwacht = {"Neck": "Neck"}
    for kant, letter in (("Left", "L"), ("Right", "R")):
        for sleutel, jp, doel in (("UpLeg", "足", "hip"), ("Leg", "ひざ", "knee"),
                                  ("Foot", "足首", None), ("Shoulder", "肩", None),
                                  ("Arm", "腕", "shoulder"), ("ForeArm", "ひじ", "elbow"),
                                  ("Hand", "手首", None)):
            tabel[kant + sleutel] = jp + "." + letter
            if doel:
                verwacht[kant + sleutel] = kant + " " + doel
    for variant, omzet in (("Mixamo", lambda x: "mixamorig:" + x), ("MMD", tabel.get)):
        doel = {omzet(k): v for k, v in verwacht.items()}
        for invoer in (list(tabel), list(reversed(tabel))):
            reeks = [omzet(k) for k in invoer]
            for weg in [None, *doel]:
                uit = kies([k for k in reeks if k != weg])
                if {k: v for k, _, v in uit} != {k: v for k, v in doel.items() if k != weg}:
                    raise ValueError((variant, weg, uit))
        print(variant, "20 naamproeven akkoord")
    return set(verwacht.values())


def controleer(doel, regels, gemist, aantal, delen, stukken):
    geplaatst = [r.split(" · ")[0] for r in regels]
    ontbreekt = re.findall(r"(?:^|; )([^();]+) \(", gemist or "")
    if (len(geplaatst) != aantal or len(geplaatst + ontbreekt) != len(doel)
            or set(geplaatst + ontbreekt) != doel or delen != aantal + 1
            or stukken != [1] * delen):
        raise ValueError("Onverklaard verschil in gewrichten of delen")
    return aantal, delen, ontbreekt


def rapporten(mapje, doel):
    for mm in (150, 300):
        hashes = set()
        for soort in ("mixamo", "mmd"):
            data = (mapje / f"{soort}-{mm}-log.txt").read_bytes()
            hashes.add(hashlib.sha256(data).digest())
            tekst = data.decode("utf-8-sig")
            if not tekst.strip().endswith("[cj-mens] KLAAR"):
                raise ValueError("Log onvolledig")
            regels = re.findall(r"^\[cj-mens\]   (.+)", tekst, re.M)
            gemist = re.search(r"OVERGESLAGEN: (.*)", tekst)[1]
            aantal = int(re.search(r"FIGUUR: .*gewrichten=(\d+)", tekst)[1])
            delen, stukken = re.search(r"DELEN: (\d+), open \[\], stukken (\[.*\])", tekst).groups()
            print(soort, mm, controleer(doel, regels, gemist, aantal, int(delen), json.loads(stukken)))
        print(mm, "unieke loginhouden", len(hashes))
    for naam in ("cat-na", "ridder-B"):
        r = json.loads((mapje / (naam + ".json")).read_text(encoding="utf-8-sig"))
        print(r["model"], r["hoogte_mm"], controleer(doel, r["regels"], r["overgeslagen"],
              r["gewrichten"], r["delen"], r["stukken"]))


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[4]
    kern = root / "producten/blender-gewrichten/kern/botten.py"
    logs = root / "organisatie/codex/team/pro-schouder/uitslag"
    if len(sys.argv) == 3:
        kern, logs = map(Path, sys.argv[1:])
    rapporten(logs, namen(runpy.run_path(str(kern))["gewrichten"]))
