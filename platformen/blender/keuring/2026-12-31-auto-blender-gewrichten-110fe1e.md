# Keuring blender-gewrichten gratis Click Joints 0.1.16, 31-12-2026 15:29 NL, automatische keurder
Wat ik keurde: commit 7274ea21a (398bd16..110fe1e): CHANGELOG, architectuur.md, `e2e/toets_hulp_gratis.py`, `uitgave/bouw_0116.py`, `uitgave/wissel_0116.py` en de twee 0.1.16-zips (de zips zelf kreeg ik niet te zien)
Akkoord: nee

## Deel A: doet het wat beloofd is?
Opdracht: de commit zegt "gratis 0.1.16 klaargezet (niet live): main plus de hulp uit 0.1.15". Bovenaan `ontwerp.md` staat geen akkoord voor 0.1.16.

| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | `bouw_0116.py` voegt `paneel.py` van main en van 0.1.15 samen met `git merge-file`. De volgorde (main, 0.1.14 als basis, 0.1.15) klopt en een conflict stopt het script. | Feit | hoog | Staat in de code. |
| 2 | De zip neemt alleen `.py`-bestanden uit de hoofdmap van `click_joints/`, dus `betaald/` blijft er netjes buiten. Als de gratis versie ook een andere bestandssoort of submap nodig heeft, ontbreekt die. | Vermoeden | midden | Een groene `toets_zips` en een groene e2e-run op precies deze zip. |
| 3 | De zip is niet meegestuurd. Ik kan dus niet zien dat de sha256's in `wissel_0116.py` (`NIEUW`, `DIRECT`) bij de zips in de commit horen, of dat 0.1.15 en 0.1.16 in de zip kloppen. | Vermoeden | midden | Zelf `sha256sum` op beide zips, of de log van `bouw_0116.py`. |
| 4 | De CHANGELOG-regel over geheugen is aangepast en de ongeteste claim "Ubuntu-pakket 5.0" is eruit. Dat is eerlijker. Er staan 5 regels en de tekst blijft onder de 1024 tekens. | Feit | hoog | Staat in de diff. |
| 5 | De CHANGELOG zegt dat Place joint niet meer "Good fit" meldt bij losse stukken of een vastzittende kogel, en dat een te zwaar model blijft staan. Dat zit in de code van main, niet in deze diff. | Vermoeden | laag | `e2e/toetsen_zwaar.py` en de e2e-run op deze zip. |
| 6 | Het manifest in de zip krijgt als website `https://dortus.com/click-joints/free/`. Of die pagina bestaat, zie ik niet. | Vermoeden | laag | `curl -I` op die URL. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | De nieuwe bestanden zijn 162, 84 en 100 regels. Er is geen test aangepast om te slagen. | Feit | hoog | Bestanden onder ±400 regels, tests niet aangepast |
| 2 | `architectuur.md` heeft een nieuwe regel over 0.1.16, `bouw_0116`, de toets en `wissel_0116`. | Feit | hoog | architectuur.md bijgewerkt |
| 3 | `toets_hulp_gratis.py` verwacht "drie STL's en 0 FOUT", maar er staat geen run-id of uitslag bij. Elders in dit product staat bij zulke claims wel een run (GEZIEN). | Feit | hoog | Cijfers met GEZIEN/DERDEN/GOK |
| 4 | De docstring van `bouw_0116.py` zegt dat het stopt als een van de twee oude zips anders is. Voor 0.1.14 staat `None` bij de hash en dus is er geen controle. | Feit | hoog | Geen bewering zonder dekking |
| 5 | De zin over zwaar.py in architectuur.md heeft cijfers zonder label: "piek 1,8 en 1,3 GB" en "20 KB per driehoek". | Feit | midden | GEZIEN/DERDEN/GOK |
| 6 | Geen persoonsgegevens, sleutels of wachtwoorden gezien in de gewijzigde tekstbestanden. | Feit | midden | Geen persoonsgegevens |
| 7 | `kijk` in `wissel_0116.py` telt "Blender Extensions 0.1.16" al als goed zodra `0.1.16` ergens op de pagina staat. Dat kan te vroeg groen geven, vlak voor de stap die pas daarna mag. | Feit | midden | Zorgvuldig uitbrengen |

## Deel C: zou een gebruiker het leuk en fijn vinden?
Ik kan niets zien of spelen. De test maakt wel schermen (`1-dicht` tot `7-export`), maar die kreeg ik niet.

| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | De hulp "First steps: two knees" is voor de gebruiker de grootste nieuwigheid van 0.1.16. Of hij na 30 seconden duidelijk of te lang is, kan ik niet beoordelen. | Daan of Iris bekijkt de schermen 2, 3 en 6. | klein |
| 2 | De test klikt op vaste plekken (`3.65 * eenheid` vanaf de bovenkant). Een andere schermschaal of Blender-versie kan die klik laten missen. | Zoek de kopregel op positie in plaats van op een vaste afstand. | midden |

## Deel C: is het goed genoeg?
Er is geen beeld en geen blinde test, want de schermen zijn niet meegestuurd. Ik geef dus geen cijfers. Een cijfer verzinnen zou oneerlijk zijn.

| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | niet te beoordelen | Geen beeld. Vergelijking met Cleave of Cut Flex moet Daan doen. |
| Zou ik het zelf kopen of bekijken op basis van dit? | niet te beoordelen | Geen beeld. |
| Zou Thijs er trots op zijn? | niet te beoordelen | Geen beeld. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet** (voor uitbrengen):
1. Een e2e-uitslag voor deze exacte zips. Dat is een groene `toets_hulp_gratis.py` (3 STL's, 0 FOUT) plus `toets_zips`, met run-id en sha256 (GEZIEN). Nu staat er alleen dat de toets bestaat.
2. Een akkoord van Daan voor de zichtbare hulp in 0.1.16 (bovenaan `ontwerp.md`, uiterlijk) en de cijfers van Deel C op de schermen. De akkoorden die er staan gaan over Pro en over 0.1.1.

**Kan:**
- Controleer met `curl` dat `dortus.com/click-joints/free/` bestaat voor het manifest ernaar linkt.
- Zet een hash of een controle op de 0.1.14-zip in `bouw_0116.py`, of pas de docstring aan.
- Laat `kijk` de versie strenger lezen dan "0.1.16 staat ergens op de pagina".
- Label de cijfers in de zwaar.py-regel van architectuur.md met GEZIEN of GOK.
- Maak de klikplekken in de test minder afhankelijk van een vaste afstand.

---
Automatische keurder, model `claude-sonnet-5-5`, 29155 tokens in, 7138 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
