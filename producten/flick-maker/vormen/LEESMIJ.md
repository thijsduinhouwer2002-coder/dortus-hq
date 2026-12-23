# Vormen van Flick Maker (F7, wo 23 dec 2026)
Vijftien eigen doorsneden met greep. Alleen gegevens en rekenwerk; niets is geprint.

- `index.js`: `VORMEN` (alle vijftien), `vorm(id)`, `letterhoogte(greep, naam)` en `AFGEVALLEN` (wat niet kan, met reden).
- `<vorm>.js`: `omtrek(maat)` geeft punten in mm, tegen de klok in. `greep(maat, keuzes)` geeft omtrek, ringen, naamvlak, stootplaat en knop. Bovenin `index.js` staat elk veld uitgelegd.
- `greep.js`: standaard speling 0,5, wand 2,4, lengte 150, naam 0,6 diep; alles instelbaar.
- `schuiven.js`: de drie banen. `node test.js` controleert alles (rond een minuut), `node maak-overzicht.js` tekent `overzicht.svg`.

## Voor de kern (F1)
- Elke vorm heeft een `baan`. **Recht** kan meteen. **Boog** (sabel, slanke boogkling): zet elke laag op `naarRuimte(baan, punt, hoogte)`. **Schroef** (roos, toverstaf, kaars): idem. De greep volgt een boog, maar blijft bij een schroef van buiten recht (`buitenBaan`).
- Maten van de kokers komen uit `../onderzoek.md`: wand 0,86, speling 0,5, koker 150, overlap 45, vijf kokers.
- Stootplaat en knop zijn losse, platte onderdelen. Hoe ze vastzitten (lijm, klik) is nog niet ontworpen, ook de afsluiting onder in de greep niet.

## Kan een kromme kling schuiven?
Ja, als de kromming overal gelijk is: opgeschoven ligt een cirkelboog weer precies op zichzelf. Alle kokers draaien om hetzelfde middelpunt, dus de speling blijft overal gelijk en klemmen gaat net als bij een rechte kling. Een golf van 3 mm of een S-bocht loopt vast (de toets rekent dit na). Een kromming die heel langzaam verandert kost weinig speling, maar is niet nodig.

## Nog te bewijzen met een print
- Schroef: elke koker moet 90 tot 126 graden meedraaien tijdens het uitschuiven. Meetkundig past het; of een polszwiep genoeg is, weten we niet. Begin met de rechte vormen.
- Boog: een koker van 150 mm helt bovenaan 14 graden (sabel) of 6 graden (slanke boogkling).
- Bij de sneeuwvlok, rechte kling en het hart valt de vorm uiteen als je verder krimpt dan 7,4, 9,4 en 11,8 mm. Meer dan vijf kokers vraagt daar een grotere maat.
