# Keuring Click Cuts 1.1.18 Load web tool settings plus knipper-zip, 7 dec 2026, Daan
Wat ik keurde: dortus-hq 014738b (add-on, changelog, e2e), 68f77cb (testfix), dortus ec45026 tak `webtool-cuts-instellingen` (`tools/split/app.js`), issue #1107 voor #1094.
Akkoord: **ja** (nog niet uitbrengen tot de tak van de knipper is samengevoegd, zie Moet bij samenvoegen)

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Zelf getest in Blender 5.3.0 (pip bpy): zwaard.stl geladen, knop met `knipper_zwaard_A1.zip` geeft "Loaded: Bambu Lab A1, 0.20 mm clearance, zwaard at 1030 mm"; printer A1, marge 2.0, speling 0.20, pen 5.0, Print size 1030 mm, model 1,03 m lang (GEZIEN) | feit | hoog | |
| A2 | Met `knipper_zwaard_A1MINI.json` wisselt de printer naar A1 mini (GEZIEN). Een STL kiezen geeft netjes "This is not a web tool settings file" (GEZIEN) | feit | hoog | |
| A3 | Printersleutels in knip.js en printers.py zijn dezelfde 9 (A1MINI tot K1) met dezelfde maten (GEZIEN, code naast elkaar) | feit | hoog | |
| A4 | json in de zip heeft geen bestandsnaam van de bezoeker (GEZIEN in de zip, 317 bytes; ook een e2e-stap) | feit | hoog | |
| A5 | Knop staat in More settings, stap 1 onder Usable, in het Engels en Japans (GEZIEN, CI-schermen paneel-meer.png en ja-paneel-meer.png van run 47903056632) | feit | hoog | |
| A6 | Het vinkje "Web tool settings loaded" staat op geen enkel scherm: niet met eigen ogen gezien | feit | hoog | een scherm na laden |
| A7 | e2e: run 47901692555 (genoemd in het issue) en 47903520639 op 014738b waren **rood** (kerntest: "beoordeel: geen fout", niet door deze wijziging). Groen pas op 68f77cb, run 47903056632 (GEZIEN). Het issue zei "alle web-stappen OK"; dat klopt, maar de run als geheel was rood | feit | hoog | |

## Deel B: regels
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | 68f77cb slaat een vergelijking over als Lite geen beoordeel.py heeft. Lite heeft dat bestand nu echt niet (GEZIEN, map lite/click_cuts_lite). Geen test die versoepeld is om dit werk te laten slagen, wel een stille overslag | feit | midden | tests niet aanpassen om te slagen |
| B2 | web_instellingen.py 135 regels, architectuur.md bijgewerkt, geen persoonsgegevens, cijfers 5/5 en 7/12 komen uit de e2e | feit | hoog | |

## Deel C: zou een koper het fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | README heeft nu twee Click Cuts-regels onder elkaar met twee links (webtool-zip en splittool-zip). Wie Click Cuts niet heeft, leest twee keer bijna hetzelfde; in Kladblok is de nieuwe regel één lange regel van ±250 tekens | één blok: eerst wat Click Cuts toevoegt, daarna "Got it? Load web tool settings ..." met één link | klein |
| C2 | Changelog 12 tegen 7: eerlijk en helder uitgelegd (raster tegen deel per deel). Een koper die vergelijkt leest alleen "Click Cuts makes 12" | een zin wat je dan kunt doen, alleen als het getest is | klein |
| C3 | Vinkje "loaded" blijft staan na het wisselen van printer of model | vinkje weg bij een andere printer of nieuw model | klein |

## Cijfers (naast de lat: Cleave, Split 3D Print, SnapSplit hebben geen gratis webtool met overstap naar Blender, `organisatie/lat/click-cuts.md`)
| Vraag | Cijfer | Waarom |
|---|---|---|
| Op niveau van de beste? | 8 | geen concurrent heeft dit; werkt in één klik, tweetalig |
| Zou ik het kopen hierop? | 8 | de stap van gratis knipper naar Click Cuts kost geen overtypen meer |
| Trots? | 8 | netjes getest met echte knipperuitvoer; README kan strakker (C1) |

## Moet
- Bij samenvoegen: de botsing met `webtool-split-pro` en `webtool-dicht` in app.js (import en README-regel) zorgvuldig oplossen, zodat `DEFAULTS` en `settings()` blijven en de README-regel niet dubbel komt. Na samenvoegen één echte zip uit de knipper nagaan (unzip -l, json erin).

## Kan
- C1, C2, C3. Een scherm van het vinkje na laden in de e2e (A6).
