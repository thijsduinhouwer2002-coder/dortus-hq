# Keuring Make watertight met schil (blender-gewrichten), 16-12-2026, automatische keurder
Wat ik keurde: commits 128f623..d6b13b7 (d6b13b70a), tekst en diff van `click_joints/gesloten.py`, `e2e/toets_zips.py`, `architectuur.md`, de logs en json's in `proef/2026-12-16-watertight/` en `keuring/2026-12-16-watertight-schil.md`. De drie beelden (jpg) zijn niet meegestuurd en ik heb ze niet gezien.
Akkoord: nee

## Deel A: doet het wat beloofd is?
De opdracht is hier: Make watertight moet gaten in VRoid-haar, kraag en strik sluiten zonder de figuur te verpesten.
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | In `manifold-na.json` hebben alle 10 kit-STL's 0 open randen (release ook 0). Dat haalt het moet-punt van de vorige keuring over open randen weg. De json is wel door de bouwer zelf gemaakt. | Feit uit json, meting zelf niet herhaald | midden | Zelfde meting op de STL's uit de release in een slicer |
| A2 | De remesh zelf is gesloten, 0 foute randen, maat gelijk (259,4 x 53,8 x 303,8 mm tegen 259,1 x 53,8 x 303,3 mm), tijd 3,1 naar 3,5 s (`remesh-voor.json`, `remesh-na.json`). | Feit uit json | hoog | |
| A3 | Kit na de fix: 9 gewrichten, 10 delen, 26 fit-tests, 0 fouten, `toetsen_vroid_haar` 0 FOUT op 5.3.0 (logs). | Feit uit log | hoog | |
| A4 | Dat gaten in pony, kraag en strik echt weg zijn, staat alleen in `verslag.md` en rust op beelden die ik niet zag. | Vermoeden | midden | `watertight-voor-na.jpg` met Read bekijken (Daan of Iris) |
| A5 | Raakranden (4 vlakken op één rand): release 24, nu 33 (hoofd 3 naar 12, romp 6 naar 12). Het verslag zegt zelf dat dit niet is opgelost. Sommige slicers melden dit als niet-manifold. | Feit uit json | hoog | Print- of slicertest op hoofd en romp |
| A6 | De delen veranderen merkbaar. Bovenarmen 7672 en 8593 naar 5120 en 5340 mm3 (ongeveer 35% minder). Romp 137528 naar 153004 mm3 (+11%), hoofd +6,5%. Beide dijen ongeveer 12% kleiner (13761 naar 12126 en 12125 naar 10586 mm3), en daar geeft het verslag geen reden voor. | Feit uit json, oorzaak dij vermoeden | hoog / laag | Positie van de heupsnede voor en na vergelijken |
| A7 | Nek ±15 in plaats van ±20, linkerheup 0 tot 60 in plaats van 0 tot 56 (log, verslag). Voor de koper is minder nekbeweging een achteruitgang. | Feit; oorzaak (haar raakt de romp) vermoeden | hoog / midden | Kit met `SCHIL_VOXELS = 0` draaien en de nekgraden vergelijken |
| A8 | `voorbeeld_README.txt` zegt nog Neck ±20 en Left hip 0 tot 56. De workflow `printkit-d.yml` faalt daardoor, zegt het verslag zelf. | Feit uit verslag | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | In `toets_zips.py` is de hash van `gesloten.py` al bijgewerkt (675baa5f...) terwijl de keuring nog "nee" zegt. Daarmee verliest `GEKEURD` zijn betekenis: het bestand is niet gekeurd. De vorige keuring noemde nog 452a1f24 voor de stand na LF. Die twee komen niet overeen, dus ofwel veranderde de code daarna nog, ofwel klopt de hash niet. | Feit dat hash vóór akkoord is gezet; mismatch vermoeden | hoog / laag | Tests niet aanpassen om te slagen, gratis zip gelijk aan gekeurde stand |
| B2 | `architectuur.md` spreekt zichzelf tegen. Er staat "staat nog niet in de gekeurde stand van toets_zips.py (nog nee)", terwijl diezelfde commit de hash al bijwerkt. Het bestaande duplicaat van de `gesloten.py`-regel (de regel zonder de schil) staat er nog. | Feit | hoog | architectuur.md bijgewerkt |
| B3 | Geen groene e2e in CI voor deze commit. De logs komen van een Windows-laptop. De hele `test_achtergrond.py` stopt daar vóór de watertight-toetsen (volgens het verslag). Voor `toetsen_vroid_haar` is alleen 5.3.0 getoond, voor de gratis build alleen `toetsen_gat` op 4.2.23. | Feit | hoog | Eis: 4.2 en 5.x groen vóór uitbrengen |
| B4 | De logs `toetsen_gat_schaal_gat_*.log` en `verslag.md` bevatten een Windows-pad met een gebruikersnaam. De waarde schrijf ik hier niet over. | Feit | hoog | Geen persoonsgegevens |
| B5 | Geen tests aangepast behalve de hash (zie B1). Het CRLF-probleem uit de vorige keuring is opgelost, de diff van `gesloten.py` is klein. Cijfers zijn als GEZIEN gelabeld met Blender-versie. | Feit | hoog | |

## Deel C: zou een gebruiker het leuk en fijn vinden? (alles wat je kunt zien of spelen)
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| C1 | Volgens het verslag blijven trapjes van één voxel op haarranden bestaan. Dat is dus nog zichtbaar voor een koper (vermoeden, niet gezien). | Lichte smooth op haar of fijnere voxel alleen daar | midden |
| C2 | Minder nekbeweging (±15) is bij poseren stijver dan ±20 (A7). | Oorzaak uitzoeken en zo mogelijk terug naar ±20 | klein tot midden |
| C3 | Bij een kit met gaten klikt een koper weg. Het verslag meldt dat dit weg is, maar ik kan dat zonder beeld niet bevestigen. | Beeld laten keuren door Daan of Iris | klein |

## Deel C: is het goed genoeg?
Ik kan zonder beelden geen cijfer geven. De cijfers 8, 8, 8 in de meegestuurde keuring komen van een eerdere keurder en ik heb ze niet kunnen controleren. Dit is geen beeld dat een klant als eerste ziet, dus de blinde test is niet nodig. Daan of Iris keuren het uiterlijk.
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | niet gegeven | Geen beeld ontvangen, en geen concurrentbeeld ernaast |
| Zou ik het zelf kopen of bekijken op basis van dit? | niet gegeven | Idem |
| Zou Thijs er trots op zijn? | niet gegeven | Idem; 33 raakranden en nek ±15 zijn punten waar hij naar kan vragen |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet**
1. B1: zet de `GEKEURD`-hash pas bij een akkoord, of laat zien dat 675baa5f de hash van de gecommitte `gesloten.py` is. Toon een groene `toets_zips.py` (de vorige keuring noemde 452a1f24).
2. B2: maak `architectuur.md` consistent. Schrap "nog niet in de gekeurde stand" en "nog nee", en haal het oude dubbele stuk weg.
3. B3: groene e2e in CI voor 4.2 en 5.x, inclusief `toetsen_vroid_haar` en de watertight-toetsen, zowel gratis als Pro.

**Kan**
- A5: raakranden in hoofd en romp (24 naar 33) in een slicer nakijken en zo mogelijk verminderen.
- A6: de ongeveer 12% kleinere dijen verklaren.
- A7 en C2: nek ±15 tegen ±20 verklaren, `voorbeeld_README.txt` bijwerken (A8).
- A4 en C3: Daan of Iris bekijken het beeld voor en na.
- B4: het gebruikerspad uit logs en verslag halen als de repo publiek is.
- Code, op basis van de diff:
  - De schil gaat naar binnen via de normalen. Bij omgekeerde normalen of een negatieve schaal gaat hij naar buiten (vermoeden, laag tot midden).
  - Een `try/finally` rond het tijdelijke object ontbreekt.
  - De marge van 2 voxels is alleen op AvatarSample_D getest. Probeer een tweede VRoid-model.

---
Automatische keurder, model `claude-sonnet-5-5`, 64104 tokens in, 8716 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
