# Regisseur 54: Short gratis Click Joints "What if it bends too far?" (houten tekenpop, knie voorbij de grens), do 3 dec 2026

Geen open regisseur-issue; volgens `organisatie/visie.md` (2 Shorts per dag, alles naar de gratis versie). Za 12 dec had geen geldige YouTube Short (tip-speling is vervallen). Nieuw tegenover 46 tot 53: wat er gebeurt als je voorbij het gemeten bereik buigt. De add-on kleurt de waaier rood met "+15° past limit" (echte tekening van de add-on in de weergave); terug binnen het bereik is het rood weg.

Lokaal opgenomen in een cloudsessie (do 3 dec ±04:30 NL): Blender 5.3.0 met interface onder Xvfb 1080x1920, schoon profiel, Click Joints 0.1.4 echt via Get Extensions (GEZIEN, film.json `versie [[0, 1, 4]]`).

- Proef vooraf in -b met de zip van 0.1.4 van extensions.blender.org (GEZIEN): knie (18/-1/60, as naar de enkel) Good fit, grens 30,4° in alle 8 richtingen; Bend 29 geeft 0 rode vlakken, 32 geeft 10, 45 geeft 35 (in richting 0°, 45°, 90° en 135° gelijk).
- `stl54.py`: kopie van `regisseur-53/stl53.py`; nieuw: Solid met kleur volgens Material (Blender-standaard) en één materiaal "Wood" op de figuur, dan na de pose op 29° een tweede echte sleep aan Bend tot 45°, echt inzoomen op de knie, terugslepen tot 24°. Geen export.
- `neem_op.sh <map>` (±7 min), STL met `regisseur-50/prep50.py`; Blender 5.3.0 in /tmp/blender, mss en python-xlib in /tmp/pylib.
- `montage54.py`: kopie van montage53.py met nieuwe zinnen en één loep (uitvergroting van hetzelfde beeld) op de rode waaier zolang hij groot in beeld is. `python3 montage54.py <map> 623.mp3 175.9 uit.mp4 poppins` en `--eerste`.
- Uitkomst (film.json, GEZIEN): pose 28,9° rood 0; pose 45,0° rood 35 vlakken (binnen de kogel, niet te zien; wat je ziet is de rode waaier); terug 23,7° rood 0; vangnet leeg.
- Controle en kaart: `marketing/wachtrij/2026-12-12-yt-short-gratis-te-ver.md`.
