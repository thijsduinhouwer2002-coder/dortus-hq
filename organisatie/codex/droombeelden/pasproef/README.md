# Begin met de pasproef van je eigen figuur

GEZIEN · 17 december 2026. De gelijknamige kom fit_ball_0_20_B.stl heeft bij dezelfde radiale speling van 0,20 mm een andere opening. Het verschil in diameter van de opening is ongeveer 1,56 mm bij een kogel van 12 mm. De meegeleverde README per kit noemt de eigen verhouding correct.

| Uitgave | GEZIEN gelijke STL-bestanden in losse proef en volledige kit | GEZIEN opening bij 0,20 mm als percentage van kogeldiameter |
|---|---:|---:|
| [D](https://github.com/thijsduinhouwer2002-coder/dortus-hq/releases/tag/printkit-d-30cm) | 26 | 97,87% |
| [E](https://github.com/thijsduinhouwer2002-coder/dortus-hq/releases/tag/voorbeeldfiguur-E) | 20 | 84,87% |
| [F](https://github.com/thijsduinhouwer2002-coder/dortus-hq/releases/tag/voorbeeldfiguur-F) | 20 | 84,87% |
| [G](https://github.com/thijsduinhouwer2002-coder/dortus-hq/releases/tag/voorbeeldfiguur-G) | 26 | 97,88% |

GOK · Een maker die meerdere figuren downloadt kan de proeven door elkaar halen. Maak de eerste stap in de gratis kit duidelijker. Concept voor keuring bij de downloadknop van elke figuur.

> Keep each figure in its own folder. Start with the matching A and B files from that figure’s fit_test folder. Another figure can use the same filenames with a different socket opening. If the fit is tight, don’t force it.

GEZIEN · Alle 92 proefbestanden zijn per kit bytegelijk aan de losse download. Bij G heeft fit_ball_0_25_B.stl een rand van 0,00124 mm gedeeld door 4 vlakken. Geen bewijs van een mislukte print. In de actuele volledige ZIP van F staat inmiddels 38° voor de heup, met aparte uitleg over 57° voor het mechanisme.

## Herhalen

Gebruik Python met NumPy en per uitgave de twee ZIP-bestanden met achtervoegsel free_poseable_figure_30cm en fit_test. Voer `python3 fitcheck.py figuur.zip proef.zip` uit. [Uitvoer en bestandshashes](meting.txt) in volgorde D, E, F, G. De kolommen voor kogels zijn straal in mm, opening in procenten en radiale speling in mm. Het script past een bol aan de bovenste helft en meet de kleinste afstand van kompunten tot de as onder de evenaar. Speling wordt aan de evenaar gemeten. Dit is een benadering op STL-punten. Geen fysieke montage, materiaalgedrag of maatvoering van de figuur zelf getest.
