# Regisseur 51: Short gratis Click Joints "Will a joint fit in this shoulder?" (houten tekenpop), wo 2 dec 2026

Geen open regisseur-issue; volgens `organisatie/visie.md` (2 Shorts per dag, alles naar de gratis versie). Di 9 dec had geen geldige YouTube Short (pro-robot-delen vervallen). Recept van de Meter (`organisatie/meten/wat-werkt.md`, 1 dec): een korte vraag over één probleem dat je vóór het printen ziet. Nieuw tegenover 46 tot 50: de add-on zegt hier eerst **nee** (te dun) en wijst een betere plek aan.

Lokaal opgenomen in een cloudsessie (wo 2 dec ±10:50 NL): Blender 5.3.0 met interface onder Xvfb 1080x1920, schoon profiel, Click Joints 0.1.4 echt via Get Extensions (GEZIEN, film.json `versie [0, 1, 4]`).

- Proef vooraf in -b met de zip van 0.1.4 van extensions.blender.org (GEZIEN): linkerschouder (27,5/0/175, as naar de elleboog) geeft rood, "Too thin here for a ball joint. Try a thicker spot.", niets gesneden; elleboog (45,5/1/131, as naar de hand) groen, wand 1,61 mm, ±30° in alle 8 richtingen; Direction 315° brengt de hand naar voren.
- `stl51.py`: kopie van `regisseur-50/stl50.py`. Schouder: echte klik op Place joint, melding in de statusbalk; dan echte Ctrl+Z; knip; elleboog: echte klik op Place joint (groen), echte klik op Direction 315°, echte sleep aan de Bend-schuif, echte klik op Export STL.
- Weergave Solid met kleur "Material" (Blender-standaard) en één materiaal "Wood" in houtkleur op de figuur, zodat de groene ring van de add-on te zien is (in 50 stond Single, dan valt de passingkleur weg).
- Opname 1 en 2: de melding stond maar 0,43 s in beeld, omdat Blender die tijd in echte seconden telt en elk opnamebeeld ±0,2 s rekentijd kost. Opname 3: in de 3 s na de klik tekent het script niet zelf en vangt elk beeld op 1/30 s echte tijd (Blender tekent zelf), dus de melding staat zo lang als op een echte pc.
- `neem_op.sh <map>` (±7 min), prep van de STL met `regisseur-50/prep50.py`.
- `montage51.py`: kopie van montage50 met drie stukken (schouder tot vlak voor Ctrl+Z, elleboog, Get Extensions), gele rand om de echte melding zolang het gele icoon van Blender in beeld is. `python3 montage51.py <map> 623.mp3 175.9 uit.mp4 poppins` en `--eerste`.
- Controle en uitkomst: `marketing/wachtrij/2026-12-09-yt-short-gratis-schouder.md`.
