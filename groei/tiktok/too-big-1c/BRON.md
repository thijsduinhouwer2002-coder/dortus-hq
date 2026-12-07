# Too big for your printer? Part 1, derde versie (issue #1069, keuring Lotte #1118)

Waarom opnieuw: Lotte zei nee op de buste (ruw model, geen bewijs, blinde test plek 3 van 4). Haar drie moets: (1) eerste beeld met de delen uit elkaar en de pennen erbij, op een model dat er af uitziet; (2) bewijs in de film: losse delen, snijvlak met pengaten, pennen; (3) blinde test opnieuw.

**Model:** eigen model van Dortus (CC0): gedraaide vaas met 12 ribben, 169 x 169 x 400 mm, massief en dicht. `python3 maak_vaas.py` maakt `vaas-400mm.stl` (niet in de repo, 6 MB). Geen bron van derden nodig.

**Opname:** echte knipper (lokale kopie van dortus.com/tools/split/ uit de repo dortus, main van 7 dec 22:44), printer Bambu Lab A1 mini (180 mm): `node opname.mjs` (slaat ook de echte zip op in `rauw/delen.zip`). Uitslag van de tool (GEZIEN): "3 numbered parts, all fit the bed | 8 pins, 0.20 mm clearance, bed 180 x 180 x 180 mm".

**Opening en bewijs:** `node bewijs.mjs` toont de echte bestanden uit die zip (piece_01 tot 03 en pins_5mm_x8.stl, niets aangepast) met three.js: elk deel op een eigen bed van 180 x 180 mm, camera draait en zoomt in op het snijvlak van deel 2 met de 4 pengaten. Boven die gaten zweven 4 pennen op ware grootte (cilinders van 5 x 12 mm, zelfde maat als pins_5mm_x8.stl; plekken gemeten in piece_02.stl, bodem van elk gat op 6,3 mm diep). Het eerste beeld en de laatste 3,5 s komen hieruit.

**Film:** `python3 maak_film.py` maakt `film-stil.mp4`: 1080x1920, 30 bps, 17,4 s, 522 beelden, stil. Opbouw: 0 tot 1,5 s delen op bedden met de vraag; 1,5 tot 7,4 s echte opname (model erin, printer kiezen, Split); 7,4 tot 11,3 s de drie delen in de kijker van de tool (2 keer versneld); 11,3 tot 14,8 s bewijs met inzoomen op de pengaten; 14,8 tot 17,4 s eindbeeld dortus.com/tools/split.

**Posttekst (voorstel):** `Too big for your printer? A 40 cm vase on an 18 cm bed: the free splitter cuts it into 3 parts that fit, with pin holes on every cut and 8 pins in the zip. No Blender, nothing uploaded: dortus.com/tools/split · Part 1 #3dprinting #bambulab #a1mini #3dprint`
**Meetlink** (bio of eerste commentaar): `https://dortus.com/tools/split/?utm_source=tiktok&utm_campaign=toobig`

**Voorleestekst (ElevenLabs, Max), zin voor zin:**
1. Too big for your printer?
2. This vase is forty centimeters. The printer bed is eighteen.
3. Drop it in, pick your printer, hit split.
4. Three parts, and every part fits the bed.
5. Pin holes on every cut, and eight pins in the zip.
6. Free, in your browser: dortus dot com slash tools slash split.

**Eerlijk:** geen "printed", geen "clicks", nergens AI. Alles op ware grootte. Het bewijsbeeld is een weergave van de echte bestanden uit de zip, geen schermopname; dat staat zo in deze tekst.
