# Avatar D | Bereik van de meegeleverde scharnieren

## Nacontrole en aanvullende heupproef

DERDEN · [Onafhankelijke keuring](keuring-claude.md) lokaliseert het eerste contact buiten het scharnier. De onderarm raakt de bovenarm links bij 129,78° en rechts bij 129,82°. Het mechanisme zelf kan verder. Bij de knie valt 134,98° afgerond samen met de opgegeven 135°. Prioriteit voor herstel ligt bij de ellebogen.

GEZIEN · De README in dezelfde kit belooft 60° voor beide heupen. De torso en beide dijen zijn byte voor byte gecontroleerd tegen de ZIP met SHA256 `7ffa37f6db264807dbc74adaf2d4b3b5665cb88ec10bb71a1ea432178c21a49b`. Bij rotatie om X in Blender 5.3.0 bleef elke hele graad van 0° tot en met 59° vrij. Eerste gemeten overlap bij verfijning van de laatste graad links rond 59,89° en rechts rond 59,91°. Dit ondersteunt afgerond 60° in deze digitale proef. Geen fysieke print getest.

[Meetprogramma](heup.py) en [uitvoer](heup.txt). Vervang in het commando hieronder controle.py door heup.py. De as komt uit de concentrische ringen van de dij. HEUP geeft kant, graden en aantal snijdende vlakparen. GRENS geeft kant, laatst vrije hoek bij verfijning, geteste hoek, aantal paren en de kleinste en grootste afstand van hun torsohoekpunten tot de as in mm. Dat is geen indringdiepte. Dubbele driehoeken zijn bij import verwijderd. Alleen dij tegen torso getest, zonder gelijktijdige beweging van andere delen.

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
