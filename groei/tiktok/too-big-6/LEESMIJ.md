# TikTok: "Too big for your printer? Part 6" (issue #1208), versie 2 ter nakeuring

**Versie 2 (8 dec 20:00, na nee Daan #1209):**
- C1: model aangepast. Pareerstang nu 170 tot 198 mm, greep 50 tot 176 mm, lemmet vanaf 190 mm (70 breed, 16 dik onderaan; was 52 x 12). De knipper snijdt op 225 mm, dus in het lemmet, 27 mm boven de stang. Echte uitslag (GEZIEN, 8 dec rond 19:55, knipper uit repo dortus main 6a8c9a8): "Done. | 4 numbered parts, all fit the bed | 3 pins, 0.20 mm clearance, bed 250 x 210 x 220 mm." Delen: 225 x 60 x 210 (knop, greep, hele stang en 27 mm lemmet), 225 x 15,8 x 69,3, 225 x 14,7 x 64,9, 225 x 13,6 x 60,5 mm, alle vier dicht en elk één stuk (trimesh, GEZIEN). De stang zit heel in deel 1, geen reepje meer.
- C2: beeld 1 opnieuw: het zwaard staat schuin over het scherm en dichterbij (lemmet nu ongeveer 95 px breed in plaats van 15), labels links van het zwaard, "25 cm printer" in de bouwruimte. Nieuwe blinde test: set groei-tiktok-too-big-6b.
- Ondertitel en tekst: "3 pins in the zip" (was 5, de knipper zet er nu 3).
- Ook: titelbalk 100 pt zodat PART 6 vrij blijft.


**Lat:** zelfde als Part 3 (Lotte ja #1194), 4 en 5: resultaat in beeld 1, eigen model, "Free, in your browser" op beeld 1, geen muispijl in de kijker. Nieuw: een cosplay-prop (zwaard van 90 cm) op een Prusa MK4, een ander publiek dan vaas, raket en schaakstuk.

**Model:** eigen zwaard (`python3 maak_zwaard.py`): knop, greep, pareerstang en ruitvormig lemmet met punt. 210 x 60 x 900 mm, dicht (trimesh is_watertight True, GEZIEN). CC0, Dortus. Het STL-bestand staat niet in de repo: het script maakt het opnieuw.

**Opname (versie 1, maten hierboven zijn van versie 2):** echte knipper (lokale kopie van dortus.com/tools/split/ uit de repo dortus, main 75fe068), printer Prusa MK4 (250 x 210 x 220 mm), Size 100%: `MODEL=zwaard-900mm.stl PRINTER=MK4 node opname.mjs`. Uitslag van de tool (GEZIEN, 8 dec rond 10:52): "Done. | 4 numbered parts, all fit the bed | 5 pins, 0.20 mm clearance, bed 250 x 210 x 220 mm." Delen in de zip: alle vier 225 mm lang (knipper legt ze plat), 225 x 60 x 210, 225 x 26 x 210, 225 x 11 x 49, 225 x 10 x 46 mm, alle vier dicht (GEZIEN).

**Opening en losse delen:** `python3 plaats.py` zet de 4 echte delen uit de zip terug op hun plek (alle 24 rechte draaiingen geprobeerd; 269, 258, 293 en 297 van 300 steekproefpunten op het oppervlak van het hele model, de rest ligt op de snijvlakken, GEZIEN). `MODE=hook|bewijs node bewijs.mjs` rendert met three.js de echte delen naast de lege rode bouwruimte van de MK4. Een weergave van de echte bestanden, geen schermopname; de film zegt nergens dat dat de site is.

**Film:** `python3 maak_film.py` maakt `film-stil.mp4`: 1080x1920, 30 bps, 15,0 s, stil. 0 tot 1,5 s resultaat plus vraag; 1,5 tot 4,5 s echte opname (model erin, Prusa MK4 kiezen, Split); 4,5 tot 9 s de 4 delen in de kijker en de lijst; 9 tot 12 s de delen uit elkaar; 12 tot 15 s eindbeeld dortus.com/tools/split. 14 beelden zelf bekeken (hook, opname, kijker, uit elkaar, eind): punt en knop blijven in beeld, ondertitels dekken geen delen.
- geluid_check: FOUT "zonder hoorbaar geluid", zoals verwacht bij de stille film. Komt er een stem onder die langer is dan 15 s: dan rek ik de film op de zinnen (zoals Part 3), niet alleen het eindbeeld.
- (Versie 1, opgelost in versie 2: de snede ging door de pareerstang.) Het lemmet is 10 tot 12 mm dik: de knipper zet daar 1 kleine pen per snede. Dat laat de film gewoon zien; er staat nergens dat het sterk is of past.
- Opnieuw maken: `python3 maak_zwaard.py; MODEL=zwaard-900mm.stl PRINTER=MK4 node opname.mjs; (mkdir -p rauw/delen && cd rauw/delen && unzip ../delen.zip && cp ../../zwaard-900mm.stl heel.stl && cp dpins_5mm_x3.stl pin1.stl); echo [] > rauw/gaten.json; python3 plaats.py; for m in hook bewijs; do MODE=$m node bewijs.mjs; done; python3 maak_film.py`

## Voorleestekst (ElevenLabs, Max), zin voor zin, ongeveer 15 s
1. Too big for your printer?
2. This sword is ninety centimeters. The printer is twenty-five.
3. Drop it in, pick your printer, hit split.
4. Four parts, and every part fits the bed.
5. Three pins in the zip.
6. Free, in your browser: dortus dot com slash tools slash split.

## Plaatsen (na ja van de keurder; hoofdchat of Roep)
- Posttekst: `Part 6: a 90 cm sword on a 25 cm printer. The free splitter cuts your cosplay prop into 4 parts that fit a Prusa MK4, with 3 pins in the zip. No Blender, nothing uploaded: dortus.com/tools/split · Sword model by Dortus (CC0) #3dprinting #cosplay #prusa #3dprint #stl`
- Link in bio of eerste commentaar: `https://dortus.com/tools/split/?utm_source=tiktok&utm_campaign=toobig`
- Eerlijk: geen "printed", geen "clicks", geen "fits together" (niet geprint), nergens AI. Stem van ElevenLabs eronder: AI-vraag van TikTok eerlijk ja.
