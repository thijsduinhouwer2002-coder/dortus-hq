# Keuring STL-weger tools/weight/, 8 dec 2026, Lotte
Wat ik keurde: repo dortus, tak webtool-weger, commit 10f0eb3 (tools/weight/, kaart op tools/index.html, sitemap, from=weight in tools/split/app.js). Issue #1214.
Akkoord: ja

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Node-test zelf gedraaid (manifold-3d 3.5.4): kubus, zwaard, invoer abc/-1/leeg/komma: alles GOED. | Feit, GEZIEN | hoog | |
| 2 | Pagina zelf in Chromium (pagina.mjs) op 1366 en 390: zwaard 288 g as printed, 851 g massief (PLA 15%, 1,2 mm). PETG 40% 465 g, abc wordt rood, 1,04 kiest ABS, 3 kopieen, doorgang naar de knipper laadt het zwaard. Geen pagina-fouten. | Feit, GEZIEN | hoog | |
| 3 | Schatting naast een echte slicer gelegd: PrusaSlicer 2.7.2 (3 wanden, 5 boven, 4 onder, laag 0,2, grid, geen rand of support). Zwaard 15%: slicer 299 g, tool 288 g (4% lager). Zwaard 40%: slicer 469 g, tool 454 g bij PLA (3% lager). Kubus 20 mm 15%: slicer 4,37 g, tool 4,52 g (3% hoger). | Feit, GEZIEN (eigen slice) | hoog voor deze twee modellen | Andere slicer-instellingen (gyroid, meer wanden) geven andere verschillen; niet getest |
| 4 | Twijfel 1 bouwer (dichtheden zonder bron per merk): de waarden zijn gangbaar en de pagina zegt "typical" en "type your own". Eerlijk genoeg, geen bronlink nodig. | Vermoeden (waarden niet per merk nagekeken) | midden | |
| 5 | Twijfel 2 (schatting grof): binnen 3 tot 4% van PrusaSlicer in mijn test, en overal "estimate, your slicer gives the exact number". Eerlijk. Niet op de pagina zetten "within 4% of PrusaSlicer": twee modellen is te weinig om dat te beloven. | Feit | hoog | |
| 6 | Links live: /tools/repair/, /tools/fit/, /tools/split/ geven 200 (curl). /tools/weight/ geeft nu 404: nog niet live, klopt. | Feit, GEZIEN | hoog | |
| 7 | Kaart op tools/index.html bekeken met stijl: netjes, gelijk aan de andere kaarten. De schermafdruk shot_kaart.png van de bouwer is zonder stijl: dat komt door de test (https naar dortus.test liep niet via de route), niet door de pagina. | Feit, GEZIEN | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen bewering dat wij printten, geen AI, geen "not print tested". Belooft alleen wat gemeten is. | Feit | hoog | eerlijk |
| 2 | Click Cuts-link met utm_source=tool-weight&utm_medium=webtool, interne links met utm_source=tool-weight. | Feit | hoog | meten |
| 3 | Bestanden onder 400 regels (index 240, app 171, weger 43). Geen persoonsgegevens. Tests niet aangepast. | Feit | hoog | |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Op de telefoon (390) staat de uitslag onder het hele formulier. Na het laden zie je alleen de bestandsnaam veranderen; ook de statusregel ("Measuring the volume...") staat onderaan het formulier, buiten beeld. Je weet niet dat er iets gebeurd is. | Na het laden op smal scherm naar #results scrollen (scrollIntoView), of uitslag boven de instellingen zetten onder 860 px. | klein |
| 2 | Geen printtijd of stroomkosten. Omni (zie onder) vraagt die wel. Niet nodig voor "filament cost", maar een maker die prints verkoopt wil een prijs per stuk. | Later: veld voor printtijd uit de slicer en stroom per kWh. | midden |
| 3 | Filament-keuze (1,75/2,85) wordt niet rood als iets mis is; is een keuzelijst, dus kan niet mis. Prima. | | |
| 4 | Het voorbeeld is een zwaard van 1030 mm: rare maat om te wegen, maar het stuurt mooi door naar "Too big? Split it". Goed voor de trechter. | | |

## Deel C: is het goed genoeg?
| Vraag | Cijfer | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit? | 8 | Rustig, duidelijk, twee grote getallen, 3D-weergave. Omni 3D Printing Cost Calculator (https://www.omnicalculator.com/other/3d-printing, curl) laat je lengte of gewicht zelf intikken en leest geen STL; wij meten het model zelf. Mist alleen de telefoonvolgorde. |
| Zou ik het gebruiken? | 8 | Ja: STL erin, binnen een paar procent van de slicer zonder slicer te openen (GEZIEN, punt A3). |
| Zou Thijs er trots op zijn? | 8 | Werkt, eerlijk, en een nette doorgang naar knipper en Click Cuts. |

## Moet (blokkeert akkoord)
Niets.

## Kan (mag later)
- C1: op smal scherm na het laden naar de uitslag scrollen (klein, graag voor of vlak na live).
- C2: printtijd en stroom als extra velden.
