# Keuring blender-gewrichten Pro na 1.2.33 (5875aa3..d861262), 28-12-2026, automatische keurder
Wat ik keurde: commit d861262db (architectuur.md, betaald/rig.py, betaald/terugval.py, e2e/toetsen_meer_figuren.py)
Akkoord: ja

## Deel A: doet het wat beloofd is?
(Er is geen opdracht voor deze wijziging in ontwerp.md. Ik toets tegen de commitbeschrijving en de codecommentaren.)
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Boven 40.000 vlakken snijdt Manifold het omhulsel en gaat Exact zonder Self Intersection over het figuur, alleen waar Manifold er is (`_zwaar`, `_met_h`, `_snij_licht`). Dit past bij het doel, het voorkomen van de crash van meer dan 10 GB. | Feit (uit de diff) | Hoog | Een groene e2e-run op Dark Astronaut in 5.3.0, zonder crash |
| 2 | `_snij_licht` zet `EXACT_ZELF` terug in een `finally`, dus een fout laat de globale instelling niet verkeerd staan. | Feit | Hoog | n.v.t. |
| 3 | De schouderfix in rig.py kijkt op 10, 20 en 30% langs het bot als de kop buiten het lijf valt. Dit gebruikt `bot_staart(arm, pb)`, en die functie staat niet in de diff. | Vermoeden | Midden | Een run op AvatarSample_A (300 mm) met de schouders erbij, en de definitie van `bot_staart` in rig.py |
| 4 | `bot_staart` kan in een andere ruimte rekenen dan `m.to_translation()`, waardoor `lerp` een verkeerd punt geeft. | Vermoeden | Laag | De definitie van `bot_staart` (wereld- of botruimte) |
| 5 | Op 4.2 (geen Manifold) verandert er niets aan het gedrag, zoals de opmerking in de code zegt. | Feit | Hoog | n.v.t. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | De test is toegevoegd en geen bestaande test is versoepeld. | Feit | Hoog | Tests niet aangepast om te slagen |
| 2 | De test dekt alleen de solverkeuze, met bollen van 400 en 60 segmenten. Hij meet de crash niet zelf, en de schouderfix in rig.py heeft geen eigen test. | Feit | Hoog | Tests |
| 3 | rig.py heeft meer dan 1400 regels en groeit nog. De overschrijding bestond al en deze wijziging maakt haar iets groter. | Feit | Hoog | Bestanden onder ±400 regels |
| 4 | architectuur.md beschrijft terugval.py. De schouderfix in rig.py staat er niet in. De codecommentaar noemt "1.2.34" en architectuur.md zegt "na 1.2.33". | Feit | Hoog | architectuur.md bijgewerkt |
| 5 | "Meer dan 10 GB" en "1 s, 0,8 GB" staan zonder GEZIEN, DERDEN of GOK en zonder runnummer. | Feit | Hoog | Cijfers met GEZIEN/DERDEN/GOK |
| 6 | De test importeert met `P.replace(".betaald.", ".gewricht")`. Dat werkt alleen als P op ".betaald." eindigt. De sfeertjes en `blok` blijven in de scène staan en `STAND` wordt niet hersteld als er iets misgaat. | Vermoeden | Laag | Tests (netheid) |
| 7 | Er staan geen persoonsgegevens, sleutels of AI-beeld in de wijziging. | Feit | Hoog | Persoonsgegevens, AI-beeld |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | Een koper met een zwaar figuur krijgt nu waarschijnlijk geen Blender-crash meer, en een schouder die eerst "joint outside the mesh" kreeg, krijgt nu een gewricht. Dat is merkbaar, maar uit tekst alleen niet te zien. | Een groene run met de aantallen gewrichten van AvatarSample_A en Dark Astronaut in het log | klein |

## Deel C: is het goed genoeg?
Dit is motorwerk zonder beeld of nieuwe tekst voor de klant. Ik geef geen cijfers, omdat ik niets kan zien of spelen en geen concurrentievoorbeeld naast een beeld kan leggen. Iris of Daan keuren de uitkomst op echte figuren, en een agent keurt bij live zetten opnieuw.
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | n.v.t. | Geen beeld in de wijziging |
| Zou ik het zelf kopen of bekijken op basis van dit? | n.v.t. | Geen beeld in de wijziging |
| Zou Thijs er trots op zijn? | n.v.t. | Dat hangt af van de run op de echte figuren |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Voor uitbrengen: een groene e2e-run in 4.2.23, 5.2.3 en 5.3.0 zien. Daarin moeten Dark Astronaut en AvatarSample_A zonder crash en met schouders door.
- Controleer of `bot_staart` bestaat en in dezelfde ruimte rekent als `m`.
- Voeg een kleine test toe voor de schouderfix: een figuur waarbij de kop 0,3 mm buiten het lijf valt.
- Zet GEZIEN, DERDEN of GOK met runnummer bij de 10 GB en 0,8 GB. Zet de schouderfix en de versie (1.2.34 of na 1.2.33) gelijk in architectuur.md en de commentaar.
- Ruim in de test de aangemaakte objecten op en herstel `STAND` ook bij een fout.
- Splits rig.py later in kleinere bestanden.

---
Automatische keurder, model `claude-sonnet-5-5`, 24588 tokens in, 5142 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
