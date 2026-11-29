# Keuring blender-gewrichten (Pro 1.2.12, issue 505 en 506), 29-11-2026, automatische keurder
Wat ik keurde: commit 06d47adfb (e866280..06d47ad), alleen de tekst van de wijziging
Akkoord: ja

## Deel A: doet het wat beloofd is?
(Opdracht: Daan #506, de terugval op de oude snede mag niet stil zijn, en de `_Stil`-aanpassing uit zijn kan-punt.)
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Na de terugval op de oude snede komt `MELD_TERUG` achter de melding, in `cj_melding`. De melding gaat als WARNING naar de gebruiker. | Feit (uit de diff) | Hoog | CI-uitslag van `toetsen_knie_eind.py` met Manifold. |
| 2 | `cj_verlies` krijgt het aantal punten via `list(verlies.LAATST[0])`. `LAATST` wordt in `scharnier.py` gevuld met `weg`. Het commentaar zegt dat `LAATST` `(weg, nagekeken)` bevat, maar de definitie van `weg` staat niet in de diff. | Vermoeden | Midden | Als `weg` een losse int is, geeft `list(...)` een TypeError. Een groene run van de knietoets (die leest `cj_verlies`) weerlegt dat. |
| 3 | `_Stil` neemt nu alle eigenschappen van de operator over, behalve `rna_type`. Dat lost het kan-punt van Daan op. | Feit | Hoog | Een extra eigenschap op de operator en een groene run. |
| 4 | Of `ZONDER[0]` en `LAATST[0]` bij elke nieuwe plaatsing worden teruggezet, is uit de diff niet te zien. Blijft `ZONDER` waar na een terugval, dan krijgt een latere goede snede ten onrechte de waarschuwing. | Vermoeden | Laag | De nieuwe elleboogtoets (geen waarschuwing bij een gewone elleboog) draait na andere gevallen. Een groene run in dezelfde sessie maakt dit onwaarschijnlijk. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er zijn toetsen toegevoegd, geen toetsen aangepast om te slagen. De knietoets verwacht de waarschuwing precies waar de oude snede wordt gebruikt (Manifold) en niet bij Exact. | Feit | Hoog | Tests niet aangepast om te slagen |
| 2 | `architectuur.md` is bijgewerkt: `MELD_TERUG`, `cj_verlies`, `_Stil` en de keuring #506 staan erin. | Feit | Hoog | architectuur.md bijgewerkt |
| 3 | `scharnier.py` loopt in de diff tot minstens regel 396. Het bestand zit dus waarschijnlijk rond of boven de 400 regels. De wijziging voegt er 7 toe. | Vermoeden | Midden | Bestanden onder ±400 regels (`wc -l` bevestigt of weerlegt dit) |
| 4 | Er staan geen persoonsgegevens, sleutels of wachtwoorden in de wijziging. | Feit | Hoog | Geen persoonsgegevens |
| 5 | De Exact-tak (4.2) wordt niet gecontroleerd en de toets vraagt daar geen waarschuwing. Dat staat zo in architectuur en toets. | Feit | Hoog | Eerlijk over wat niet gemeten is |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | De waarschuwing is duidelijk en geeft een uitweg ("Undo and turn the 3D cursor..."). Hoe hij in het paneel valt, kan ik uit tekst niet zien. | Een scherm van het paneel met de waarschuwing laten zien aan Daan. | klein |
| 2 | De waarschuwing zegt niet hoeveel er veranderd is. Dat staat alleen in `cj_verlies`. | Het aantal punten of een percentage in de zin zetten. | klein |

## Deel C: is het goed genoeg?
Er is geen nieuw beeld, geen video, geen winkeltekst en geen spelscherm in deze wijziging. Een blinde test en een vergelijking met een concurrent zijn hier niet van toepassing. Cijfers geef ik niet, want ik kan het uiterlijk niet zien. Daan keurt het uiterlijk, en bij uitbrengen blijft een keuring door een agent nodig.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Controleer met `wc -l` of `scharnier.py` over de 400 regels is. Zo ja, splits er een stuk af (Deel B 3).
- Bevestig dat `weg` een tuple `(weg, nagekeken)` is, of laat `list(...)` dat afvangen (Deel A 2).
- Zet `ZONDER` en `LAATST` aan het begin van elke plaatsing terug als dat nog niet gebeurt (Deel A 4).
- Noem het aantal verloren punten in de melding (Deel C 2).
- Dit akkoord geldt voor de code in deze commit. Daan heeft Pro 1.2.12 nog niet goedgekeurd om uit te brengen; het laatste akkoord in `ontwerp.md` is voor 1.2.8.

---
Automatische keurder, model `claude-sonnet-5-5`, 25156 tokens in, 3456 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
