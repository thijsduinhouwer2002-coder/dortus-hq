# TikTok: "Will it fit your printer? Part 2" (issue #1217, reeks naast Too big), ter nakeuring (versie 2)

**Versie 2 (8 dec 21:15, na nee van de keurder in de run, keuring.md):** M1 geen aantal delen meer in ondertitel of stem (het derde deel was het topje van de lantaarn). M2 iets nieuws: kabouter op 26 cm, waardoor maar 2 van de 9 printers hem passen (Core One 270 hoog en H2D); de lijst kleurt bijna helemaal rood. Volgorde Core One, H2D, dan A1 te groot (8 mm te hoog, rode doos). Eerste beeld: A1 te groot.

**Waarom:** zelfde opbouw als Part 1 versie 2 (keurder in de run: ja, #1240), nu met een gedetailleerd vrij model (de blinde test vroeg om figuren in plaats van simpele vormen). Elke kijker zoekt zijn eigen printer in de lijst; trechter naar de gratis bedpasser en knipper.

**Model:** tuinkabouter van Poly Haven (CC0), 26 cm (`python3 maak_model.py`, STL niet in de repo). Zie BRON.md.

**Opname:** `node opname.mjs` (echte bedpasser, lokale kopie van dortus main 6a8c9a8 = live). Uitslag van de tool (GEZIEN, rauw/rijen.json, 8 dec rond 21:15):
A1 mini, A1, X1/P1, MK4, MINI, Ender 3, K1: 3 parts (3 pins); H2D Fits; Core One Fits. Dus 2 van de 9 passen.
Bij 260 mm maakt de foute X1/P1-hoogte in de tool (#1239) niets uit: 250 en 256 zijn allebei te laag.

**Film:** `python3 maak_film.py` maakt `film-stil.mp4`: 1080x1920, 30 bps, 15,0 s, stil.
- 0 tot 1,5 s: echt laatste beeld (Bambu A1: too big, rode doos), vraag "Will it fit your printer?", band "Free, in your browser", label Part 2.
- 1,5 tot 3 s: model erin ("A 26 cm garden gnome. One file.").
- 3 tot 12 s: de lijst ("Only 2 of 9 printers fit it."), dan Core One (fits), H2D (fits), A1 (too big).
- 12 tot 15 s: eindbeeld dortus.com/tools.
- Ondertitel op de vloer van de kijker (y 820), geen printerrij bedekt.
- geluid_check: FOUT "geen geluidsspoor", zoals verwacht bij de stille film.

**Eerlijk voor de keurder:**
- In de lijst staat klein "3 parts" bij 7 printers (zo telt de knipper; bij 240 mm was het derde deel een topje van de lantaarn, keuring.md). De film en de stem noemen geen aantal.
- In de lijst staat klein "256 x 256 x 250" bij X1 / P1 (fout in de tool, #1239). Na een fix: opnieuw opnemen (`python3 maak_model.py && node opname.mjs && python3 maak_film.py`).
- Opname 540x960 opgeschaald naar 1080x1920, net als de andere delen.

## Voorleestekst (ElevenLabs, Max), zin voor zin, ongeveer 15 s
1. Will it fit your printer?
2. A twenty-six centimeter garden gnome. Drop it in.
3. Only two of these nine printers fit it.
4. Prusa Core One: it fits.
5. Bambu H2D: it fits.
6. Bambu A1: too big. The free splitter cuts it for you.
7. Check yours free: dortus dot com slash tools.

## Plaatsen (na ja van de keurder; hoofdchat of Roep)
- Posttekst: `Part 2: a 26 cm garden gnome. Only 2 of 9 printers fit it. The free fit checker tells you if it fits, fits when turned, or how many parts the splitter makes. Nothing uploaded: dortus.com/tools · Gnome model by Bhargav Kubal, Poly Haven (CC0) #3dprinting #bambulab #prusa #ender3 #stl`
- Link in bio of eerste commentaar: `https://dortus.com/tools/fit/?utm_source=tiktok&utm_campaign=willitfit2`
- Eerlijk: geen "printed", geen "clicks", nergens AI. Stem van ElevenLabs eronder: AI-vraag van TikTok eerlijk ja.
