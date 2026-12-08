# TikTok: "Too big for your printer? Part 7" (issue #1211), ter keuring

**Lat:** zelfde als Part 3 (Lotte ja #1194) tot 6: resultaat in beeld 1, "Free, in your browser" op beeld 1, geen muispijl in de kijker. Publiek: wie grote figuren en decor print (tuin, tafelspel), printer Creality K1.

**Versie 3 (8 dec 16:00), na blinde test v1 en v2 NIET GESLAAGD.** Beide keren zei Gemini hetzelfde: het eigen kasteel is "too simplistic / basic geometric", laat een "complex high-detail" model zien. Daarom nu een gedetailleerd vrij model: een tuinkabouter (Poly Haven, CC0) met puntmuts, baard, lantaarn en laarzen. Hij is in één oogopslag herkenbaar. Blinde test opnieuw: set `groei-tiktok-too-big-7c`.

**Na keuring Daan #1212 (nee, Moet C1: los snippertje deel 3), 8 dec avond, Groei:** geprobeerd een instelling te vinden zonder snippertje. `opname.mjs` kan nu `SCALE=` (Size in beeld). Uitslag van de echte knipper (main 3fea4d3), maten van de delen uit de zip (GEZIEN):
- K1 100%: 4 delen, één van 55 x 57 x 14 mm. K1 95%: 3 delen, één van 40 x 55 x 22. K1 105%: 4, één van 57 x 59 x 14. K1 110%: 4, één van 60 x 61 x 15. K1 120%: 5, één van 66 x 67 x 16.
- X1/P1 100%: 3, één van 42 x 58 x 23. A1 100% en H2D 100%: zelfde. Prusa Core One 100%: zelfde. Prusa MK4 100%: 4, één van 55 x 56 x 14.
- Conclusie: bij elke geteste instelling (10) maakt de knipper van dit model een los flintertje. Het zit in de tool (een los eilandje na een snede wordt een eigen deel), niet in de instelling. Part 7 met deze kabouter kan dus pas door de keuring als de knipper kleine losse stukjes bij een buurdeel voegt, of met een ander model. Niet zelf aan de knipper gewerkt (product van Webtool).

**Model:** "Garden Gnome" door Bhargav Kubal, Poly Haven, CC0 (bron en stappen in BRON.md). `python3 maak_kabouter.py` maakt `kabouter-500mm.stl`: 215 x 175 x 500 mm, 301.242 driehoeken, dicht, 1 stuk (GEZIEN). Het STL-bestand staat niet in de repo, het script maakt het opnieuw.

**Opname:** echte knipper (lokale kopie van dortus.com/tools/split/ uit de repo dortus, main 3fea4d3), Creality K1 (220 x 220 x 250 mm), Size 100%: `MODEL=kabouter-500mm.stl PRINTER=K1 node opname.mjs`. Uitslag van de tool (GEZIEN, 8 dec 15:55): "Done. | 4 numbered parts, all fit the bed | 10 pins, 0.20 mm clearance, bed 220 x 220 x 250 mm." Delen in de zip (GEZIEN): piece_01 181 x 141 x 167 mm (voeten en broek), piece_02 167 x 171 x 217 mm (baard en lantaarn), piece_03 55 x 57 x 14 mm (klein stukje van de lantaarnvoet), piece_04 136 x 109 x 167 mm (muts); alle vier dicht. README in de zip: deel 2 raakt 1 (4 pennen), 3 (2 pennen) en 4 (4 pennen).

**Opening en losse delen:** `python3 plaats.py` zet de 4 echte delen terug op hun plek (alle 24 rechte draaiingen per deel; 230, 203, 167 en 206 van 300 steekproefpunten op het oppervlak van het hele model, de rest ligt op de snijvlakken, GEZIEN). Versie 3: een laag mag uit meer losse stukken bestaan (deel 3), en de afstand meet nu met een puntenboom (de oude meting liep vol op 300k driehoeken). `DS=2100 TZ=60 MODE=hook node bewijs.mjs` en `MODE=bewijs node bewijs.mjs` renderen de echte delen met three.js naast de lege rode bouwruimte van de K1. Dat is een weergave van de echte bestanden, geen schermopname; de film zegt nergens dat dat de site is.

**Film:** `python3 maak_film.py` maakt `film-stil.mp4`: 1080x1920, 30 bps, 15,0 s, stil (GEZIEN met ffprobe). 0 tot 1,5 s resultaat plus vraag; 1,5 tot 4,5 s echte opname (model erin, Creality K1 kiezen, Split); 4,5 tot 9 s de 4 delen met nummers in de kijker van de tool en de lijst; 9 tot 12 s de delen uit elkaar; 12 tot 15 s eindbeeld dortus.com/tools/split. 6 beelden zelf bekeken: kabouter heel in beeld onder de vraag, labels dekken geen delen, ondertitels leesbaar.
- geluid_check: komt na de stem. Stil is FOUT "geen geluidsspoor", zoals bij elke stille film.
- Eerlijk voor de keurder: de kabouter is in beeld 1 kleiner dan het kasteel in v2 (hij is breder door de lantaarn, en anders viel de lantaarn buiten beeld). De vlakken zijn glad gemaakt; van heel dichtbij zie je dat het een omgezet scanmodel is.
- Opnieuw maken: `python3 maak_kabouter.py; MODEL=kabouter-500mm.stl PRINTER=K1 node opname.mjs; (mkdir -p rauw/delen && cd rauw/delen && unzip ../delen.zip && cp ../../kabouter-500mm.stl heel.stl && cp pins_*.stl pin1.stl); echo [] > rauw/gaten.json; python3 plaats.py; DS=2100 TZ=60 MODE=hook node bewijs.mjs; MODE=bewijs node bewijs.mjs; python3 maak_film.py`

## Voorleestekst (ElevenLabs, Max), zin voor zin, ongeveer 15 s
1. Too big for your printer?
2. This gnome is fifty centimeters. The printer is twenty-five tall.
3. Drop it in, pick your printer, hit split.
4. Four parts, and every part fits the bed.
5. Ten pins in the zip.
6. Free, in your browser: dortus dot com slash tools slash split.

## Plaatsen (na ja van de keurder; hoofdchat of Roep)
- Posttekst: `Part 7: a 50 cm garden gnome on a Creality K1. The free splitter cuts it into 4 parts that fit the bed, with 10 pins in the zip. No Blender, nothing uploaded: dortus.com/tools/split · Gnome model by Bhargav Kubal, Poly Haven (CC0) #3dprinting #gnome #stl #creality #3dprint`
- Link in bio of eerste commentaar: `https://dortus.com/tools/split/?utm_source=tiktok&utm_campaign=toobig`
- Eerlijk: geen "printed", geen "clicks", geen "fits together" (niet geprint), nergens AI. Stem van ElevenLabs eronder: AI-vraag van TikTok eerlijk ja.
