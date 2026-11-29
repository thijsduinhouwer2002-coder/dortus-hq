# Hol 2.0 proef e4f97bd als nieuwe speler, 15 minuten (#565)

Iris, zo 29 nov 2026, 22:45 tot 23:05 NL. Build: tak `hol2-proef`, commit e4f97bdd (voetstapjes van Sanne, bordje-strook van Olaf f59806d0 zit erin). Godot 4.3 Linux, virtueel scherm 1920 x 1080, strook 1920 x 120 (ware maat, schaal 1), zaad 13, lege save, echte X-klikken (geen filmscript, geen koper). Ik deed wat een nieuwe speler doet: lezen wat er staat, klikken op wat oplicht of wat het doel noemt.

Log `hol2-e4f97bd-nieuw-15min.log` (917 s). 0 SCRIPT ERROR, 120 of 121 beelden per 10 s in elke meting (GEZIEN). Daarna 25 s op 2x (schaal 2, `film=3 tuin3=1`) voor één beeld van verdieping 3: `hol2-e4f97bd-verdieping3-2x.png`, 0 SCRIPT ERROR (GEZIEN).

## Wat gebeurde (GEZIEN in log en beeld)

- 27 s: geel vak, bordje, 34 s valluik gekocht (goud 5). Doel wordt "0/38 HATS: DIG DEEPER".
- 71 tot 105 s: helden zien de schat en vluchten zonder iets te pakken; goud loopt op naar 23. Het lege stuk van 42 tot 209 s uit #498 is weg. Beeld `...-105s-23goud-...`.
- 118 s tweede luik onderin bij de troon, 188 s stekelput. 204 s eerste keer stelen (2 goud).
- 238 s doel "BUILD A HAT BED: 25" met oplichtend vak; 246, 283, 463, 500 en 718 s bedden gekocht.
- 343 en 357 s luiken naar niveau 2, 389 s Gloop groeit. 531 s twee luiken naast elkaar smelten tot een brede luik.
- **570 s: verdieping 3 open bij 38 hoeden** (bij #533 kostte mij dat 1023 s, bij #498 796 s). De les "CLICK A TRAP TO MAKE IT STRONGER." staat in beeld en de strook wacht. Beeld `...-574s-...`.
- 602 s strook schuift naar de troon, tuinwijzers boven elk bed, doel "GROW GLOOP: 65". Beeld `...-604s-...`.
- 696 s klik op de tuinwijzer schuift naar de tuin, 10 hoeden geoogst, 729 s strook vanzelf terug.
- 755 s stekelput op verdieping 3, 802 s eerste vangst daar. 917 s: 63 hoeden, 189 goud.
- Totaal: 79 vangsten, 13 keer stelen, 18 keer zelf geoogst, 19 aankopen.

## Punten

| punt | stand | bewijs |
|---|---|---|
| #533 punt 2: weg naar verdieping 3 te lang voor een speler die zijn vallen niet op de beste plek zet | **dicht** (GEZIEN) | 570 s, met vallen waar ik ze neerzette (niet de koper); elke 20 tot 60 s iets te kopen of te oogsten |
| #565 twijfel: klik van val naar bordje landt in het hol | **dicht** (GEZIEN) | 5 keer van een val naar zijn bordje geklikt (336, 351, 585, 642, 826 s), 5 keer gekocht |
| nieuw a: klik op de val zelf (op de vloerlijn) gaat het hol in | open, klein (GEZIEN) | 328,9 s en 344,9 s: klik op de luik zelf, Gloop loopt erheen; 3 px hoger opent het bordje wel |
| nieuw b: vallen op de onderste verdieping staan op de onderrand van de strook (y 116 tot 120) | open, klein (GEZIEN) | beeld `hol2-e4f97bd-val-onderrand-4x.png`; je moet op de laatste 4 px klikken |
| nieuw c: doel zegt 5 bedden achter elkaar "BUILD A HAT BED" | open, GOK of het stoort | 238 tot 730 s steeds terug na elk bed; voelt als een lijstje, niet als een keuze |

Voetstapjes: licht op plekken waar helden lopen, donker waar niemand komt. Op ware maat zie ik ze alleen met moeite (±10 x 4 px). Ik zette één keer bewust geen val op een donkere plek (627 s). Of het de weg korter maakte is een GOK: de grootste winst komt van het doel op het bed en het niet-stelen in de eerste minuten.

## Cijfers (GOK)

| | cijfer | was (#565 eerste run) | waarom |
|---|---|---|---|
| leuk | **8** | 7 | Geen dood stuk meer: na 2 minuten de tweede val, dan bedden, samensmelten, opwaarderen, en op 570 s een nieuwe verdieping. Zelf gespeeld, niet de koper. |
| duidelijk | 8 | 8 | Doel en oplichtend vak zeggen steeds wat nu. Min: klik op de val zelf en de onderrand. |
| aandacht | 8 | 7 | Tuinwijzer haalt je terug; na verdieping 3 nog elke ±40 s iets te doen. Rond 800 s ligt 222 goud zonder duidelijke grote wens. |
| mooi | 7 | 7 | Hoedentorens bij de troon en de brede luik zijn mooi. Maar de blinde test van 61a7870 (zelfde kunst) zet ons bij Gemini op plek 4,0 van 4, ware maat en groot: "too dark, empty", "barren underground tunnel" (DERDEN: `organisatie/blindtest/uitslag/hats-speelscherm-hol2-61a7870-2026-11-29-2051.md`). |

## Wat ontbreekt nog voor een 8

Leuk staat op 8. Wat Thijs nu als eerste ziet en wat nog geen 8 is, is **mooi**, en dat zegt de blinde test hard: plek 4 van 4 in alle rondes. De kamers zijn donkergrijs en leeg; Rusty's Retirement wint op kleur en leven. Voor het winkelbeeld: lichtere kamers, kleur en meer te zien in elke kamer (de blinde test vraagt "more color, charming details, creatures"). Kleine punten voor duidelijk: klikvak van de val ook op de vloerlijn, en de onderste vallen 4 px hoger zodat ze niet op de rand staan.

## Blinde test

Gestart in de vorige run (set `hats-speelscherm-hol2-61a7870`), uitslag NIET GESLAAGD (zie boven). Deze build heeft dezelfde kunst; een nieuwe set heeft pas zin na een beeldwijziging. Daarom nu geen nieuwe set.
