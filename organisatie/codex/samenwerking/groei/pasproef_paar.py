"""Neem alleen het paar 20 uit de nieuwe binaire maak_strip.py-uitvoer.

Gebruik: python3 pasproef_paar.py fit-test-strip.stl paar.stl
Voor deze indeling met vijf kolommen. Keur geometrie en slicer apart.
"""
import hashlib
import struct
import sys
from pathlib import Path


def paar(data):
    aantal, = struct.unpack_from("<I", data, 80)
    if len(data) != 84 + 50 * aantal:
        raise ValueError("Geen complete binaire STL")
    gekozen = []
    vakken = set()
    for i in range(84, len(data), 50):
        vlak = data[i:i + 50]
        punten = list(struct.iter_unpack("<3f", vlak[12:48]))
        kolommen = {round((x - 10) / 30) for x, y, z in punten}
        if len(kolommen) != 1:
            raise ValueError("Vlak loopt over meerdere kolommen")
        kolom = kolommen.pop()
        for x, y, z in punten:
            rij = int(y > 26)
            if abs(x - 10 - 30 * kolom) > 10.001 or not (32 * rij - 0.001 <= y <= 20.001 + 32.4 * rij):
                raise ValueError("Onverwachte afmetingen")
            vakken.add((kolom, rij))
        if kolom == 2:
            gekozen.append(vlak)
    if vakken != {(x, y) for x in range(5) for y in range(2)}:
        raise ValueError("Andere indeling dan vijf paren")
    return data[:80] + struct.pack("<I", len(gekozen)) + b"".join(gekozen)


if __name__ == "__main__":
    bron = Path(sys.argv[1]).read_bytes()
    uitvoer = paar(bron)
    with open(sys.argv[2], "xb") as bestand:
        bestand.write(uitvoer)
    print("Bron en paar:", *(hashlib.sha256(b).hexdigest() for b in (bron, uitvoer)))
