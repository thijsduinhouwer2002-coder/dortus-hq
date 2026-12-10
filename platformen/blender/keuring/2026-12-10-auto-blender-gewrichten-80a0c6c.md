# Keuring blender-gewrichten plakkaart Pro 1.2.21, 10-12-2026, automatische keurder
Wat ik keurde: commits f397134..80a0c6c (80a0c6ce0): architectuur.md, winkel/blendkit-zip.sh, winkel/plak-1.2.20.md, winkel/plak-1.2.21.md
Akkoord: ja

Het is alleen documentatie en een bouwscript, geen add-on-code. Akkoord geldt dus voor deze commit, niet voor het plakken in de winkels. Dat blokkeert de plakkaart zelf tot er een ja op staat.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De hashes en de versie in `blendkit-zip.sh` (f397134c, 1.2.21, 2240b1b1, 385ff0b1) komen overeen met architectuur.md en de plakkaart. | Feit | hoog | Staat in de drie bestanden van de diff. |
| 2 | Dat het script echt "GELIJK" geeft op f397134c kan ik niet nagaan. | Vermoeden | midden | `bash blendkit-zip.sh uit.zip` draaien en de laatste regel lezen. |
| 3 | De winkelzinnen over de gebogen elleboog en de knie-as passen bij de bronnen in de kaart (toets mens_buig, toets knie_achter, run 48441400477 groen in 4.2, 5.2 en 5.3). | Vermoeden | midden | De run en de logs d121_knie_* openen. Ik zie alleen de verwijzingen. |
| 4 | De kaart zegt eerlijk wat er niet beweerd mag worden: geen "print tested", de terugval in 4.2 en de elleboog alleen op MakeHuman getest. Dat past bij het ontwerp, want een echte print is daar nog niet bewezen. | Feit | hoog | Staat in de kaart. |
| 5 | De kaart bevat de afkeuring door een aparte keurder (bec274f5, "nee"). Een nieuwe keuring van de reparatie in 685b7854 staat er niet bij, alleen groene toetsen. | Feit | hoog | Een keuring van 685b7854 of f397134c met "Akkoord: ja". |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | architectuur.md is bijgewerkt met 1.2.20 en 1.2.21 (code, inhoud-hash, Blendkit-hash, plakkaart). | Feit | hoog | architectuur.md bijwerken |
| 2 | De bijgewerkte regel in architectuur.md is één enorme alinea, en het hele bestand heeft zulke regels. Of het onder ±400 regels blijft, zie ik niet. | Vermoeden | laag | Bestanden onder ±400 regels |
| 3 | Er zijn geen tests aangepast. | Feit | hoog | Tests niet aanpassen om te slagen |
| 4 | De cijfers in de kaart hebben een label: GEZIEN, GOK voor het verkoopeffect, bij 37 tot 53 procent staan de runs en logs erbij. | Feit | hoog | GEZIEN/DERDEN/GOK |
| 5 | plak-1.2.21.md bevat een lokaal pad met een voornaam en gebruikersnaam (`C:\Users\...\Projects\dortus-uitgaven\`). Het is geen wachtwoord of sleutel, maar het is wel een persoonlijk pad. | Feit | hoog | Geen persoonsgegevens |
| 6 | Geen AI-beeld of -geluid, geen sleutels, geen spelerstekst. | Feit | midden | Regels Steam en Hats |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | De winkeltekst noemt wat de koper merkt (elleboog in rustpose, minder weggesneden bij de knie, dikkere wand). De Gumroad-tekst is duidelijk. | Niets nodig. | klein |
| 2 | "Tested in Blender 4.2, 5.2 and 5.3" staat zonder voorbehoud in de winkeltekst, terwijl de knie-as in 4.2 kan terugvallen. | Zet er "in 4.2 sometimes falls back to the old axis" bij, of laat "4.2" bij de knie weg. | klein |
| 3 | De winkelplaatjes en de blinde test ontbreken in deze wijziging. | Voor het plakken een voor-en-na-beeld van de knie laten keuren. | midden |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | niet te geven | Er is alleen tekst, geen beeld, en ik kan niet naast een concurrent leggen wat de koper ziet. Dit moet vóór het plakken gebeuren. |
| Zou ik het zelf kopen of bekijken op basis van dit? | niet te geven | Zie hierboven. |
| Zou Thijs er trots op zijn? | niet te geven | Zie hierboven. |

Er is geen klantbeeld in deze commit en er wordt niets live gezet. De plakkaart eist zelf een ja en een ja van Thijs. De cijfers horen bij die stap.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
1. Vóór het plakken: laat de reparatie in 685b7854 (en de definitieve code f397134c) opnieuw keuren door een aparte keurder. Nu staat daar alleen een "nee" en daarna groene toetsen.
2. Zet in de winkeltekst een voorbehoud bij de terugval van de knie in 4.2.
3. Haal het lokale pad met gebruikersnaam uit plak-1.2.21.md en noem alleen de mapnaam.
4. plak-1.2.19.md staat op een tak buiten main (`place-hinge-weigert`). Voeg hem samen of kopieer de nodige stappen in de nieuwe kaart.
5. Splits de lange regels in architectuur.md per versie op, zodat het bestand leesbaar blijft.
6. Draai `blendkit-zip.sh` één keer en noteer de uitslag "GELIJK" (nu vermoeden).

---
Automatische keurder, model `claude-sonnet-5-5`, 30747 tokens in, 5009 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
