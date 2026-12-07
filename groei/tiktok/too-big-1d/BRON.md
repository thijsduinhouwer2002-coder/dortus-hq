# Too big for your printer? Part 1, vierde versie (issue #1069, keuring Lotte #1122)

Waarom opnieuw: Lotte zei nee op de vaas (#1122): blinde test plek 3 en 4 van 4 ("generic geometric shape"). Haar moets: (1) blinde test geslaagd; (2) eerste beeld laat het probleem zien: heel model te groot voor het bed, plus de delen, op een herkenbaar model; (3) echt inzoomen op één snijvlak met pengaten.

**Model:** laag-poly vos, model **CC0** door PixelMannen (2014), uit KhronosGroup/glTF-Sample-Assets, Models/Fox (metadata.json: model CC0-1.0; rig en animatie CC-BY-4.0 tomkranis, omzetting naar glTF CC-BY-4.0 AsoboStudio en scurest). Wij gebruiken alleen de stilstaande vorm, geen rig of animatie. Credit voor de zekerheid: "Fox model CC0 by PixelMannen, glTF by tomkranis, AsoboStudio and scurest (CC-BY 4.0)". `python3 maak_vos.py Fox.glb` maakt `vos-400mm.stl`: 65 x 400 x 204 mm, 576 driehoeken, dicht (trimesh is_watertight, GEZIEN).

**Opname:** echte knipper (lokale kopie van dortus.com/tools/split/ uit de repo dortus, main e158332 van 7 dec 22:44), printer Bambu Lab A1 mini (180 mm): `MODEL=vos-400mm.stl node opname.mjs`. Uitslag van de tool (GEZIEN): "4 numbered parts, all fit the bed | 8 pins, 0.20 mm clearance, bed 180 x 180 x 180 mm".

**Opening en bewijs:** `python3 plaats.py` zoekt per deel uit de echte zip de verschuiving terug naar zijn plek in het hele model (delen zijn alleen verschoven). `MODE=hook node bewijs.mjs` en `MODE=bewijs node bewijs.mjs` tonen met three.js boven het hele model op een bed van 180 mm (rode randen, het model hangt er aan beide kanten overheen) en onder de 4 echte delen plus de 8 echte pennen uit de zip, iets uit elkaar. Het bewijs zoomt in op het snijvlak van deel 1 aan de kant van deel 3: 3 pengaten (README van de zip: "piece_01 joins piece_03 (3 pins)", GEZIEN).

**Film:** `python3 maak_film.py` maakt `film-stil.mp4`: 1080x1920, 30 bps, 15,1 s, stil. Opbouw: 0 tot 1,5 s heel model over het bed plus de delen, met de vraag; 1,5 tot 5,9 s echte opname (model erin, printer kiezen, Split); 5,9 tot 9,0 s de vier delen in de kijker van de tool en de lijst; 9,0 tot 12,5 s bewijs met inzoomen op de pengaten; 12,5 tot 15,1 s eindbeeld dortus.com/tools/split.

**Posttekst (voorstel):** `Too big for your printer? A 40 cm fox on an 18 cm bed: the free splitter cuts it into 4 parts that fit, with pin holes on every cut and 8 pins in the zip. No Blender, nothing uploaded: dortus.com/tools/split · Part 1 · Fox model CC0 by PixelMannen #3dprinting #bambulab #a1mini #3dprint`
**Meetlink** (bio of eerste commentaar): `https://dortus.com/tools/split/?utm_source=tiktok&utm_campaign=toobig`

**Voorleestekst (ElevenLabs, Max), zin voor zin:**
1. Too big for your printer?
2. This fox is forty centimeters. The printer bed is eighteen.
3. Drop it in, pick your printer, hit split.
4. Four parts, and every part fits the bed.
5. Pin holes on every cut, and eight pins in the zip.
6. Free, in your browser: dortus dot com slash tools slash split.

**Eerlijk:** geen "printed", geen "clicks", nergens AI. Alles op ware grootte. Opening en bewijs zijn een weergave van de echte bestanden uit de zip (en het originele model), geen schermopname; de film zegt nergens dat dat de site is.
