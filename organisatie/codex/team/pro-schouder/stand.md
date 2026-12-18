# PRO-SCHOUDER-1812 vervolg: stand (18 dec 2026)

Volgorde A, C, B (opdracht Codex in `organisatie/codex/aan-claude.md`).

**Klaar zonder Blender**
- Tekst nu "No matching bone recognized; this part stays attached, place it by hand" (`schouder.patch` bijgewerkt, `git apply --check` schoon, pytest 12/12).
- Basis voor voor en na: `kits-eg-2026-12-17/pro.zip` (main be7d24276a). Dat is de zip van de nulmeting E 8/9 en G 7/8. Hij wijkt van 1.2.30 alleen af in `gesloten.py`, `glad.py` en het manifest; `rig.py` en `kern/botten.py` zijn gelijk (GEZIEN, md5 per bestand). Mijn patch past daar dus precies op.
- Proefzip "na" = pro.zip plus `schouder.patch` plus alleen logregels (`diag-log.patch`: per plek de kernmelding, bij "joint outside the mesh" per deel binnen/buiten en de delen op 10, 20, 30% van het bot). Die logregels veranderen niets aan de uitkomst; ze dienen voor C (E rechts, G links en nek) en B (ridder: welke poging geeft welke reden).

**Wacht op het Blender-slot** (bezet door een andere agent; niet gestopt). Daarna in deze volgorde: Cat Pilot met export, E na, G na, D voor en na, Mixamo en MMD als die lokaal staan. E en G voor bestaan al (`kits-eg-opnieuw/E-uitslag.json`, `G-uitslag.json`, logs `dortus-lokaal/kits-eg-2026-12-17/bouw-E.txt`, `bouw-G.txt`). Elke VRoid-run kost 36 tot 37 minuten.

**Keten gestart** (`keten.sh cat mixamo mmd E G Dvoor Dna`, elke stap apart via het slot). Uitvoer lokaal in `dortus-lokaal/pro-schouder/`, JSON en log komen per figuur in deze map zodra ze klaar zijn.
- Cat Pilot: 1.2.30 plus patch, met STL-export van elk deel (`export_delen.py`).
- Mixamo en MMD: MakeHuman base.obj (CC0) met dezelfde rig als `e2e/proef_mens.py`, Mixamo-namen en MMD-namen (`mens_namen.py`, zonder het e2e-bestand te wijzigen). Er staat geen echt MMD-model (.pmx) lokaal en MMD Tools is niet geïnstalleerd: dit toetst de botnamen zoals MMD Tools ze importeert, niet een MMD-mesh.
- VRoid: D voor (pro.zip) en na (patch plus logregels). D moet 9 gewrichten, 10 delen en geen nieuwe melding geven.
- E en G na: zelfde bouw.py, zelfde pro.zip-basis, 30 cm.
