# Keuring beeldje bij de kitdienst (maak_beeldje, #1188), 08-12-2026, automatische keurder
Wat ik keurde: commit c497f1f6c (producten/blender-gewrichten: levering/maak_beeldje.sh en .py, architectuur.md, KAART.md, proeven/1188-beeldje/*.json; de twee jpg's zijn niet meegestuurd)
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De opdracht (KAART en architectuur) is: .vrm, hoogte en stand of wave leveren één dicht beeldje met zip, stl, jpg en README. Script en .sh doen dat in de tekst, met een foutcontrole op "KLAAR" in het log. | Feit | hoog | Een nieuwe run op een ander .vrm dan AvatarSample_D. |
| 2 | Beide uitslagen zeggen `gesloten: true`, geen fouten, 24 s, maten 77 x 49 x 206 mm (stand) en 80 x 53 x 226 mm (wave). Dat past bij de beweringen in KAART. | Feit | hoog | Niets, de cijfers staan in de json. |
| 3 | De bewering "1 deel" staat in KAART en architectuur, maar niet in `uitslag_*.json`. Daar staat alleen `gesloten`, `genus` en `delen_mee: ["Body"]`. Dat laatste is het aantal samengevoegde meshes, niet het aantal losse stukken. | Vermoeden | midden | Een veld `aantal_losse_delen` in de uitslag, of een telling van losse stukken in het log. |
| 4 | `genus` is 46 (stand) en 43 (wave): er zitten dus tientallen gaten door de wand. Dat is gedeeltelijk te verwachten bij haar en kleren, maar #1163 liet zien dat zulke "venstertjes" een fout kunnen zijn. Hier is niets over gezegd. | Vermoeden | laag | Een beeld van het beeldje van dichtbij, of een vergelijking met het genus van het lichaam alleen. |
| 5 | De houding wordt per bot gezocht: drie assen, twee richtingen, de hoogste of laagste hand. Bij de onderarm laat een draai om de botas de hand-z gelijk, dus kiezen valt dan op een gelijke stand. De uitkomst hangt af van de import. | Vermoeden | midden | Een run op een tweede VRoid-avatar met de jpg erbij. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | `architectuur.md` en `KAART.md` zijn bijgewerkt, ook met een leerpunt (pip bpy zonder binary). | Feit | hoog | architectuur.md bijgewerkt |
| 2 | `maak_beeldje.py` is 234 regels en het .sh 30 regels. De proefbestanden zijn klein. | Feit | hoog | Bestanden onder ±400 regels |
| 3 | Er staan geen klantbestanden of persoonsgegevens in de wijziging. Het testfiguur is het CC0-AvatarSample_D, en de .sh zegt dat de uitmap buiten de repo moet. | Feit | midden | Geen persoonsgegevens |
| 4 | Cijfers staan met GEZIEN en de proefmap als bron. "Niet geprint" staat er eerlijk bij. | Feit | hoog | Cijfers met GEZIEN, DERDEN of GOK |
| 5 | Er is geen test voor het nieuwe script in de wijziging. Een eerdere tekst verwijst naar `e2e/toetsen_beeldje.py` met een andere armhoek (100 graden). Of die test nog klopt weet ik niet. | Vermoeden | midden | Tests niet aangepast om te slagen: laat de e2e-run zien |
| 6 | In `maak_beeldje.sh` draait de pipe met `tee` onder `set -e` en `pipefail`. Crasht python, dan stopt het script direct. De nette melding "MISLUKT" en het bewaren van `uitslag.json` worden dan niet bereikt. | Feit | hoog | Geen regel, wel een foutafhandeling die niet werkt |
| 7 | De commentaren bij `ARM_OMHOOG` en `ELLEBOOG` spreken elkaar tegen: eerst "onderarm 90 graden", dan 45. | Feit | hoog | Geen regel, wel leesbaarheid |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Ik zie de jpg's niet. Of de pose er natuurlijk uitziet (wave met onderarm 45 graden, stand met armen 20 graden van het lijf) kan ik niet zeggen. | Daan of Iris bekijkt beide jpg's naast het voorbeeld van een concurrent voordat /avatar/ het beeldje belooft. | klein |
| 2 | Er zijn maar twee houdingen, en bij stand hangen de armen stijf. Dat voelt na een paar kopers voorspelbaar. | Een derde houding aanbieden (bijvoorbeeld een lichte buiging van het hoofd of een hand op de heup). | midden |
| 3 | De README geeft printadvies (tree supports, hars, magneet 6 x 3 mm) dat niemand getest heeft. Een koper die mislukt print, geeft daar de schuld aan de dienst. | Eerst één echte print van het beeldje, daarna pas de advieszinnen in de README laten staan. | midden |
| 4 | De jpg is een Workbench-render met één effen kleur. Dat toont de vorm, maar niet de kleuren van de avatar, de reden dat iemand zijn eigen karakter wil. | De render kleuren met de eigen texturen, of een tweede beeld met kleur. | midden |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | geen cijfer | Beelden niet gezien en geen vergelijking met een concurrent mogelijk. |
| Zou ik het zelf kopen of bekijken op basis van dit? | geen cijfer | Zie hierboven. |
| Zou Thijs er trots op zijn? | geen cijfer | Zie hierboven. |

Dit is geen hoofdbeeld, omslag of thumbnail. Zonder cijfers is het akkoord daarom niet automatisch nee, maar Daan of Iris moet de jpg's zien voor de belofte op /avatar/ live gaat.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Zet het aantal losse delen in `uitslag_*.json` en toon het in het log, zodat "1 deel" bewezen is.
- Zorg dat `maak_beeldje.sh` ook bij een crash van python netjes meldt en `uitslag.json` bewaart.
- Controleer het genus (43 tot 46) bij het beeld van dichtbij, om te zien of het echte venstertjes zijn.
- Laat zien dat de bestaande e2e-test voor het beeldje nog slaagt met de nieuwe armhoeken.
- Print het beeldje eenmaal voor de belofte "elke kit krijgt er een beeldje bij" live gaat, en haal het printadvies uit de README als de print tegenvalt.
- Corrigeer de tegenstrijdige commentaren bij `ARM_OMHOOG` en `ELLEBOOG`.

---
Automatische keurder, model `claude-sonnet-5-5`, 30180 tokens in, 6360 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
