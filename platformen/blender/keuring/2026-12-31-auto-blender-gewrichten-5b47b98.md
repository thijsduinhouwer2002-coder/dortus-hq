# Keuring blender-gewrichten Pro 1.2.35 (test), 31-12-2026, automatische keurder
Wat ik keurde: commits 18f415c..5b47b98 (laatste 5b47b983a), alleen de tekst van de wijziging; toetsen_meer_figuren.py was te groot en kreeg ik niet te zien
Akkoord: nee

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De afspraak vooraf (keuring/1.2.35) eist: 9 botten bij alle zeven Sketchfab-skeletten, minstens 5 van 7 slechte figuren met 5 of meer gewrichten, en geen goed figuur slechter. In de wijziging staat geen uitslag tegen die punten. | Feit | Hoog | Een uitslagbestand in keuring/1.2.35 met de aantallen per figuur, plus de groene run van toetsen_meer_figuren.py. |
| 2 | De botnaamlogica (`VOLGNUMMER`, `NUMMER_ACHTER`) heeft eigen unit tests: Unreal, Blender, Mixamo en knie/leg-namen met volgnummer. Een gewoon skelet blijft ongewijzigd. | Vermoeden | Midden | Groene run van `kern/tests/test_botnamen.py`. De tests lijken de nieuwe regels goed te dekken. |
| 3 | De naadvolgorde in `dicht_gaten` en de nieuwe `dun.dik_maken` zijn bedoeld tegen vliezen en sprieten. `dun.py` zit niet in de wijziging en `naden.py` toont de import van `dun` niet. | Vermoeden | Midden | Groene `toetsen_zoom.py` (nieuwe toets d: punt hooguit de dikte van het blad) en een controle dat `dun.dik_maken` bestaat. |
| 4 | De rig van de koper blijft na Figure from rig open staan (dijen 10 tot 20° naar buiten) en de melding noemt dat. Bij een fout of 0 gewrichten gaat alles terug (`herstel`, `alles_terug`). De logica lijkt consistent. | Vermoeden | Midden | De toetsen in `toetsen_meer_figuren.py` die de rig daarna vergelijken met de stand ervoor. |
| 5 | In `waaier.py` roept de nieuwe code `_plaat(vlak, ...)` aan en gebruikt `getal` ook als `hoek` kleiner is dan `SCHUIN_MIN`. Of `vlak` en `getal` daar altijd gezet zijn, staat niet in de diff. | Vermoeden | Laag | De schermtest van de gradenboog, en een blik op de eerste regels van `teken_een`. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | In `e2e/toets_zips.py` zijn de GEKEURD-hashes van `gesloten.py` en `waaier.py` aangepast, met als verwijzing "keuring/1.2.35". Die map bevat alleen een afspraak vooraf, geen keuring. | Feit | Hoog | Een toets mag niet worden aangepast om te slagen voordat de keuring er is. |
| 2 | Alleen de nieuwe unit test en de toets (d) in toetsen_zoom zijn toegevoegd. De andere toetsaanpassingen zijn de hernoeming `_gesloten` naar `_watertight`. Daar is niets versoepeld. | Feit | Hoog | Tests niet aangepast om te slagen: voldaan. |
| 3 | `rig.py` is veruit boven de 400 regels (hunks bij regel 1739 en hoger) en krijgt hier nog ruim 150 regels bij. | Feit | Hoog | Bestanden onder ±400 regels (al eerder overschreden, nu groter). |
| 4 | `architectuur.md` beschrijft benen_open, naden, terugval, heel_bereik en botten. De wijziging in `waaier.py` (donker vlak achter het getal) en de hernoeming naar `_watertight` met `basis_naam` staan er niet in. | Feit | Hoog | architectuur.md bijgewerkt. |
| 5 | Cijfers en bevindingen in architectuur.md en de code zijn gelabeld (GEZIEN, eigen meting). Geen persoonsgegevens of sleutels gezien. Alleen de zin "MakeHuman-koper" zonder naam. | Feit | Midden | Cijfers met GEZIEN/DERDEN/GOK, geen persoonsgegevens: voldaan. |
| 6 | `gesloten.py` en `waaier.py` zitten ook in de gratis kern. De opmerking in toets_zips zegt zelf dat gratis 0.1.16 een eigen keuring vraagt. | Feit | Hoog | Daan keurt uiterlijk (`Akkoord: ja` in ontwerp.md); het laatste ja is voor Pro 1.2.8. |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Het donkere vlak achter het getal van de gradenboog lost een echt leesprobleem op bij kleine hoeken (witte lijnen over een wit getal). Vermoeden, ik zag geen beeld. | Beeld bij 20° en bij 90° bekijken voor het opaciteit 0,86 goed voelt. | Klein |
| 2 | De knop draait de dijen van de koper zelf naar buiten en laat de rig zo staan. Dat is een grote verrassing in je eigen pose. | Eerst vragen, of een duidelijke knop "Reset legs" naast de melding naast Ctrl+Z. | Midden |
| 3 | De melding in de statusbalk wordt lang (kopie, krappe ellebogen, benen open, raakt eerder). | De regels als lijst in het paneel zetten, niet alles in één statusregel. | Midden |
| 4 | De regel "Touches another part at N°" onder een gewricht is eerlijk en bruikbaar. | Een kleine waarschuwingsicoon naast de regel in plaats van een leeg icoon. | Klein |

## Is het goed genoeg?
Niet te beoordelen uit tekst: geen beeld, geen blinde test, geen vergelijking met een concurrent. Ik geef daarom geen cijfers. Daan en Iris keuren beeld en gebruik. Voor een uitgave is een keuring door een agent nodig.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet**
1. Zet de uitslag tegen de afspraak vooraf in `keuring/1.2.35/` (aantal gewrichten per figuur, geen goed figuur slechter, groene runs in 4.2, 5.2 en 5.3). Zonder dat is de belofte "meer figuren bruikbaar" niet bevestigd, en `toetsen_meer_figuren.py` kon ik niet lezen.
2. Zet de nieuwe hashes in `toets_zips.py` pas nadat de keuring van 1.2.35 er is. Nu verwijst de toets naar een keuring die niet bestaat.

**Kan**
1. Splits `rig.py` (ver boven 400 regels), bijvoorbeeld de krappe-ellebogenronde en de dichte kopie naar eigen modules.
2. Vul `architectuur.md` aan met `waaier._plaat` en de naam `_watertight` (met terugval voor oude `_gesloten`).
3. Controleer `dun.dik_maken` en de variabelen `vlak` en `getal` in `waaier.py` (Deel A 3 en 5).
4. Overweeg een knop om de geopende benen weer terug te zetten (Deel C 2).
5. Daan keurt het uiterlijk van de gradenboog voor gratis 0.1.16 apart.

---
Automatische keurder, model `claude-sonnet-5-5`, 56678 tokens in, 7046 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
