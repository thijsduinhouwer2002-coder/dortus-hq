"""Onafhankelijke tegenproef op N5: blijft de knop staan en krijgt alleen de oude download een alarm?

Draaien vanuit de repo-wortel: python -I organisatie/codex/team/rollen-2112/n5-proef/tegenproef_knop_download.py
Gebruikt toets() uit pakket_tegen_tekst.py ongewijzigd. Leest alleen.
LIVE = letterlijk van de openbare pagina (curl 21 dec 2026, 21:1x NL). K3 = uit strip-winkel-k3.md. ZELF = zelf bedacht.
"""
import importlib.util
import sys
from pathlib import Path

spec = importlib.util.spec_from_file_location("n5", Path(__file__).with_name("pakket_tegen_tekst.py"))
n5 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(n5)

STL = "https://dortus.com/click-joints/fit-test-strip.stl"
KNOP = [  # moet stil blijven
    ("LIVE Gumroad Pro, stap 2", "pro", "Print the Fit test strip first: every printer is different. Click Fit test: ball, then Export STL."),
    ("LIVE Gumroad Pro, functielijst", "pro", "Fit test strip (0.10 to 0.30 mm), body-part buttons for models without a rig, and Make figurine with a magnet base."),
    ("LIVE /click-joints/, stap Pro-knop, pagina als gratis", "gratis", "Print the Fit test strip first: every printer is different. Click Fit test: ball, then Export STL."),
    ("LIVE /click-joints/, Pro-lijst, pagina als gratis", "gratis", "Fit test strip, body-part buttons"),
    ("LIVE /click-joints/, melding over de strip", "gratis", "The free fit test strip is being updated to the current joint shape."),
    ("ZELF knop met Pro in de zin", "gratis", "Click Fit test strip in Click Joints Pro."),
]
DOWNLOAD = [  # moet alarm geven
    ("K3 itch gratis", "gratis", n5.K3[0][2]),
    ("K3 BOOTH gratis", "gratis", n5.K3[2][2]),
    ("ZELF directe STL-link, gratis tekst", "gratis", f"Download the fit test strip: {STL}"),
    ("ZELF directe STL-link, Pro-tekst", "pro", f"Download the fit test strip: {STL}"),
    ("ZELF anker in Pro-tekst", "pro", n5.K3[0][2]),
    ("ZELF gratis tekst die Pro noemt", "gratis", f"Pro makes its own, or download the fit test strip here: {STL}"),
    ("ZELF alleen de STL-link", "gratis", f"Print this first: {STL}"),
]


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    fout = 0
    for kop, rijen, moet in (("KNOP, moet stil", KNOP, False), ("DOWNLOAD, moet alarm", DOWNLOAD, True)):
        goed = 0
        print(f"== {kop} ==")
        for naam, product, tekst in rijen:
            alarm = bool(n5.toets(tekst, product))
            goed += alarm == moet
            print(f"{'goed' if alarm == moet else 'FOUT'}  {'alarm' if alarm else 'stil '}  {naam}")
        print(f"{goed}/{len(rijen)} goed\n")
        fout += len(rijen) - goed
    return 1 if fout else 0


if __name__ == "__main__":
    sys.exit(main())
