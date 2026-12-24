# Keuring blender-gewrichten, links en rechts dezelfde kogel, 24-12-2026, automatische keurder
Wat ik keurde: commit a667d31f1 (ea7ca60..a667d31), `betaald/kogel_schuin.py`, `betaald/rig.py`, `betaald/snede_vooraf.py`
Akkoord: ja

## Deel A: doet het wat beloofd is?
Toetsmaat: de commitregel "links en rechts dezelfde kogel, ook in Blender 4.2" en `ontwerp.md`.

| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | `eerst` bevat nu ook de kogelmaat (graden, ruimte, kogel in mm). Rig en preview geven die door en `_keur` gebruikt hem als `vast_mm` in plaats van Auto. Dat is de bedoelde route naar dezelfde kogel links en rechts. | Feit (uit de diff) | Hoog | Een e2e-run waarin `kogel_mm` links gelijk is aan rechts op een figuur met twee armen en twee benen. |
| 2 | Past de vaste kogel niet (niet groen), dan valt de code terug op Auto. Links en rechts kunnen dan toch verschillen, zonder melding aan de gebruiker. | Feit (uit de diff) | Hoog | Een proef met een lichaam waar één kant te krap is, met een melding of een toets die het verschil benoemt. |
| 3 | "Ook in Blender 4.2" is in de tekst niet te zien. Er is geen toets gewijzigd en geen runnummer genoemd. | Vermoeden | Midden | Een groene e2e-run op 4.2.23, 5.2.3 en 5.3.0 voor deze commit. |
| 4 | `rig.py` slaat `eerst` niet meer op als het een eigen schijf van de gebruiker is (`graden` is None). Zo wordt er geen kogel van een zelf geplaatste schijf aan de andere kant opgelegd. In `snede_vooraf.py` ontbreekt die controle. Daar wordt dan (None, None, mm) opgeslagen, wat nooit overeenkomt en dus onschuldig lijkt. | Vermoeden | Midden | Een preview-toets met een verschoven heup- of schouderschijf. |
| 5 | De sorteersleutel vergelijkt nu `(graden, ruimte)` met `(eerst or ())[:2]`. Dat is goed voor zowel None als de nieuwe drietupel. | Feit | Hoog | Niet nodig. |
| 6 | `eerst[2]` geeft een IndexError als een andere aanroeper van `plekken` nog een tupel van twee meegeeft. In de diff staan twee aanroepers, beide aangepast. Of er meer zijn zie ik niet. | Vermoeden | Laag | Zoeken naar andere aanroepen van `plekken` en `schuin_eerst`, of een toets die ze langsloopt. |
| 7 | De wijziging in de `bl_description` van de preview is alleen een regelbreuk. De tekst blijft gelijk. | Feit | Hoog | Niet nodig. |

## Deel B: houdt het zich aan onze regels?

| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er is geen toets bijgewerkt of verwijderd, dus niets aangepast om te slagen. Er is ook geen toets bij het nieuwe gedrag gekomen. | Feit | Hoog | Tests niet aanpassen om te slagen; ontwerp: toetsbaar in de echte Blender |
| 2 | `rig.py` is veel groter dan 400 regels (de wijziging zit rond regel 1337). Dat was al zo en is niet nieuw. | Feit | Hoog | Bestanden onder ±400 regels |
| 3 | `architectuur.md` is niet bijgewerkt. Dat hoeft misschien niet, maar de keuzelogica voor de kogel is veranderd. | Vermoeden | Laag | architectuur.md bijgewerkt |
| 4 | Geen persoonsgegevens, sleutels of cijfers zonder label in de diff. De docstring is korter en duidelijker geworden. | Feit | Hoog | Geen persoonsgegevens; cijfers met GEZIEN/DERDEN/GOK |
| 5 | Geen spelerstekst van Hats, geen AI-beeld of AI-geluid. | Feit | Hoog | Hats-regels, Steam |

## Deel C: zou een gebruiker het leuk en fijn vinden?
Alleen code is meegestuurd, geen beeld of spel. Ik kan dus niets zien.

| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Als de gebruiker links en rechts andere ballen krijgt, valt dat op een poppetje meteen op. Het is een kleine stap om dat in het paneel te melden, bijvoorbeeld "Right side uses a smaller ball: no room". | Een regel in het resultaat van Figure from rig als de terugval is gebruikt. | Klein |
| 2 | Een voor-en-nadeel van de preview ("Preview cuts") op een vast figuur laat in één beeld zien dat de maten gelijk zijn. | Dat beeld is ook bruikbaar voor de winkelplaatjes. | Klein |

## Deel C: is het goed genoeg?
Niet te beoordelen. Deze wijziging heeft geen beeld, video, winkeltekst of speelbare uitvoer die een klant als eerste ziet. Er is geen blinde test van toepassing en ik geef geen cijfers. Daan keurt het uiterlijk later op de echte schermen.

| Vraag | Cijfer 1 tot 10 | Waarom |
|---|---|---|
| Top, op het niveau van de beste in de winkel? | niet gegeven | Geen beeld in de wijziging; vergelijken met Cut Flex of Cleave kan pas op schermen |
| Zou ik het zelf kopen of bekijken op basis van dit? | niet gegeven | Idem |
| Zou Thijs er trots op zijn? | niet gegeven | Idem |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
1. Voor uitbrengen: een groene e2e-run voor commit a667d31f1 in 4.2.23, 5.2.3 en 5.3.0, anders is "ook in Blender 4.2" niet bewezen.
2. Voeg een toets toe die laat zien dat links en rechts dezelfde `kogel_mm` krijgen. Voeg er een toe voor het geval dat het niet past en de terugval op Auto gebruikt wordt.
3. Meld de gebruiker als de terugval is gebruikt en links en rechts toch verschillen.
4. Zet in `snede_vooraf.py` dezelfde controle op `graden is None` als in `rig.py`, zodat beide plekken hetzelfde doen.
5. Zoek andere aanroepers van `plekken` die nog een tupel van twee doorgeven (IndexError op `eerst[2]`).
6. Werk `architectuur.md` bij met de nieuwe inhoud van `eerst`.
7. `rig.py` is veel te groot (al eerder zo). Splitsen is iets voor een aparte ronde.

---
Automatische keurder, model `claude-sonnet-5-5`, 22209 tokens in, 5236 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
