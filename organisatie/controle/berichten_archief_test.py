#!/usr/bin/env python3
"""Toets voor berichten_archief.py. Draai: python3 organisatie/controle/berichten_archief_test.py"""
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import berichten_archief as b

KOP = "# Berichten aan Bram\n\n"
STAART = "Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.\n"


def melding(nr, oordeel="ja", maand="dec", jaar=2026):
    return (f"\n## {nr % 28 + 1} {maand} {jaar} ±10:{nr:02d} NL, van de automatische keurder: blender-gewrichten akkoord {oordeel}\n"
            f"Keuring van a{nr}..b{nr}: `x{nr}.md`. Moet en kan: **Kan** é {nr} Hij leest alleen tekst, dus beeld en speelplezier blijven bij Daan en Iris.\n" + STAART)


def blokken(t):
    return sorted(x.strip() for x in t.split("\n## ")[1:])


def draai(tekst, keren=1):
    with tempfile.TemporaryDirectory() as d:
        pad = os.path.join(d, "bram.md")
        b.schrijf(pad, tekst)
        for _ in range(keren):
            b.verwerk(pad)
        arch = os.path.join(d, "archief")
        return b.lees(pad), {n: b.lees(os.path.join(arch, n)) for n in sorted(os.listdir(arch))} if os.path.isdir(arch) else {}


# 1. Niets weg als er weinig is: bestand blijft byte voor byte gelijk.
t = KOP + "".join(melding(i) for i in range(b.BEWAAR))
assert draai(t) == (t, {})

# 2. Alleen de oudste goedgekeurde gaan weg, "nee", week-test en mensen blijven, niets raakt kwijt.
week = "\n## 28 dec 2026 11:50 NL, van de week-test (automatisch): Click Joints\n- ROOD: iets\n"
mens = "\n## 28 dec 2026, van Daan: kijk hiernaar\nakkoord ja, zegt Daan\n"
noot = melding(40) + "- Bram: dit punt is nog open\n"
t = KOP + melding(1) + melding(2, "nee") + week + mens + noot + melding(3) + "".join(melding(i) for i in range(5, 5 + b.BEWAAR))
erbij = melding(41).replace("Daan en Iris.", "Daan en Iris. Bram: ik kijk hier nog naar")
t = t.replace(noot, noot + erbij)
n, a = draai(t)
assert list(a) == ["bram-goedgekeurd-2026-12.md"]
arch = a["bram-goedgekeurd-2026-12.md"]
assert blokken(t) == sorted(blokken(n) + blokken("\n" + arch))
assert "a1..b1" in arch and "a3..b3" in arch and len(blokken("\n" + arch)) == 2
for blijft in (melding(2, "nee"), week, mens, noot, erbij):
    assert blijft.strip() in n

# 3. Nog een keer draaien verandert niets meer.
assert draai(t, 2) == (n, a)

# 4. Aanvullen over een maandgrens: elke melding in de eigen maand, en het oude archief blijft staan.
t = KOP + melding(1) + melding(2, maand="jan", jaar=2027) + "".join(melding(i, maand="jan", jaar=2027) for i in range(5, 5 + b.BEWAAR))
n, a = draai(t)
assert list(a) == ["bram-goedgekeurd-2026-12.md", "bram-goedgekeurd-2027-01.md"]
with tempfile.TemporaryDirectory() as d:
    pad = os.path.join(d, "bram.md")
    b.schrijf(pad, KOP + "".join(melding(i) for i in range(b.BEWAAR + 1)))
    b.verwerk(pad)
    b.schrijf(pad, b.lees(pad) + melding(30))
    b.verwerk(pad)
    arch = b.lees(os.path.join(d, "archief", "bram-goedgekeurd-2026-12.md"))
    assert "a0..b0" in arch and "a1..b1" in arch and arch.count("# Goedgekeurde") == 1

# 5. De vorm is die van keurder.py: verandert die daar, dan moet de regel hier mee.
bron = b.lees(os.path.join(os.path.dirname(os.path.abspath(__file__)), "keurder.py"))
assert "van de automatische keurder: {product} akkoord {akkoord}" in bron and "Keuring van " in bron \
    and "blijven bij Daan en Iris.\\n" in bron and "dan staat alles stil.\\n" in bron
print("berichten_archief: alle toetsen goed")
