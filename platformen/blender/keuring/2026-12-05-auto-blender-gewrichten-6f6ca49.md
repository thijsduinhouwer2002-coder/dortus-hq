# Keuring blender-gewrichten keuring 914, 05-12-2026 12:09 NL, automatische keurder
Wat ik keurde: commit 6f6ca49 (alleen `keuring/914/keuring.md` en drie jpg's). Ik keur dus het keuringsstuk, niet de add-on. Mijn "ja" betekent alleen dat het stuk bruikbaar is. Het product blijft geblokkeerd door het "nee" in het stuk zelf.
Akkoord: ja

## Deel A: doet het wat beloofd is?
Opdracht: een keuring van #900 (VRoid met haar) volgens het formulier, met eigen beelden.
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Het stuk volgt het formulier: kop, "Wat ik keurde", Akkoord, deel A, B en C, cijfers en een moet/kan-lijst. Akkoord "nee" klopt met de moet-punten en met cijfers onder 8. | feit | hoog | Het bestand zelf. |
| 2 | De moet-punten zijn concreet en toetsbaar: `hide_render` op verborgen meshes, het gladde vlak op de romp, en e2e groen via een bewuste update van de gekeurde stand. | feit | hoog | Een nieuwe keuring van alleen die drie punten. |
| 3 | De beweringen over de beelden (grijze kopie over de delen, gladde halve romp, rok weg) kan ik niet nagaan. De jpg's zijn niet meegestuurd en ik zie alleen tekst. | vermoeden | midden | `delen_voor_zij.jpg`, `romp.jpg` en `rok.jpg` bekijken met Read. |
| 4 | De eigen run (9 van 9 gewrichten, KLAAR 0 FOUT) en de rode e2e-stap `toets_zips.py` staan als feit met run-id's. Ik kan geen log inzien. | vermoeden | midden | Run 47509893695 en 47505010221 openen. |
| 5 | Het stuk zet A5 netjes als vermoeden met wat het zou bevestigen (zelfde render met 1.2.15). | feit | hoog | Die render. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | De wijziging bevat geen code en geen aangepaste tests. B2 in het stuk ("toetsen niet aangepast") klopt voor dit commit. | feit | hoog | Tests niet aangepast om te slagen |
| 2 | Geen persoonsgegevens, sleutels of wachtwoorden in het stuk. | feit | hoog | Geen persoonsgegevens |
| 3 | De Cleave-claim in de cijfers ("knipt zonder het oppervlak buiten de snede te veranderen") heeft geen label GEZIEN, DERDEN of GOK. De link gaat naar de productpagina, niet naar een beeld. | feit | hoog | Cijfers met GEZIEN/DERDEN/GOK |
| 4 | Het stuk noemt "Daan" als keurder, maar het commit is van "(Claude)". Of de keurder ook de bouwer van #900 is, kan ik niet zien. | vermoeden | laag | Keurder is niet de maker |
| 5 | Meerdere cellen (A2, A3, A4) zijn langer dan twee zinnen. | feit | hoog | Formulier: hooguit twee zinnen per cel |

## Deel C: zou een gebruiker het leuk en fijn vinden?
Er is niets te zien of te spelen in deze wijziging. Dit gaat over de opmerkingen in het stuk.
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | De Kan-lijst vraagt een melding bij verloren dunne delen zoals de rok (C3). Een koper zou dat anders pas na het knippen merken. Dat is goed gezien. | Dit meenemen in het issue voor 1.2.x. | klein |
| 2 | De cijfers 5, 5 en 4 zijn zonder beeld van Cleave naast het eigen resultaat gegeven. Ze zijn daardoor minder overtuigend voor wie ze naleest. | Bij de hernieuwde keuring een beste concurrentvoorbeeld naast het resultaat zetten. | klein |

## Is het goed genoeg?
Geen beeld voor klanten (hoofdbeeld, omslag, thumbnail) in deze wijziging, dus geen blinde test nodig. De cijfers in het stuk (5, 5, 4) zijn lager dan 8. Voor het product blijft het akkoord daarom "nee", zoals het stuk zelf zegt.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen voor dit keuringsstuk.

**Kan:**
1. Zet bij de beeldbewijzen of bij de cijfers wat GEZIEN, DERDEN of GOK is. Link naar het beste Cleave-beeld.
2. Maak de lange cellen korter, hooguit twee zinnen.
3. Controleer dat de keurder van #914 niet de bouwer van #900 is.
4. Een mens of agent met Read-tool bekijkt de drie jpg's voordat de bouwer op A3 en A4 aan het werk gaat.

---
Automatische keurder, model `claude-sonnet-5-5`, 20614 tokens in, 3563 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
