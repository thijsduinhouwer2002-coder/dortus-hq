# TikTok: "Too big for your printer? Part 5" (issue #1203), ter keuring

**Lat:** zelfde als Part 3 (Lotte ja #1194) en Part 4: resultaat in beeld 1, eigen model, "Free, in your browser" op beeld 1, geen muispijl in de kijker. Nieuw: een groot model (70 cm) op een grote printer (Bambu X1 / P1, 256 mm), zodat ook mensen met een grote printer zich aangesproken voelen (voorraad groei.md).

**Model:** eigen schaakkoning (`python3 maak_koning.py`): voet, romp, kraag, kroon, koepel en kruis. 220 x 220 x 700 mm, dicht (trimesh is_watertight True, GEZIEN). CC0, Dortus. Het STL-bestand (8 MB) staat niet in de repo: het script maakt het opnieuw.

**Opname:** echte knipper (lokale kopie van dortus.com/tools/split/ uit de repo dortus, main 75fe068), printer Bambu Lab X1 / P1 series (256 x 256 x 250 mm), Size 100%: `MODEL=koning-700mm.stl PRINTER=X1P1 node opname.mjs`. Uitslag van de tool (GEZIEN, 8 dec 09:51): "Done. | 3 numbered parts, all fit the bed | 7 pins, 0.20 mm clearance, bed 256 x 256 x 250 mm." Delen in de zip: 220 x 220 x 233, 140 x 140 x 233, 156 x 156 x 233 mm, alle drie dicht (GEZIEN).

**Opening en losse delen:** `python3 plaats.py` zet de 3 echte delen uit de zip terug op hun plek (geen deel gedraaid; 300 van 300 steekproefpunten per deel binnen het hele model, GEZIEN). `MODE=hook|bewijs node bewijs.mjs` rendert met three.js de echte delen naast de lege rode bouwruimte van 25 cm. Een weergave van de echte bestanden, geen schermopname; de film zegt nergens dat dat de site is.

**Film:** `python3 maak_film.py` maakt `film-stil.mp4`: 1080x1920, 30 bps, 15,0 s, stil. 0 tot 1,5 s resultaat plus vraag; 1,5 tot 4,5 s echte opname (model erin, X1 / P1 kiezen, Split); 4,5 tot 9 s de 3 delen in de kijker en de lijst; 9 tot 12 s de delen uit elkaar; 12 tot 15 s eindbeeld dortus.com/tools/split. 16 beelden zelf bekeken (hook, opname, kijker, uit elkaar, eind): ondertitels dekken geen delen, voet blijft boven de ondertitel.
- geluid_check: FOUT "geen geluidsspoor", zoals verwacht bij de stille film. Komt er een stem onder die langer is dan 15 s: dan rek ik de film op de zinnen (zoals Part 3 op 8 dec), niet alleen het eindbeeld.
- Opnieuw maken: `python3 maak_koning.py; MODEL=koning-700mm.stl PRINTER=X1P1 node opname.mjs; (mkdir -p rauw/delen && cd rauw/delen && unzip ../delen.zip && cp ../../koning-700mm.stl heel.stl); echo [] > rauw/gaten.json; python3 plaats.py; for m in hook bewijs; do MODE=$m node bewijs.mjs; done; python3 maak_film.py`

## Voorleestekst (ElevenLabs, Max), zin voor zin, ongeveer 15 s
1. Too big for your printer?
2. This chess king is seventy centimeters. The printer is twenty-five.
3. Drop it in, pick your printer, hit split.
4. Three parts, and every part fits the bed.
5. Seven pins in the zip.
6. Free, in your browser: dortus dot com slash tools slash split.

## Plaatsen (na ja van de keurder; hoofdchat of Roep)
- Posttekst: `Part 5: a 70 cm chess king on a 25 cm printer. Even a big printer is too small sometimes. The free splitter cuts it into 3 parts that fit, with 7 pins in the zip. No Blender, nothing uploaded: dortus.com/tools/split · Chess king model by Dortus (CC0) #3dprinting #bambulab #3dprint #stl #chess`
- Link in bio of eerste commentaar: `https://dortus.com/tools/split/?utm_source=tiktok&utm_campaign=toobig`
- Eerlijk: geen "printed", geen "clicks", geen "fits together" (niet geprint), nergens AI. Stem van ElevenLabs eronder: AI-vraag van TikTok eerlijk ja.
