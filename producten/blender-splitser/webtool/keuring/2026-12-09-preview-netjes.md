# Keuring preview "Try Split Pro on this model" netjes (kan-punten), 2026-12-09, keurder keur4 (aparte keurder, niet de bouwer)
Wat ik keurde: site-repo dortus, tak `splitpro-preview-netjes` (de46524) vanaf origin/main 60f1ef8; diff: tools/split/app.js (+4), tools/split/procard.js (+33 -7). Eigen clone in scratchpad `keur4/site`.

**Akkoord: ja**

## Moet (blokkeert akkoord)
Geen.

## Kan (mag later)
1. **Een deel is weg als je uitzoomt.** Het deel direct boven het snijvlak wordt niet getekend (`mesh.visible = false`, procard.js `draw`). Wie in de preview uitzoomt of draait ziet een gat in het model: bij de balk 40x40x600 staat deel 1 paars, deel 3 doorzichtig, en deel 2 ontbreekt (`keur4/k4_b40_uit.png`). Werkt wel tegen het gespiegelde nummer. Netter: dat deel heel doorzichtig maar zonder het snijvlak tekenen, of de zin "the part above is hidden so you can see the number".
2. **Notitie belooft wat je niet ziet als er geen nummer past.** Balk 14x14x400 met magneten: geen label past, dus geen focus; de weergave toont het hele model van opzij en de oranje gaten zitten verstopt tussen de twee snijvlakken (`k4_b14_preview.png`). De notitie zegt toch "The numbers are white and the magnet holes orange". Niet oneerlijk (de gaten zijn er en zijn oranje), wel verwarrend. Het stuk over witte nummers stond er al voor deze tak.
3. Tikfout in de notitie: "1 magnet hole pairs" (enkelvoud bij 1). Stond er al.
4. Geheugen deels: de eind-delen van de preview worden nu vrijgegeven (`.delete()`), maar knip.js geeft geen enkel tussenstuk vrij (geen `.delete()` in heel knip.js), en ook het invoermodel van `resplit` niet. Elke knip, gratis of Pro, laat dus nog veel achter. Vermoeden, midden: niet gemeten. Al zo voor deze tak.
5. app.js `setModel` ruimt de geometrie op maar niet de textuur van de nummerbolletjes in de gratis weergave (`material.map`, wat `clearView` in procard.js wel doet). Klein.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Punt 1, nieuw bestand: preview, previewzin, kaart en resultaat weg, 3D-weergave leeg ("empty" zichtbaar), bestandsregel toont het nieuwe model; daarna knippen geeft een nieuwe kaart. Op 1366 en 390 | feit (test kapitein `preview-netjes.mjs` op mijn clone) | hoog | |
| 2 | Punt 2, geheugen: `.delete()` op `original`, `onBed` en pin-delen na `draw`; `draw` leest de meshes synchroon, dus pas na gebruik vrij. `clearView` doet dispose bij preview, Back en ontgrendelen; `setModel` bij nieuw bestand. Drie keer achter elkaar proberen en Back gaat zonder fouten | feit (code + run) | hoog | zie kan 4 |
| 3 | Punt 3, oranje gaten: duidelijk oranje schijfjes in de gaten, alleen in het gat; geen oranje rand om het deel, niet op het snijvlak zelf, niet op de buitenkant (gecontroleerd op staaf, balk 40x40 gedraaid en het zwaard-handvat met ribbels) | feit (`netjes_1366_magneet.png`, `netjes_390_magneet.png`, `k4_b40_preview.png`, `k4_b40_gedraaid.png`, `k4_zw_uit.png`, `k4_zw_gedraaid.png`) | hoog | |
| 4 | Notitie met magneten: "...The numbers are white and the magnet holes orange here so they stand out."; zonder magneten de oude zin. Klopt met het beeld wanneer er een nummer in beeld is | feit | hoog | zie kan 2 |
| 5 | Punt 4, gespiegeld nummer: weg op staaf, balk en zwaard; "1-2" staat schoon, geen schaduw erboven | feit (schermen hierboven, `netjes_*_label.png`) | hoog | |
| 6 | Back: gratis delen in kleur met nummerbolletjes, zip en bestandenlijst terug, Try-knop terug; zip is de gratis versie (geen "Labels:"-regel; "magnet" komt alleen voor in de verkoopzin van de README) | feit (`k4_b40_back.png`, zip uitgepakt) | hoog | |
| 7 | Pro ontgrendelen tijdens preview (test `proberen-ontgrendel.mjs`, localhost:8123): balk en kaart weg, zip zichtbaar, Pro aan, weergave toont de gratis delen 1 t/m 5, geen fouten | feit (`keur4/ontgrendel_view.png`) | hoog | |
| 8 | In de preview geen enkele zichtbare download-, zip- of 3MF-knop | feit | hoog | |
| 9 | Opnieuw knippen tijdens de preview: preview dicht, nieuwe kaart, zip zichtbaar, weergave gratis delen (`k4_b40_opnieuw.png`) | feit | hoog | |
| 10 | Printerpagina Ender 3 op 390 met eigen balk 14x14x400: alles werkt, geen fouten | feit | hoog | A1 mini en MK4 niet apart gedraaid; zelfde code |
| 11 | Consolefouten: geen, in alle runs (1366 en 390, vier modellen) | feit | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Tekst eerlijk, geen claim dat wij printten, geen AI | feit | hoog | regel 5 |
| 2 | app.js 405 regels, procard.js 302 | feit | hoog | ±400 regels |
| 3 | Geen test aangepast; geen persoonsgegevens | feit | hoog | |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Nu zie je in één blik waar de magneten komen, naast het nummer. Dat verkoopt het vinkje | | |
| 2 | Bij focus op het nummer valt het tweede gat soms half buiten beeld (staaf, `netjes_1366_magneet.png`) | camera iets verder of beide gaten mee in het kader nemen | klein |
| 3 | Gat in het model bij uitzoomen | zie kan 1 | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer | Waarom |
|---|---|---|
| Ziet het er top uit? | 8 | Schoon wit nummer, felle oranje gaten, geen schaduw meer; tweede gat soms half buiten beeld |
| Zou ik het zelf kopen op basis hiervan? | 8 | Je ziet nummer en magneten op je eigen model voor je koopt |
| Zou Thijs er trots op zijn? | 8 | Ja, alle vier kan-punten van de vorige keuring zijn opgelost zonder regressie |

Blinde test niet nodig: geen hoofdbeeld van een winkelpagina.

Schermen en scripts: `C:\Users\thijs\AppData\Local\Temp\claude\s\124162530576\scratchpad\keur4\*.png`, `...\scratchpad\kap\k4_eigen.mjs`, `k4_eigen4.mjs`, `k4_netjes.mjs`, `k4_ontgrendel.mjs`.
