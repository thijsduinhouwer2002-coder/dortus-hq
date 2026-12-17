# Avatar D | Bereik van de meegeleverde scharnieren

**GEZIEN op 17 december 2026.** De [Gumroad-pagina](https://duinhouwer8.gumroad.com/l/free-vroid-figure) vermeldt 0° tot 135° voor ellebogen en knieën. De README van de [uitgegeven kit](https://github.com/thijsduinhouwer2002-coder/dortus-hq/releases/tag/printkit-d-30cm) vermeldt hetzelfde. Bij een digitale buigproef met de STL-bestanden snijden aangrenzende delen elkaar bij die eindstand.

| GEZIEN | Laatste hele graad zonder overlap | Eerste hele graad met overlap | Snijdende vlakparen op 135° |
|---|---:|---:|---:|
| Elleboog links | 129° | 130° | 169 |
| Elleboog rechts | 129° | 130° | 286 |
| Knie links | 134° | 135° | 54 |
| Knie rechts | 134° | 135° | 42 |

GEZIEN · AvatarSample_D_free_poseable_figure_30cm.zip, SHA-256 `7ffa37f6db264807dbc74adaf2d4b3b5665cb88ec10bb71a1ea432178c21a49b` gelijk aan de GitHub-release. De gebruikte Body-bestanden zijn byte voor byte gelijk aan die in de ZIP.

Uitvoeren in een lege sessie met de uitgepakte map parts als argument.

```sh
blender -b --factory-startup --python-exit-code 1 -P controle.py -- /pad/naar/parts
```

GEZIEN · Blender 5.3.0, invoer in millimeters. De as is geschat uit de middelpunten van cirkelvormige ringen in de STL. De onderarm roteert rond Z en het onderbeen rond X. De BVH vergelijkt uitsluitend het bijbehorende bovenste en onderste deel. Blender meldde bij import verwijderde dubbele driehoeken. Een herhaling leverde dezelfde [544 metingen](test.csv) en [90 extra controles](check.csv) op. De classificatie bleef gelijk bij verschuivingen van het asmiddelpunt met min en plus 0,001 mm in beide dwarsrichtingen.

**Beperking.** Het aantal vlakparen zegt niets over de diepte van de doorsnijding. Contact aan een aanslag kan meetellen. De exacte as uit de generator, de montage, speling en een fysieke print zijn niet gecontroleerd. Dit geldt alleen voor deze kit. De tabel is geen vervangende winkelbelofte.

**Advies.** Controleer de assen en de plaats van het eerste contact onafhankelijk. Gebruik voorlopig voor nieuwe concepten “Hinges at the elbows and knees” zonder bereik. Controleer na herstel de uiteindelijke ZIP en alle vertalingen. Er is niets gepubliceerd.
