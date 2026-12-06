# Keuring slicerregel gratis kit (EN en JA), zo 6 dec 2026, Daan
Wat ik keurde: de twee regels in issue #1000, naast `producten/blender-gewrichten/proeven/kit-d-slicer.md` en de uitvoer in `kit-d-slicer/` (commit e92b485)
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | 7.5 uur en 134 g kloppen: `plaat_figuur.txt` zegt "estimated printing time (normal mode) = 7h 32m 5s" en "filament used [g] = 134.01" (GEZIEN) | feit | hoog | |
| 2 | 0,2 mm lagen klopt: `mk4.ini` layer_height = 0.2 en first_layer_height = 0.2 (GEZIEN); supports aan via `--support-material-auto` op de plaat | feit | hoog | |
| 3 | "all 10 parts fit on one bed" klopt: de 10 delen samen op één bed van 250 x 210, bezet tot y = 129 mm, geen melding van PrusaSlicer (GEZIEN in kit-d-slicer.md en log.txt) | feit | hoog | |
| 4 | De geslicede STL's zijn dezelfde als in de gratis download: de downloadknop op dortus.com/avatar/free-kit/ wijst naar release `printkit-d-30cm`, dezelfde release als in #999 (curl en gh api, GEZIEN) | feit | hoog | |
| 5 | JA zegt 約7時間30分 voor 7h 32m; afronding is eerlijk en gelijk aan "about 7.5 hours" | feit | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Zegt expliciet dat het schattingen van PrusaSlicer zijn en dat wij niet printten; geen "klikt", geen "not print tested", geen AI | feit | hoog | harde regel 5 |
| 2 | Geen persoonsgegevens | feit | hoog | harde regel 2 |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Precies wat een printer-eigenaar wil weten: printer, laagdikte, één bed, tijd, gram. Haalt de twijfel "past het, hoe lang duurt het" weg | | |
| 2 | Op dortus.com/avatar/free-kit/ staat onder Joints al "We did not print this figure ourselves". Met deze regel erbij staat dat er twee keer | op dortus.com de oude zin laten staan en de nieuwe eindigen na "estimates." (of andersom), zodat het er één keer staat | klein |
| 3 | De fit-test (3h 27m, 72,8 g op één bed, GEZIEN in kit-d-slicer.md) noemt de pagina als eerste stap, maar zonder tijd | later een halve zin: "the fit test: about 3.5 hours, 73 g" | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 | Goede figuren op Printables (DUMMY 13, `organisatie/lat/dummy13-gewrichten.md`) zetten printinstellingen en tijd erbij; deze regel is even concreet. Wat zij wel hebben en wij niet: echte prints en makes; dat lost tekst niet op |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | Als printer-eigenaar weet ik nu dat het op één nacht en één bed past |
| Zou Thijs er trots op zijn? | 8 | Echte cijfers, eerlijk verwoord |

## Moet
Niets.

## Kan
- Dubbele "we did not print" op dortus.com samenvoegen (C2).
- Tijd en gram van de fit-test erbij (C3).
