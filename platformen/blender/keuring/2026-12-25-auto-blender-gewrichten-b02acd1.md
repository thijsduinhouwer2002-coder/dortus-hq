# Keuring blender-gewrichten concept 0.1.16 eerste knie, 25-12-2026, automatische keurder
Wat ik keurde: commit b02acd15e (LEESMIJ.md, eerste-knie.patch, toets_echte_muis.py in `concept-0116-eerste-knie/`)
Akkoord: nee

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De oorzaak is logisch beschreven: `redraw_timer` wist het 3D-beeld uit de context. De patch zet dat terug met `temp_override(window, area, region)` rond die ene aanroep. | Vermoeden | midden | `toets_echte_muis.py` met de patch erop, in 5.3.0 en 4.2.23: uitslag `[muis] GOED`. |
| 2 | De uitslag van de nieuwe muistoets op de gepatchte versie staat nergens in de wijziging. Er staat alleen dat de fout zonder patch optreedt. | Feit | hoog | Een regel in LEESMIJ met de uitslag van de muistoets met patch, voor beide Blender-versies. |
| 3 | Punt 6 (melding voor vastzittende benen): 2 van 2 knieën met Good fit na 10 graden spreiden op VRoid Male. Bij AvatarSample A en B hielp spreiden niet (0 of 1 van 2). | Feit (door de bouwer gemeld) | midden | Dezelfde proef op een tweede gewoon figuur met broek. |
| 4 | Bij AvatarSample A zegt Place joint "Good fit" terwijl de snede door beide broekspijpen gaat. Dat staat er eerlijk bij en is niet hersteld (PR 1276). | Feit | midden | Na PR 1276 opnieuw meten. |
| 5 | De `rig_van`-import en `EERSTE_HULP` staan niet in de diff. Of ze bestaan in `concept-0116-gratis/volgende/bron`, kan ik niet zien. | Vermoeden | laag | `patch --dry-run` op die bron, en importeren in Blender. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | De 4 falende toetsen zijn niet aangepast en dat staat er openlijk bij. | Feit | hoog | Tests niet aangepast om te slagen: goed. |
| 2 | `gewricht.py` is al meer dan 640 regels (af te leiden uit de regelnummers in de patch) en wordt ±30 regels groter. `kopie_met_skelet` en `BENEN_VAST` hadden in een eigen module gekund. | Feit | midden | Bestanden onder ±400 regels. |
| 3 | `architectuur.md` is niet bijgewerkt voor de nieuwe functies. Dat kan bij het samenvoegen, maar moet dan gebeuren. | Feit | hoog | architectuur.md bijgewerkt. |
| 4 | Punt 6 is na de laatste herstelronde niet opnieuw apart gekeurd. De bouwer meldt dat zelf. | Feit | hoog | Keuring door een aparte keurder. Voor uitgave opnieuw doen. |
| 5 | Item 5 (de fix voor `redraw_timer`) staat in LEESMIJ onder "alleen achter `EERSTE_HULP`", maar de wijziging in de patch heeft geen `EERSTE_HULP`-voorwaarde. Dat is bij een foutherstel goed, maar de tekst klopt niet. | Feit | midden | Beschrijving moet kloppen met de code. |
| 6 | Geen persoonsgegevens of sleutels gezien. Cijfers zijn gemarkeerd met GEZIEN. | Feit | hoog | Goed. |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | `BENEN_VAST` is één regel van ±700 tekens met 4 stappen. Een Blender-melding in de statusbalk laat dat afkappen en is bijna niet te lezen. | Korte melding plus een knop of de volledige uitleg in een tekstvenster of op de website. | midden |
| 2 | De uitleg (Alt + H, Pose Mode, R, 10, Enter, -10) is lastig voor een beginner. | Een knop "Spread legs" die dit zelf doet. | groot |
| 3 | Bij een wijde broek of lange jas helpt de uitleg niet (0 of 1 van 2), maar de melding belooft wel een oplossing. | Zeg dat het bij wijde kleding kan mislukken en wijs dan naar de Join-oplossing. | klein |
| 4 | De cursor staat nu direct op een knie. Dat is een goede eerste ervaring (vermoeden, ik zie geen beeld). | Zichtbaar bevestigen met `beeld-5.3.png`. | klein |

## Deel C: is het goed genoeg?
Ik kan niets zien of spelen en `beeld-5.3.png` is niet meegestuurd. Daarom geef ik geen cijfers.
| Vraag | Cijfer | Waarom |
|---|---|---|
| Top, op het niveau van de beste in de winkel? | geen | Geen beeld en geen vergelijking met een concurrent mogelijk. |
| Zou ik het kopen of bekijken? | geen | Idem. |
| Zou Thijs er trots op zijn? | geen | Idem. |
Voor uitbrengen moet Daan of Iris dit zien. Dit blokkeert het concept niet, wel de uitgave.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet**
1. Zet de uitslag van `toets_echte_muis.py` met de patch erop in LEESMIJ (5.3.0 en 4.2.23). De hele reden voor de wijziging is dat alleen deze toets de fout ziet, en nergens staat dat hij nu slaagt. Staat het al ergens, dan is dit met één regel opgelost.

**Kan**
1. Verplaats de nieuwe code uit `gewricht.py` naar een eigen module.
2. Maak `BENEN_VAST` korter en leesbaar in de statusbalk.
3. Pas de LEESMIJ-tekst bij punt 5 aan (staat niet achter `EERSTE_HULP`).
4. Werk `architectuur.md` bij bij het samenvoegen.
5. `KNOP_Y=709` in de muistoets is vast en `"5." in blender` is bros. Lees de knopplek uit het venster.
6. Laat punt 6 opnieuw keuren voor de uitgave van 0.1.16, en laat Daan of Iris het beeld bekijken.

---
Automatische keurder, model `claude-sonnet-5-5`, 26278 tokens in, 5951 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
