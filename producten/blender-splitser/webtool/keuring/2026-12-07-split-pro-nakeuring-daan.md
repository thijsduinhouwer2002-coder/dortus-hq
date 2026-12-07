# Nakeuring Split Pro (magneten en README), 7 dec 2026, Daan
Wat ik keurde: repo dortus, tak webtool-split-pro, commit a9f62ff (tools/split/knip.js, app.js, index.html). Alleen de 2 moet-punten van Lotte (#1106).
Akkoord: ja

## Deel A: zijn de 2 moet-punten weg?
| # | Bevinding | Feit of vermoeden | Zekerheid | Bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Zwaard op bed 256 mm: 5 delen, 4 verbindingen, alle 4 met 2 magneten (8 paren, 16 magneten). Zelf gedraaid met knip.js. | Feit (GEZIEN) | hoog | |
| 2 | Staaf 14 x 14 mm: 1 magneet plus melding "that joint can turn, so line it up by hand"; plank 60 x 12 mm: 2 magneten, geen melding. Test pro-magneten-dun.mjs zelf gedraaid. | Feit (GEZIEN) | hoog | |
| 3 | Afstand tussen 2 magneetgaten: minGap = 2 x (magD/2 + speling) + wand + 1 mm, met pinD = magD bij magneten. Wand ertussen dus minstens wand + 1 mm. | Feit (code gelezen) | hoog | |
| 4 | README Pro-zip eindigt met "Split with Split Pro by Dortus. Want part numbers engraved on the cut faces and your own cut lines?" plus Click Cuts-link utm_medium=split-pro. Geen "free split tool", magneten niet meer als gemis. Gratis tekst ongewijzigd. | Feit (app.js r. 293 tot 298) | hoog | |
| 5 | Bouwvolgorde in README zet "can turn: line it up by hand" achter elke verbinding met 1 magneet (app.js r. 267). Pro-vak zegt "two per cut where they fit, so parts cannot turn" (beeld pro-open-390.png bekeken). | Feit (GEZIEN) | hoog | |

## Deel B: regels
Niets gevonden: geen persoonsgegevens, geen belofte over printen ("not tested" staat eerlijk in het issue, niet op de pagina).

## Kan (blokkeert niet)
- Bed 180 mm (A1 mini, heeft een eigen printerpagina): zwaard geeft 7 delen, 8 verbindingen, 4 daarvan met 1 magneet, maar de pagina toont geen melding (r.notes leeg). Oorzaak: de melding wordt per snijvlak gegeven, en een vlak met 2 magneten wordt door een latere snede over 2 delen verdeeld. De README waarschuwt wel per verbinding, dus de klant wordt bij het bouwen gewaarschuwd. Of die delen echt draaien als de buren vastzitten: GOK, waarschijnlijk niet. Maak pagina en README gelijk: tel na het knippen per verbinding, niet per vlak.
- FAQ en "How it splits" voor Pro bij live (al bekend).

Webpagina's lees je met curl in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.
