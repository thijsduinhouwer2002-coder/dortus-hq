# TikTok: "Will it fit your printer? Part 1" (issue #1217), versie 2 ter nakeuring

**Versie 2 (8 dec 20:55, na nee Daan #1218):**
- C2: pop nu 240 mm. Bij die maat hangt geen enkele uitslag af van de foute X1 / P1-hoogte in de tool (250 of 256 geeft allebei "Fits"), dus de film zegt niets wat fout is. De beat "fits when turned" is nu de Prusa MK4 (220 hoog): echte uitslag van de tool.
- C1 (maat X1 / P1 naar 256 x 256 x 256) is werk voor Webtool, apart issue. Let op: in de lijst staat nog klein "256 x 256 x 250 mm" bij X1 / P1. Is dat live gerepareerd voor het plaatsen, dan opnieuw: `python3 maak_pop.py && node opname.mjs && python3 maak_film.py` (2 minuten).
- Kan C3: ondertitel staat nu op de vloer van de kijker (y 820), geen printerrij meer bedekt.
- Kan C4: leeg formulier en klik ingekort van 3 naar 1,5 s; de lijst krijgt 9 s.
- Uitslag van de tool (GEZIEN, opname 8 dec 20:50, rauw/rijen.json, dortus main 6a8c9a8 = live, diff knip.js en fit/index.html leeg): A1 mini 4 parts (4 pins), A1 Fits, X1/P1 Fits, H2D Fits, MK4 Fits when turned, Core One Fits, MINI 4 parts, Ender 3 Fits, K1 Fits.

## Versie 1 (hieronder, ter vergelijking)

**Waarom een nieuwe reeks:** de bedpasser /tools/fit/ is sinds 8 dec 11:19 live en heeft nog geen bezoek uit een filmpje. Eén model, alle printers in één lijst: elke kijker zoekt zijn eigen printer. De blinde test van Too big Part 5 en 6 vroeg om een figuur in plaats van een simpele vorm, dus een ledenpop.

**Model:** eigen ledenpop (CC0 Dortus) op 250 mm (`python3 maak_pop.py`, het STL-bestand staat niet in de repo).

**Opname:** echte bedpasser (lokale kopie van de repo dortus, main 12982ec): `node opname.mjs`. Uitslag van de tool (GEZIEN, 8 dec rond 13:15, rauw/rijen.json):
A1 mini 4 parts (4 pins), A1 Fits, X1/P1 Fits when turned, H2D Fits, MK4 4 parts, Core One Fits, MINI 4 parts, Ender 3 4 parts, K1 4 parts.

**Film:** `python3 maak_film.py` maakt `film-stil.mp4`: 1080x1920, 30 bps, 15,0 s, stil.
- 0 tot 1,5 s: laatste beeld van de opname (A1 mini: too big, de lijst), vraag "Will it fit your printer?", band "Free, in your browser", label Part 1.
- 1,5 tot 4,5 s: model erin, lijst verschijnt ("A 25 cm figure. One file.").
- 4,5 tot 12 s: de lijst, dan A1 (fits, groen), X1/P1 (gedraaid, de pop ligt), A1 mini (rood, "The splitter makes 4 parts").
- 12 tot 15 s: eindbeeld dortus.com/tools.
- Ondertitels op y ±1460, dus boven de TikTok-balk met naam en posttekst (Lotte #1194, #1195 kan-punt).
- geluid_check: FOUT "geen hoorbaar geluid", zoals verwacht bij de stille film.

**Eerlijk voor de keurder:**
- De opname is 540x960 opgeschaald naar 1080x1920, net als Part 2 tot 7. Kleine tekst in de lijst (maten) is op een telefoon klein; de tags (Fits, 4 parts) en de printernamen zijn leesbaar.
- 1,5 tot 4,5 s toont het lege formulier en de klik; de lijst komt pas op 4,5 s. Zeg het als dat te traag is.
- 250 mm tegen de Ender 3 (248 mm bruikbaar) geeft ook 4 delen: zo snijdt de knipper (armen en benen worden losse stukken). Dat staat niet in de film, de film toont alleen A1 mini.

## Voorleestekst (ElevenLabs, Max), zin voor zin, ongeveer 15 s (versie 2)
1. Will it fit your printer?
2. This figure is twenty-four centimeters. Drop it in.
3. Every printer, in one list.
4. Bambu A1: it fits.
5. Prusa MK4: it fits when you lay it down.
6. A1 mini: too big. The free splitter makes four parts.
7. Check yours free: dortus dot com slash tools.

## Plaatsen (na ja van de keurder; hoofdchat of Roep)
- Posttekst: `Part 1: one 24 cm figure, every printer in one list. The free fit checker tells you if it fits, fits when turned, or how many parts the splitter makes. Nothing uploaded: dortus.com/tools · Figure by Dortus (CC0) #3dprinting #bambulab #prusa #ender3 #stl`
- Link in bio of eerste commentaar: `https://dortus.com/tools/fit/?utm_source=tiktok&utm_campaign=willitfit`
- Eerlijk: geen "printed", geen "clicks", nergens AI. Stem van ElevenLabs eronder: AI-vraag van TikTok eerlijk ja.
