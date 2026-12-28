# Keuring blender-gewrichten (Click Joints Pro 1.2.31 en 1.2.32, gratis 0.1.16), 28-12-2026, automatische keurder
Wat ik keurde: commits a6403dc..9f0942d, alleen de meegestuurde tekst. `rig.py`, `architectuur.md`, de keuringsbestanden en bijna alle `toetsen_*.py` zijn niet meegestuurd (te groot of plafond), dus die heb ik niet gezien.
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Het nakijken na de snede is logisch opgebouwd (`los_stuk.py`, `snij_heel`). Er komt geen "Good fit" zonder snede, bij een kwijtgeraakt stuk, een los brok of een kogel die in deel B vastzit. | Feit voor de code, vermoeden dat het werkt | midden | Groene e2e met `toetsen_fouten` en `toetsen_pro_in_beeld` op 4.2, 5.2 en 5.3. De uitslag zag ik niet. |
| 2 | `snij_heel` snijdt bij verlies tot drie keer, de laatste keer met Self Intersection aan. Ontwerp.md mat daarmee 87 s en open delen op 261K driehoeken. | Vermoeden | midden | Een meting op een zwaar figuur dat een stuk kwijtraakt, met een tijdslimiet. |
| 3 | `bereid_smal` zet de aanpassingen van `_huid_punten`, `KOM` en `KRAAG` netjes terug in `finally`. `RIG[0]` wordt in dit diff nergens aan gezet, want `rig.py` is niet meegestuurd. | Vermoeden | midden | `grep RIG\[0\]` in `rig.py`. Staat het er niet, dan krijgt Figure from rig geen ruim omhulsel. |
| 4 | De proefsnede `manifold_werkt()` klopt rekenkundig (blok min blok geeft 14 punten). Hij maakt tijdelijke objecten in de scène. Gaat er iets mis tussen aanmaken en opruimen, dan blijven ze staan. | Feit voor de som, vermoeden voor de lekkage | laag | Toets die na een mislukte proef `bpy.data.objects` telt. |
| 5 | De binaire STL-schrijver vervangt de exporter van Blender. De recordgrootte (50 bytes) en de kopregel kloppen met de STL-specificatie. | Feit voor het formaat, vermoeden voor slicers | midden | De test `toets_zips` en een inleestest in PrusaSlicer of Bambu Studio zonder "non-manifold". |
| 6 | `_renderstand` zet modifier-eigenschappen en leest dan de mesh uit. `_driehoeken` is niet meegestuurd, dus ik kan niet zien of de depsgraph daarna wordt bijgewerkt. | Vermoeden | laag | Een 5.2-toets met Subdivision op scherm 1 en render 2 waarin het aantal driehoeken viermaal zo hoog uitkomt. |
| 7 | Het laatste Daan-akkoord in ontwerp.md gaat over Pro 1.2.8, en het bestand is afgekapt. Voor 1.2.31 en 1.2.32 zie ik geen akkoord voor het uiterlijk, terwijl het paneel is veranderd (legs-vak, "look from the side"). | Vermoeden | midden | Een regel "Akkoord: ja" van Daan voor 1.2.32 in ontwerp.md. Het blokkeert niet, want de versie is nog niet uitgebracht. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | `gewricht.py` is minstens ±610 regels (hunk bij regel 570) en `gesloten.py` minstens ±550. Beide groeien in deze wijziging. | Feit | hoog | Bestanden onder ±400 regels. Het was al over, dus "kan". |
| 2 | In `verlies.py` staat elke regel als gewijzigd. Dat lijkt een wijziging van regeleinden, de oorzaak is niet te zien. Het diff is daardoor moeilijk te reviewen. | Feit voor het diff, vermoeden voor de oorzaak | midden | Nette wijzigingen. |
| 3 | `toetsen_knie_eind.py` is aangepast: de verwachting is strenger geworden, want de terugval is er nooit meer, met uitleg in de comment. De test is dus niet versoepeld om te slagen. | Feit | hoog | Tests niet aanpassen om te slagen. Dit voldoet. |
| 4 | In `toets_zips.py` zijn de hashes van 8 bestanden bijgewerkt, met de verwijzing naar keuring 1.2.31. De hashes kan ik niet narekenen. `maat.py` en `passing.py` zijn ongewijzigd, terwijl `gewricht.py` en `een_lid.py` er nieuwe namen uit halen (o.a. `KRAAG_WAND_MM`). | Vermoeden | midden | Gratis en betaalde zip blijven apart. Controle: staan die namen al in `maat.py` en `passing.py`? |
| 5 | `SCHIL_VOXELS = 0.0` maakt de `open_delen`-tak in `dichte_kopie` dood, en daarmee ook `zet_naar_buiten` voor losse delen. De changelog van 0.1.16 belooft toch "keeps more of figures built from separate or flipped pieces". Voor de gratis versie kan die regel dus te veel beloven. | Vermoeden | midden | Een toets met een omgekeerd deel in Make watertight (gratis build) die het verschil laat zien. Anders de regel schrappen. |
| 6 | `architectuur.md` staat in de lijst met gewijzigde bestanden. De inhoud kon ik niet zien. | Vermoeden | laag | Controle dat `los_stuk.py`, `bereid_smal` en `schrijf_stl` erin staan. |
| 7 | De bouw- en keuringscommits hebben dezelfde auteur ("Claude"), ook "Keuring 1.2.32: ja, 8". Of de keurder een aparte agent was, is hieruit niet af te leiden. | Vermoeden | laag | Een regel in `keuring/1.2.32/keuring.md` over wie keurde. |
| 8 | In de zichtbare diffs staan geen persoonsgegevens of sleutels. De cijfers in comments hebben GEZIEN-labels. De niet meegestuurde bestanden heb ik hierop niet gecontroleerd. | Feit | midden | n.v.t. |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Het vak "The legs are joined" bovenaan het paneel is ±10 regels met stappen. Dat is duidelijk, maar het duwt de knoppen omlaag. | Een uitklapbaar vak, met de eerste twee stappen altijd zichtbaar. | klein |
| 2 | "Knee, elbow, ankle: look from the side" blijft staan zolang de as de kijkrichting volgt, ook voor wie het al weet. | Weghalen na het eerste geslaagde gewricht in deze scène. | klein |
| 3 | De weigeringen ("Not placed: ...", "so nothing was cut...") zijn lang. De statusbalk knipte eerder al lange teksten in het midden. | Korte hoofdregel, details in het paneel of in een tooltip. | klein |
| 4 | Bij "try a spot a little further along the limb" moet de gebruiker zelf zoeken. | Een knop "Try next spot" of een stip die de plek voorstelt. | midden |
| 5 | Een mislukte export zegt nu duidelijk wat er mis is (map, bestand geopend in een slicer). Dat is prettig. | n.v.t. | n.v.t. |

## Deel C: is het goed genoeg?
Ik kan geen beeld of spel zien en heb geen uitslag van de blinde test. Daarom geef ik geen cijfers. Daan en Iris moeten beeld en speelplezier keuren. De keuring "ja, 8" voor 1.2.32 staat in het log, maar die kon ik niet lezen.
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | niet beoordeeld | Alleen tekst gezien, geen scherm. |
| Zou ik het zelf kopen of bekijken op basis van dit? | niet beoordeeld | Er is geen winkelbeeld in deze wijziging. |
| Zou Thijs er trots op zijn? | niet beoordeeld | Zie hierboven. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Check of `RIG[0]` echt in `rig.py` wordt gezet (A3).
- Schrap of onderbouw de changelogregel "keeps more of figures built from separate or flipped pieces", want `SCHIL_VOXELS = 0.0` maakt die fix voor de gratis build waarschijnlijk dood (B5).
- Voeg een tijdslimiet of toets toe voor de derde snede met Self Intersection op een zwaar figuur (A2).
- Splits `gewricht.py` en `gesloten.py` (B1) en controleer de regeleinden van `verlies.py` (B2).
- Voeg een regel van Daan voor 1.2.32 toe aan ontwerp.md (A7) en noteer in de keuring wie keurde (B7).
- Noem de nieuwe eigen STL-schrijver en de renderstand van modifiers (5.2 en hoger) in de changelog van 0.1.16.

---
Automatische keurder, model `claude-sonnet-5-5`, 78859 tokens in, 17311 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
