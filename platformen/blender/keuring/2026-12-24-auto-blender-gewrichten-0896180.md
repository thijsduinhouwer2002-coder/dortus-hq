# Keuring blender-gewrichten Click Joints 0.1.16 (concept), 24-12-2026, automatische keurder
Wat ik keurde: commit 08961808c (dfdc856..0896180), alleen als tekst
Akkoord: ja

Dit akkoord geldt voor deel A en B van deze wijziging, onder voorwaarde dat de e2e-run en `toets_zips.py` groen zijn. Het is geen akkoord om 0.1.16 uit te brengen: de Deel C-cijfers kan ik uit tekst niet geven.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De telling van losse stukken is overal weg: `losse_stukken`, `_holtes`, `stukken_regels`, `na_weigering`, de knop "Join into one", `cj_stukken` in Check mesh en de melding na een geweigerde snede. De CHANGELOG-regel is ook weg. De commit zegt dit zelf (keuring D84), dus het is consequent. | Feit | Hoog | Geen verwijzing meer naar die namen: grep in `click_joints/` en `e2e/`. |
| 2 | De tip "Turn off Exploded view" is weg. Er komt geen kubustip meer naast een voorbeeldfiguur (`cj_voorbeeld`). | Feit (diff) | Hoog | De test `wegwijs: geen advies meer over Exploded view` slaagt. |
| 3 | De kubustip-uitzondering werkt alleen als `voorbeeld.py` echt `cj_voorbeeld` op het figuur zet. Dat bestand staat niet in de wijziging en de test zet de eigenschap zelf. | Vermoeden | Midden | `cj_voorbeeld` komt voor in `voorbeeld.py`, of een test die eerst "Load sample character" draait. |
| 4 | Andere code of toetsen kunnen nog `cj_stukken` of de verwijderde functies lezen, bijvoorbeeld in `betaald/` of andere toetsen. Dat zie ik niet. | Vermoeden | Laag | Een grep, of een groene volledige e2e-run. |
| 5 | Zonder PR 1276 (`gesloten.in_elkaar`) krijgt een model van 100 losse stukken in 0.1.16 weer geen hint. De robot gaf eerst overal "Too thin". LEESMIJ legt de volgorde vast: eerst PR 1276, dan deze. | Feit (volgorde), vermoeden (gevolg) | Midden | PR 1276 staat vóór 0.1.16 in main. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Tests zijn verwijderd, maar alleen die van de verwijderde functies. Er is er een bijgekomen (geen advies over Exploded view) en een voor het voorbeeldfiguur. Het lijkt dus niet "aangepast om te slagen". | Feit | Hoog | Tests niet aangepast om te slagen |
| 2 | De test "in Pro staan de aanwijzingen uit" roept nu `bij_stap1` aan op een leeg object (`objects.new(..., None)`). Of die functie bestaat en op een leeg object iets zinnigs teruggeeft, zie ik niet. De test kan dus slagen om een andere reden dan de schakelaar. | Vermoeden | Midden | Tests moeten echt iets toetsen |
| 3 | `bmesh` en `Matrix` zijn uit de toets-imports gehaald. Gebruikt het ongeziene deel van het bestand ze nog, dan faalt de test. | Vermoeden | Laag | CI laat dat zien |
| 4 | `architectuur.md` is bijgewerkt voor `wegwijs.py` en verwijst naar PR 1276. De LEESMIJ-volgorde klopt daarmee. | Feit | Hoog | architectuur.md bijgewerkt |
| 5 | De hashes in `GEKEURD` (`gesloten`, `gewricht`, `paneel`, `wegwijs`) zijn door de bouwer zelf aangepast. Of ze kloppen met de bestanden, kan ik niet narekenen. | Vermoeden | Midden | `toets_zips.py` groen in CI |
| 6 | Het README-diff is het hele bestand, waarschijnlijk door een wijziging van regeleindes. De inhoud is alleen korter: de claims "9 of 9", "8" en "7 of 9" zijn vervangen door "results vary". Er staat nu geen cijfer zonder bron meer. Het commitbericht noemt dit niet. | Feit (diff), vermoeden (regeleindes) | Midden | Cijfers met GEZIEN/DERDEN/GOK |
| 7 | In het README staat een zakelijk e-mailadres (`repo-click-joints/README.md`). Dat was er al en is bedoeld voor meldingen. Verder zie ik geen persoonsgegevens, sleutels of wachtwoorden. | Feit | Hoog | Geen persoonsgegevens |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | Wie een eigen model uit losse stukken laadt, krijgt in dit paneel geen uitleg meer. Dat valt pas weg als PR 1276 het opvangt. | Controleer na PR 1276 met het robotmodel (100 stukken) dat Make watertight de reden duidelijk noemt. | Klein |
| 2 | De tips zijn kort en staan in het Engels. Hoe ze in de zijbalk lopen, kan ik niet zien. | Daan kijkt naar het paneel op 35 tekens breed. | Klein |

## Deel C: is het goed genoeg?
Er is geen beeld, geen blinde test en geen vergelijking met een concurrent. Een cijfer zou nu gokken zijn.
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | niet te geven | Alleen tekst. Daan beoordeelt het paneel voor uitbrengen. |
| Zou ik het zelf kopen of bekijken op basis van dit? | niet te geven | Idem. |
| Zou Thijs er trots op zijn? | niet te geven | Idem. Het is een verkleining van een concept zonder nieuw gezicht. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
1. Controleer of `voorbeeld.py` `cj_voorbeeld` zet, anders doet de kubustip-uitzondering niets (A3).
2. Zorg dat de test "in Pro uit" een echt Pro-pad toetst, niet een leeg object (B2).
3. Grep op `cj_stukken` en de verwijderde functies, en laat de volledige e2e-run groen zijn (A4, B3, B5).
4. Noem de wijziging van de README-regeleindes in het commitbericht, of houd ze buiten dit diff (B6).
5. Zet PR 1276 vóór 0.1.16 in main (A5).
6. Daan keurt het paneel voor uitbrengen; dat akkoord ontbreekt nog.

---
Automatische keurder, model `claude-sonnet-5-5`, 38933 tokens in, 7029 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
