# Keuring blender-gewrichten Pro 1.2.40 (korte arm), 02-01-2027, automatische keurder
Wat ik keurde: commits abb121d..b842109 (b84210910, 676784016, 08d59d6f9, 6cc87b84a): `korte_arm.py` (nieuw), `rig.py`, `scharnier_vorm.py`, `e2e/toetsen_korte_arm.py`
Akkoord: nee

## Deel A: doet het wat beloofd is?
Er staat geen ontwerptekst voor 1.2.40 in de opdracht. Ik toets tegen de commitberichten en de docstrings in de code.

| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Schouder en elleboog samen op een korte arm staat in een aparte module en wordt pas geprobeerd als de gewone weg faalt. De elleboog moet nog even ver buigen (`_heel`), de kogels van het figuur moeten heel blijven, en anders gaat alles terug. Dat is een nette opzet. | Feit (code) | Hoog | Een groene e2e-run van `toetsen_korte_arm.py` in 5.2.3 en 5.3.0. Die run zie ik niet. |
| 2 | De toets eist vijf delen, gesloten delen, schouder als scharnier van minstens 30 graden, elleboog van minstens 59 graden en de elleboog voor de pols. Een lange arm houdt zijn kogelschouder. | Feit (toetstekst) | Hoog | Het run-log met de regels `[cj-kortearm] OK` en `KLAAR 0 FOUT`. |
| 3 | De docstring van de toets belooft dat de uitleg in de melding wordt gecontroleerd. De code controleert die tekst niet (`uit` wordt alleen geprint). | Feit | Hoog | Een `check` op "Short arm" in de melding. |
| 4 | De lange-arm-toets is zwak. Hij vraagt alleen of er ergens een KOGEL is, niet of de schouder er een is. De `boven is not None` telt bijna niets. | Feit | Midden | Een check op `cj_soort` van het schouderdeel zelf. |
| 5 | De heupwijziging (08d59d6f9) geldt nu voor alle skeletten, niet meer alleen voor `uit_voeten`. Er is geen toets voor die heup in deze wijziging. De Mage-claim is GEZIEN in een commentaar, maar er is geen bewijs van het aantal graden. | Vermoeden | Midden | Een heup-toets, plus een groene run van de bestaande VRoid-, Mixamo- en KayKit-toetsen. |
| 6 | `plekken_klein` en `plekken_n` krijgen hun beginwaarde diep in de poging-lus en worden daarbuiten gelezen. Slaat een stap die lus over, dan is er een `UnboundLocalError`, of er blijven waarden uit de vorige stap hangen en valt de kleinere-kogelronde soms ten onrechte weg. | Vermoeden | Laag tot midden | Een run waarin een scharnier- of lid-stap zonder kandidaten voorkomt, of de volledige functie lezen. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | `architectuur.md` staat niet bij de gewijzigde bestanden. De nieuwe module `korte_arm.py`, de vlag `KORT_MM`, de uitgebreide heupregel en het nieuwe stuk melding ontbreken daar dus. | Feit | Hoog | architectuur.md bijgewerkt |
| 2 | `rig.py` is ruim 2200 regels (regelnummers in de diff tot 2229) en groeit nog, ver boven de ±400. Het nieuwe stuk zit wel in een eigen bestand van 120 regels. | Feit | Hoog | bestanden onder ±400 regels (bestaande schuld, nu erger) |
| 3 | De toets is nieuw en er is geen bestaande toets versoepeld. | Feit | Hoog | tests niet aangepast om te slagen |
| 4 | `WAND_MM = 3.0` heeft "GOK". Andere getallen (0.8, 0.55 tot 0.95, 90 en 60 graden) hebben geen label. De maten van de Mage zijn niet gelabeld in de toets. | Feit | Midden | cijfers met GEZIEN/DERDEN/GOK |
| 5 | In een commentaar in `rig.py` staat een volledige naam die een persoon kan zijn. Ik schrijf hem niet over. | Vermoeden | Laag | geen persoonsgegevens |
| 6 | Geen spelerstekst van Hats of AI-beeld in deze wijziging. | Feit | Hoog | Hats en Steam (niet van toepassing) |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | Bij een korte arm krijg je een schouder als scharnier in plaats van een kogel, met minder beweging. De melding zegt dat wel eerlijk ("the shoulder is a hinge..."). Of de speler het als winst ziet (beweegt nu wel iets) of als verlies, kan ik niet zien. | Toon in het paneel het bereik van de schouder naast de melding. Laat Daan een echte print en een schermafbeelding beoordelen. | Klein |
| 2 | De uitleg staat in één lange zin achter de rest van de melding. Bij meerdere uitzonderingen (krappe ellebogen, knieën, korte arm) wordt de melding lang. | Een korte kop en losse regels. | Klein |
| 3 | Ik kan het resultaat niet zien. Of de elleboog "een beetje dichter bij de hand" er goed uitziet, is nog onbekend. | Een beeld van de Mage vóór en na, met de Read-tool. | Klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | Geen cijfer | Alleen code en een toets. Een schermafbeelding van de korte-armfiguur en een vergelijking met Cut Flex of Cleave ontbreken. |
| Zou ik het zelf kopen of bekijken op basis van dit? | Geen cijfer | Dit is geen klantbeeld. De blinde test is niet van toepassing. |
| Zou Thijs er trots op zijn? | Geen cijfer | Niet uit tekst te halen. Daan en Iris keuren dit. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet**
1. Werk `architectuur.md` bij voor `korte_arm.py`, `KORT_MM`, de heupregel die nu voor alle skeletten geldt en de korte-armmelding (deel B1).

**Kan**
1. Lever bewijs: een groene e2e-run voor deze reeks in 4.2.23, 5.2.3 en 5.3.0, ook van de bestaande heup- en armtoetsen. Zonder die run blijft deel A1, A2 en A5 een vermoeden.
2. Voeg een heup-toets toe voor de heupwijziging op een ander skelet (A5).
3. Controleer in `rig.py` of `plekken_klein` en `plekken_n` altijd gezet zijn voor ze gelezen worden, of zet ze boven de lus (A6).
4. Laat de toets de uitleg in de melding controleren en maak de lange-arm-check specifiek voor de schouder (A3, A4).
5. Zet de rest van de getallen in `korte_arm.py` en de toets op GEZIEN, DERDEN of GOK (B4).
6. Haal de volledige naam uit het commentaar in `rig.py` of vervang hem door een modelnaam (B5).
7. Laat Daan en Iris de korte arm bekijken en speelplezier en beeld keuren voor uitbrengen (deel C).

---
Automatische keurder, model `claude-sonnet-5-5`, 30001 tokens in, 7954 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
