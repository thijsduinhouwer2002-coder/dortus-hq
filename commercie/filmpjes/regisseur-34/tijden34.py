#!/usr/bin/env python3
"""Stem eerst voor de Short Pro "STL zonder rig" (regisseur-34, Regisseur 28 nov 2026).

Gebruikt tijden_lang.py van regisseur-32 (knippen van de mp3 van Max met stem/splits.py, zinnen op vaste pauzes,
tijden.json), maar leest de 8 zinnen uit het blok "## Versie 2" van voorlees.md. Eén hoofdstuk, dus geen labels.
Korter dan de lange video: pauze 0,35 s, staart 1,6 s.
    STEM_MP3=pro-stl-elevenlabs.mp3 python3 tijden34.py <uitmap>      (zonder STEM_MP3: Kokoro, alleen als proef)"""
import os
import re
import sys
from pathlib import Path

HIER = Path(__file__).resolve().parent
os.environ.setdefault("PAUZE", "0.35")
os.environ.setdefault("STAART", "1.6")
os.environ.setdefault("VOORLOOP", "0.25")
sys.path.insert(0, str(HIER.parent / "regisseur-32"))
import tijden_lang as tl  # noqa: E402


def lees_zinnen(pad=HIER / "voorlees.md"):
    zinnen, binnen = [], False
    for regel in pad.read_text().split("\n"):
        if regel.startswith("## "):
            binnen = regel.startswith("## Versie 2")
            continue
        m = re.match(r"(\d+)\. (.+)$", regel.strip())
        if binnen and m:
            zinnen.append({"nr": int(m.group(1)), "tekst": m.group(2).strip(), "hoofdstuk": "Short"})
    assert [z["nr"] for z in zinnen] == list(range(1, 9)), f"verwacht 8 zinnen, kreeg {len(zinnen)}"
    return zinnen


tl.lees_zinnen = lees_zinnen

if __name__ == "__main__":
    tl.main()
