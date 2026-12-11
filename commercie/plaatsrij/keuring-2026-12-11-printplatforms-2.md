# Keuring printplatforms 2 (kit D op Printables bijwerken, MakerWorld overslaan), vr 11 dec 2026, aparte keurder-agent
Wat ik keurde: commercie/plaatsrij/2026-12-11-printplatforms-2.md (ongecommit), naast plakkaart A in 2026-12-10-printplatforms.md
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Stand klopt: naam, summary, CC0, aiGenerated true, 8 tags, README.txt bij overige bestanden, 3 beelden in de genoemde volgorde, categorie Action Figures & Statues, 5 downloads, 43 keer getoond. 30 modelbestanden: 8 STL plus hoofd en romp als 3MF plus 20 fit-test-STL's. | Feit (Printables-API, curl vr 11 dec) | hoog | |
| 2 | Zoekplekken nagedaan, gelijk aan de kaart: vroid 1 (439 uitslagen), anime figure 10 van 27, poseable figure 29 van 55, action figure niet in top 100 (633), articulated anime figure 1 van 1. | Feit (zoek-API) | hoog | |
| 3 | MakerWorld-citaten staan letterlijk op de wiki (200): "at least three real printed images", "Missing Real Printed Images", "personally printed physical object". Overslaan is juist: wij hebben geen printfoto en de licentie is CC0. | Feit | hoog | |
| 4 | Bijwerken in plaats van opnieuw uploaden is juist: een tweede model zou met het eigen model concurreren en de 5 downloads en plek 1 op "vroid" verliezen. Alleen naam, summary, eerste alinea en 2 tags wijzigen; de rest (met utm_source=printables en printables-kit, prijzenalinea van 10 dec) blijft. | Feit (API-tekst gelezen) | hoog | |
| 5 | "Sinds 6 dec" live: niet nagegaan; geplaatst.md noemt 1944474 voor het eerst op 8 dec 23:00 (titelwijziging). Doet niets af aan het besluit. | Vermoeden | midden | uploaddatum in de API |
| 6 | Tekst in 1d: "utm_source=printables-kit (naar Gumroad)"; die utm staat ook op de link naar extensions.blender.org. Klein. | Feit | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Niets over zelf geprint of "klikt"; "we did not print this figure ourselves" blijft live staan. Geen v1.3-functies. Geen AI in titel of tekst, AI-vakje blijft aan. Beelden blijven renders. | Feit | hoog | regel 5 |
| 2 | Cijfers zijn gemerkt GEZIEN of GOK; de GOK op "hoger door de naam" is als GOK benoemd. | Feit | hoog | regel 5 |
| 3 | Geen persoonsgegevens; check.py: "Controle openbare repo: OK". Geen gedachtestreepjes in de kaart. | Feit | hoog | regel 2, 8 |
| 4 | Eigen utm aanwezig (printables, printables-kit), blijft staan. | Feit (API) | hoog | meten |
| 5 | Lengtes (python): naam 97, summary 138, nieuwe eerste alinea 193. Klopt met de kaart en met plakkaart A. | Feit | hoog | |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | De opening "An anime figure on your desk that you can pose." verkoopt de droom, en "action figure" en "anime figure" komen in naam, tags en eerste zin. | | |
| 2 | Plakkaart A had de zin "The pictures are renders in Blender, not photos of a print."; de Printables-tekst mist die. Alleen het vierkante beeld zegt "Rendered in Blender". | die zin achter de printtijd-alinea zetten | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer | Waarom |
|---|---|---|
| Top, op niveau van de beste? | 8 | Naam met zoekwoorden letterlijk, zoals de toppers (Iron Man action figure, Hatsune Miku Anime Figure); beelden ongewijzigd en al gekeurd. |
| Zelf bekijken op basis hiervan? | 8 | Droomzin eerst, dan harde feiten (30 cm, 10 delen, 9 gewrichten). |
| Thijs trots? | 8 | Klein, meetbaar, met terugval. |

## Moet (blokkeert akkoord)
Geen.

## Kan (mag later)
1. Stap 4 en tabel 1d: "Laat het formulier er niet 10 toe: `vrm` eruit" is warrig (8 + 2 = 10). Beter: "Weigert het formulier een tiende tag, haal dan `vrm` weg."
2. Zin "The pictures are renders in Blender, not photos of a print." toevoegen (deel C 1, nr 2); dat is wel een extra wijziging buiten de opening, dus alleen als de hoofdchat dat wil.
3. "sinds 6 dec" en "(naar Gumroad)" rechtzetten (deel A 5 en 6).
4. Stap 6: neem ook `summary` op in de controle-query, zodat je ziet dat de samenvatting is meegekomen.
