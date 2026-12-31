# Keuring blender-gewrichten (gratis Click Joints 0.1.16), 31-12-2026 16:13, automatische keurder
Wat ik keurde: commits 657c009..18f415c (11606812d): CHANGELOG.md, keuring/gratis-0.1.16/keuring.md en uitgave/wissel_0116.py
Akkoord: ja

Ik zie alleen tekst. De zips, Blender-proeven en cijfers in de bijgevoegde keuring heb ik niet zelf gezien. Ze staan hieronder als "volgens die keuring".

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | De nieuwe CHANGELOG-zin over Make watertight is smaller dan de oude ("keeps more of figures built from separate or flipped pieces"). Hij noemt nu twee dingen die de bijgevoegde keuring op 5.3.0 mat: een open beker met gesplitste rand blijft open, en een gedraaid deel onder een uitgerekte ouder houdt zijn vorm. | feit (de tekst), vermoeden (dat het klopt) | midden | Het rust volgens die keuring op één beker en één gedraaid deel. Een tweede open vorm of ouder-schaling met een ander resultaat weerlegt de zin. |
| A2 | De zin over zware modellen is voorzichtiger: "needs far less memory ... where it could crash Blender before". Dat past bij de tekst "far less" en bij de meting van 1,7 tot 1,9 GB piek in de keuring. | feit (tekst), vermoeden (de meting) | midden | Een eigen meting van het geheugengebruik van 0.1.15 tegen 0.1.16 op een dicht mesh. |
| A3 | De CHANGELOG-sectie heeft nog 5 regels onder Fixed en blijft in de buurt van de 1024 tekens voor de release notes. De nieuwe tekst is iets langer dan de 606 tekens uit de keuring. | vermoeden | midden | Tekens van de sectie tellen. Dat kan ik hier niet exact. |
| A4 | De nieuwe modus `pers` in `wissel_0116.py` scheidt het perskit van `site1`. Dat past bij M2 uit de keuring: eerst Pro 1.2.33 naar 1.2.34, en pas na de winkels een controledatum. | feit | hoog | De diff: `site1` raakt het perskit niet meer, `pers` doet dat wel en stopt bij een verkeerde telling. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Er is geen test aangepast en geen code van de add-on gewijzigd. Alleen tekst en een uitgavescript. | feit | hoog | Tests niet aangepast om te slagen |
| B2 | Het script en het keuringsbestand blijven ruim onder 400 regels. | feit | hoog | Bestandsgrootte |
| B3 | Er staan geen persoonsgegevens, sleutels of wachtwoorden in de wijziging. | feit | hoog | Geen persoonsgegevens |
| B4 | De CHANGELOG zegt nergens dat er geprint is of dat het klikt. | feit | hoog | Geen onbewezen beloftes |
| B5 | `sitemap()` wordt door `site1` en `pers` allebei aangeroepen en schrijft `sitemap.xml`. Draai je ze achter elkaar op dezelfde MAP, dan hangt het van `tekst()` af (niet in de diff) of de eerste wijziging bewaard blijft. | vermoeden | laag | Beide modi na elkaar draaien en kijken of beide lastmod-regels veranderd zijn. |
| B6 | `pers` controleert niet of Extensions en de winkels 0.1.16 al tonen. De volgorde staat alleen in de docstring en de plakkaart. | feit | hoog | Een afspraak, geen controle. Zie Kan. |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | De CHANGELOG is geschreven vanuit de gebruiker en heeft concrete voorbeelden (een beker, dezelfde bestandsnaam, een enkel los punt). Dat leest prettig. | Niets nodig. | klein |
| C2 | De regels zijn lang. Dat past bij de regel van hooguit 5 regels, maar de eerste regel is dicht en moeilijk in één keer te lezen. | Splits "a piece broke loose, ball or pin stuck, part missing" in kortere zinnen. | klein |

## Deel C: is het goed genoeg?
Er zijn geen nieuwe beelden, dus geen blinde test nodig. Ik kon niets naast een concurrent leggen. De cijfers gelden voor de tekst en zijn een vermoeden.
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 | Alleen tekst gezien, geen vergelijking met een concurrent. De bijgevoegde keuring geeft ook 8. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | De release notes zeggen duidelijk wat er beter werkt. |
| Zou Thijs er trots op zijn? | 8 | De stellige claim ("no longer runs out of memory") is weg. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
1. Controleer B5: draai `site1` en `pers` na elkaar op dezelfde kopie en kijk of `sitemap.xml` beide aanpassingen houdt.
2. Laat `pers` stoppen of waarschuwen als de gratis versie nog niet op Extensions staat. Nu hangt dat alleen aan de volgorde in de plakkaart.
3. Maak de eerste Fixed-regel korter (C2).
4. Volgens de bijgevoegde keuring blijven K2 tot K4 (snij_heel probeert maar één methode, de grens in `los_stuk.kwijt`, "verkochte 1.2.30" in commentaar) nog open. Dat zijn aandachtspunten voor later. Ze zitten niet in deze wijziging.

---
Automatische keurder, model `claude-sonnet-5-5`, 26494 tokens in, 4005 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
