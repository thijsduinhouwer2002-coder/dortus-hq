# Keuring blender-gewrichten Pro 1.2.41 (testversie), 02-01-2027, automatische keurder
Wat ik keurde: commits 33c8b32..953a7ec (953a7ec5d), bestanden `nek_taille.py`, `maak_zip.sh` en `keuring/1.2.41/keuring.md`
Akkoord: nee

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Commit belooft: hals boven een lange snuit goed vinden. De nieuwe eis "boven de hals minstens 1,15 keer zo dik" in `nek_taille.py` past daarbij. | Feit (uit de code) | hoog | Een Wendigo-proef die in deze wijziging staat en groen is. |
| 2 | Of de eis het goed doet, volgt niet uit de tekst. Op figuren met een smal hoofd kan de eis een goede hals afkeuren, en dan levert dat geen neksnede meer op. | Vermoeden | midden | Een toets op een paar andere figuren (pop, smal hoofd, skelet) met dezelfde uitkomst als vóór de wijziging. |
| 3 | De strengere hoofdcontrole (smalle én brede kant, alleen boven het nekbot) weigert vaker. Dat is veilig, maar de kans is groot dat er minder neksneden komen. | Vermoeden | midden | Aantallen per figuur vóór en na in de toetsen. |
| 4 | `keuring.md` noemt `heup_schuin.py`, `los_vast.py`, `geheugen.py` en de weigering van een arm met hoofdstuk. Die staan niet in deze wijziging. | Feit | hoog | Een verwijzing naar de commits waar ze wel in zitten, of een uitleg waarom ze hier genoemd worden. |
| 5 | `keuring.md` zegt dat de score van ronde 3 "na de meting" komt, maar die staat er niet. Het stuk is dus niet af. | Feit | hoog | De ingevulde score of de regel weghalen. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen toetsbestand in de wijziging, ook niet `e2e/toetsen_nek_taille.py`, terwijl het gedrag van `taille()` verandert. | Feit | hoog | Nieuw gedrag wordt getoetst. |
| 2 | `keuring.md` zegt dat in `toetsen_rig_armen.py` de oude eis "met de nieuwe heupen uit" draait en dat er een eis bij kwam met de heupen aan. Die wijziging staat niet in de diff, dus ik kan niet nagaan of de test is aangepast om te slagen. | Vermoeden | midden | Tests niet aanpassen om te slagen. |
| 3 | De versie 1.2.41 uit de commitnaam staat niet in de gewijzigde bestanden (geen manifest). Ook `architectuur.md` is niet bijgewerkt. | Vermoeden | midden | architectuur.md bijgewerkt. |
| 4 | "Alle acht 0 fout in 5.3.0" is alleen de bewering van de bouwer, zonder run of log. | Vermoeden | hoog | Cijfers met GEZIEN, DERDEN of GOK. |
| 5 | Regel met nakomende spatie in `nek_taille.py` (`... for r in hoofd) `). Dat is alleen stijl. | Feit | hoog | Klein, geen regelbreuk. |
| 6 | Geen persoonsgegevens of sleutels gezien. `nek_taille.py` blijft ruim onder 400 regels voor zover te zien. | Feit | midden | Persoonsgegevens, bestandsgrootte. |
| 7 | `maak_zip.sh`: `.pytest_cache` gaat nu ook uit de zip, in de betaalde en de directe build. Dit klopt met de commitboodschap. | Feit | hoog | Geen regelbreuk. |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Er is niets te zien of te spelen, dus ik oordeel niet over plezier. Voor de gebruiker is het gevolg wel dat een figuur met een lange snuit of een groot hoofd een nekgewricht krijgt op een plek die logisch voelt. | Een beeld vóór en na van de neksnede op Wendigo en een paar andere figuren bij de keuring zetten. | klein |
| 2 | Bij een weigering zonder uitleg voelt het stroef. | Een korte melding in het paneel als de nek niet gevonden wordt, met de reden. | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | niet te keuren | Geen beeld of scherm in de wijziging. Dit is intern rekenwerk aan een testversie, niet iets wat een klant als eerste ziet. |
| Zou ik het zelf kopen of bekijken op basis van dit? | niet te keuren | Geen winkelbeeld of tekst in de wijziging. |
| Zou Thijs er trots op zijn? | niet te keuren | Daan of Iris moeten de neksneden zien. |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet**
1. Voeg een toets toe of laat zien dat `e2e/toetsen_nek_taille.py` de nieuwe eis dekt, met het Wendigo-geval en minstens twee figuren waar de neksnede gelijk moet blijven.
2. `keuring.md` beschrijft werk (heup_schuin, los_vast, geheugen, arm met hoofdstuk, aangepaste rig_armen-toets) dat niet in deze wijziging zit. Laat zien waar het staat, of haal het uit dit stuk. Toon daarbij de wijziging in `toetsen_rig_armen.py`, zodat duidelijk is dat de test niet is aangepast om te slagen.

**Kan**
- Vul de score van ronde 3 in of haal de zin weg.
- Zet GEZIEN, DERDEN of GOK bij de testuitslagen en verwijs naar een run.
- Werk `architectuur.md` en het manifest bij zodra de versie echt wordt uitgebracht.
- Haal de nakomende spatie in `nek_taille.py` weg.
- Draai de grote test in 4.2 en 5.2 voordat de zip wordt uitgebracht. Dat staat nu als "nog niet gedaan".

---
Automatische keurder, model `claude-sonnet-5-5`, 21704 tokens in, 3999 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
