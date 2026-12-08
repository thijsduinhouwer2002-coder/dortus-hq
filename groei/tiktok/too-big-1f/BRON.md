# Too big for your printer? Part 1, zesde versie (issue #1069, na nee Lotte #1142)

Wat er anders is dan de vijfde versie (punten van Lotte, groei/tiktok/too-big-1e/keuring-2026-12-08-lotte.md):
1. Eerste beeld: alleen de hele helm in de rode bouwruimte, groot en midden in beeld; helm scherper (voxels 0,9 mm in plaats van 1,0, gladstrijken 4 in plaats van 12 keer). Vraag en label Part 1 staan erboven met lucht, niet over de helm.
2. Geen pennenstrook meer; de onderste 20% van het eerste beeld is leeg.
3. Geen inzoom op een pengat meer. In plaats daarvan 5 s de 6 echte delen uit de zip, uit elkaar, draaiend, groot en gecentreerd; de tekst staat erboven en dekt de delen niet.
4. Schermopname ingezoomd: deel B 2,6x (uitsnede 420x747 van de pagina van 540 breed), deel C 2,2x. Label Part 1 alleen in de eerste 1,5 s, zodat het geen tekst van de site afdekt.
Uitslag van de tool deze keer (GEZIEN, opname 8 dec 02:52): "6 numbered parts, all fit the bed | 4 pins, 0.20 mm clearance, bed 256 x 256 x 256 mm. A small cut face got no pin (too thin for a 3 mm pin). Glue it flat." Het andere dichte model geeft 4 pennen in plaats van 9; tekst en voorleestekst zijn daarop aangepast. README van de zip: piece_05 en piece_06 zonder pennen (lijmen).
Film: 19,0 s, 1080x1920, 30 bps, stil (geluid_check FOUT "geen geluidsspoor", zoals verwacht; stem komt er later onder). Zelf bekeken: 13 beelden (GEZIEN).
Knipper: lokale kopie uit de repo dortus, main 8daf905 (8 dec).

**Voorleestekst (ElevenLabs, Max), zin voor zin:**
1. Too big for your printer?
2. This helmet is thirty-two centimeters. The printer bed is twenty-five and a half.
3. Drop it in, pick your printer, hit split.
4. Six parts, and every part fits the bed.
5. Pin holes where they fit, and four pins in the zip.
6. Free, in your browser: dortus dot com slash tools slash split.

**Posttekst (voorstel):** `Too big for your printer? A 32 cm helmet on a 25.6 cm printer: the free splitter cuts it into 6 parts that fit, with pin holes where they fit and 4 pins in the zip. No Blender, nothing uploaded: dortus.com/tools/split · Part 1 · Sci-fi helmet model CC0 by Michael Pavlovic #3dprinting #bambulab #cosplay #3dprint`

Hieronder de beschrijving van de vijfde versie (model, licentie en werkwijze zijn gelijk; scripts hier aangepast zoals boven).

---
# Too big for your printer? Part 1, vijfde versie (issue #1069, na nee Daan #1130)

Waarom opnieuw: Daan zei nee op de vos (#1130): blinde test plek 2,5 ("basic", "childish"), dus een gedetailleerd model met een zekere CC0-licentie; en "Pin holes on every cut" klopt niet meer met de knipper.

**Model:** sci-fi helm, **CC0** door Michael Pavlovic, glTF door Norbert Nopper (ook CC0), uit KhronosGroup/glTF-Sample-Assets, Models/SciFiHelmet (metadata.json: beide CC0-1.0, GEZIEN met curl 8 dec). Geen merk, geen bekend figuur.
Gekeken en afgewezen: Smithsonian 3D (gorillaschedel, 3d-api.si.edu): de licentie per model kon ik met curl niet nakijken (collections.si.edu en 3d.si.edu geven 403, het scenebestand zegt "All rights reserved"), dus niet gebruikt.

**Dicht maken:** het origineel is een spelmodel (16 losse stukken, niet dicht). `python3 maak_helm.py 320 SciFiHelmet.gltf` maakt er één dichte holle helm van: voxels van 1,0 mm, wand 3 voxels dikker, marching cubes, licht gladgestreken, 148.464 driehoeken, daarna geschaald naar 320 mm hoog: 253 x 275 x 320 mm, dicht (trimesh is_watertight, GEZIEN). Het STL-bestand (7 MB) staat niet in de repo; het script maakt het opnieuw. Bron: `curl -O https://raw.githubusercontent.com/KhronosGroup/glTF-Sample-Assets/main/Models/SciFiHelmet/glTF/SciFiHelmet.gltf` en `.bin`.
Eerlijk: door het dicht maken is de helm iets zachter dan het origineel (de fijne panelen zitten in het origineel deels in de textuur, niet in de vorm).

**Opname:** echte knipper (lokale kopie van dortus.com/tools/split/ uit de repo dortus, main f27f55b van 8 dec 01:28), printer Bambu Lab A1 (256 mm): `MODEL=helm-320mm.stl PRINTER=A1 node opname.mjs`. Uitslag van de tool (GEZIEN): "6 numbered parts, all fit the bed | 9 pins, 0.20 mm clearance, bed 256 x 256 x 256 mm. A small cut face got no pin (too thin for a 3 mm pin). Glue it flat."
Waarom de A1 en niet de A1 mini: op de A1 mini werden het 10 delen, op de Ender 3 8; 6 delen is beter te volgen in 1,5 s.

**Opening en bewijs:** `python3 plaats.py` zoekt per deel uit de echte zip terug waar het in de helm zat (de knipper verschuift delen en draait er soms één: deel 4 is 90 graden gedraaid; per deel 25 tot 39 van 40 steekproefpunten precies terug, GEZIEN). `MODE=hook node bewijs.mjs` en `MODE=bewijs node bewijs.mjs` tonen met three.js boven de hele helm in de bouwruimte van 256 mm (rode randen, hij steekt er boven en achter uit) en onder de 6 echte delen plus de 9 echte pennen, iets uit elkaar, in de kleuren van de kijker van de tool. Het bewijs zoomt in op het snijvlak van deel 1 aan de kant van deel 4 (README van de zip: "piece_01: joins ... piece_04 (4 pins)", GEZIEN) tot één pengat groot in beeld.

**Film:** `python3 maak_film.py` maakt `film-stil.mp4`: 1080x1920, 30 bps, 17,2 s, stil. Opbouw: 0 tot 1,5 s hele helm boven de bouwruimte plus de delen, met de vraag; 1,5 tot 6,5 s echte opname (model erin, printer kiezen, Split), op 1,6x; 6,5 tot 11,0 s de zes delen in de kijker van de tool en de lijst; 11,0 tot 14,5 s bewijs met inzoomen op een pengat; 14,5 tot 17,2 s eindbeeld dortus.com/tools/split.

**Posttekst (voorstel):** `Too big for your printer? A 32 cm helmet on a 25.6 cm printer: the free splitter cuts it into 6 parts that fit, with pin holes where they fit and 9 pins in the zip. No Blender, nothing uploaded: dortus.com/tools/split · Part 1 · Sci-fi helmet model CC0 by Michael Pavlovic #3dprinting #bambulab #cosplay #3dprint`
**Meetlink** (bio of eerste commentaar): `https://dortus.com/tools/split/?utm_source=tiktok&utm_campaign=toobig`

**Voorleestekst (ElevenLabs, Max), zin voor zin:**
1. Too big for your printer?
2. This helmet is thirty-two centimeters. The printer bed is twenty-five and a half.
3. Drop it in, pick your printer, hit split.
4. Six parts, and every part fits the bed.
5. Pin holes where they fit, and nine pins in the zip.
6. Free, in your browser: dortus dot com slash tools slash split.

**Eerlijk:** geen "printed", geen "clicks", geen "wearable" (niet gemeten of hij op een hoofd past), nergens AI. Alles op ware grootte. Opening en bewijs zijn een weergave van de echte bestanden uit de zip (en het dichte model), geen schermopname; de film zegt nergens dat dat de site is.
**Keuring:** #1142
