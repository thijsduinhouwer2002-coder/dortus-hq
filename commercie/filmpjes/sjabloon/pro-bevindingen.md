# Pro-bevindingen op CC0-figuren (do 17 dec 2026), productinformatie voor Codex

Gedraaid met Click Joints Pro 1.2.30 (`dortus-uitgaven/click-joints-pro-1.2.30/click_joints_pro-1.2.30.zip`), Blender 5.3.0, headless. Daarvoor gebruikte ik `sjabloon/pro_run.sh`: dat roept `commercie/filmpjes/studio/proef_figuur.py` aan met lege Blender-instellingen. Het figuur wordt geladen met `figuur_laden.laad` (rusthouding, schaal op hoogte, Make watertight met voxel 0,6 mm), daarna komt Figure from rig met speling 0,2 mm. Bewijs: de json's in deze map, `held/CatPilot-240.json` en `held/Knight0-240.json`, en lokaal `dortus-lokaal/sjabloon/pro/*.json` en `*.log` (Knight0-320 daar ook). Botnamen zijn nog niet uitgelezen: de lijst (`kern.botten.herken` op elk bot, met use_deform en positie) stond klaar, maar het Blender-slot was bezet en ik heb hem gestopt om het slot vrij te laten. Het script staat in `botten_lijst.py`. Dat is de eerste stap voor wie dit oppakt.

Bronnen (CC0 nagekeken met curl, "License(s): CC0" op de pagina):
- Cat Pilot: https://opengameart.org/content/cat-pilot-rigged-animated (CatPilot.blend)
- Gepantserde ridder: https://opengameart.org/content/knight-rigged-mid-poly (Knight_0.blend, Rigify-rig). Zwaard en schild weggelaten.

| Figuur | Hoogte | Delen | Gewrichten (GEZIEN) | Overgeslagen (melding van Pro) |
|---|---|---|---|---|
| Cat Pilot | 240 mm | 6 | ellebogen en knieën scharnier 0 tot 135°, nek kogel ±25° | beide heupen: "no room on this 20 mm bone for a ball joint next to the knee" |
| Ridder | 240 mm | 5 | ellebogen scharnier 0 tot 135°, linkerheup kogel ±30°, rechterheup scharnier 0 tot 60° | knieën en nek: "joint outside the mesh"; schouders: "too close to another joint, keep 26 mm apart" |
| Ridder | 320 mm | 5 | linkerelleboog 0 tot 108°, rechterelleboog 0 tot 76°, heupen kogel ±20° en ±25° | knieën en nek: "joint outside the mesh"; schouders: "too close to another joint, keep 36 mm apart" |

## 1. Cat Pilot: de schouders worden stil niet geplaatst en ook niet gemeld
- **Wat een koper merkt:** hij krijgt een figuur waarvan de bovenarmen aan de romp vastzitten. De waarschuwing noemt alleen de heupen ("Skipped: Left hip ...; Right hip ..."). Hij denkt dus dat de schouders gelukt zijn of nooit bestonden.
- **Bewijs:** `CatPilot-240.json`: 5 gewrichten, `overgeslagen` noemt alleen de heupen. Er is geen deel "upper arm": de bovenarm zit in "Figuur body".
- **Vermoedelijke plek:** `kern/botten.py`, `gewrichten()` en `herken()`. Een gewricht komt alleen in de lijst als de botnaam herkend wordt. Wordt het schouderbot niet als SHOULDER herkend, dan probeert Pro hem niet en meldt hij hem ook niet. De lus in `betaald/rig.py` (rond regel 1161, `overgeslagen.append`) ziet hem dan nooit. Te bevestigen met `botten_lijst.py` op CatPilot.blend.
- **Voorstel:** meld na de herkenning elk STANDAARD-gewricht (SHOULDER, ELBOW, HIP, KNEE, NECK) dat in de rig ontbreekt, met de tekst "no bone found for the left shoulder". Een elleboog zonder schouder is daarvoor een duidelijk teken.

## 2. Cat Pilot: de heupen vallen weg (bot van 20 mm)
- **Wat een koper merkt:** de benen zitten aan de romp. Alleen de knie buigt. Pro meldt het eerlijk en geeft een uitweg ("place it by hand or give the knee a smaller range").
- **Bewijs:** `CatPilot-240.json`, `overgeslagen`.
- **Vermoedelijke plek:** `betaald/rig.py`, `geen_ruimte()`. De kern vraagt meer afstand tot de knie dan 0,8 keer het dijbot van 20 mm. Dat is de chibi-bouw: korte dijen onder een groot hoofd. Op 320 mm wordt dat bot naar verhouding 27 mm (gerekend, niet gemeten). GOK dat dat helpt, niet getest.

## 3. Ridder: schouders, knieën, nek en scheve heupen
- **Schouders (240 en 320 mm):** "too close to another joint, keep 26 mm apart", op 320 mm "keep 36 mm apart". De nodige afstand groeit mee met de maat, dus groter maken helpt niet. Vermoedelijke plek: `betaald/figuur.py` rond regel 180 (`cj_te_dicht_mm`) en `betaald/rig.py` `geen_ruimte()`. Die laatste zet de melding alleen om als de afstand groter is dan 0,8 keer het bot. Hier bleef de kale "too close"-melding staan, waar een koper niets mee kan. GOK op de oorzaak: de schouderkogel van een Rigify-rig zit tegen het schouderblad of tegen de nek (DEF-shoulder of upper_arm), te dicht bij een ander gewricht. Te bevestigen met `botten_lijst.py` op Knight_0.blend.
- **Wat een koper merkt:** juist bij een ridder met pantser, waar de schouder het mooiste gewricht zou zijn, zitten de armen vast.
- **Knieën en nek, "joint outside the mesh" (240 en 320 mm):** de plek van het gewricht ligt niet in een deel van het figuur. Vermoedelijke plek: `betaald/rig.py` rond regel 1158, `deel_met(context, delen, m.to_translation())`. Bij een Rigify-rig kiest `kern/botten.py` `gewrichten()` het eerste bot met een herkende naam, in de volgorde van de rig. Het commentaar zegt "de eerste met een vervormend bot gaat voor", maar de code kijkt niet naar `use_deform`. Wordt een ORG-, MCH- of metarig-bot gekozen dat niet op het lichaam staat (of in de ruststand ergens anders), dan valt het punt buiten de mesh. In het log van de Pro-run staat ook een afhankelijkheidskring in de rig ("Stretch To" op DEF-ear.R). GOK, te bevestigen met `botten_lijst.py`.
- **Scheve heupen (240 mm):** links een kogel ±30°, rechts een scharnier 0 tot 60°. Op 320 mm zijn het allebei kogels (±20° en ±25°). Pro valt per kant terug op een scharnier als de kogel niet past (`betaald/rig.py` rond regel 1363: "de dijen staan dicht tegen elkaar"). Een koper krijgt dan een figuur dat links anders beweegt dan rechts, zonder dat hij een reden ziet. **Voorstel:** maak bij een paar beide kanten gelijk, dus beide een scharnier als één kant terugvalt, of meld het.
- **Ellebogen op 320 mm:** 0 tot 108° en 0 tot 76° in plaats van 0 tot 135°, verschillend per kant. Het pantser van de onderarm botst eerder. Dat is eerlijk gemeten, maar ook weer scheef.

## 4. Wat 320 mm verandert bij de ridder
Er blijven 4 gewrichten en 5 delen. De heupen worden allebei een kogel, dus niet meer scheef. De ellebogen krijgen minder bereik (108° en 76°). De schouders blijven weg, nu met "keep 36 mm apart". Knieën en nek blijven "outside the mesh". Groter maken lost het rig-probleem dus niet op. Bewijs: `dortus-lokaal/sjabloon/pro/Knight0-320.json` en `knight0-320.log`.

## 5. Textuur en UV verdwijnen na Make watertight
- **Wat een koper merkt:** een getextureerd model (Cat Pilot: het gezicht, de ogen en de bril zitten in `catPilotTex.png`) komt eruit als een kale vorm. Het gezicht is weg en de bril is alleen nog een ribbel op de helm. Voor de print maakt dat niet uit, want een STL heeft geen kleur. Maar in Blender schrikt de koper ("my character lost its face"), en onze winkelbeelden worden er zwakker van.
- **Bewijs:** de render `held/cat-heel.jpg`. Het figuur na watertight is één mesh van 379.350 punten zonder UV (`cat.log`: "Watertight copy Figuur_gesloten made (379424 faces)").
- **Vermoedelijke plek:** `gesloten.py`, `_remesh()` en `dichte_kopie()`. Een REMESH-modifier met mode VOXEL geeft nieuwe geometrie zonder UV en zonder materiaal.
- **Voorstel:** zet na de remesh de kleur over met een Data Transfer-modifier (face corner data of vertex color) van het origineel naar de kopie, of bak de textuur naar vertex colors. Dan houdt de koper in Blender zijn gezicht. De STL verandert niet.

## Wat goed ging
Op beide figuren is elk deel één stuk (`stukken` overal 1). Er zitten geen gaten in de nek. De sjaal van Cat Pilot is netjes meegesmolten in de romp. De meldingen bij de heupen van Cat Pilot zijn eerlijk en bruikbaar.
