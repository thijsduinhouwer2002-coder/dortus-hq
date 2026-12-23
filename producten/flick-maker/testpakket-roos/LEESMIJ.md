# Testpakket van de roos
**Klaar om te versturen, niets is verstuurd en niets is geprint.** Zelfde aanpak als `../testpakket` (het zwaard).

| Bestand | Wat |
|---|---|
| `rose-test-print.zip` | dit krijgt de tester: kaart, plaatje en zeven STL's |
| `TEST-CARD.txt` | printuitleg, vier vragen, toestemming voor foto en filmpje |
| `BERICHT.md` | oproep, korte versie, antwoord na een ja, vraag na zeven dagen |
| `maak.sh` | keurt de STL's opnieuw en maakt de zip |

## Nagemeten op 23 dec
- Alle zeven bestanden: dicht, op het bed, passen op 180 x 180 mm. Ruimte tussen de buizen: A 0,3, B 0,4 en C 0,5 mm.
- Gesneden in OrcaSlicer 2.3.1 zonder fouten en zonder steun, met 3 wanden, 15% vulling, geen brim. Tijd met opwarmen:

| Bestand | Gewicht | Bambu P1S | Bambu A1 mini | Ender-3 V2 |
|---|---|---|---|---|
| passtuk | 11 g | 25 min | 33 min | 1 u 16 |
| steel B | 57 g | 1 u 36 | 2 u 07 | 6 u 58 |
| roos | 31 g | 1 u 18 | 1 u 32 | 3 u 49 |
| vaas | 95 g | 2 u 21 | 3 u 04 | 8 u 57 |

- Met brim op "Auto" zet OrcaSlicer een brim om het passtuk. Daarom staat "No-brim" op de kaart.
- **Hij valt snel om als hij open staat:** het zwaartepunt ligt op 18 cm hoogte boven een voet van 7,4 cm breed. Bij 12 graden scheef valt hij (berekend). Dicht is dat 27 graden.

## Als er antwoord komt
- Een tester met een ander getal dan 13 tot 27 mm: maak een eigen steel. Zet de speling in `STELEN` in een kopie van `../speelgoed/gratis-roos/maak.js`; de middelste blijft 0.4. Speling = 0,8 min (mm gedeeld door 50), of 0,9 min (mm gedeeld door 50) bij het 0,5-passtuk. Alleen 0,2 tot 0,6 versturen, die twee zijn nagerekend. Bloem en vaas blijven hetzelfde.
- Verder: `../testpakket/ANTWOORDEN.md`, alleen de oorzaken en de Engelse antwoorden (blade wordt stem, free access wordt free license). De opdrachten daar maken een zwaard. Namen, mailadressen en toestemming blijven bij Thijs, nooit in de repo.
- Licentie: voor eigen prints, zodra het programma af is. Bijhouden wie er een krijgt doet Thijs.

## Gevonden bij de keuring, hersteld op 23 dec
- Met de oude dop bleef alleen de tweede buis 10 mm uit. De twee dunste zakten tot op de plaat, tot de blaadjes op de vaasrand hingen. Nu staat er een blokje van 10 mm in de dop en rusten alle drie op 10,0 mm. De blaadjes blijven dan 0,3 mm vrij van de vaas (berekend). `toetsDicht` in `../speelgoed/roos/toets.js` meet dat in het bestand.
- De lijmuitleg in `../speelgoed/gratis-roos/README.txt` is gelijkgemaakt aan de kaart.
- Op de kaart is na de keuring één zin veranderd: hoe ver de buizen uitsteken met de dop erin. De tijden en gewichten hierboven zijn van voor het blokje (ongeveer 2 cm3 per steel erbij).

Gekeurd op 23 dec door een aparte keurder: eerst nee (lijmuitleg), na aanpassing ja.
