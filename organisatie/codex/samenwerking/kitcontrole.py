"""Vergelijk de onderdelenlijst van een Dortus-voorbeeldkit met de ZIP, zonder uitpakken.

Gebruik: python3 kitcontrole.py E.zip G.zip
Controleert inhoudsopgave en leesbaarheid. Een geslaagde controle zegt niets over
ontbrekende gewrichten in het ontwerp, maatvoering, geometrie of passing.
"""
import argparse
from collections import Counter
from pathlib import Path
import re
from zipfile import BadZipFile, ZipFile


def controle(pad):
    with ZipFile(pad) as kit:
        namen = kit.namelist()
        if namen.count("README.txt") != 1:
            raise ValueError("Verwacht één README.txt")
        tekst = kit.read("README.txt").decode("utf-8-sig").splitlines()
        blokken = [(i, m) for i, regel in enumerate(tekst)
                   if (m := re.match(r"^parts/ \((\d+) files\):", regel))]
        if len(blokken) != 1:
            raise ValueError("Geen eenduidige onderdelenlijst")
        begin, kop = blokken[0]
        einde = next((i for i in range(begin + 1, len(tekst))
                      if tekst[i].startswith("fit_test/ (")), None)
        if einde is None:
            raise ValueError("Einde onderdelenlijst ontbreekt")
        verwacht = [regel.strip() for regel in tekst[begin + 1:einde]]
        if len(verwacht) != int(kop[1]) or len(verwacht) < 2:
            raise ValueError("Aantal onderdelen wijkt af of is te klein")
        if any(not re.fullmatch(r"[^/\\]+\.stl", n, re.I) for n in verwacht):
            raise ValueError("Ongeldige STL-naam")
        if len(set(n.casefold() for n in verwacht)) != len(verwacht):
            raise ValueError("Dubbele naam in onderdelenlijst")
        vereist = Counter("parts/" + n for n in verwacht)
        aanwezig = Counter(n for n in namen if n.startswith("parts/") and n.lower().endswith(".stl"))
        if vereist != aanwezig:
            raise ValueError(f"ontbreekt {list(vereist-aanwezig)}, extra of dubbel {list(aanwezig-vereist)}")
        for naam in vereist:
            if not kit.getinfo(naam).file_size:
                raise ValueError(f"Leeg bestand {naam}")
            with kit.open(naam) as bron:
                while bron.read(65536):
                    pass  # Lees tot het einde zodat zipfile de CRC controleert.
        return len(verwacht)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("kits", nargs="+", type=Path)
    mislukt = False
    for pad in parser.parse_args().kits:
        try:
            print(pad.name, controle(pad), "onderdelen volgens lijst, leesbaar")
        except (BadZipFile, OSError, ValueError, RuntimeError) as fout:
            print(pad.name, "STOP", fout)
            mislukt = True
    raise SystemExit(int(mislukt))
