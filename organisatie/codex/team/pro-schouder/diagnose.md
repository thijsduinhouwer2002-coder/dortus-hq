# PRO-SCHOUDER-1812: waarom Pro schouders overslaat (eerste diagnose, vr 18 dec 2026)

Bron: Pro 1.2.30 (zip in dortus-uitgaven). `betaald/rig.py`, `betaald/figuur.py` en `kern/botten.py` in de zip zijn gelijk aan die op main (diff leeg, GEZIEN). Bottenlijst: `commercie/filmpjes/sjabloon/botten_lijst.py`, gedraaid via het Blender-slot, uitslag in `dortus-lokaal/sjabloon/botten.json` (lokaal, niet in de repo).

## Cat Pilot (CatPilot.blend): schouder bestaat niet voor Pro, en dat wordt nergens gemeld

GEZIEN in de bottenlijst. De arm heeft twee botten: `Shoulder.L` (kop op het nekpunt x=0, z=1.333, lengte 0.37, vervormend) en `Forearm.L` (kop x=0.429, z=1.042). Er is geen bovenarmbot.

- `kern/botten.py` `KERNEN["SHOULDER"]` kent `upper_arm`, `upperarm`, `arm`, `shldr`, ... maar niet `shoulder`. Dat is bewust: bij Mixamo, Rigify en Unreal is `shoulder`/`clavicle` het sleutelbeen. `herken("Shoulder.L")` geeft dus None (GEZIEN).
- `gewrichten()` geeft daarom 7 gewrichten: nek, 2 ellebogen, 2 heupen, 2 knieën. Geen schouder (GEZIEN).
- `betaald/rig.py` `_uit_rig` loopt alleen over die lijst. Een gewricht dat nooit in de lijst kwam, komt ook nooit in `overgeslagen`. Daarom noemt de waarschuwing alleen de heupen (GEZIEN in `held/CatPilot-240.json`).

Oorzaak: stille uitval in de herkenning, geen fout in het snijden. Correctie: na `gewrichten()` elk ontbrekend STANDAARD-gewricht melden (zie `schouder.patch`).

Niet doen (GOK, afgeraden): `Shoulder.L` als schouder herkennen. De kop staat midden in de borst op het nekpunt; een kogel daar snijdt door de romp. Het echte schouderpunt is de staart van dat bot. Dat vraagt een eigen regel en een proef, geen minimale correctie.

## Ridder (Knight_0.blend): schouders worden wel gemeld, de reden klopt niet met het log

Geen stille uitval: beide schouders staan in "Skipped" (GEZIEN, `held/Knight0-240.json` en `-320.json`). Wat ik nagemeten heb met `knight_rig.py` (in deze map, via het slot):

- Mijn eerste vermoeden (studio-lader pakt `metarig`) is FOUT. De lader pakt `rig`, de eerste armature, en daar hangen alle meshes aan (GEZIEN: VOLGORDE `['rig', 'metarig']`, `Man`, `Helmet`, `BreastPlate` enz. met Armature-modifier `rig`).
- Op `rig` kiest `gewrichten()` ORG-botten (use_deform False) in plaats van DEF-botten. Het commentaar in `gewrichten()` belooft "de eerste met een vervormend bot gaat voor", de code doet dat niet (GEZIEN). Maar ORG en DEF staan hier op dezelfde plek, ook in de scène (verschil hooguit 3 mm in modelmaat, GEZIEN). Dat is dus niet de oorzaak van de ridder-uitslag.
- Het log (`dortus-lokaal/sjabloon/knight0.log`) zegt bij elke schouderpoging "only a tiny ball fits here (the bone sits near the skin)", met kogels van 3,0 en 3,5 mm op een arm van 22 mm breed (GEZIEN). De lijst voor de koper zegt toch "too close to another joint, keep 26 mm apart". De gemelde reden is dus niet de reden waarop de laatste plekken strandden (GOK: `reden_eerste`/`kleinere_maten` in `betaald/rig.py` zet de "too close" van de eerste plek boven de latere). Ook "bot buiten de dij" op 9 van 12 hoogtes in `[cj-spleet]`: de botten van deze rig lopen dicht langs of buiten de huid van het pantser (GEZIEN in log, oorzaak in de rig GOK).
- Knieën en nek "joint outside the mesh": niet verder uitgezocht. De gemeten afstand van botkop tot huid van `Man` is 0,07 (knie) tot 0,17 (nek) modelmaat, zonder teken, dus binnen of buiten blijft open.

Gevolg: voor de ridder is er geen minimale correctie. Wel een tweede klus: de melding bij de schouder moet de echte reden geven ("the bone sits near the skin"), anders zoekt een koper op de verkeerde plek.

## VRoid E en G (kits-eg-opnieuw): gemeld, niet stil

E: "Right shoulder (joint outside the mesh)". G: "Left shoulder (no clean spot for a shoulder ball on this upper arm (arm touches the body or is short))" (GEZIEN in `E-uitslag.json` en `G-uitslag.json`). Beide gemeld, dus buiten de eis "geen stille uitval". Oorzaak is plaatsing aan één kant terwijl de andere kant lukt: GOK dat de botkop van de bovenarm na Make watertight net buiten de huid valt (E) of dat de arm tegen de romp ligt (G). Niet nagemeten: een herbouw van E of G kost 36 tot 37 minuten Blender per avatar.

Suggestie (GOK, niet getest): in `_uit_rig` bij een kogel met de kop buiten elk deel eerst punten op 10, 20 en 30% langs het bot proberen voor "joint outside the mesh"; `kogel_schuif` schuift daarna toch al langs het bot.

## Correctie: `schouder.patch` (alleen Cat Pilot-soort uitval)

- `kern/botten.py`: nieuwe `ontbrekend(lijst)` en `GEEN_BOT_TEKST`. Meldt een STANDAARD-gewricht zonder herkend bot alleen als hetzelfde lid op die kant het andere gewricht wel heeft (schouder bij elleboog, heup bij knie). Een rig zonder armen of benen meldt niets; Mixamo, Rigify en VRoid melden niets (toets).
- `click_joints/betaald/rig.py`: één regel na `gelukt, overgeslagen = [], []`: die namen gaan in `overgeslagen`.
- `kern/tests/test_kern.py`: `test_ontbrekend_gewricht_gemeld` (Cat Pilot, Mixamo, Rigify, alleen benen, één knie mist).
- Niet aangeraakt: `naden.py`, `e2e/toetsen_dun.py`, `grof_net.py`.

Getest:
- `git apply --check` op main: schoon (GEZIEN).
- `pytest kern/tests/test_kern.py`: 12 geslaagd, ook `test_namen_zoals_pro` (meer dan 100 namen, 0 fout) (GEZIEN).
- Cat Pilot 240 mm met Pro 1.2.30 plus patch (kopie van de zip in mijn kladmap, nooit main): zelfde 5 gewrichten, 6 delen, elk deel 1 stuk, en nu "Skipped: Left shoulder (no bone for this joint found in the rig, so this part stays attached; place it by hand); Right shoulder (...); Left hip (...); Right hip (...)" (GEZIEN, `dortus-lokaal/sjabloon/pro-schouder/CatPilot-240.json` en `cat.log`).
- Niet getest: de e2e-reeks in Blender, en de ridder met de patch (daar verandert niets, want alle vier gewrichten per lid worden herkend).
