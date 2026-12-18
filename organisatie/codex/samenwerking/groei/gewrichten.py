"""Controleer rapporten van de volledige mensvormige preset, zonder Blender."""
import json
import re
import sys
from pathlib import Path

VERWACHT = {f"{kant} {deel}" for kant in ("left", "right")
            for deel in ("shoulder", "elbow", "hip", "knee")} | {"neck"}


def meldingen(tekst):
    """Splits alleen buiten de reden, ook bij geneste haakjes zoals bij G."""
    diepte = begin = 0
    for i, teken in enumerate(tekst):
        if teken == "(":
            diepte += 1
        elif teken == ")":
            diepte -= 1
            if diepte < 0:
                raise ValueError("Onverwacht sluithaakje")
        elif teken == ";" and diepte == 0:
            yield tekst[begin:i]
            begin = i + 1
    if diepte:
        raise ValueError("Onvolledige melding")
    yield tekst[begin:]


def controle(d):
    aantal = d["gewrichten"]
    if isinstance(aantal, list) and "regels" not in d:
        regels = aantal
        aantal = len(regels)
    else:
        regels = d["regels"]
    if not isinstance(regels, list) or len(regels) != aantal:
        raise ValueError("Aantal regels en gewrichten verschilt")
    geplaatst = {}
    for regel in regels:
        delen = [x.strip().lower() for x in regel.split("·")]
        if len(delen) < 2 or not delen[1] or delen[0] in geplaatst:
            raise ValueError("Onleesbaar of dubbel gewricht")
        geplaatst[delen[0]] = delen[1]
    gemeld = set()
    tekst = d.get("overgeslagen")
    if tekst is None and "overgeslagen" in d:
        # Blender schrijft null bij nul meldingen. De controle op stille uitval blijft gelden.
        tekst = ""
    if not isinstance(tekst, str):
        raise ValueError("Veld overgeslagen ontbreekt of bevat geen tekst of null")
    for melding in meldingen(tekst.lower()):
        if not melding.strip():
            continue
        match = re.fullmatch(r"([^()]+)\s*\(.+\)", melding.strip())
        if not match or match[1].strip() in gemeld:
            raise ValueError("Onbekende of dubbele melding")
        gemeld.add(match[1].strip())
    if gemeld & geplaatst.keys() or (gemeld | geplaatst.keys()) - VERWACHT:
        raise ValueError("Tegenstrijdige melding of afwijkende preset")
    stil = VERWACHT - geplaatst.keys() - gemeld
    ongelijk = [deel for deel in ('shoulder','elbow','hip','knee')
                if geplaatst.get('left '+deel) != geplaatst.get('right '+deel)]
    return dict(geplaatst=len(geplaatst), gemeld=len(gemeld), overgeslagen=sorted(gemeld),
                stil=sorted(stil),
                type_of_kant_verschilt=ongelijk)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit("Geef een of meer volledige humanoid-rapporten mee.")
    stop = False
    for naam in sys.argv[1:]:
        resultaat = controle(json.loads(Path(naam).read_text(encoding="utf-8-sig")))
        print(Path(naam).name, resultaat)
        stop |= bool(resultaat["stil"] or resultaat["type_of_kant_verschilt"] or resultaat["gemeld"])
    sys.exit(int(stop))
