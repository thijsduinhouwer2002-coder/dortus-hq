"""Controleer twee bewaarde CI-logs zonder Blender of nieuwe productrun.
python3 toets_reis_nek.py /pad/naar/organisatie/actions-logs
Bron: tak actions-logs, commit dc9d159cc4. Grens uit betaald/rig.py
op 4312ea357, regels 653, 675, 684 en 1288. Alleen deze twee runs.
"""
from pathlib import Path
import re
import sys

RUNS = {
    "week-test-50698169906.txt": {"5.2.6-stable", "5.3.1-stable", "5.4.0-alpha", "5.3.0"},
    "blender-gewrichten-e2e-49894228522.txt": {"5.2.3", "5.3.0"},
}
MATEN = {"Body 300 mm": 1, "hele figuur 300 mm": 2, "Body 280 mm": 2}
NAMEN = {kant + " " + deel for kant in ("Left", "Right")
         for deel in ("shoulder", "elbow", "hip", "knee")}


def kogels(tekst, geweigerd):
    for regel in tekst.splitlines():
        if not regel.startswith("cj-maat Neck:"):
            continue
        m = re.match(r"cj-maat Neck: kogel (\d+\.\d\d) mm, breedte (\d+\.\d\d) mm,", regel)
        if not m:
            raise ValueError(regel)
        dia, breedte = map(float, m.groups())
        # Beide waarden zijn afgerond op 0,01 mm. Test het ongunstigste uiterste.
        if geweigerd:
            ok = (dia + .005 < .35 * (breedte - .005)
                  and "overgeslagen: only a tiny ball fits here" in regel)
        else:
            ok = (dia - .005 >= .35 * (breedte + .005) and regel.endswith(", geplaatst"))
        if min(dia, breedte) <= 0 or not ok:
            raise ValueError(regel)
        yield dia, breedte


def toets(tekst, versies):
    jobs = re.split(r"^===== (?:Click Joints / )?e2e \(([^)]+)\) / .*?$", tekst, flags=re.M)
    if len(jobs[1::2]) != len(versies) or set(jobs[1::2]) != versies:
        raise ValueError("Onvolledige of dubbele jobs")
    for versie, job in zip(jobs[1::2], jobs[2::2]):
        stukken = re.split(r"^\[cj-reis\] == maat ([^:]+):", job, flags=re.M)
        if stukken[1::2] != list(MATEN):
            raise ValueError("Onverwachte reeks maten")
        apart, = kogels(stukken[0], False)
        for maat, blok in zip(stukken[1::2], stukken[2::2]):
            begin = blok.split("[cj-reis] RIG BEGIN")
            if len(begin) != 2:
                raise ValueError(maat)
            rig, slot = begin[1].split("[cj-reis] RIG EIND")
            pogingen = list(kogels(rig, True))
            resultaat = f"[cj-reis] Figure from rig ({maat}): {{'FINISHED'}}, 8 gewrichten, 9 delen, overgeslagen Neck (only a tiny ball"
            namen = re.findall(r"^\[cj-reis\]   ([A-Za-z ]+) ·", slot, re.M)
            if (len(pogingen) != MATEN[maat] or not slot.strip().startswith(resultaat)
                    or len(namen) != 8 or set(namen) != NAMEN):
                raise ValueError((versie, maat, namen, pogingen))
            yield versie, maat, pogingen, apart


if __name__ == "__main__":
    for naam, versies in RUNS.items():
        regels = list(toets((Path(sys.argv[1]) / naam).read_text(), versies))
        for versie, maat, pogingen, apart in regels:
            print(naam, versie, maat, pogingen, "andere proef in deze job", apart)
