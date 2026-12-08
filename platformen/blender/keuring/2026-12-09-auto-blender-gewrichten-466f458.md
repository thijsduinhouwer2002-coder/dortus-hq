# Keuring blender-gewrichten toets_zips.py hashlijst, 09-12-2026, automatische keurder
Wat ik keurde: commit 466f45859 (6a62490..466f458), alleen `producten/blender-gewrichten/e2e/toets_zips.py`
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De wijziging vervangt de verwachte sha256 van `gesloten.py`, `gewricht.py` en `schaal.py` en voegt een commentaarregel toe. De opdracht (#1182, gekeurd 9 dec) staat niet in de tekst. Ik kan dus niet nagaan of de nieuwe hashes bij de gekeurde bestanden horen. | Vermoeden | Midden | Het keuringsbestand van 9 dec en een run van `toets_zips.py` op de zip die erbij hoort. |
| 2 | De drie bestanden komen overeen met wat de commentaarregel noemt: voxel volgt objectschaal, mm gaat voor. Dat past bij `gesloten.py` (voxel), `schaal.py` (mm) en `gewricht.py`. | Feit (alleen de bestandsnamen) | Hoog | De inhoud van die bestanden zie ik niet. |
| 3 | De lijst raakt `__init__.py`, `paneel.py` en de andere modules niet. Er komt dus geen nieuw bestand bij en de betaalde versie wordt nergens genoemd. | Feit | Hoog | Geen. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Dit is geen test die is aangepast om te slagen. De lijst is bedoeld als sluis voor gekeurde bestanden en wordt bijgewerkt na een keuring. De commentaarregel zegt dat die keuring er is, maar verwijst niet naar een bestand. | Vermoeden | Midden | Tests niet aanpassen om te slagen |
| 2 | Het bestand is door deze wijziging maar 2 regels langer. De totale lengte kan ik niet zien. | Vermoeden | Laag | Bestanden onder ±400 regels |
| 3 | `architectuur.md` is in deze commit niet bijgewerkt. Dat hoeft ook niet bij een hashlijst, maar de wijziging in `schaal.py` en `gesloten.py` (voxel volgt objectschaal) hoort er wel in te staan. | Vermoeden | Laag | architectuur.md bijgewerkt |
| 4 | In de wijziging staan geen persoonsgegevens, sleutels of wachtwoorden. | Feit | Hoog | Geen persoonsgegevens |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Dit is een testbestand. Er valt voor een gebruiker niets te zien of te spelen, dus ik geef geen oordeel. | n.v.t. | n.v.t. |
| 2 | In `CHANGELOG.md` onder "Next" staat de Mixamo-fix (ware grootte, voxel volgt objectschaal) niet. Een gebruiker leest dat dus niet in de release-notes. | Eén regel van hooguit 5 toevoegen vanuit de kant van de gebruiker. | klein |

## Deel C: is het goed genoeg?
Niet van toepassing. Er is geen beeld, winkeltekst, spel of site die een klant als eerste ziet, dus geen blinde test en geen cijfers.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
1. Zet in de commentaarregel de naam van het keuringsbestand van 9 dec. Dan kan een volgende keurder de hashes tegen een keuring leggen.
2. Voeg de fix toe aan `CHANGELOG.md` onder "Next", vóór de uitgave.
3. Controleer in de run van `toets_zips.py` dat de hashes bij de zip passen. Dat kan ik uit de tekst niet halen.
4. Controleer of `architectuur.md` het gedrag van voxel en objectschaal noemt.

---
Automatische keurder, model `claude-sonnet-5-5`, 20133 tokens in, 2276 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
