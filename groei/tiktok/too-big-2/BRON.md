# Too big for your printer? Part 2 (issue #1161)

**Keuring:** #1162

**Waarom zo:** Part 1 (#1069) kreeg in de nakeuring van Daan (#1151) nee om drie punten. Part 2 is een nieuw model en lost die drie meteen op:
1. Blinde test: set `organisatie/blindtest/sets/groei-tiktok-too-big-2.json` draait na de push.
2. Tekst dekt nergens de delen: ondertitels onderaan, delen en vaas staan erboven met lucht (13 beelden zelf bekeken, GEZIEN).
3. Laat zien wat je belooft: alle 12 delen zijn even groot (geen snippers, 587 tot 616 KB, GEZIEN), en het laatste stuk toont deel 5 met de 4 echte pengaten op het snijvlak naar deel 7 (README van de zip: "piece_05: joins ... piece_07 (4 pins)"), waar 4 pennen in schuiven.

**Model:** eigen, met code gemaakt (`python3 maak_vaas.py`), gedraaide vaas met 12 ribben, 215 x 215 x 400 mm, massief en dicht (trimesh is_watertight, GEZIEN). Licentie CC0, Dortus. Geen bron van derden, geen merk.

**Opname:** echte knipper (lokale kopie van dortus.com/tools/split/ uit de repo dortus, main 8daf905), printer Bambu Lab A1 mini (180 mm): `MODEL=vaas-400mm.stl PRINTER=A1MINI node opname.mjs`. Uitslag van de tool (GEZIEN, 8 dec): "Done. | 12 numbered parts, all fit the bed | 44 pins, 0.20 mm clearance, bed 180 x 180 x 180 mm."

**Opening en delen:** `python3 plaats.py` zet elk deel uit de echte zip terug op zijn plek (12 van 12, 31 tot 38 van 40 steekproefpunten, geen deel gedraaid, GEZIEN). `MODE=hook|bewijs|detail node bewijs.mjs` rendert met three.js: de hele vaas in de bouwruimte van 180 mm (rode randen), de 12 echte delen uit elkaar, en deel 5 met de pengaten. De gaten zijn gevonden in het echte deel (4 gaten van 5,4 mm: pen 5 mm plus 2 x 0,2 mm speling, GEZIEN); de pen is pen 1 uit `pins_5mm_x44.stl` uit de zip. Dit is een weergave van de echte bestanden, geen schermopname; de film zegt nergens dat dat de site is.

**Film:** `python3 maak_film.py` maakt `film-stil.mp4`: 1080x1920, 30 bps, 20,0 s, stil (GEZIEN, ffprobe). Opbouw: 0 tot 1,5 s hook (vaas in de te kleine bouwruimte, vraag in geel, label Part 2); 1,5 tot 6,9 s echte opname (model erin, printer kiezen, Split); 6,9 tot 11,4 s de 12 delen in de kijker van de tool en de lijst; 11,4 tot 14,4 s de delen uit elkaar; 14,4 tot 17,4 s pengaten met pennen; 17,4 tot 20,0 s eindbeeld dortus.com/tools/split.
geluid_check: FOUT "geen geluidsspoor", zoals verwacht bij de stille film; de stem van Max komt er later onder.

**Voorleestekst (ElevenLabs, Max), zin voor zin:**
1. Too big for your printer?
2. This vase is forty centimeters. The printer bed is eighteen.
3. Drop it in, pick your printer, hit split.
4. Twelve parts, and every part fits the bed.
5. Pin holes on the cut faces, and forty-four pins in the zip.
6. Free, in your browser: dortus dot com slash tools slash split.

**Posttekst (voorstel):** `Too big for your printer? A 40 cm vase on an 18 cm printer: the free splitter cuts it into 12 parts that fit, with pin holes on the cut faces and 44 pins in the zip. No Blender, nothing uploaded: dortus.com/tools/split · Part 2 · Vase model by Dortus (CC0) #3dprinting #bambulab #3dprint #a1mini`
**Meetlink** (bio of eerste commentaar): `https://dortus.com/tools/split/?utm_source=tiktok&utm_campaign=toobig`

**Eerlijk:** geen "printed", geen "clicks", geen "fits together" (niet geprint), nergens AI. Alles op ware grootte.
