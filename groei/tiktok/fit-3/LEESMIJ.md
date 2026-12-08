# TikTok: "Will it fit your printer? Part 3" (issue #1244), ter keuring

**Wat is nieuw tegenover Part 1 en 2:** de knipper in actie. Na de lijst tikt de muis op "Split it for this printer" bij de A1 mini, de knipper opent met de printer al ingevuld, "Split to fit", en de 4 gekleurde, genummerde delen staan in beeld. Daar vroegen de keurder van Part 2 (keuring.md C2) en Lotte (#1242) om. Beeld 1: de kat steekt zichtbaar ver boven de rode doos van de A1 mini uit (Lotte #1242 moet 2).

**Model:** betonnen kattenbeeld van Poly Haven (CC0), 32 cm (`python3 maak_model.py 320`, STL niet in de repo). Zie BRON.md.

**Uitslag van de tool (GEZIEN, opname 8 dec rond 22:00 NL, rauw/rijen.json):**
A1 mini 4 parts (12 pins); A1 3 (8); X1/P1 3 (8); H2D Fits; MK4 3 (8); Core One 2 (4); MINI 4 (12); Ender 3 3 (8); K1 3 (8). Dus 1 van de 9 past.
Knipper op A1 mini: "4 numbered parts, all fit the bed" (rauw/som.txt).

**Geen snippertje (les Too big Part 7, Part 2):** delen nagemeten met de echte splitModel uit knip.js en manifold-3d 3.5.4 (`MANIFOLD_DIR=... node delen.mjs kat-320mm.stl A1MINI MK4`), GEZIEN:
- A1 mini: 4 delen, 12 pennen, maten 169x133x160, 173x133x160, 119x108x160, 109x108x87 mm. Dunste maat 87 mm.
- MK4: 3 delen, 8 pennen, dunste maat 119 mm.

**Opname:** `node opname.mjs` (playwright, viewport 540x960, opgeschaald naar 1080x1920 zoals de andere delen).
**Film:** `python3 maak_film.py` maakt `film-stil.mp4`: 1080x1920, 30 bps, 18,2 s, stil.
- 0 tot 1,5 s: echt beeld (A1 mini: too big, rode doos), vraag "Will it fit your printer?", band "Free, in your browser", label PART 3.
- 1,5 tot 3 s: model erin ("A 32 cm cat statue. One file.").
- 3 tot 8,2 s: lijst ("Only 1 of 9 printers fits it."), H2D (fits), A1 mini (too big).
- 8,2 tot 11,7 s: tik op "Split it for this printer" (ondertitel onder de lijst, de tik is te zien), knipper opent, Split to fit.
- 11,7 tot 15,2 s: "4 parts. Each fits the A1 mini." met de delen in beeld; de kijker zoomt in en draait, de regel van de tool "4 numbered parts, all fit the bed" blijft zichtbaar.
- 15,2 tot 18,2 s: eindbeeld dortus.com/tools.
- Versie 2 (na nee keurder in de run, keuring.md): ondertitels van het knipstuk en de band van beeld 1 op y 1450, kijker draait en zoomt.
- geluid_check: FOUT "geen geluidsspoor", zoals verwacht bij de stille film (stem komt later).

**Eerlijk voor de keurder:**
- In de lijst staat klein "256 x 256 x 250" bij X1 / P1. Dat is bewust (#1239: Bambu Studio-profiel stopt op 250). Bij 320 mm maakt het niets uit.
- De film zegt niet dat iemand de kat printte of dat de delen klikken. "Each fits the A1 mini" is wat de knipper meldt ("all fit the bed").
- Het model heeft 491.792 driehoeken; daardoor reageert de kijker traag. De opname is versneld, de volgorde is echt.

## Voorleestekst (ElevenLabs of Kokoro), zin voor zin, ongeveer 15 s
1. Will it fit your printer?
2. A thirty-two centimeter cat statue. Drop it in.
3. Only one of these nine printers fits it.
4. Bambu H2D: it fits.
5. Bambu A1 mini: way too big.
6. So tap split it for this printer.
7. Four parts, each one fits the A1 mini.
8. Check yours free: dortus dot com slash tools.

## Plaatsen (na ja van de keurder; hoofdchat of Roep)
- Posttekst: `Part 3: a 32 cm cat statue. Only 1 of 9 printers fits it. Tap "Split it" and the free splitter cuts it into parts that fit your printer, with pin holes. Nothing uploaded: dortus.com/tools · Cat statue by Riley Queen, Poly Haven (CC0) #3dprinting #bambulab #a1mini #prusa #stl`
- Link in bio of eerste commentaar: `https://dortus.com/tools/fit/?utm_source=tiktok&utm_campaign=willitfit3`
- Eerlijk: geen "printed", geen "clicks", nergens AI. Komt er een stem van ElevenLabs of Kokoro onder: AI-vraag van TikTok eerlijk ja.
