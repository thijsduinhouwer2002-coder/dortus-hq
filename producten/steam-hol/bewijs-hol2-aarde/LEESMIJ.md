# Hol 2.0: geen kale aarde, geen stippelvak op het gras (Sanne 1 dec, #686, Daan #712 kan 2 en 4)

Tak `hol2-proef` 006ed894 (op Olaf a80190c0 en Mila 76f43f13). Spelregels, kaart en balans gelijk (eigen zaad 6861 voor de nieuwe stap).

Wat de speler ziet:
- **Aarde tussen de kamers** (Daan #712 kan 2, "Rusty heeft geen enkele lege tegel"): om de 8 tot 16 spelpx iets in de aarde: steentjes, een bot, een cyaan of paars kristal, een oude pot met munten, een wormgang met een roze worm aan het eind. Alleen in de bovenste 24 spelpx, dus nooit achter een lopende held (20 spelpx), nooit over een ladder of in een kamer. Op 1080 (schaal 2) 89 dingen in de twee open verdiepingen (GEZIEN, toets).
- **Lege bedplek op het gras** (Daan #712 kan 4, "stippelvakjes lezen als een fout"): nu een omgespit akkertje (ruggen en voren) met twee paaltjes, een touwtje en een wit labeltje. Lichter dan een bed (donkere aarde in een houten rand), dus leeg en vol blijven uit elkaar. De stippelvakken binnen de kamers (bouwplekken) blijven zoals ze zijn.

Bewijs (GEZIEN, Linux, Godot 4.3, Xvfb, `--write-movie --fixed-fps 1`):
- `voor-boven-na-onder-2x.png`: film=2 zaad=7 hoogte=120 schaal=1, beeld 90, linkerhelft; boven 76f43f13, onder 006ed894.
- `zoom-voor-na-5x.png`: hetzelfde, x 420 tot 720, 5x.
- `na-1x.png`: hele strook op 1x. `film3-216-1x.png`: film=3 zaad=11 hoogte=216, drie verdiepingen.
- `strook-aarde-1080.png` en `bureau-aarde-notes.png`: film=2 zaad=7 schaal=2 beeld 94 (Godot schreef 960 x 120, elke pixel 2x NEAREST, zoals het spel op schaal 2 doet), op het bureaublad met `itch/maak_schermen.py ... -1 notes` (main). Voor de blinde test `hats-hol2-aarde`.

Toetsen (GEZIEN, Linux): de 11 van main en toets_hol2 0 FOUT; toets `hol2_sier` 1 regel erbij (aarde vol, minstens 20 dingen, nooit in een kamer of waar helden lopen). Film=2 (100 s) en film=3 (70 s): 0 SCRIPT ERROR. CPU: alles zit in het vaste beeld dat één keer gebakken wordt (`kaart.gd _draw`), dus geen kosten per beeld (GOK: niet gemeten).
