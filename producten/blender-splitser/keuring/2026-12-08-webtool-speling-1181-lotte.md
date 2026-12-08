# Keuring speling pennenmaker naar knipper, 8 dec 2026, Lotte
Wat ik keurde: dortus tak `webtool-speling` (5b9ad17), 7 bestanden, voor #1179. Keurissue #1181.
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Bewijs |
|---|---|---|---|---|
| 1 | /tools/pins/: na Make pins heeft elke rij van de testbloktabel een link 'Use in split tool' naar /tools/split/?clearance=0.10, 0.20, 0.30 met utm_source=tool-pins-fit en umami-label | feit | hoog | zelf in Chromium lokaal, 1366 en 390 breed (GEZIEN) |
| 2 | Klik op de derde link zet 0.30 in het spelingvak van de knipper | feit | hoog | GEZIEN, op beide breedtes |
| 3 | Knipper leest ?clearance= netjes: 0.333 wordt 0.33, 0.8 blijft 0.80; abc, leeg, -1 en 1.2 geven de standaard 0.20 | feit | hoog | GEZIEN |
| 4 | Noot verborgen bij rond 5 mm, zichtbaar bij vierkant | feit | hoog | GEZIEN |
| 5 | Speling betekent in beide tools hetzelfde: gat is speling groter aan elke kant (straal), rond 5 mm pen. Dus een speling die past in het testblok (rond 5 mm) past ook in de knipper | feit | hoog | code: pins.js profile() `d/2 + grow`, knip.js `rh = d/2 + o.clearance` |
| 6 | FAQ-zin op alle vier knipperpagina's klopt: testblok heeft drie gaten met drie spelingen | feit | hoog | pins.js makeBlock, drie `clears` |
| 7 | Geen consolefouten, geen horizontale scroll (scrollWidth gelijk aan breedte) | feit | hoog | GEZIEN |

## Deel B: regels
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen beweren dat wij printten of dat het klikt, geen AI, geen cijfers zonder bron | feit | hoog | eerlijk |
| 2 | Elke link naar binnen heeft een eigen utm_source (tool-pins-fit, split-clearance) | feit | hoog | meten |
| 3 | Geen persoonsgegevens | feit | hoog | openbaar |

## Deel C: klant en lat
Lat: SnapSplit heeft een losse tolerance-test ([Superhive](https://superhivemarket.com/products/snapsplit), beeld in lat/click-cuts.md), maar daar moet je de waarde zelf overtikken. Bij ons: printen, kijken welk gat past, één klik en de knipper staat goed. Dat is kleiner gedoe dan bij de concurrent.

| Vraag | Cijfer | Waarom |
|---|---|---|
| Op niveau van de beste? | 8 | doet één ding goed en eerlijk; tabel leest duidelijk op 390 en 1366 |
| Zou ik het gebruiken? | 8 | ja, scheelt overtikken en een verkeerde proefprint |
| Thijs trots? | 8 | klein, maar het verbindt twee gratis tools naar de knipper (en zo naar Split Pro) |

## Moet
Geen.

## Kan (mag later, klein)
1. Bij vierkant, D-pen of een andere maat dan 5 mm staan de links 'Use in split tool' er nog wel, terwijl de noot eronder zegt dat je met rond 5 mm moet testen. Dat spreekt elkaar tegen. Beter: links alleen tonen bij rond 5 mm (de noot blijft).
2. Speling 1.00 in de pennenmaker geeft een link met 1.10; de knipper negeert die en zet stil 0.20. Zeldzaam, maar dan krijgt de klant een andere waarde dan hij klikte. Link weglaten of naar 1.00 klemmen als de waarde boven 1 komt.
3. FAQ-antwoord in het JSON-LD bovenin de vier pagina's is nog de oude tekst (de bouwer meldde het zelf). Gelijk trekken met de zichtbare tekst bij de volgende wijziging.
