# Keuring blender-gewrichten Pro 1.2.33 (schouders bij lange armbotten), 28-12-2026, automatische keurder
Wat ik keurde: commit 81ca769ea (f226dff..81ca769): `click_joints/betaald/rig.py`, `e2e/toetsen_reis_vroid.py`, `architectuur.md`
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Bij SHOULDER komen er na de gewone kandidaten ook de plekken van een half zo lang bot bij (`kogel_schuif(..., lengte / 2)`), zonder dubbelen (marge 0,2 mm). Dat past bij het probleem in de commit: bij lange botten schoof de kogel te dicht bij de elleboog. | Feit (uit de diff) | Hoog | n.v.t. |
| 2 | De nieuwe plekken komen achteraan de lijst. Een rig waar het al lukte merkt dus niets, en alleen na een weigering wordt er langer gezocht. | Feit | Hoog | n.v.t. |
| 3 | Dat het nu 9 gewrichten geeft op AvatarSample_D via de VRM Add-on, staat niet in de tekst. Ik zie geen CI-run of logregel met "0 FOUT". | Vermoeden | Midden | Een groene run van `toetsen_reis_vroid.py` in 4.2.23, 5.2.x en 5.3.0 met de regel "beide schouders geplaatst". |
| 4 | De toets bootst de VRM Add-on na door de `_UpperArm`-botten te verlengen tot het kind `_LowerArm`. Het is dus niet de echte VRM Add-on 4.10.8. Het lijkt dezelfde situatie, maar dat is niet bewezen. | Vermoeden | Midden | Een run met het echte VRM-importbestand, of een vergelijking van de botlengtes met die van de VRM Add-on. |
| 5 | De toets controleert alleen of beide schouders er zijn (alleen log bij Blender onder 4.5). Hij controleert niet of de kogel ver genoeg van de elleboog zit, of dat het resultaat Good fit is. | Feit | Hoog | Een extra check op de afstand tot de elleboog of de passing. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er is een nieuwe toets bij gekomen en geen bestaande toets is aangepast of versoepeld. | Feit | Hoog | Tests niet aangepast om te slagen |
| 2 | `architectuur.md` is bijgewerkt in de regel van `recht_bot.py`, met verwijzing naar de vijfde ronde in de toets. | Feit | Hoog | architectuur.md bijgewerkt |
| 3 | `rig.py` heeft minstens 1370 regels en de toetsfile en `architectuur.md` zijn ook groot. Dit bestond al voor deze wijziging, maar de wijziging maakt de bestanden nog langer. | Feit | Hoog | Bestanden onder ±400 regels (kan, niet nieuw) |
| 4 | Getallen in de code-opmerking en in `architectuur.md` ("7,5 tot 12,8 mm", "4 mm", "VRM Add-on 4.10.8") hebben geen GEZIEN-, DERDEN- of GOK-label. | Feit | Hoog | Cijfers met GEZIEN/DERDEN/GOK (kan) |
| 5 | Er staan geen persoonsgegevens, sleutels of wachtwoorden in de wijziging. | Feit | Hoog | Geen persoonsgegevens |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Ik kan alleen tekst lezen en dus niets zien of spelen. Voor de koper zijn de schouders er nu wel in plaats van dat ze wegvallen (vermoeden). Waar de kogel nu precies zit, en hoeveel bereik de schouder houdt, is uit de tekst niet te halen. | Een scherm van de schouders op de VRM-avatar naast de beweegproef-uitslag, bekeken door Daan of Iris. | klein |

## Deel C: is het goed genoeg?
Er is geen klantbeeld, winkeltekst of blinde-testbeeld in deze wijziging. Ik geef geen cijfers, want ik kan niets zien en heb niets om mee te vergelijken. Alleen een code- en toetswijziging; er is geen beoordeling door Daan of Iris nodig om dit werk te blokkeren.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
1. Voeg een check toe in de toets: afstand kogel tot elleboog, of Good fit bij de schouders (A5).
2. Laat een groene run in 4.2.23, 5.2.x en 5.3.0 zien voor uitbrengen, met run-id in `architectuur.md` (A3).
3. Draai de toets ook met het echte VRM Add-on-bestand, niet alleen met verlengde botten (A4).
4. Label de getallen met GEZIEN, DERDEN of GOK (B4).
5. Splits `rig.py` op, bij een volgende grote wijziging (B3).

---
Automatische keurder, model `claude-sonnet-5-5`, 26754 tokens in, 3558 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
