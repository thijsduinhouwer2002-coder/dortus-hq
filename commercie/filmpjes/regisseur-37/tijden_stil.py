#!/usr/bin/env python3
"""Tijdlijn zonder stem (#527, Regisseur 29 nov 2026).

Leest de regels uit tekst.md en geeft elke regel een tijd in beeld: leestijd uit het aantal woorden
(BASIS + PER_WOORD per woord), of de minimale tijd tussen [ ] als de echte muis meer nodig heeft. Tussen regels PAUZE,
vóór een nieuw hoofdstuk HOOFDSTUK_PAUZE. Schrijft hetzelfde tijden.json als regisseur-32/tijden_lang.py, zodat
regisseur-32/cuts_lang.py (CC_TIJDEN) de echte opname op deze regels laat wachten, plus een stille stem-lang.wav.
    python3 tijden_stil.py <uitmap>"""
import json
import os
import re
import sys
import wave
from pathlib import Path

HIER = Path(__file__).resolve().parent
VOORLOOP = float(os.environ.get("VOORLOOP", "0.35"))
PAUZE = float(os.environ.get("PAUZE", "0.3"))
HOOFDSTUK_PAUZE = float(os.environ.get("HOOFDSTUK_PAUZE", "0.6"))
STAART = float(os.environ.get("STAART", "2.4"))
BASIS, PER_WOORD = 0.85, 0.27
SR = 24000


def lees_regels(pad=HIER / "tekst.md"):
    uit, hoofdstuk = [], None
    for regel in pad.read_text().split("\n"):
        r = regel.strip()
        m = re.match(r"\*\*(.+?)\*\*$", r)
        if m:
            hoofdstuk = m.group(1)
            continue
        m = re.match(r"(\d+)\. (?:\[([\d.]+)\] )?(.+)$", r)
        if m and hoofdstuk:
            tekst = m.group(3).strip()
            woorden = len(tekst.replace(" / ", " ").split())
            duur = max(BASIS + PER_WOORD * woorden, float(m.group(2) or 0))
            for deel in tekst.split(" / "):
                assert len(deel.split()) <= 6, f"meer dan 6 woorden op een regel: {deel}"
            uit.append({"nr": int(m.group(1)), "tekst": tekst, "hoofdstuk": hoofdstuk, "duur": round(duur, 2)})
    assert [z["nr"] for z in uit] == list(range(1, len(uit) + 1)), "regels niet op volgorde"
    return uit


def main():
    uit = Path(sys.argv[1])
    uit.mkdir(parents=True, exist_ok=True)
    zinnen = lees_regels()
    t = VOORLOOP
    for i, z in enumerate(zinnen):
        if i:
            t += HOOFDSTUK_PAUZE if z["hoofdstuk"] != zinnen[i - 1]["hoofdstuk"] else PAUZE
        z["begin"], z["eind"] = round(t, 3), round(t + z.pop("duur"), 3)
        t = z["eind"]
    lengte = round(t + STAART, 3)
    with wave.open(str(uit / "stem-lang.wav"), "wb") as wf:   # stil: de film heeft geen stem
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(b"\0\0" * int(lengte * SR))
    hoofdstukken = []
    for z in zinnen:
        if not hoofdstukken or hoofdstukken[-1]["naam"] != z["hoofdstuk"]:
            hoofdstukken.append({"naam": z["hoofdstuk"], "begin": z["begin"]})
    (uit / "tijden.json").write_text(json.dumps({"stem": {"soort": "stil"}, "lengte": lengte, "zinnen": zinnen,
                                                 "hoofdstukken": hoofdstukken}, indent=1, ensure_ascii=False))
    print(f"tijden: {len(zinnen)} regels, film {lengte:.1f} s, zonder stem")


if __name__ == "__main__":
    main()
