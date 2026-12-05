# Keuring blender-gewrichten BOOTH Pro avatar-alinea 1.2.15, 05-12-2026, automatische keurder
Wat ik keurde: commit 1b8888ce5, bestand `producten/blender-gewrichten/winkel/plak-booth-pro-1215.md`
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid (hoog/midden/laag) | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | De wijziging doet wat de titel zegt. Het is een plakkaart met een vervangtekst en een controle achteraf: de oude zin over overgeslagen heupen weg, een nieuwe zin met 9 gewrichten en een bereik voor de heupen erin. | Feit | hoog | Het diff-bestand zelf. |
| 2 | "9 gewrichten, AvatarSample_D op 300 mm" past bij de changelog ("all 9 joints are placed ... AvatarSample_D at 300 mm"). | Feit | midden | Die changelog-regel staat onder "Next" van de gratis add-on. Voor Pro 1.2.15 zelf zie ik geen bewijs in wat ik kreeg. |
| 3 | "Beide heupen buigen 0 tot 60 graden" en "alleen vooruit zwaaien" kan ik nergens in de meegestuurde tekst terugvinden. | Vermoeden | midden | Een gemeten bereik in het testlog van 1.2.15, of de regel op https://dortus.com/ja/avatar/. |
| 4 | Dat de zin "letterlijk" van de Japanse avatarpagina komt en dat Daan ja zei (#908), kan ik niet nakijken. | Vermoeden | laag | Die pagina vergelijken met de nieuwe zin, en Daan #908 lezen. |
| 5 | De nieuwe zin noemt ook wat het gewricht niet kan (niet naar achteren of opzij). Dat is eerlijk en past bij de belofte van het ontwerp. | Feit | hoog | De tekst zelf. |
| 6 | "De zin over de rok erna blijft staan." Als die zin nog iets over overgeslagen heupen of een ander aantal gewrichten zegt, spreekt hij de nieuwe tekst tegen. | Vermoeden | laag | De volledige live BOOTH-tekst lezen met curl. |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Er is geen code of test gewijzigd, dus er is niets aangepast om te slagen. | Feit | hoog | Tests niet aangepast om te slagen |
| 2 | Het bestand is 11 regels. `architectuur.md` hoeft niet bij, want dit is alleen winkeltekst. | Feit | hoog | Bestanden onder ±400 regels, architectuur.md |
| 3 | Er staan geen persoonsgegevens, sleutels of wachtwoorden in. Het BOOTH-productnummer is openbaar. | Feit | hoog | Geen persoonsgegevens |
| 4 | De live-tekst is als GEZIEN gemarkeerd (curl 5 dec). De getallen in de nieuwe zin (60 graden, 300 mm, 9) hebben geen eigen label, ook niet GEZIEN of GOK. | Feit | midden | Cijfers met GEZIEN/DERDEN/GOK |
| 5 | De controle achteraf eist voor "0〜60度" minstens 1 keer. De tekst komt 2 keer voor, dus 2 keer is de juiste eis. | Feit | hoog | Controle zonder gat |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite (klein/midden/groot) |
|---|---|---|---|
| 1 | De nieuwe zin is concreet (9 gewrichten, 0 tot 60 graden) en noemt de beperking. Dat geeft vertrouwen. Ik lees Japans niet goed genoeg voor een oordeel over toon en grammatica. | Een Japanse lezer of Daan laten meelezen. | klein |
| 2 | De zin begint met "Version 1.2.15 で", dat is een technische opening. Een koper leest liever eerst wat hij ermee kan. | Beginnen met het resultaat ("alle 9 gewrichten met één klik") en het versienummer later. | klein |

## Is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | niet te geven | Het is alleen tekst en ik heb geen concurrentpagina ernaast gelegd. Beeld en winkelweergave beoordeel ik niet. |
| Zou ik het zelf kopen of bekijken op basis van dit? | niet te geven | Zie hierboven. De alinea is wel duidelijk over wat er wel en niet kan. |
| Zou Thijs er trots op zijn? | niet te geven | Dit is een kleine tekstcorrectie. De afwegingen van Daan (#895, #908) zijn niet mee gestuurd. |

Er zijn geen beelden en geen cijfers onder 8 gegeven, dus dit blokkeert het akkoord niet.

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet:** geen.

**Kan:**
- Vergelijk vóór het plakken het bereik 0 tot 60 graden met het testlog van Pro 1.2.15 (deel A, punt 3).
- Lees de rokzin op de live pagina mee om tegenspraak uit te sluiten (deel A, punt 6).
- Zet GEZIEN, DERDEN of GOK bij de getallen in de nieuwe zin (deel B, punt 4).
- Begin de zin met wat de koper krijgt in plaats van met het versienummer (deel C, punt 2).

---
Automatische keurder, model `claude-sonnet-5-5`, 18750 tokens in, 3849 tokens uit (GEZIEN in het antwoord van de API). Deze keurder leest alleen tekst; beeld en speelplezier keuren Daan en Iris nog steeds.
