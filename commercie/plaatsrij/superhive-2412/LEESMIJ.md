# Superhive bijwerken · do 24 dec 2026 · Pro en Click Cuts geplaatst

**Gezien op de openbare pagina's, 24 dec tussen 14:30 en 15:00 NL (ingebouwde browser, uitgelogd):**
- Click Cuts: FAQ en Documentation noemen `click_cuts-1.0.0.zip`, het tabblad Versions zegt "No versions found". In `commercie/geplaatst.md` staat nergens dat 1.1.x op Superhive is gezet. Gumroad, itch en BOOTH hebben 1.1.21. Welke zip er echt in zit, kan alleen ingelogd worden gezien.
- Click Joints Pro: de uitslag van een koper staat er nog twee keer (tekst en FAQ), terwijl die op dortus.com, Gumroad en BOOTH vanochtend weg is.
- Click Bind: de openbare pagina geeft 403, dus nog niet live.

## A. Click Cuts (https://superhivemarket.com/products/click-cuts)
1. Dashboard, Products, Click Cuts: noteer welke zip en versie er staat.
2. Zip `click_cuts-1.1.21.zip` uit de projectmap `superhive/` (niet in deze openbare repo) als nieuwe versie 1.1.21, bij Standard en Supporter. Inhoud-hash `16999eea247abd31e24fd4cc0a0519af4ae6bab0a4e71b64ef26463a1d014d4e` (37): de geteste zip `525e8afb` plus alleen `winkel.txt`, zodat de vraag om een beoordeling naar Superhive wijst.
3. Versietekst: `cuts-versie.txt`.
4. Blender-versies in de instellingen: 4.5 tot en met 5.3.
5. Tekst: `cuts-about.txt`. FAQ: `cuts-faq.txt`. Documentation: `cuts-docs.txt`. Dit vervangt blad 07 uit `d102-plakpakket`, dat van de oude 1.0.0-tekst uitgaat.
6. Titel, prijs, tags en beelden blijven gelijk.
7. Controle uitgelogd: "1.0.0" 0 keer, "1.1.21" in FAQ en Documentation, "4.5 and newer" 1 keer in de tekst, Versions toont 1.1.21.

Terug: de oude teksten staan in `platformen/blender/superhive/click-cuts-winkeltekst.md` en de git-geschiedenis van `producten/blender-splitser/winkel/`; kopieer de live tekst eerst uit het bewerkveld. De oude zip niet wissen.

## B. Click Joints Pro
Blad `organisatie/codex/team/rollen-2112/d102-plakpakket/06-superhive-pro.md`, velden 6.1 tot en met 6.7. Alle zeven oude zinnen stonden vandaag nog live. 6.8 (kerstregel) pas op 27 dec om 07:00. 6.9 niet.

## Niet doen
Titel en tags van Pro: de titel van 23 dec werkt. ball joint van plek 5 naar 2, articulated van 34 naar 9, action figure bleef 1, vroid van 1 naar 2.

## Test en keuring
- Superhive-zip in Blender 5.3.0: 2.557 toetsen goed, 2 fout. Die 2 verwachten de Gumroad-versie en kregen de Superhive-link, precies zoals bedoeld. Niet getest op 4.5.
- Teksten: aparte keurder, eerst nee (6), daarna ja (9). De vier kan-punten zijn verwerkt.
- De cijfers 15 van 23, 10 van 12 en 6 van 12 komen uit eerdere stukken; de ruwe meting staat niet in de repo.

## Gevonden fout in Click Cuts 1.1.21 (hersteld in 1.1.22, op 24 dec op Superhive gezet; Gumroad, itch en BOOTH hebben nog 1.1.21)
Draw cut of Add free cut op een dunne wand boort pengaten zonder het blokje erbij: `vrije_snede.py` r192-193 plant de blokjes, maar alleen `splitsen.py` voegt ze toe. Het deel wordt rood in stap 4. De omweg staat in de documentatie. Herstel hoort in 1.1.22, dan in alle winkels.

## Stand 24 dec, 14:55 NL
- **B is gedaan:** velden 6.1 tot en met 6.7 staan live, uitgelogd nagekeken: elke nieuwe zin 1 keer, `buyer` 0 keer.
- **A wacht:** in het dashboard GEZIEN: alleen `click_cuts-1.0.0.zip` (62,6 KB), Standard en Supporter elk 0 verkopen. Claude kan geen zip uploaden in Chrome; Thijs sleept hem erin op https://superhivemarket.com/creator/products/click-cuts/edit/files. Daarna de zip koppelen bij beide varianten en pas dan de teksten plakken.
- **Versie 1.1.22** (`KLAAR 0 FOUT` op Blender 5.3.0 en 4.2.23) ligt klaar in de projectmap `superhive/`, teksten in `versie-1.1.22/`. Alleen plaatsen na een ja van Thijs. De fout over de speling van staven in README.txt zit er nog in, dus die zin in de documentatie blijft.

## Stand 24 dec, 18:30 NL: A is ook gedaan
- Versie 1.1.22 voor Standard en Supporter (Chrome op de HP, file_upload, per variant New Version). De varianten leveren nu via versies; de oude zip 1.0.0 staat nog bij de productbestanden.
- Tekst, documentatie en 24 vragen uit `versie-1.1.22/`, laagste Blender-versie van 4.2 naar 4.5. Uitgelogd nagekeken: tekst, FAQ (24, juiste volgorde), documentatie en versies kloppen.
