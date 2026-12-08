# TikTok: "Too big for your printer? Part 7" (issue #1211), ter keuring

**Lat:** zelfde als Part 3 (Lotte ja #1194) tot 6: resultaat in beeld 1, eigen model, "Free, in your browser" op beeld 1, geen muispijl in de kijker. Nieuw: een kasteeltoren voor tafelspel en terrein (ander publiek dan vaas, raket, schaakstuk, zwaard) op een Creality K1.

**Versie 2 (8 dec 14:30), na blinde test v1 NIET GESLAAGD** (Gemini plek 3,0: "a tower graphic is too simplistic", "use a cooler, more detailed model"): nieuw model met veel meer detail en groter in beeld 1 (camera dichterbij, poort naar de kijker). Rest van de film gelijk. Blinde test opnieuw: set groei-tiktok-too-big-7b.

**Model:** eigen kasteel-donjon (`python3 maak_toren.py`): rotsvoet, ronde toren met steenlagen en verspringende voegen, schietgaten, boogramen, kraagstenen, kantelen, kegeldak met vlag, twee zijtorentjes met eigen kantelen, poort met boog. 186 x 195 x 502 mm, 20.810 driehoeken, dicht (trimesh is_watertight True, GEZIEN). CC0, Dortus. Het STL-bestand staat niet in de repo: het script maakt het opnieuw.

**Opname:** echte knipper (lokale kopie van dortus.com/tools/split/ uit de repo dortus, main cd2b910), printer Creality K1 (220 x 220 x 250 mm), Size 100%: `MODEL=toren-500mm.stl PRINTER=K1 node opname.mjs`. Uitslag van de tool (GEZIEN, 8 dec rond 14:10, versie 2): "Done. | 3 numbered parts, all fit the bed | 8 pins, 0.20 mm clearance, bed 220 x 220 x 250 mm." Delen in de zip: alle drie 167,3 mm hoog (194,5 x 186, 139 x 146,7, 136 x 136 mm), alle drie dicht (GEZIEN). README in de zip: elk raakvlak 4 pennen.

**Opening en losse delen:** `python3 plaats.py` zet de 3 echte delen terug op hun plek (alle 24 rechte draaiingen; versie 2: 273, 217 en 163 van 300 steekproefpunten op het oppervlak van het hele model, de rest ligt op de snijvlakken, GEZIEN). Let op: de toren is rond, dus een draaiing van 90 graden om de staande as scoort bijna gelijk; ramen en deur kunnen in de weergave een kwartslag verschoven staan ten opzichte van het origineel. Het zijn wel de echte delen. `MODE=hook|bewijs node bewijs.mjs` rendert ze met three.js naast de lege rode bouwruimte van de K1. Een weergave van de echte bestanden, geen schermopname; de film zegt nergens dat dat de site is.

**Film:** `python3 maak_film.py` maakt `film-stil.mp4`: 1080x1920, 30 bps, 15,0 s, stil. 0 tot 1,5 s resultaat plus vraag; 1,5 tot 4,5 s echte opname (model erin, Creality K1 kiezen, Split); 4,5 tot 9 s de 3 delen met nummers in de kijker en de lijst; 9 tot 12 s de delen uit elkaar; 12 tot 15 s eindbeeld dortus.com/tools/split. 6 beelden plus 3 renders zelf bekeken: toren past onder de vraag, ondertitels dekken geen delen.
- geluid_check: FOUT "geen geluidsspoor", zoals verwacht bij de stille film. Komt er een stem onder die langer is dan 15 s: dan rek ik de film op de zinnen (zoals Part 3).
- Eerlijk voor de keurder: Gemini vroeg ook om "complex character models". Een figuur met code maken lukt niet goed; dit kasteel is wel veel rijker dan v1. Zakt hij weer, dan is de les: in deze reeks een vrij figuurmodel (CC0 met bron) in plaats van een eigen codemodel.
- Opnieuw maken: `python3 maak_toren.py; MODEL=toren-500mm.stl PRINTER=K1 node opname.mjs; (mkdir -p rauw/delen && cd rauw/delen && unzip ../delen.zip && cp ../../toren-500mm.stl heel.stl && cp pins_5mm_x8.stl pin1.stl); echo [] > rauw/gaten.json; python3 plaats.py; for m in hook bewijs; do MODE=$m node bewijs.mjs; done; python3 maak_film.py`

## Voorleestekst (ElevenLabs, Max), zin voor zin, ongeveer 15 s
1. Too big for your printer?
2. This castle is fifty centimeters. The printer is twenty-five tall.
3. Drop it in, pick your printer, hit split.
4. Three parts, and every part fits the bed.
5. Eight pins in the zip.
6. Free, in your browser: dortus dot com slash tools slash split.

## Plaatsen (na ja van de keurder; hoofdchat of Roep)
- Posttekst: `Part 7: a 50 cm castle on a Creality K1. The free splitter cuts your terrain piece into 3 parts that fit the bed, with 8 pins in the zip. No Blender, nothing uploaded: dortus.com/tools/split · Castle model by Dortus (CC0) #3dprinting #tabletop #terrain #wargaming #stl`
- Link in bio of eerste commentaar: `https://dortus.com/tools/split/?utm_source=tiktok&utm_campaign=toobig`
- Eerlijk: geen "printed", geen "clicks", geen "fits together" (niet geprint), nergens AI. Stem van ElevenLabs eronder: AI-vraag van TikTok eerlijk ja.
