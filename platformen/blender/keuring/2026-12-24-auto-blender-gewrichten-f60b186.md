# Keuring Click Joints kwijt-controle los_stuk.py, 24-12-2026, automatische keurder
Wat ik keurde: commit f60b18684 (6230e64..f60b186), bestand `producten/blender-gewrichten/click_joints/los_stuk.py`
Akkoord: nee

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De marge voor "dit punt hoort bij een deel" gaat van 0,5 mm naar 0,1 mm. Een dun stuk dat verder dan 0,1 mm van de delen ligt, telt nu als kwijt, tenzij de snipper-uitzondering geldt. Dat past bij de bedoeling "dunne stukken ver van de snede tellen als kwijt". | Feit (uit de diff) | Hoog | Een test met een dun flapje ver van de snede: de melding MELD_KWIJT moet komen. |
| 2 | De snipper-uitzondering meet de afstand tot `van_a + van_b`. Uit de regel erboven lijken dat de hulpvormen van spleet en kom, niet de snede zelf. Het commentaar zegt "binnen 2 mm van de snede". Bij een dik lid (zoals een schouder) ligt de rand van de snede ver van die hulpvormen. Een snipper op de rand wordt dan toch als kwijt geteld en de knip wordt ten onrechte geweigerd. | Vermoeden | Midden | Een test met een snipper op de rand van een brede snede, waar de rand meer dan 2 mm van kogel en kom ligt. Of de definitie van `van_a` en `van_b` in het bestand. |
| 3 | `b.find_nearest(co)[3]` is de afstand, dat klopt voor mathutils BVH. Geeft `find_nearest` `None` terug, dan volgt een TypeError. `van_a + van_b` werkt alleen als het lijsten zijn. | Vermoeden | Laag | De typen van `van_a` en `van_b` en een run met een lege of afwijkende BVH. |
| 4 | De drempels `weg >= 3` en `KWIJT_MM2 = 15` blijven gelijk, terwijl de marge ruim vijf keer kleiner is. Op een ruw of geremeshed oppervlak kan dat meer valse "kwijt"-meldingen geven. | Vermoeden | Midden | De bestaande e2e-figuren (pop, gesculpt, 200K AI-mesh) draaien en kijken of er geen nieuwe weigering komt. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Het gedrag van een poort die knippen weigert verandert, maar er is geen toets of testuitslag meegestuurd. Alleen `los_stuk.py` is gewijzigd. | Feit | Hoog | Elke gedragswijziging heeft een toets in de echte Blender (ontwerp: "Wanneer is het af"). |
| 2 | De constante `KWIJT_MM` is verwijderd. Of er elders iets naar verwijst (toetsen, `architectuur.md`, Pro-code), zie ik niet. | Vermoeden | Laag | Zoeken op `KWIJT_MM` in de hele repo bevestigt of weerlegt dit. |
| 3 | `architectuur.md` is niet bijgewerkt. Of de kwijt-controle daar staat, kan ik niet zien (de tekst is afgekapt). | Vermoeden | Laag | architectuur.md bijhouden. |
| 4 | Het bestand blijft waarschijnlijk onder de ±400 regels. Er staan geen persoonsgegevens of sleutels in de wijziging. | Feit voor de diff, vermoeden voor de totale lengte | Midden | `wc -l` op het bestand. |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | Ik kan hier niets zien of spelen. Een valse weigering ("Part of the model would disappear...") is voor een gebruiker wel stroef, want hij kan dan niet knippen. | Een eerlijke melding met de plek van het kwijte stuk, bijvoorbeeld in de viewport gemarkeerd. | Midden |

## Deel C: is het goed genoeg?
Niet van toepassing: dit is geen beeld, winkeltekst of ander werk dat een klant als eerste ziet, en er is geen blinde test. Ik geef geen cijfers, want ik heb niets gezien en niets vergeleken.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet**
1. Voeg een toets toe of laat een groene e2e-run zien voor beide kanten van de wijziging: een dun stuk ver van de snede moet nu als kwijt tellen, en een snipper op de rand moet nog steeds niet tellen (deel B 1). Draai de toets ook op een figuur met een brede snede, zodat bevinding A2 bevestigd of weerlegd is.

**Kan**
1. Maak `SNIPPER_MM` duidelijk in het commentaar: tot welk object de 2 mm gemeten wordt, de snede of de hulpvormen. Als het de snede moet zijn, meet dan daartegen (A2).
2. Zoek `KWIJT_MM` in de repo voor het geval iets er nog naar verwijst (B2).
3. Vang een `None` van `find_nearest` af (A3).
4. Werk `architectuur.md` bij als de kwijt-controle daar staat (B3).

---
Automatische keurder, model `claude-sonnet-5-5`, 19685 tokens in, 4208 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
