# TikTok: "Too big for your printer? Part 4" (issue #1199), versie 2 ter nakeuring

**Lat:** zelfde als Part 3 (Lotte ja #1194): resultaat in beeld 1, eigen model, "Free, in your browser" op beeld 1, geen muispijl in de kijker. Nieuw: de schaal. De knipper zet het model op **Size 150%** en de tool toont zelf "Model: 186 x 186 x 450 mm" (GEZIEN in de opname).

**Versie 2 (8 dec avond, Moet C1 uit keuring Daan #1200):** de ondertitel van 4,5 tot 9 s ("6 parts. Every part fits an 18 cm bed.") liep van rand tot rand. Nu drie regels ("6 parts." / "Every part fits" / "an 18 cm bed."), tekst 519 px breed, dus 280 px vrij links en rechts. `python3 fix_c1.py` legt de nieuwe balk beeld voor beeld over versie 1 (beeld 135 tot en met 268, gemeten), omdat de ruwe opname niet in de repo staat. Verder is elk beeld gelijk, ook beeld 1 en eerste-beeld.png, dus geen nieuwe blinde test (zoals Daan schreef). Gecontroleerd (GEZIEN): 451 beelden, 15,03 s, 1080x1920, 30 bps, stil; beeld 134, 135, 200, 268 en 269 zelf bekeken, oude balk komt nergens meer voor. De ondertitel van 9 tot 12 s is 806 px breed (137 px vrij aan elke kant), die bleef. Kan-punten C2 (muispijl) en C3 (balk over de voeten bij 10 s) niet gedaan: daarvoor moet de opname opnieuw.

**Model:** eigen vuurtoren (`python3 maak_vuurtoren.py`): voet, taps toelopende toren, galerij, lantaarn, dak met bol. 124 x 124 x 300 mm, dicht (trimesh is_watertight True, GEZIEN). CC0, Dortus.

**Opname:** echte knipper (lokale kopie van dortus.com/tools/split/ uit de repo dortus, main fd420d8), printer Bambu Lab A1 mini (180 x 180 x 180 mm), Size 150%: `MODEL=vuurtoren-300mm.stl PRINTER=A1MINI SCALE=150 node opname.mjs`. Uitslag van de tool (GEZIEN, 8 dec 09:05): "Done. | 6 numbered parts, all fit the bed | 20 pins, 0.20 mm clearance, bed 180 x 180 x 180 mm." Delen in de zip: 4 x 93 x 93 x 150, 124 x 124 x 150, 138 x 138 x 150 mm (GEZIEN). Let op: piece_02 is volgens trimesh niet helemaal dicht (de andere 5 wel); niets over gezegd in de film.

**Opening en losse delen:** `python3 plaats.py` zet de 6 echte delen uit de zip terug op hun plek (geen deel gedraaid; controle: 300 van 300 steekproefpunten per deel binnen het hele model op 150%, GEZIEN). `MODE=hook|bewijs node bewijs.mjs` rendert met three.js de echte delen naast de lege rode bouwruimte van 18 cm. Een weergave van de echte bestanden, geen schermopname; de film zegt nergens dat dat de site is.

**Film:** `python3 maak_film.py` maakt `film-stil.mp4`: 1080x1920, 30 bps, 15,0 s, stil. 0 tot 1,5 s resultaat plus vraag; 1,5 tot 4,5 s echte opname (model erin, A1 mini, Size 150, Split); 4,5 tot 9 s de 6 delen in de kijker en de lijst; 9 tot 12 s de delen uit elkaar; 12 tot 15 s eindbeeld dortus.com/tools/split. 8 beelden zelf bekeken.
- geluid_check: FOUT "geen geluidsspoor", zoals verwacht bij de stille film. Stem eronder langer dan 15 s: eindbeeld langer maken (`-t 3.0` in maak_film.py).
- Opnieuw maken: `python3 maak_vuurtoren.py; MODEL=vuurtoren-300mm.stl PRINTER=A1MINI SCALE=150 node opname.mjs; (mkdir -p rauw/delen && cd rauw/delen && unzip ../delen.zip && cp ../../vuurtoren-450mm-op-150.stl heel.stl); echo [] > rauw/gaten.json; (pin1.stl: eerste pen uit pins_5mm_x20.stl); python3 plaats.py; for m in hook bewijs; do MODE=$m node bewijs.mjs; done; python3 maak_film.py`

## Voorleestekst (ElevenLabs, Max), zin voor zin, ongeveer 15 s
1. Too big for your printer?
2. This lighthouse is thirty centimeters.
3. Set the size to one hundred fifty percent, and it's forty-five.
4. Pick a small printer, hit split.
5. Six parts, and every part fits an eighteen centimeter bed.
6. Twenty pins in the zip.
7. Free, in your browser: dortus dot com slash tools slash split.

## Plaatsen (na ja van de keurder; hoofdchat of Roep)
- Posttekst: `Part 4: a 30 cm lighthouse, scaled to 150% right in the free splitter. Now it's 45 cm, and it still fits an 18 cm printer: 6 parts, 20 pins in the zip. No Blender, nothing uploaded: dortus.com/tools/split · Lighthouse model by Dortus (CC0) #3dprinting #bambulab #a1mini #3dprint #stl`
- Link in bio of eerste commentaar: `https://dortus.com/tools/split/?utm_source=tiktok&utm_campaign=toobig`
- Eerlijk: geen "printed", geen "clicks", geen "fits together" (niet geprint), nergens AI. Stem van ElevenLabs eronder: AI-vraag van TikTok eerlijk ja.
