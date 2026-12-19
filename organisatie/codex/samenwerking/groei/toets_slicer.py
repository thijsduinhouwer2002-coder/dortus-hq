"""Interne vergelijking met CuraEngine 4.13.0. Geen printeraansturing.
python3 toets_slicer.py /pad/CuraEngine definities voor na [0.2|0.16|0.12]
Eerste laag steeds 0,2 mm. Exit 2 bij afwijking van LAYER_COUNT.
Gebruik fdmprinter.def.json en fdmextruder.def.json uit
https://github.com/Ultimaker/Cura/tree/4.13.0/resources/definitions
Vergelijk G0 en G1 vanaf laag 0. Tijdelijke G-code is geen printadvies.
"""
import hashlib
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile


def meet(engine, defs, pad, doel, hoogte="0.2"):
    opties = ["center_object=true", f"layer_height={hoogte}", "layer_height_0=0.2",
              "adhesion_type=none", "support_enable=false"]
    cmd = [str(engine), "slice", "-m1", "-j", str(defs / "fdmprinter.def.json")]
    for optie in opties:
        cmd.extend(["-s", optie])
    doel.unlink(missing_ok=True)
    run = subprocess.run(cmd + ["-o", str(doel), "-l", str(pad)], timeout=180,
                         env=dict(os.environ, CURA_ENGINE_SEARCH_PATH=str(defs)),
                         stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    if run.returncode or "[ERROR]" in run.stdout:
        raise RuntimeError(f"{pad.name}: {run.stdout[-500:]}")
    waarschuwingen = [r[:150] for r in run.stdout.splitlines()
                      if r.startswith("[WARNING]") and " -s " not in r]
    return analyse(doel, pad, waarschuwingen)


def analyse(doel, pad, waarschuwingen):
    verwacht = None
    per_laag = {}
    laag = None
    lagen = set()
    beweging = hashlib.sha256()
    with doel.open() as bestand:
        for regel in bestand:
            if regel.startswith(";LAYER_COUNT:"):
                verwacht = int(regel.split(":")[1])
            if regel.startswith(";LAYER:"):
                laag = int(regel.split(":")[1])
                per_laag[laag] = hashlib.sha256()
                beweging.update(regel.encode())
            if laag is None or not regel.startswith(("G0 ", "G1 ")):
                continue
            beweging.update(regel.encode())
            per_laag[laag].update(regel.split(" E")[0].rstrip().encode() + b"\n")
            if regel.startswith("G1 ") and " E" in regel and re.search(r" [XY]", regel):
                lagen.add(laag)
    if not lagen or lagen != set(range(max(lagen) + 1)):
        raise ValueError(f"{pad.name}: ontbrekende lagen met extrusiebewegingen")
    if verwacht is None or verwacht <= 0:
        raise ValueError(f"{pad.name}: LAYER_COUNT ontbreekt of is ongeldig")
    return (len(lagen), beweging.hexdigest(), waarschuwingen,
            {k: v.digest() for k, v in per_laag.items()}, verwacht)


if __name__ == "__main__":
    hoogte = sys.argv[5] if len(sys.argv) == 6 else "0.2"
    if len(sys.argv) not in (5, 6) or hoogte not in ("0.2", "0.16", "0.12"):
        sys.exit(__doc__)
    engine, defs, voor, na = (Path(s).resolve() for s in sys.argv[1:5])
    afwijking = False
    namen = sorted(p.name for p in voor.glob("*.stl"))
    if not namen or namen != sorted(p.name for p in na.glob("*.stl")):
        sys.exit("Lege of verschillende sets")
    with tempfile.TemporaryDirectory() as tmp:
        for naam in namen:
            a, b = [meet(engine, defs, mapnaam / naam, Path(tmp) / "deel.gcode", hoogte)
                    for mapnaam in (voor, na)]
            print(naam, a[0], b[0], "gelijk" if a[1] == b[1] else "afwijkend", flush=True)
            for fase, meting in (("voor", a), ("na", b)):
                if meting[0] != meting[4]:
                    afwijking = True
                    print(f"  {fase} bij {hoogte} mm: {meting[0]} lagen met extrusie "
                          f"tegen {meting[4]} aangekondigd")
            if a[1] != b[1]:
                print("  Afwijkende lagen zonder E-waarden",
                      sorted(k for k in a[3].keys() | b[3].keys() if a[3].get(k) != b[3].get(k)))
            for melding in sorted(set(a[2] + b[2])):
                print("  ", melding, "voor", a[2].count(melding), "na", b[2].count(melding))
    if afwijking:
        sys.exit(2)
