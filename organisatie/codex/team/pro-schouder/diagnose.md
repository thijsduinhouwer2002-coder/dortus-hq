# PRO-SCHOUDER-1812: waarom Pro schouders overslaat (eerste diagnose, vr 18 dec 2026)

Bron: Pro 1.2.30 (zip in dortus-uitgaven). `betaald/rig.py`, `betaald/figuur.py` en `kern/botten.py` in de zip zijn gelijk aan die op main (diff leeg, GEZIEN). Bottenlijst: `commercie/filmpjes/sjabloon/botten_lijst.py`, gedraaid via het Blender-slot, uitslag in `dortus-lokaal/sjabloon/botten.json` (lokaal, niet in de repo).

## Cat Pilot (CatPilot.blend): schouder bestaat niet voor Pro, en dat wordt nergens gemeld

GEZIEN in de bottenlijst. De arm heeft twee botten: `Shoulder.L` (kop op het nekpunt x=0, z=1.333, lengte 0.37, vervormend) en `Forearm.L` (kop x=0.429, z=1.042). Er is geen bovenarmbot.

- `kern/botten.py` `KERNEN["SHOULDER"]` kent `upper_arm`, `upperarm`, `arm`, `shldr`, ... maar niet `shoulder`. Dat is bewust: bij Mixamo, Rigify en Unreal is `shoulder`/`clavicle` het sleutelbeen. `herken("Shoulder.L")` geeft dus None (GEZIEN).
- `gewrichten()` geeft daarom 7 gewrichten: nek, 2 ellebogen, 2 heupen, 2 knieën. Geen schouder (GEZIEN).
- `betaald/rig.py` `_uit_rig` loopt alleen over die lijst. Een gewricht dat nooit in de lijst kwam, komt ook nooit in `overgeslagen`. Daarom noemt de waarschuwing alleen de heupen (GEZIEN in `held/CatPilot-240.json`).

Oorzaak: stille uitval in de herkenning, geen fout in het snijden. Correctie: na `gewrichten()` elk ontbrekend STANDAARD-gewricht melden (zie `schouder.patch`).

Niet doen (GOK, afgeraden): `Shoulder.L` als schouder herkennen. De kop staat midden in de borst op het nekpunt; een kogel daar snijdt door de romp. Het echte schouderpunt is de staart van dat bot. Dat vraagt een eigen regel en een proef, geen minimale correctie.

## Ridder (Knight_0.blend): eerst de proefopstelling, dan pas Pro

GEZIEN in de bottenlijst: het bestand heeft twee armatures, `rig` (Rigify, 170 botten) en `metarig`. Op `rig` kiest `gewrichten()` ORG-botten (`ORG-upper_arm.L`, `ORG-shin.L`, use_deform False), omdat die in de botvolgorde voor de DEF-botten staan. Het commentaar in `gewrichten()` zegt "de eerste met een vervormend bot gaat voor", maar de code kijkt niet naar use_deform (GEZIEN). In ruststand staan ORG en DEF wel op dezelfde kop, dus dat verklaart de plek niet (GEZIEN: zelfde coördinaten).

GOK, wordt nu nagemeten (`knight_rig.py`): de studio-lader `commercie/filmpjes/studio/figuur_laden.py` neemt de eerste armature (`next(...)`), en dat is waarschijnlijk `metarig`, terwijl de meshes op `rig` staan. Dan zet `rust()` de verkeerde rig in ruststand, wordt de mesh in de houding van `rig` vastgezet en daarna `rig` weggegooid. Het log past daarbij: "[cj-spleet] bot buiten de dij" op 9 van 12 hoogtes, "the bone sits near the skin" bij elke schouderkogel, en knieën en nek "joint outside the mesh". Dan is de ridder-uitslag een fout in onze proefopstelling, niet wat een koper krijgt.

Vervolg in deze map zodra het slot vrij is.
