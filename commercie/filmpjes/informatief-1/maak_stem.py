#!/usr/bin/env python3
"""Stem voor de informatieve pilot: per zin een wav met Kokoro (via ../stem/stem.py), lengtes in stem.json.

Gebruik: KOKORO_MODEL=... KOKORO_VOICES=... python maak_stem.py <script.json> <uitmap>
Snelheid en stem komen uit het script (sneller dan de standaard 0,95: de best bekeken uitleg-Shorts praten
2,5 tot 4,4 woorden per seconde, zie ../formule-informatief.md)."""
import json
import os
import sys
from pathlib import Path

HIER = Path(__file__).resolve().parent
sys.path.insert(0, str(HIER.parent / "stem"))

script = json.loads(Path(sys.argv[1]).read_text(encoding="utf8"))
os.environ.setdefault("KOKORO_STEM", script["stem"]["stemnaam"])
os.environ.setdefault("KOKORO_SNELHEID", str(script["stem"]["snelheid"]))
import stem  # noqa: E402

uit, info = stem.maak_zinnen(script["zinnen"], sys.argv[2])
Path(sys.argv[2], "stem.json").write_text(json.dumps({"zinnen": uit, "info": info}, indent=1), encoding="utf8")
print("totaal", round(sum(z["duur"] for z in uit), 2), "s")
