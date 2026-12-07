# Keuring Free STL Splitter titel, FAQ en printerpagina's, 7 dec 2026, Daan
Wat ik keurde: repo dortus, tak `vindbaar-tools-split` 012e40f (dortus-hq#1067, opdracht #1056)
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Bewijs |
|---|---|---|---|---|
| A1 | Alle vier pagina's knippen het voorbeeldzwaard, juiste printer voorgekozen, geen consolefouten, geen horizontaal scrollen op 390 en 1366: hoofd A1 5 delen, A1 mini 7 delen 9 pinnen, Ender 3 5, MK4 5 | feit | hoog | zelf gedraaid met Playwright, GEZIEN |
| A2 | Bedmaten kloppen: A1 mini 180x180x180, Ender 3 220x220x250, MK4 250x210x220 (knip.js) | feit | hoog | code en de uitslag in de tool |
| A3 | Canonical per pagina naar zichzelf, alle vier in sitemap.xml, WebApplication met prijs 0, geen nepbeoordelingen | feit | hoog | bron gelezen |
| A4 | Sneltoetsen: Arrange A in Bambu Studio en PrusaSlicer, Ctrl+R in Cura (Arrange All Models), F voor Lay on face (Bambu) en Place on face (PrusaSlicer), File > Open File(s) in Cura | vermoeden, klopt met wat ik van die programma's weet | midden | niet hier getest; de slicers zelf openen zou het bevestigen |
| A5 | FAQ-antwoorden kloppen met de tool: 5 mm pinnen (4 of 3), 12 mm, 6,3 mm diep, 1,2 mm wand, D-pen, 0,20 mm start, geen watermerk, geen account | feit | hoog | knip.js, app.js readme(), eigen split |

## Deel B: regels
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen AI, geen persoonsgegevens, geen belofte over printen, "print one pin and two small parts first" eerlijk | feit | hoog | harde regel 5 |
| B2 | Eigen utm_source per printerpagina (webtool-bambu-lab-a1-mini enz.) | feit | hoog | meten |

## Deel C: zou een bezoeker het fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Tak `webtool-pro-knoppen` (#1065, akkoord) wijzigt hetzelfde `tools/split/index.html`, en de drie printerpagina's hebben het Pro-blok met slotjes niet | bij samenvoegen beide takken mergen en het Pro-blok ook op de drie printerpagina's zetten, met eigen utm_content of utm_source per pagina | klein |
| C2 | FAQ zegt "Size 100000 %", het veld heeft max="10000"; werkt wel (novalidate), maar het pijltje stopt bij 10000 | max op 100000 zetten | klein |
| C3 | Drie printerpagina's delen veel tekst (How it splits en 3 algemene vragen): kans dat Google ze als bijna gelijk ziet | per printer één eigen zin meer (bijv. wat typisch niet past: helm, zwaard) | klein |
| C4 | 3dsplitter.com noemt in zijn titel "Split STL, OBJ & 3MF Files Online" (curl GEZIEN); wij alleen STL | ons verschil (pins included) staat goed in de titel; OBJ en 3MF later | groot |

## Is het goed genoeg?
| Vraag | Cijfer | Waarom, vergeleken met |
|---|---|---|
| Top niveau? | 8 | titel noemt zoekwoord en ons verschil (pins), naast 3dsplitter.com (https://www.3dsplitter.com) even sterk en eerlijker over wat er uitkomt |
| Zou ik het gebruiken? | 9 | printer al gekozen, werkt meteen, FAQ beantwoordt de echte vraag na het downloaden (openen in je slicer) |
| Trots? | 8 | netjes en eerlijk |

## Moet
Niets.
## Kan
C1 (bij het samenvoegen), C2, C3, C4.
