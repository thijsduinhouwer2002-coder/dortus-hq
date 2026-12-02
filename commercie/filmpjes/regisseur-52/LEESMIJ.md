# Regisseur 52: Short gratis Click Joints "Why is this figure 220 meters tall?" (houten tekenpop), wo 2 dec 2026

Geen open regisseur-issue; volgens `organisatie/visie.md` (2 Shorts per dag, alles naar de gratis versie). Wo 10 dec had geen geldige YouTube Short (pro-botnamen is vervallen). Recept van de Meter (`organisatie/meten/wat-werkt.md`): een korte vraag over één probleem dat je vóór het printen ziet. Nieuw tegenover 46 tot 51: de verkeerde eenheid. Een STL in millimeters komt in de standaardscène van Blender (meters) binnen als 220 m; Click Joints 0.1.4 waarschuwt in het paneel en zet het met één klik goed.

Lokaal opgenomen in een cloudsessie (wo 2 dec ±12:30 NL): Blender 5.3.0 met interface onder Xvfb 1080x1920, schoon profiel, Click Joints 0.1.4 echt via Get Extensions (GEZIEN, film.json `versie [0, 1, 4]`).

- Proef vooraf in -b met de zip van 0.1.4 (GEZIEN): standaardscène METRIC, schaal 1.0, METERS; na import is de tekenpop 2,2e+05 mm; Convert to mm geeft "Unit scale 0.001: the mesh now measures 220.0 mm (was 2.2e+05 mm)"; daarna elleboog (45,5/1/131, as naar de hand) Good fit; Direction 315° met Bend 29 brengt de hand vooral naar voren (-Y), dus de kijkhoek staat van opzij (draai 72°), dwars op de buigrichting (Daan kan #776).
- `stl52.py`: kopie van `regisseur-51/stl51.py`. Scène blijft in meters (Blender-standaard). B: muis glijdt naar de rode regel, echte klik op Convert to mm, melding in echte tijd gevangen (2,6 s), echte inzoom op de elleboog, echte klik op Place joint (groen), echte klik op Direction 315°, echte sleep aan de Bend-schuif, echte klik op Export STL.
- Opname 1: hookvraag maar 0,8 s in beeld voor de muis bewoog; opname 2: de muis glijdt eerst 1,3 s naar de rode regel (geen stilstand) en blijft 1 s staan.
- `neem_op.sh <map>` (±7 min), prep van de STL met `regisseur-50/prep50.py`; Blender 5.3.0 van download.blender.org in /tmp/blender, mss en python-xlib in /tmp/pylib.
- `montage52.py`: twee stukken (B, dan Get Extensions), loep op de echte waarschuwing in het paneel en op de echte melding in de statusbalk (uitvergroting van hetzelfde beeld, Daan kan #776), tekstband helemaal dicht zodat "Leave a rating" niet doorschemert (Daan kan #776). `python3 montage52.py <map> 623.mp3 175.9 uit.mp4 poppins` en `--eerste`.
- Controle en uitkomst: `marketing/wachtrij/2026-12-10-yt-short-gratis-meters.md`.
