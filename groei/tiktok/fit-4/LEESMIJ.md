# TikTok: "Will it fit your printer? Part 4" (issue #1252), ter keuring

**Wat is nieuw tegenover Part 3:** beeld 1 is al het model in delen. Gemini bij fit-3: "show the model actually sliced into pieces with pins". De opening is de echte kijker van de knipper (uitsnede uit de opname, vergroot) met de 4 gekleurde, genummerde delen. En: geen enkele printer in de lijst past, dus de knipper is echt nodig.

**Model:** houten olifant van Poly Haven (Greg Zaal, CC0), 34 cm hoog en 39 cm lang (`python3 maak_model.py 340 carved_wooden_elephant olifant`, STL niet in de repo). Zie BRON.md.

**Uitslag van de tool (GEZIEN, opname 9 dec rond 01:07 NL, rauw/rijen.json, niet in de repo):**
A1 mini 7 parts (20 pins); A1 4 (12); X1/P1 4 (12); H2D 2 (4); MK4 4 (12); Core One 4 (12); MINI 7 (20); Ender 3 5 (13); K1 5 (13). Dus 0 van de 9 past in één stuk.
Knipper op A1: "4 numbered parts, all fit the bed", "12 pins, 0.20 mm clearance, bed 256 x 256 x 256 mm".

**Geen snippertje:** delen nagemeten met de echte splitModel uit knip.js en manifold-3d 3.5.4 (`MANIFOLD_DIR=... node delen.mjs olifant-340mm.stl A1`), GEZIEN: 4 delen, 12 pennen, maten 193x131x157, 128x109x169, 182x140x157, 193x192x169 mm. Dunste maat 109 mm.

**Opname:** `node opname.mjs` (playwright, viewport 540x960, opgeschaald naar 1080x1920 zoals de andere delen).
**Film:** `python3 maak_film.py` maakt `film-stil.mp4`: 1080x1920, 30 bps, 18,2 s, stil.
- 0 tot 1,5 s: de 4 echte delen groot in beeld en draaiend (stuk uit het eind van de opname, versneld), vraag "Will it fit your printer?", label PART 4, band "Free, in your browser".
- 1,5 tot 3 s: model erin ("A 39 cm elephant. One file.").
- 3 tot 8,2 s: lijst ("Not one of 9 printers fits it."), A1 mini (way too big, rode doos zichtbaar veel kleiner), A1 (too big).
- 8,2 tot 11,7 s: tik op "Split it for this printer" bij de A1, knipper opent met de A1 al gekozen, Split to fit.
- 11,7 tot 15,2 s: "4 parts, 12 pins. Each fits the A1." met de delen in beeld; de kijker zoomt in en draait.
- 15,2 tot 18,2 s: eindbeeld dortus.com/tools.
- Versie 2 (na nee keurder in de run, keuring.md): H2D-scène vervangen door de A1 mini (de olifant leek in de H2D-doos te passen), alle ondertitels op y 1450 boven de lijst, opening beweegt, .gitignore erbij, "Tap" stopt als de knipper opent.
- geluid_check: FOUT "geen geluidsspoor", zoals verwacht bij de stille film (stem komt later, eerst stem eronder dan plaatsen).

**Eerlijk voor de keurder:**
- "Each fits the A1" is wat de knipper meldt ("all fit the bed"). De film zegt niet dat iemand de olifant printte of dat de delen klikken.
- 12 pins staat letterlijk in de tool. De pennen zelf zie je niet los: de kijker van de gratis knipper toont de delen op hun plek, zonder tussenruimte. De naden zie je aan de kleuren. (De schets onderin is die van het Split Pro-vak, valt onder de TikTok-beschrijving; daar leunen we niet op.)
- Het model heeft 638.828 driehoeken; de kijker reageert traag. De opname is versneld, de volgorde is echt.

## Versie 3: nieuwe opening (Lotte #1254, 9 dec rond 04:00 NL)
- **Beeld 0 tot 1,5 s en eerste-beeld.png** komen nu uit een eigen opname van alleen de kijker van de gratis knipper (`opening.mjs`, `N=46 STAP=1.5 UIT=0`): echt gerenderd op 1080x874 (deviceScaleFactor 2), dus geen 2,6 keer vergroting meer, alleen 1,15 keer bijgesneden. Geen muispijl (niet toegevoegd en niet in beeld). De draai begint op het zijaanzicht met slurf, oor en poten en draait 25 graden verder naar puur opzij.
- Uitslag in die opname (GEZIEN, rauw/open-som.txt): "4 numbered parts, all fit the bed", printer Bambu Lab A1 (256 x 256 x 256 mm), zelfde model (385,7 x 203,1 x 340 mm, opnieuw gemaakt met maak_model.py).
- knip.js, app.js en tools/split/index.html van de lokale kopie md5 gelijk aan live (curl 9 dec 03:56 NL, GEZIEN).
- `python3 maak_opening.py` plakt de nieuwe opening voor versie 1 vanaf 1,5 s (de rest van de film is ongewijzigd). Film: 1080x1920, 30 bps, 18,17 s, stil (GEZIEN ffprobe).
- Blinde test: set `organisatie/blindtest/sets/groei-tiktok-fit-4.json` (zelfde rol en concurrenten als fit-3).
- Kan-punt A5 (band "A 39 cm elephant" iets later) niet gedaan: de rest van de film is bewust gelijk gelaten, zodat alleen beeld 0 nagekeurd hoeft.

## Versie 4: opening met de pennen in beeld (blinde test v3 NIET GESLAAGD, 9 dec 03:58)
- Blinde test van versie 3: Gemini twee keer plek 3, "lacks visible connectors", "show visible alignment pins" (organisatie/blindtest/uitslag/groei-tiktok-fit-4-2026-12-09-0358.md). De kijker van de knipper toont de delen dicht op elkaar, dus de pennen zie je daar niet.
- Nieuw: `export_delen.mjs` draait de echte splitModel uit knip.js (lokale kopie, md5 gelijk aan live) op de olifant voor de A1 en schrijft de echte bestanden weg: 4 delen met gaten en de pen (5 x 5 x 12 mm), plus de plek en richting van alle 12 gaten (GEZIEN: 4 delen, 12 pennen, pins_5mm_x12.stl). `toon_delen.mjs` zet die bestanden in een eigen three.js-beeld (zelfde kleuren en nummers als de knipper): delen 38 procent uit elkaar, elke pen op de plek van zijn gat, verschoven met de delen eromheen. De draai gaat van 8 naar 30 graden.
- Eerlijk voor de keurder: beeld 0 tot 1,5 s is dus **niet de kijker van de knipper**, maar een uit-elkaar-beeld van de echte bestanden die de knipper geeft. Vormen en pennen zijn echt; de plek van de pennen tussen de delen is getekend (in het echt zitten ze half in elk gat). Daarna begint de echte opname van de tools, zoals versie 1.
- Film: 1080x1920, 30 bps, 18,17 s, stil. `BRON=rauw/open python3 maak_opening.py` maakt versie 3 opnieuw.

## Versie 5 (keurder v4 nee, keuring-v4.md)
- Dichterbij op de naad (pennen op telefoonmaat zichtbaar, nog steeds op ware maat 5 x 12 mm), vlak gevuld (1080x1000), cijfers groter, en een regel in beeld: "The 4 parts + 12 pins it makes", zodat niemand denkt dat dit de kijker van de tool is.
- Maken: `N=46 A0=18 A1=30 EL=24 Z=0.62 Z1=0.76 F=0.25 DX=-40 HH=500 node toon_delen.mjs` en dan `python3 maak_opening.py`.
- Voor de hoofdchat: de eerste 1,5 s is geen schermopname maar een uit-elkaar-beeld van de echte bestanden uit de knipper; vanaf 1,5 s echte opname.

## Voorleestekst (ElevenLabs of Kokoro), zin voor zin, ongeveer 15 s
1. Will it fit your printer?
2. A thirty-nine centimeter elephant. One file.
3. Not one of these nine printers fits it.
4. Bambu A1 mini: way too big.
5. Bambu A1: too big.
6. So tap split it for this printer.
7. Four parts, twelve pins. Each one fits the A1.
8. Check yours free: dortus dot com slash tools.

## Plaatsen (na ja van Daan; hoofdchat of Roep)
- Posttekst: `Part 4: a 39 cm elephant. Not one of 9 printers fits it. Tap "Split it" and the free splitter cuts it into numbered parts with pin holes that fit your printer. Nothing uploaded: dortus.com/tools · Elephant by Greg Zaal, Poly Haven (CC0) #3dprinting #bambulab #prusa #stl #3dprint`
- Link in bio of eerste commentaar: `https://dortus.com/tools/fit/?utm_source=tiktok&utm_campaign=willitfit4`
- Eerlijk: geen "printed", geen "clicks", nergens AI. Komt er een stem van ElevenLabs of Kokoro onder: AI-vraag van TikTok eerlijk ja.
