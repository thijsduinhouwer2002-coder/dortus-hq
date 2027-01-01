#!/usr/bin/env python3
"""Zet goedgekeurde meldingen van de automatische keurder letterlijk in het archief.

Gebruik: python3 organisatie/controle/berichten_archief.py berichten/bram.md [meer bestanden]

Waarom: berichten/<naam>.md mag hooguit 60.000 tekens zijn (check.py). Op 1 jan 2027 liep bram.md daaroverheen
en kon de keurder niets meer opslaan.

Wat verhuist: alleen een melding die precies de vorm heeft die keurder.py schrijft, met "akkoord ja".
De nieuwste BEWAAR goedgekeurde meldingen blijven staan. Alles wat ook maar iets anders is blijft ook staan:
"akkoord nee", de week-test, de beeldvergelijking, berichten van mensen, en een melding waar iemand iets onder schreef.
Archief: berichten/archief/<naam>-goedgekeurd-<jaar>-<maand>.md, de maand van de melding zelf.
"""
import os
import re
import sys

BEWAAR = 10
MAANDEN = ["jan", "feb", "mrt", "apr", "mei", "jun", "jul", "aug", "sep", "okt", "nov", "dec"]
JA = re.compile(
    r"^## \d{1,2} (" + "|".join(MAANDEN) + r") (\d{4}) ±\d\d:\d\d NL, van de automatische keurder: [a-z0-9-]+ akkoord ja\n"
    r"Keuring van [^\n]* blijven bij Daan en Iris\.\n"
    r"Webpagina's lees je met [^\n]* dan staat alles stil\.\n"
    r"\n*(?=^## |\Z)", re.M)


def splits(tekst):
    """Geeft (wat blijft, {jaar-maand: tekst voor het archief}). Volgorde en tekst blijven letterlijk gelijk."""
    alle = list(JA.finditer(tekst))
    weg = alle[:-BEWAAR] if BEWAAR else alle
    blijft, archief, plek = [], {}, 0
    for m in weg:
        blijft.append(tekst[plek:m.start()])
        plek = m.end()
        sleutel = f"{m.group(2)}-{MAANDEN.index(m.group(1)) + 1:02d}"
        archief[sleutel] = archief.get(sleutel, "") + m.group(0).rstrip("\n") + "\n\n"
    blijft.append(tekst[plek:])
    return "".join(blijft), archief


def lees(pad):
    with open(pad, encoding="utf-8", newline="") as f:
        return f.read()


def schrijf(pad, tekst):
    with open(pad + ".nieuw", "w", encoding="utf-8", newline="") as f:
        f.write(tekst)
    os.replace(pad + ".nieuw", pad)   # nooit een half bestand


def verwerk(pad):
    blijft, archief = splits(lees(pad))
    naam = os.path.basename(pad)[:-3]
    map_ = os.path.join(os.path.dirname(pad), "archief")
    aantal = 0
    for maand, stuk in sorted(archief.items()):
        doel = os.path.join(map_, f"{naam}-goedgekeurd-{maand}.md")
        os.makedirs(map_, exist_ok=True)
        if os.path.exists(doel):
            oud = lees(doel).rstrip("\n") + "\n\n"
        else:
            oud = f"# Goedgekeurde meldingen van de automatische keurder aan {naam}, {maand} (nieuwer: berichten/{naam}.md)\n\n"
        schrijf(doel, oud + stuk.rstrip("\n") + "\n")
        aantal += len(JA.findall(stuk))
    if aantal:
        schrijf(pad, blijft)   # pas als het archief er staat
    print(f"{pad}: {aantal} goedgekeurde meldingen naar het archief")
    return aantal


if __name__ == "__main__":
    for p in sys.argv[1:]:
        verwerk(p)
