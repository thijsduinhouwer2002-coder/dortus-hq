# TikTok: "Too big for your printer? Part 3" (issue #1193), ter keuring

**Lat:** zelfde als Part 2 (Lotte ja #1178): resultaat in beeld 1, eigen model, geen muispijl in de kijker, ondertitels dekken niets. Nieuw (kan-punt 1 van Lotte #1178): "Free, in your browser" al op het eerste beeld.

**Model:** eigen speelgoedraket, met code gemaakt (`python3 maak_raket.py`): romp, ronde punt, straalpijp, 4 vinnen, rand. 260 x 260 x 450 mm, dicht (trimesh is_watertight, GEZIEN). CC0, Dortus. Geen bron van derden, geen merk.

**Opname:** echte knipper (lokale kopie van dortus.com/tools/split/ uit de repo dortus, main b91bbb8), printer Creality Ender 3 (220 x 220 x 250 mm): `MODEL=raket-450mm.stl PRINTER=ENDER3 node opname.mjs`. Uitslag van de tool (GEZIEN, 8 dec): "Done. | 5 numbered parts, all fit the bed | 16 pins, 0.20 mm clearance, bed 220 x 220 x 250 mm."

**Opening en losse delen:** `python3 plaats.py` zet de 5 delen uit de echte zip terug op hun plek (geen deel gedraaid; deel 5 40 van 40 steekproefpunten, de vier onderste 3 tot 9 van 40 omdat veel punten op snijvlakken en pengaten liggen; plekken symmetrisch en kloppend met de snede op 225 mm, GEZIEN in de render). `MODE=hook|bewijs node bewijs.mjs` rendert met three.js de echte delen naast de lege rode bouwruimte van 22 x 22 x 25 cm. Een weergave van de echte bestanden, geen schermopname; de film zegt nergens dat dat de site is.

**Film:** `python3 maak_film.py` maakt `film-stil.mp4`: 1080x1920, 30 bps, 15,0 s, stil. Opbouw: 0 tot 1,5 s resultaat plus vraag, labels "45 cm rocket, 5 parts", "22 cm printer", "Free, in your browser"; 1,5 tot 4,5 s echte opname (model erin, Ender 3 kiezen, Split); 4,5 tot 9,0 s de 5 delen in de kijker van de tool en de lijst; 9 tot 12 s de delen uit elkaar (kleine pengaten zichtbaar); 12 tot 15 s eindbeeld dortus.com/tools/split. 9 beelden zelf bekeken.
- Bewust geen "Pin holes on the cut faces" als ondertitel: er is geen inzoom op een snijvlak, dus ik beloof alleen wat te zien is ("16 pins in the zip" staat ook in de lijst van de tool).
- geluid_check: FOUT "geen geluidsspoor", zoals verwacht bij de stille film. Komt er een stem onder die langer is dan 15 s: eindbeeld langer maken (`-t 3.0` in maak_film.py), anders valt de slotzin weg (zo ging het bij Part 2).
- Opnieuw maken: `python3 maak_raket.py; MODEL=raket-450mm.stl PRINTER=ENDER3 node opname.mjs; (mkdir -p rauw/delen && cd rauw/delen && unzip ../delen.zip && cp ../../raket-450mm.stl heel.stl); python3 plaats.py; echo [] > rauw/gaten.json; (pin1.stl: eerste pen uit pins_5mm_x16.stl); for m in hook bewijs; do MODE=$m node bewijs.mjs; done; python3 maak_film.py`

**Met stem (8 dec 09:5x, Groei):** stem Max van de hoofdchat (19,8 s) stond onder de film van 15 s, dus de slotzin met dortus.com/tools/split viel weg. Nu `film.mp4` 20,8 s (geluid_check GOED): de gekeurde film zelf, alleen op de zinnen getimed. Resultaat 0 tot 1,7 s (zin 1); opname 1,7 tot 9,4 s, 2,6 keer trager (zin 2 onder "A 45 cm rocket. A 22 cm printer.", zin 3 onder "Hit Split to fit."); 5 delen 9,4 tot 12,9 s (zin 4); uit elkaar 12,9 tot 14,8 s, 1,6 keer sneller (zin 5); eindbeeld 14,8 tot 20,8 s (zin 6). Geen beeld of tekst toegevoegd of weggehaald. Zinsgrenzen gemeten met ffmpeg silencedetect, 12 beelden op de grenzen zelf bekeken.

## Voorleestekst (ElevenLabs, Max), zin voor zin, ongeveer 15 s
1. Too big for your printer?
2. This rocket is forty-five centimeters. The bed is twenty-two.
3. Drop it in, pick your printer, hit split.
4. Five parts, and every part fits the bed.
5. Sixteen pins in the zip.
6. Free, in your browser: dortus dot com slash tools slash split.

## Plaatsen (na ja van de keurder; hoofdchat of Roep)
- Posttekst: `Part 3: a 45 cm rocket on a 22 cm printer bed. The free splitter cuts it into 5 parts that fit, with 16 pins in the zip. No Blender, nothing uploaded: dortus.com/tools/split · Rocket model by Dortus (CC0) #3dprinting #ender3 #3dprint #stl`
- Link in bio of eerste commentaar: `https://dortus.com/tools/split/?utm_source=tiktok&utm_campaign=toobig`
- Eerlijk: geen "printed", geen "clicks", geen "fits together" (niet geprint), nergens AI. Stem van ElevenLabs eronder: AI-vraag van TikTok eerlijk ja.
