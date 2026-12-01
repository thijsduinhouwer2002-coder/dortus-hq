# Hol 2.0: kamers feller en levendiger (Mila, #688), code op tak `hol2-proef` commit ed2e2437

Waarom: Thijs 30 nov 19:40 "wat meer flair, kamers wat mooier maken"; de blinde test zei vier keer "too dark and sparse", "dull" (DERDEN: `organisatie/blindtest/uitslag/hats-speelscherm-hol2-d35eb8b-2026-11-30-1448.md`).

Wat er veranderde voor de speler (spelregels gelijk):
- **Feller palet.** Aarde warm oranjebruin en lichter (de donkere laag over elke verdieping van 0,4 naar 0,12), gras frisser, vloeren lichter hout, kamers een lichte crème wand. Zo heeft elk een eigen toon: kamer licht, aarde midden, helden en Gloop daar fel tegenaan.
- **Elke kamer een eigen sfeer in kleur.** De wand krijgt de kleur van zijn thema: schatkamer goud, werkplaats en keuken oranje, slaapkamer roze, bibliotheek blauwgroen, kerker koel blauw (spin) en koel paars (geraamte), wapenkamer staal, hoedenkamer lila. Buren hebben nooit hetzelfde thema, dus nooit dezelfde kleur. Bovenste stenen een tint lichter (licht van boven).
- **Altijd iets dat beweegt** (levende laag, een paar pixels per kamer, geen rng): vlamtong van 1 tot 3 px en zwevend stof bij elke fakkel, fakkelgloed wijder; zzz boven het bed, bubbels en damp uit de kookpot, een ster die over het goud springt, een druppel die in de kerker van het plafond valt en spat, wapperende pluim en glans op het harnas, flakkerende kaars op de boekenkast, een muisje dat bij de kapstok heen en weer rent. Daarnaast de vleermuizen van Sanne.

Beelden (GEZIEN, Godot 4.3 onder Xvfb, `--write-movie --fixed-fps 1`, `film=2 zaad=7 hoogte=120` beeld 90, en `film=3 zaad=11 hoogte=216` beeld 60; doorzichtige lucht op hetzelfde blauwe bureaublad als eerdere sets):
- `scherm-hol2-688-ware-maat.png` en `scherm-hol2-688-dichtbij.png`: de kandidaten voor de blinde test.
- `voor-boven-na-onder-2x.png`: boven d35eb8b-stand (2d2daaf1), onder nu.
- `strook-120-1x-na.png`, `strook-216-1x-na.png`: hele strook op ware maat.
- `leven-3x-6s.gif`, `leven-rechts-3x-6s.gif`: 6 s op 6 beelden per s, 3x, om de beweging te zien.

Toetsen (GEZIEN, Linux): de 11 van main en toets_hol2 0 FOUT. Twee regels van de toets hielden me binnen de lijnen: wandkleur onder alpha 0,3 (niet dekkend op bouwplek of ladder) en fakkellicht onder 0,14. Film=2 op 120 en film=3 op 216: 0 SCRIPT ERROR.

Nog niet gedaan: geen echte tuinkamer als nieuw thema (de acht thema's bleven); CPU niet opnieuw gemeten (de levende laag tekent nu ±6 kleine rechthoeken per kamer en 3 per fakkel extra, GOK: verwaarloosbaar naast de vleermuizen).

## Ronde 2, 1 dec ±10:00 NL (Mila): kamerkleuren uit elkaar (Daan #700 moet 1 en 2)
Daan: slaapkamer (roze) en hoedenkamer (lila) lazen allebei roze; keuken oranje leek op de buren. Oorzaak: op de warme crème wand verdwijnt blauw en paars bij alpha 0,28. Kleinste verschil tussen twee thema's was 4 in Lab (spinkerker en geraamtekerker), slaapkamer en keuken 13 (GEZIEN, `tinten_verschil.py`).
- Tak `hol2-proef` 76f43f13 (`hol2/sier.gd` WAND_TINT): keuken terracotta rood, hoedenkamer echt paars, bibliotheek groen, spinkerker mossig blauwgroen, geraamtekerker donker paars, wapenkamer staalblauw, schatkamer goud, slaapkamer roze. Alpha 0,40 tot 0,44: de stenen blijven zichtbaar. Kleinste verschil nu 22 (spinkerker en wapenkamer), keuken tegen slaapkamer 27 (GEZIEN, berekend).
- Toets `hol2_sier`: de wandtint telt niet als dekkend vlak (bouwplekken worden er na getekend, in `kaart.gd`), maar moet onder 0,5 blijven. 12 toetsen 0 FOUT, film=2 (100 s) en film=3 (70 s) 0 SCRIPT ERROR (GEZIEN, Linux, Godot 4.3, Xvfb).
- `tinten-voor-boven-na-onder-2x.png`: film=2 zaad=7 op 94 s, boven a80190c0, onder 76f43f13.
- `tinten-216-acht-kamers-1x.png` en `-2x.png`: film=3 zaad=11 hoogte=216, alle acht thema's open.
- `bureau-1080-tinten-notes.png`: ware maat op een bureaublad voor de blinde test (set `hats-speelscherm-hol2-76f43f13`). De strook is met zijn echte doorzichtigheid op het bureaublad gelegd, dus de lege bouwplekken in het gras zijn grijs zoals op Windows, niet zwart zoals in Xvfb.
