# Keuring blender-gewrichten (Click Joints), 24-12-2026, automatische keurder
Wat ik keurde: commit 0c2b4a66d "fouten uit de proef op veel figuren hersteld" (3848625..0c2b4a6), 13 bestanden in `click_joints/` en 2 nieuwe e2e-toetsen. Ik zag alleen de diff en de opdrachttekst, geen testuitslag.
Akkoord: nee

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De wijziging past bij de ontwerpeisen: delen blijven gesloten, een gewricht op een te dunne plek geeft een melding en geen kapot model. Nieuw zijn meldingen bij losse stukken, een kogel die in deel B vastzit, en delen die door elkaar lopen. | Feit (uit de code) | hoog | Groene run van `toetsen_fouten.py` en de bestaande e2e op 4.2, 5.2 en 5.3 |
| 2 | `los_stuk.ruim` verwijdert na de snede kruimels (≤2 mm³ of een zeer dun plaatje) uit de delen. Het gaat om hele losse stukken, dus de delen blijven gesloten. | Feit (code), vermoeden dat het goed uitpakt | midden | Run op de drie testfiguren en de 200K-mesh: nog steeds twee gesloten delen en onder 5 s |
| 3 | `een_lid.KOM` en `een_lid.KRAAG` worden alleen in `gewricht.py` gezet en niet in `reset()` gewist. Roept een ander pad (scharnier of Pro) `bereid` aan zonder ze te zetten, dan wordt de kom van het vorige gewricht in H meegenomen. | Vermoeden | laag tot midden | Zoeken naar andere aanroepen van `een_lid.bereid` in `betaald/`, of een toets met kogel en daarna scharnier |
| 4 | `kogel_fout` geldt nu ook voor een scharnier (knie) en kijkt ook naar driekwart van het andere bot. Dat kan een goede knie of schouder ten onrechte weigeren. | Vermoeden | midden | Rig-toetsen op Rigify, Mixamo, MakeHuman en de yeti zonder nieuwe weigeringen |
| 5 | `schrijf_stl` zegt dezelfde driehoeken te schrijven als de 3MF. Het is niet te zien of dat de rand met vier vlakken echt oplost: dat hangt af van `driehoeken()`, dat niet in de diff staat. | Vermoeden | midden | De toets "STL: elke rand precies twee vlakken" groen op een figuur met n-hoeken |
| 6 | In `beeldje.py` komt na de nieuwe weigering geen opruiming van `nieuw`, alleen van `kopie`. Is `nieuw` een apart object, dan blijft er een los object in de scene achter. | Vermoeden | laag | Bekijken of `nieuw` een eigen object is, en `toetsen_beeldje_schaal.py` met een geweigerd beeldje |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | `architectuur.md` staat niet in de wijziging. Nieuw zijn `los_stuk.py`, `schrijf_stl`, `bestandsnamen`, `manifold_werkt`, `noot_in_elkaar` en `in_elkaar`. De STL-export gaat niet meer via de exporter van Blender. | Feit | hoog | architectuur.md bijgewerkt |
| 2 | Er is geen bestaande toets aangepast om te slagen. Er zijn twee nieuwe toetsen bij gekomen. | Feit | hoog | Tests niet aangepast om te slagen |
| 3 | Er is geen toets voor de grote veranderingen in `betaald/rig.py`: `bot_lengte`, `voor_uit_paar`, `voor_uit_voetbot`, `driekwart` en `binnen_streng` op echte plek. `toetsen_fouten.py` dekt alleen de gratis versie. | Feit | midden | Kwaliteit, verwacht bewijs per fix |
| 4 | De wijziging noemt geen run-nummer en geen GEZIEN. Ook ontbreekt `.github/workflows/*` in de bestandslijst, dus het is onduidelijk of de twee nieuwe toetsen in CI draaien. `toetsen_fouten.py` importeert `hulp` uit `e2e/`, dat hier niet staat. | Vermoeden | midden | Cijfers met GEZIEN/DERDEN/GOK |
| 5 | `gesloten.py` is boven de 500 regels, `rig.py` boven de 1200, en `gewricht.py` rond de 500. De wijziging maakt ze groter, onder meer +200 regels in `gesloten.py`. | Feit (uit de regelnummers), grotendeels al zo | midden | Bestanden onder ±400 regels |
| 6 | Geen persoonsgegevens, sleutels of wachtwoorden gezien. Geen spelerstekst van Hats en geen AI-beeld of -geluid. | Feit | hoog | Geen persoonsgegevens |
| 7 | `CHANGELOG.md` en het manifest zijn niet aangepast, terwijl de gebruiker verandering merkt: andere STL-bestandsnamen, nieuwe meldingen en Manifold-terugval. Daan keurde 1.2.8 en niet deze stand, dus uitbrengen vraagt een nieuw akkoord. | Feit | hoog | Changelog per versie |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | De nieuwe meldingen zijn duidelijk en geven een volgende stap, bijvoorbeeld "N parts run through each other" met de knop Make watertight. | Niets nodig. | klein |
| 2 | "Not placed: the cut left a loose piece" en de melding over de kogel in het andere deel laten de gebruiker raden hoe ver hij moet schuiven. | Noem een afstand in mm en eventueel een richting. | midden |
| 3 | Een gebruiker ziet niet dat kruimels stil worden weggehaald. | Eén regel in het resultaat: "removed N tiny pieces". | klein |
| 4 | De fout bij een schrijfprobleem bij export noemt map en oorzaak. Dat is een duidelijke verbetering. | Niets nodig. | klein |

## Deel C: is het goed genoeg?
Deze wijziging bevat geen beeld, spel of winkeltekst die een klant als eerste ziet. Ik kan niets zien, en er is geen blinde-testuitslag. Daarom geef ik geen cijfers en kan ik niet "goed genoeg" bevestigen. Iris en Daan keuren plezier en beeld.

| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | niet te beoordelen | Alleen tekst gezien, geen scherm |
| Zou ik het zelf kopen of bekijken op basis van dit? | niet te beoordelen | Geen winkelmateriaal in de wijziging |
| Zou Thijs er trots op zijn? | niet te beoordelen | Dat hangt af van Daan en Iris |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet**
1. Werk `architectuur.md` bij met de nieuwe onderdelen en de eigen STL-schrijver (Deel B, rij 1).

**Kan**
1. Laat zien dat de e2e (`toetsen_fouten.py`, `toetsen_beeldje_schaal.py` en de rig-toetsen) groen is op 4.2, 5.2 en 5.3. Zet dat met run-nummer erbij. Controleer of de nieuwe toetsen in de workflow draaien en of `e2e/hulp.py` bestaat.
2. Voeg toetsen toe voor de rig-fixes in `betaald/rig.py`, vooral het strengere `kogel_fout` voor scharnieren (Deel A, rij 4).
3. Maak `een_lid.KOM` en `een_lid.KRAAG` leeg in `reset()`, of zet ze bij elke aanroep van `bereid` (Deel A, rij 3).
4. Controleer of `nieuw` in `beeldje.py` bij de nieuwe weigering wordt opgeruimd.
5. Splits de grote bestanden (`gesloten.py`, `rig.py`, `gewricht.py`) bij een volgende ronde.
6. Werk `CHANGELOG.md` bij, en vraag een nieuw akkoord van Daan voor het uitbrengen (zijn akkoord geldt voor 1.2.8).

---
Automatische keurder, model `claude-sonnet-5-5`, 57460 tokens in, 8990 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
