# Keuring Split Pro: nummers op beide snijvlakken, 8 dec 2026 22:55, keurder (agent, niet de bouwer)
Wat ik keurde: repo dortus, tak `splitpro-plus`, commit cee4bd3 (tools/split/knip.js, app.js, 4 index.html); tests `test/pro-labels.mjs` en `test/pro-labels-pagina.mjs`; beelden `kijken/labels-snijvlakken.png`, `labels-vak-1366.png`, `labels-pagina-390.png`; tekst `splitpro-plus-tekst.md`, onderzoek `splitpro-plus-onderzoek.md`.
Akkoord: nee (één tekstpunt en één zichtbaarheidspunt, allebei klein; de geometrie is in orde)

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Beide tests zelf gedraaid: `pro-labels.mjs` 15 van 15 OK (staaf, zwaard met pennen, met magneten, met magneten plus plat: 4 labels voor 4 verbindingen, alles waterdicht); `pro-labels-pagina.mjs` alles OK op 1366 en 390, "4 of 4 joints labelled", geen consolefouten. | Feit (GEZIEN, log) | hoog | |
| A2 | Niet gespiegeld: `toZ` is een cyclische draaiing (geen spiegeling). Onderdeel (vlak kijkt naar +Z) krijgt de tekst gewoon, bovendeel gespiegeld om de eigen as; van buiten bekeken lezen beide goed. Test toetst dat met het oppervlak van de "2" (L 29,9 > 10,2; H 23,8 > 16,4). In het beeld zijn de "2"-en op piece_01 en piece_02 echte 2-en (halve balk linksboven en rechtsonder, een gespiegelde 2 zou een 5 zijn) en loopt de leesrichting tegengesteld, zoals hoort bij twee vlakken die tegen elkaar liggen. | Feit (code, test, beeld) | hoog | |
| A3 | De kwartslag (`turn`) is een echte draaiing (x,y naar -y,x), dus ook gedraaide labels zijn niet gespiegeld. Alleen de rechte stand wordt door de test getoetst; de gedraaide stand zie ik alleen in het beeld (blad: 2-3, 3-4, 4-5 kloppen). | Feit (code), beeld | midden | een test met een smal vlak die de "2" ook in gedraaide stand toetst |
| A4 | Raakt geen pen- of magneetgat: de vrije plek is de doorsnede van 4 sneden (0,1 en 0,7 mm aan beide kanten), dus elk gat in een van beide delen telt mee; daaromheen 0,8 mm rand, rasterstap 1 mm (fout aan een rond gat hooguit ±0,06 mm, ruim binnen die rand). Test: overlap 0,00 mm2 met 0,5 mm marge. Beeld blad: ±1,2 mm tussen D-gat en label. | Feit | hoog | |
| A5 | Waterdicht: Manifold-verschil, status NoError op alle delen. Zelf extra gedraaid (`scratchpad/nm/keur-extra.mjs`): blok 300 mm op bed 120 = 27 delen, 45 verbindingen, 45 labels (ook tweecijferig, zoals 10-11), alles waterdicht, 4,3 s; met magneten 10 x 3 mm idem, 2,7 s. | Feit (GEZIEN) | hoog | |
| A6 | Kleine vlakken: staafje 6 x 6 en 10 x 10 mm geven 1 pen, 0 labels en de melding "A cut face was too small ... no engraved number", geen crash, delen waterdicht. Een buis met 2 mm wand of een plaat van 3 mm krijgt geen verbinding en dus ook geen label (dat was al zo). Kleinste label 3,5 mm hoog met streep 0,8 mm: een vlak smaller dan ±10 mm met een pen in het midden krijgt dus nooit een nummer. | Feit (GEZIEN) | hoog | |
| A7 | **De tekst belooft "the page and the README tell you which" (welk vlak geen label kreeg). Dat doen ze niet**: de pagina zegt "3 of 4 joints labelled" en een algemene zin, de README zegt "A face too small for a label has none". Niemand noemt de verbinding (bijv. 3-4). | Feit (code app.js r. 356, knip.js engraveJoint-lus) | hoog | |
| A8 | Nummers kloppen met bestandsnamen: label = `newNo + 1`, bestanden heten `piece_` + (i + 1) in dezelfde volgorde. | Feit | hoog | |
| A9 | Met "plat leggen" komt het snijvlak vaak op het bed: dan staat de gravering onderop. Strepen van 0,8 mm kunnen door de eerste laag (elephant foot) dichtlopen. Niet geprint, dus onbekend. De tekst vangt dit eerlijk op ("print two small parts first and check that ... the numbers come out"). | Vermoeden | midden | één printje van een plat gelegd deel |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Tests niet aangepast om te slagen; het zijn nieuwe tests. | Feit | hoog | tests |
| B2 | knip.js is nu 577 regels, boven de ±400. Was al groot; deze commit voegt er 85 aan toe. Het labelstuk (±70 regels) kan los in een eigen bestand. | Feit | hoog | bestanden onder ±400 regels |
| B3 | Geen beweringen over printen, geen "not print tested"; "Niet getest: geprint" staat alleen intern. Klanttekst zegt "print two small parts first and check". | Feit | hoog | eerlijk |
| B4 | Cijfers in de interne tekst gemerkt (GEZIEN 8 dec); onderzoek gebruikt GEZIEN/DERDEN/GOK met links. Klanttekst bevat alleen productmaten (0,6 mm in README) die uit de code komen. | Feit | hoog | GEZIEN/DERDEN/GOK |
| B5 | Geen gedachtestreepjes (gezocht in tekst, onderzoek en commit), geen persoonsgegevens; `check.py`: "Controle openbare repo: OK". | Feit | hoog | regels 2 en 8 |
| B6 | Engels helder en kort. Kleinigheid: "Split Pro unlocks three extras in the free STL splitter on dortus.com/tools/split/" mag een link zijn. | Feit | midden | |
| B7 | architectuur.md niet gezien in deze commit (de tool woont in repo dortus). | Vermoeden | laag | architectuur bijwerken |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | De koper ziet de nummers nergens: niet in de 3D-voorvertoning (alleen bolletjes met deelnummers), niet op Gumroad. Hij moet de STL in de slicer openen en het vlak omdraaien om te zien wat hij kocht. | Eén beeld van een gegraveerd snijvlak (render of het bestaande vlakkenbeeld, netjes) in het Pro-vak en op Gumroad; of de labels zichtbaar in de voorvertoning | klein tot midden |
| C2 | Gratis gebruikers zien in hun README nog "Want part numbers engraved on the cut faces, magnets and your own cut lines? Click Cuts" en op de pagina de kaart "Part numbers engraved ... In Click Cuts" (alleen weg als het Pro-vak zichtbaar is). Precies het moment om Split Pro ($19, zelfde tool) te noemen. | README-regel en kaart laten wijzen naar Split Pro met eigen utm | klein |
| C3 | Zevensegment-cijfers op een smal vlak staan een kwartslag gedraaid; zonder richtingteken kun je ze ondersteboven lezen ("1-6" wordt dan "9-1"). Door de vaste volgorde laag-hoog is het meestal te raden, maar niet altijd fijn. | Een puntje of streepje onder het label als "onderkant" | klein |
| C4 | Vlakken onder ±10 mm met een pen krijgen nooit een nummer; juist kleine figuren (armen, benen) hebben dat. | Kleiner label (3 mm) of label naast de pen proberen voor je opgeeft | midden |

## Deel C: is het goed genoeg?
| Vraag | Cijfer | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 7 | Techniek is netjes (labels netjes uit de buurt van gaten, gedraaid waar nodig, waterdicht). Maar de klant ziet het niet voor hij koopt of zelfs na het knippen (C1). Split3MF "Fit to printer" noemt "Number both cut faces" ook als Pro-optie (GEZIEN door bouwer 8 dec, split3mf.com/fit-to-printer); wij hebben het daar ongeveer gelijk mee, niet erboven. |
| Zou ik het zelf kopen op basis van dit? | 8 | Magneetgaten plus nummers plus plat leggen voor $19 eenmalig, alles in de browser: dat is het eerste pakket dat de gratis slicers niet hebben. Nummers zijn nuttig bij 5+ delen. |
| Zou Thijs er trots op zijn? | 8 | Werkt in één keer op een echt model en op 27 delen, eerlijk over kleine vlakken. |

Een 7, dus volgens de lat Akkoord: nee tot C1 is opgelost.

## Moet (blokkeert akkoord)
1. **Tekst A7:** "the page and the README tell you which" klopt niet. Of de pagina en README noemen de verbinding zonder nummer (bijv. "Joint 3-4 has no number: its cut face is too small"), of de Gumroad-zin wordt "the page and the README tell you how many".
2. **Zichtbaar maken (C1):** de koper moet het gegraveerde vlak kunnen zien voor hij koopt: één echt beeld (render van de tool-uitvoer, geen AI, niet als print voorgesteld) in het Pro-vak en op Gumroad. Hoofdbeeld van Gumroad blijft voor Daan of Lotte en de blinde test.

## Kan (mag later)
- C2: gratis README en kaart naar Split Pro laten wijzen.
- A3: test die ook een gedraaid label op spiegeling toetst, en een test voor het kleine-vlak-pad (zoals mijn staafje 10 x 10: 0 labels, melding, geen crash).
- C3 richtingteken, C4 kleiner label.
- B2: labelcode naar een eigen bestand, knip.js weer richting 400 regels.
- A9: één testprint van een plat gelegd deel door Thijs of een gebruiker, als bewijs.

## Nakeuring, 8 dec 2026 23:10, zelfde keurder (alleen de twee moet-punten)
Wat ik keurde: repo dortus, tak `splitpro-plus`, commit e2e17af; `test/pro-labels.mjs`; `tools/split/pro-labels.png`; `kijken/labels-vak-1366.png`; `splitpro-plus-tekst.md`.
Akkoord: ja

| # | Moet-punt | Uitslag | Bewijs |
|---|---|---|---|
| 1 | A7: pagina en README noemen welke verbinding geen nummer kreeg | Opgelost. knip.js geeft `unlabelled` (bijv. "1-2"); pagina: "(no room for a number on joint 3-4 (piece_03 and piece_04))", README idem met verwijzing naar de bouwvolgorde. Gumroad-zin is nu "the page and the README name that joint", en dat klopt. | Code gelezen; `pro-labels.mjs` zelf gedraaid: alles OK, nieuw "smal staafje: 0 labels, verbinding 1-2 genoemd" en waterdicht (GEZIEN). |
| 2 | C1: koper ziet het gegraveerde vlak | Opgelost voor de tool. `pro-labels.png` staat onder het vinkje op alle 4 pagina's, ook in de vergrendelde stand (zit niet in het "Pro aan"-blok). Het is een tekening uit de echte uitvoer (twee vlakken van het zwaard, 1-2, gaten aan tegengestelde kant zoals hoort bij twee vlakken die tegen elkaar liggen), geen AI, niet als print voorgesteld; onderschrift eerlijk. Voor Gumroad staat het in de tekst als extra beeld; hoofdbeeld blijft voor Daan of Lotte. | Beelden met Read bekeken. |

Deel C opnieuw: "ziet het er top uit" 8 (nu zie je in één oogopslag wat je koopt); de andere twee blijven 8.

Kan (nieuw): het onderschrift in het beeld is in het vak op 1366 te klein om te lezen; weglaten of groter. Hoe goed 0,6 mm cijfers uit een printer komen blijft ongetest; eerste echte printfoto van een koper of Thijs is het beste bewijs.
