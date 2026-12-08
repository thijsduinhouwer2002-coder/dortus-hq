# Keuring Click Cuts 1.1.20 dunne wanden (pennen in binnenblokjes), 2026-12-08, keurder (agent)
Wat ik keurde: tak `clickcuts-dunne-wanden`, commit 08c612f7 (binnenblok.py, splitsen.py, verbind_3d.py, eigenschappen.py, paneel.py, in_een_klik.py, e2e/toetsen_naven.py, kijken/naven_3mm.png en naven_2mm.png, CHANGELOG, architectuur.md)
Akkoord: nee (één moet-punt: test_kern staat rood; de rest is goed)

Zelf gedraaid in Blender 4.2.23 (Exact solver), zip gebouwd uit deze commit:
- `e2e/toetsen_naven.py`: 98 keer OK, 0 FOUT. Helm 3 en 2 mm: 4 stukken, 2 pennen per snijvlak, 8 pennen, uitslag "8 pins (8 in inner bosses), 0.20 mm clearance", met het vinkje uit 0 gaten.
- Eigen script (scratchpad `keur_naven/eigen.py`): buis uit test_kern aan en uit, Suzanne aan en uit, helm met magneten, smalle buizen (R10 en R6 met 2 mm wand), platgedrukte helm (holte laag), één klik op de helm.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Alleen waar de planner geen pen kwijt kan: `vul_aan` werkt alleen op eilanden zonder pen. Suzanne (dik) met vinkje aan en uit: zelfde 8 gaten op dezelfde plek, zelfde aantal punten per stuk, 0 blokjes. Dikke delen precies als nu. | Feit (gedraaid) | hoog | |
| A2 | Vinkje standaard aan (`naven` default True), in stap 3 onder de pen-instellingen; uitslagregel "8 pins (8 in inner bosses)" in Split en in one-click. | Feit | hoog | |
| A3 | Elk stuk waterdicht, groen en op het bed, op helm 3 en 2 mm, buis, smalle buizen en one-click. | Feit (gedraaid) | hoog | |
| A4 | Boss niet buiten de buitenkant: helm r max 110,000; buis 60 mm r max 30,000; smalle buis R6 r max 6,00. Ook bij sterke kromming (R6) steekt niets door de buitenkant. | Feit (gedraaid) | hoog | |
| A5 | Speling 0,195 tot 0,22: elk gat gemeten in toetsen_naven, allemaal binnen. | Feit | hoog | |
| A6 | Tegenoverliggende wand: de platgedrukte helm (holte een paar mm) krijgt geen blokjes, gewoon de oude melding; geen stuk dat aan de overkant vastgroeit. De controle is wel één straal vanaf één punt (`vrij_in`), geen 3D-toets van het hele blokje tegen de rest van het model. | Feit (gedraaid) en vermoeden voor rare vormen (riem of binnendetail in een helm) | midden | Helm met een losse binnenrand of riem op 3 mm van de wand splitsen |
| A7 | Smalle holte: buis R6 met 2 mm wand (holte 8 mm): één blokje dat tot 0,09 mm van de as komt, het blokje vult zo driekwart van de doorsnede. Raakt de overkant niet en is waterdicht, maar een buis voor een kabel of led is dan dicht. | Feit (gedraaid) | hoog | |
| A8 | Magneten: geen blokjes (`soort != "magneet"`), helm met magneten geeft 0 gaten en de oude melding "too small for a magnet". Geen fout, maar nergens gezegd dat blokjes alleen voor pennen zijn. | Feit (gedraaid) | hoog | |
| A9 | One-click (`split_to_fit`) op de helm: 4 stukken, deelnummers 1 tot 4, 16 gaten met blokje, uitslag noemt de blokjes. | Feit (gedraaid) | hoog | |
| A10 | Oude stap test_kern "buis: geen pennen" faalt nu (buis krijgt 2 pennen in blokjes). Oordeel: dit is een **gewenste wijziging van de belofte**, geen fout. De buis is 60 mm met 2 mm wand, open aan beide kanten, holte 56 mm: blokjes steken 5,6 mm naar binnen (r min 22,4 van 28), waterdicht, groen, buitenkant onaangeroerd. Dat is precies de helmgeval. Maar de bouwer heeft de toets laten falen in plaats van hem bewust te herschrijven: de suite staat rood. Zie moet M1. | Feit (gedraaid) | hoog | |
| A11 | De eerste stap "melding too small for a pin" slaagt nog toevallig, omdat de nieuwe melding "wall too thin, too small for a pin in the wall: 2 pins in inner bosses" die woorden bevat. De melding zegt "te klein voor een pen" terwijl er wel pennen zijn: verwarrend voor de koper. | Feit | hoog | |
| A12 | Union niet waterdicht: Split opnieuw zonder blokjes met melding (`_zonder_naven`). Niet getoetst (geen model dat dit uitlokt). | Vermoeden dat het werkt | midden | Een toets die `met_naven` laat falen |
| A13 | CHANGELOG belooft "2 to 6 mm"; getoetst zijn 2 en 3 mm. 4 en 5 mm niet gezien. | Feit | hoog | Helm 4 en 5 mm in toetsen_naven |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Bestaande test niet aangepast om te slagen (goed), maar hij is ook niet bewust herschreven: test_kern faalt nu. Een rode suite uitbrengen kan niet. | Feit | hoog | tests |
| B2 | binnenblok.py 251 regels, verbind_3d.py 190. splitsen.py ging van 451 naar 475: stond al boven ±400, nu verder. | Feit | hoog | ±400 regels |
| B3 | architectuur.md en CHANGELOG bijgewerkt, duidelijk en volledig (ook waarom geen lip). | Feit | hoog | architectuur |
| B4 | Nieuwe teksten (vinkje, tooltip, uitslag " ({} in inner bosses)", melding, "Inner bosses left out") staan niet in `vertaal.py` JA: Japanse kopers (BOOTH) zien hier Engels tussen Japans. | Feit | hoog | kwaliteit |
| B5 | Geen persoonsgegevens, geen cijfers zonder bron. | Feit | hoog | |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Grote winst: een cosplayhelm of masker ging van 0 naar 8 pennen, helemaal vanzelf, buitenkant gaaf. Dit is een echt verkoopargument. | Een winkelbeeld en een korte clip "helm 3 mm, 8 pennen in blokjes" (na keuring Daan/Lotte) | midden |
| C2 | Een geslaagde plaatsing telt als "note" en maakt de melding onderaan een WARNING ("8 notes in the panel"). De koper denkt dat er iets mis is. | Blokjes-melding als info tonen, niet als waarschuwing tellen | klein |
| C3 | Smalle buis wordt bijna dichtgezet (A7). | Een grens: geen blokje als het meer dan ongeveer de helft van de holte inneemt, of een melding "inner boss fills most of the hollow" | klein |
| C4 | Beelden naven_3mm/2mm zijn duidelijk als testbeeld (blokje met gat, half op elk stuk), niet als winkelbeeld: kaal, één kleur, uitsnede. | Voor de winkel een beeld met twee stukken uit elkaar en een pen ertussen | midden |

## Deel C: is het goed genoeg?
| Vraag | Cijfer | Waarom |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 | Een blokje met gat, half op elk stuk, netjes waterdicht. Bekende splitters (Meshmixer, LuBan, Puzzlecut) zetten bij dunne schalen geen pennen; dit doet het vanzelf. Beelden zijn testbeelden, geen winkelbeeld (geen hoofdbeeld, dus geen blinde test nodig). |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | Ja voor helmen en pantser, het lost een echte klacht op. |
| Zou Thijs er trots op zijn? | 8 | Ja, zodra de suite weer groen is en de melding niet meer "too small for a pin" zegt. |

## Moet (blokkeert akkoord)
- M1. test_kern groen maken door de buisstap **bewust te herschrijven met reden** (de belofte is veranderd, de oude toets is niet fout geraakt door een bug): `te_klein` splitst de buis met `naven = False` en toetst daar de oude belofte (melding "too small for a pin", geen pennen); daarnaast een stap met het vinkje aan: 2 pennen in blokjes, buitenkant r max 30, waterdicht. Reden in een regel commentaar en in architectuur.md bij test_kern. Daarna de hele test_kern draaien en de uitslag noemen.

## Kan (mag later, liefst in dezelfde release)
- K1. Melding bij blokjes niet "too small for a pin" laten zeggen, maar bv. "thin wall: 2 pins in inner bosses"; en niet als waarschuwing tellen (C2). Let op: dan klopt ook de herschreven buistoets niet meer op die woorden, dus samen doen.
- K2. JA-vertalingen voor de 5 nieuwe teksten in vertaal.py.
- K3. Grens voor smalle holtes (C3), met een toets op buis R6/2 mm.
- K4. In tooltip of CHANGELOG zeggen: alleen bij pennen, niet bij magneten.
- K5. Helm 4 en 5 mm in toetsen_naven, of "2 to 6 mm" in de CHANGELOG terugbrengen tot wat getoetst is.
- K6. 3D-toets van het hele blokje tegen de rest van het model in plaats van één straal (A6).
- K7. splitsen.py (475) bij de volgende wijziging opsplitsen; `_zonder_naven` en het blokjesdeel kunnen naar binnenblok.py.
- K8. Een toets voor het pad "Union niet waterdicht" (A12).

## Nakeuring 8 dec
Keurder: aparte keurder, commit 92db68a6, log kern2.log (KLAAR 0 FOUT []). **Akkoord ja.**
- M1 opgelost: `te_klein` bewust herschreven met reden in commentaar en architectuur.md; vinkje uit toetst de oude belofte ongewijzigd ("too small for a pin", geen pennen, past en waterdicht), vinkje aan toetst 2 pennen en `sj_naven` 2, melding zonder "too small", per stuk past, waterdicht en r max 30,01. Niet versoepeld. Toetsnamen in het log passen precies bij de stappen (r max 30.000 gemeten).
- K1 opgelost: melding is nu "Cut 1-2: thin wall: 2 pins in inner bosses"; `is_info` haalt hem uit de telling in de operator (geen WARNING, geen "notes in the panel") en uit `noten_regel`. De echte notes (zoals "no room for the number") tellen nog.
- K4 opgelost: tooltip zegt "Pins only, not magnets", CHANGELOG zegt dat magneten bij een dunne wand nog de lijm-melding krijgen (klopt met A8).
- K5 opgelost: CHANGELOG en tooltip zeggen nu "2 and 3 mm" getoetst in plaats van "2 to 6 mm".
- Blijft open (niet blokkerend): K2 (JA-vertalingen, ook voor de nieuwe melding), K3, K6, K7, K8.
