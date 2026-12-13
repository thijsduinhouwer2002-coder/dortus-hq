# Prints-galerij en Print of the month op dortus.com (13 dec 2026, 10:40)

**EERST AAN THIJS VOORLEGGEN. NIET LIVE.** Nieuwe belofte met een prijs: elke maand een gratis Studio-licentie ($49), of een gratis upgrade naar Studio. De hoofdchat legt dit eerst aan Thijs voor; pas na zijn ja mergen.

## Status
- Gebouwd en gekeurd, staat op tak `prints-galerij` in de site-repo (commit 8dde602, gepusht; `git ls-remote origin prints-galerij` toont hem). Main is niet aangeraakt.
- Bron: punt 5 uit `commercie/concurrentie/2026-12-12-mail-betaling.md`, punt 3 uit `commercie/concurrentie/2026-12-12-sites.md`.

## Wat er op de tak staat
- Nieuwe pagina `/click-joints/prints/` ("Your prints"), Engels, zelfde stijl als `/click-joints/gids/`:
  - kop met de droom ("Your character, printed, on your desk. Show us.") en een echt Blender-schermbeeld (`panel.jpg`) met onderschrift "A screenshot, not a print";
  - eerlijke lege galerij: "The gallery is empty. Be the first", geen renders, geen nepfoto's, geen AI-beelden;
  - twee beloningen: direct een gratis Pro-code voor een foto van de fit test strip (bestaand aanbod uit `/click-joints/#fit-test`) en elke maand een gratis Studio-licentie;
  - meedoen: mail naar thijs@dortus.com of reply op de aankoopmail; mailto-knop met naam of handle, ja/nee voor dortus.com en ja/nee voor winkelpagina's en socials;
  - spelregels: iedereen die iets met Click Joints printte (gratis of Pro), geen aankoop nodig, 16+ of met OK van een ouder, alleen eigen echte printfoto's, Thijs kiest per kalendermaand (Amsterdamse tijd), mail in de eerste week van de maand erna, je houdt alle rechten, tonen alleen waar je ja zei, intrekken kan, hooguit 3 foto's per maand, geen geld, wijzigen of stoppen telt vanaf de volgende maand, wettelijk voorbehoud. Heb je al Studio: een code om door te geven.
- `/click-joints/` sectie "Your prints": een zin "Print of the month: each month one maker gets a free Studio licence. No purchase needed." met link naar de nieuwe pagina.
- `sitemap.xml`: nieuwe pagina erbij.
- Enige link naar buiten (extensions.blender.org) heeft `utm_source=dortus&utm_medium=prints-page&utm_campaign=print-of-the-month`.

## Keuring
Aparte keurder (skill `keuren`). Eerste keuring: **akkoord nee**, 5 moets (reply op downloadmail bestaat niet bij gratis download; fit-test-aanbod ontbrak; leeftijd; rechten en toestemming buiten dortus.com; geen beeld). Alles verwerkt. Nakeuring: **akkoord ja**, geen moets, cijfers deel C 8 / 8 / 8. Kan later: een uitsnede van het kopbeeld voor smalle schermen.

Zelf bekeken op desktop (1440) en smal scherm (390, via iframe omdat headless Chrome niet smaller dan ongeveer 500 rendert).

## Wat er moet gebeuren om live te gaan
1. Thijs zegt ja op de belofte (gratis Studio per maand, gratis Pro-code voor de fit test strip blijft zoals hij al op de site stond).
2. In `dortus-site`: `git merge prints-galerij` op main en pushen; daarna controleren met `curl -s https://dortus.com/click-joints/prints/ | grep "Be the first"`.
3. Wie de inzendingen leest: Thijs (mail thijs@dortus.com). Begin van elke maand een winnaar kiezen, een Studio-code (100% korting) op Gumroad maken en mailen, en met toestemming de foto op de pagina zetten.
4. Daarna kan de mailreeks (dag 6 "Printed something? Show us", dag 7 na koop) naar deze pagina linken.
