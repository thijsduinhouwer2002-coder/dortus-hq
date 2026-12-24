# Keuring blender-gewrichten (Click Joints Pro, gelijke heupen), 24-12-2026, automatische keurder
Wat ik keurde: commit d45eda1fc (a667d31..d45eda1), bestand `producten/blender-gewrichten/click_joints/betaald/rig.py`
Akkoord: nee

## Deel A: doet het wat beloofd is?
De commit belooft twee gelijke heupen en de eerlijke reden bij overslaan. Er is geen ontwerpregel voor deze wijziging; de laatste akkoorden in `ontwerp.md` gaan over 1.2.8 en eerder.

| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Nieuwe set `schuin_uit`: lukte een heup of schouder alleen recht, dan slaat de andere kant de schuine poging over. De code doet dat, en daarmee zijn beide kanten gelijk als de eerste kant recht werd. | Feit (uit de diff) | Hoog | Een run op een rig met twee heupen die dezelfde snede laat zien links en rechts. |
| 2 | Een mislukte schuine poging zet `melding` en `fout` niet meer vast en gaat door naar de gewone plek. De reden bij overslaan komt dus van een gewone plek. | Feit | Hoog | Een run waarin de schuine poging faalt en de overslagtekst van een gewone plek komt. |
| 3 | Het vangnet voor een kogel die niet beweegt blokkeert de heup niet meer als de schuine poging faalde (`geblokkeerd or i >= schuin_n`). | Feit | Hoog | Een figuur met een schuine poging die faalt op de beweegproef: de gewone plek moet dan nog volgen. |
| 4 | Bij `if ok:` staat nu `i >= schuin_n` en `soort`. Of `i`, `schuin_n` en `soort` op dat punt altijd bestaan, is uit de diff niet te zien. `schuin_n` lijkt binnen de HIP/SHOULDER-tak te worden gezet. Bij andere gewrichten of een lege kandidatenlus kan dat een NameError of een oude waarde van `i` geven. | Vermoeden | Midden | De volledige functie lezen, of een run met een rig met alleen knieën, nek en enkels. |
| 5 | Als de eerste kant recht lukte en de tweede kant recht faalt, is er geen schuine terugval meer. Dat kan een heup minder laten slagen dan voorheen. | Vermoeden | Laag | Een run op meerdere rigs (Mixamo, Rigify) vóór en ná de wijziging, met het aantal overgeslagen gewrichten. |

## Deel B: houdt het zich aan onze regels?

| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er is geen test of e2e-run meegestuurd of aangepast voor deze wijziging in de kernlus van "Figure from rig". Alleen `rig.py` is gewijzigd. | Feit | Hoog | Eisen moeten toetsbaar zijn in de echte Blender (ontwerp, "Wanneer is het af") |
| 2 | `architectuur.md` is niet bijgewerkt, terwijl de volgorde van de heupkeuze (schuin, dan recht, en nu gelijke kanten) verandert. | Feit dat het bestand niet in de wijziging staat; of het er al staat is niet na te gaan | Midden | architectuur.md bijgewerkt |
| 3 | `rig.py` is minstens 1400 regels lang en groeit met deze wijziging. Het was al ver boven de ±400 regels. | Feit | Hoog | Bestanden onder ±400 regels |
| 4 | Geen persoonsgegevens, sleutels of cijfers zonder label in de diff. | Feit | Hoog | Geen persoonsgegevens, GEZIEN/DERDEN/GOK |

## Deel C: zou een gebruiker het leuk en fijn vinden?
Ik kan niets zien of spelen. Dit is een vermoeden uit de tekst.

| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Twee gelijke heupen ogen netter dan links schuin en rechts recht. Dat is voor een koper goed, mits het figuur er ook beter van buigt. | Een beeld van een figuur met beide heupen naast elkaar en de gemeten hoek per kant. | Klein |
| 2 | Als de tweede kant recht faalt (A5), krijgt de gebruiker mogelijk vaker "overgeslagen". | De reden bij overslaan controleren op een echte rig. | Klein |

Deel C, is het goed genoeg: geen cijfers. Er is geen beeld en geen blindtest. Dit is geen nieuw klantbeeld, maar het uiterlijk van het resultaat moet Daan of Iris nog zien.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet**
1. Lever bewijs dat de wijziging werkt: een groene e2e-run in 4.2, 5.2 en 5.3 op een rig met twee heupen (en schouders), met het resultaat links en rechts (B1, A1).
2. Laat zien of `i`, `schuin_n` en `soort` op de plek van `if ok:` altijd gezet zijn, ook voor gewrichten buiten HIP en SHOULDER en bij een lege kandidatenlus. Een run met een rig zonder heupen mag niet crashen (A4).

**Kan**
1. Werk `architectuur.md` bij met de nieuwe heupvolgorde (B2).
2. Splits `rig.py` verder op (B3, bestond al).
3. Meet of het aantal overgeslagen heupen en schouders niet stijgt door de regel "andere kant ook recht" (A5).
4. Laat Daan of Iris een beeld van de gelijke heupen bekijken (C1).

---
Automatische keurder, model `claude-sonnet-5-5`, 20500 tokens in, 4324 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
