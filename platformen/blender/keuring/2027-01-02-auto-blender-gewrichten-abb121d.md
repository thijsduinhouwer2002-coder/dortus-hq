# Keuring blender-gewrichten (1.2.40 in de maak), 02-01-2027, automatische keurder
Wat ik keurde: commits 89a8ed9..abb121d (abb121d8c): benen_open.py, benen_vast.py, rig.py en keuring/1.2.38/keuring.md
Akkoord: nee

## Deel A: doet het wat beloofd is?
De opdracht is `ontwerp.md`: een gewricht in twee gesloten delen, en "Figure from rig" zonder afvallende knieën. Het commitbericht zegt zelf dat 1.2.40 "in de maak" is.

| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Nieuw pad: valt een knie af omdat de broekspijpen elkaar raken, dan start `_uit_rig` opnieuw met de benen open (`knie_ook`). Een nieuwe toets of run voor dit pad zit niet in de wijziging. | Feit | Hoog | Een e2e-toets met Rocketbox Male_Adult_01 (of een gelijkwaardig figuur) in 4.2.23, 5.2.3 en 5.3.0 die beide knieën en heupen als gesloten delen geeft. |
| 2 | De code zegt "6,5 mm lager gaat het goed" en "beide knieën en een heup vielen af (GEZIEN)". Run-id of log staat er niet bij. | Feit | Midden | Het run-id en de regel `[cj-rig] legs are joined at the knee` in het log. |
| 3 | De nieuwe hulpfuncties roepen functies aan die ik niet kan zien: `samen(..., bij_cursor=False)`, `_terug` uit `rig_dicht`, en `Matrix` in `benen_open.py`. Ik zie niet of die er zijn of zo werken. | Vermoeden | Laag | Een groene import- en rigtoets. |
| 4 | `begin, bron = ..., mesh` wordt bovenin vastgelegd en pas na de eerste poging gebruikt. Wordt `bron` of `mesh` in de tussentijd herbruikt of vervangen, dan zet `_terug` de verkeerde toestand terug. | Vermoeden | Laag | Een toets waarbij de eerste poging al een kopie maakt en daarna het terugzetten slaagt. |
| 5 | De herstart werkt één keer (`_knie_ook` wordt True), dus een eindloze lus is uitgesloten. | Feit | Hoog | n.v.t. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | `architectuur.md` is niet meegewijzigd. Het gedrag van Figure from rig verandert wel (tweede poging met de benen open bij een vastzittende knie, nieuwe `knie_vast`). | Feit | Hoog | architectuur.md bijgewerkt |
| 2 | Er is geen toets bijgekomen, ook geen aangepaste toets. Het nieuwe pad is dus ongetest. | Feit | Hoog | Tests: wel nodig bij nieuw gedrag |
| 3 | `rig.py` heeft minstens 2100 regels, ver boven de ±400. Deze wijziging maakt het bestand nog groter. | Feit | Hoog | Bestanden onder ±400 regels |
| 4 | De keuringsnotitie zegt: "klaar op 2 jan rond 00:45 NL, GEZIEN". Deze keuring draait om 00:41 NL, dus de tijd klopt niet. Ook staat er geen run-id bij. | Feit | Midden | Cijfers met GEZIEN, dus met bewijs |
| 5 | Persoonsgegevens, sleutels en AI-beeld of -geluid zie ik niet in de wijziging. | Feit | Hoog | n.v.t. |

## Deel C: zou een gebruiker het leuk en fijn vinden?
Uit tekst is hier weinig te zien. Ik kan niets draaien of bekijken.

| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Een figuur waarvan een knie afvalt is voor een koper een ernstige teleurstelling. Dit is dus de goede richting. Of de koper er ook iets van merkt, weet ik niet. | Laat de melding "legs are joined at the knee" de koper iets vertellen, bijvoorbeeld dat de benen opengezet zijn. | Klein |
| 2 | De tweede poging kan bij een zwaar figuur de rigtijd verdubbelen (vermoeden). | Meet de tijd op het zwaarste testfiguur en toon een voortgangsregel. | Klein |

## Deel C: is het goed genoeg?
Niet te beoordelen. Er is geen beeld of scherm meegestuurd en de blinde test ontbreekt. Ik geef geen cijfers en kan die niet uit tekst halen. Dat raakt dit akkoord niet: de moet-punten hieronder zijn bepalend.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet**
1. Voeg een toets toe voor het nieuwe kniepad (`knie_ook`, `knie_vast`, hernieuwde poging) en laat die groen draaien in 4.2.23, 5.2.3 en 5.3.0. Zonder toets is het nieuwe gedrag ongetest.
2. Werk `architectuur.md` bij voor `knie_vast`, `rest_vast`, `KNIE_HOOG` en de tweede poging in `_uit_rig`.
3. Maak de keuringsnotitie 1.2.38 controleerbaar: voeg het run-id van de herhaling toe en zet de juiste tijd erin. Nu staat er "GEZIEN" bij een tijdstip dat na deze keuring ligt.

**Kan**
1. Zet de nieuwe logica in een eigen module, want `rig.py` is veel te groot.
2. Laat de koper in het paneel of de melding weten dat de benen opengezet zijn.
3. Meet de extra rigtijd van de tweede poging.
4. Noem in de notitie het run-id of log bij "Rocketbox Male_Adult_01 (GEZIEN)".

---
Automatische keurder, model `claude-sonnet-5-5`, 22814 tokens in, 4554 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
