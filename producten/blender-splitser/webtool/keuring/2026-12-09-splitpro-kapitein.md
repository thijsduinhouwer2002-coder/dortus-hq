# Keuring Split Pro kapitein (kaart na knippen, tool boven de vouw, Gumroad-tekst), 8 dec 2026 23:40, aparte keurder

Wat ik keurde: repo dortus, `origin/splitpro-na-knippen` (4d73742) en `origin/split-boven-vouw` (4296c0c), samen gemerged op origin/main 6d7bd7f in een lokale testtak; `commercie/plaatsrij/2026-12-09-splitpro.md` sectie 2.

**Akkoord tak 1 `splitpro-na-knippen`: nee** (één moet-punt, ontstaat pas samen met tak 2, één regel werk)
**Akkoord tak 2 `split-boven-vouw`: ja**
**Akkoord Gumroad-tekst: nee** (één moet-punt, één zin)

Merge: beide takken gaan samen zonder conflict (GEZIEN, `git merge` in volgorde 1 dan 2).

## Deel A: doet het wat beloofd is?
Getest in Chromium (playwright), lokale clone van de samengevoegde stand, analytics geblokkeerd. Schermafbeeldingen: `C:\Users\thijs\AppData\Local\Temp\claude\s\124162530576\scratchpad\keur\shots\`.

| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Kaart verschijnt na gratis knippen met de verbindingen van het eigen model: zwaard op A1 (256): "Engrave 1-2, 2-3, 3-4 and 4-5"; zwaard op A1 mini (390 breed): "1-2, 2-3, 4-5, 5-6 and 6-7" (3-4 heeft geen plek, eerlijk weggelaten); eigen balk 40x40x300 op A1 mini: 2 delen, "1-2"; balk 40x40x600 op Ender 3: 3 delen, "1-2 and 2-3". | Feit | hoog | gezien in de pagina |
| A2 | Getallen kloppen met de echte Pro-uitvoer: in Node `planLabels` naast `splitModel({labels:true})` gelegd voor bed 180, 256 en 220: zelfde verbindingen met pennen, zelfde aantal delen. Met magneten op bed 180 graveert Pro er zelfs meer (7) dan de kaart belooft (5): de kaart belooft dus niet te veel. | Feit | hoog | `scratchpad\nm\keur-plan.mjs` |
| A3 | Geen kaart als het model in 1 deel past (balk 40x40x100: "It already fits: 1 part", kaart null). | Feit | hoog | gezien |
| A4 | Geen kaart als Pro aan is (ontgrendeld met de testcode op localhost, zwaard geknipt: kaart null); Pro-vak klapt dan open en de prijs verdwijnt. | Feit | hoog | gezien |
| A5 | Lege kop "Only in Click Cuts for Blender" is weg op alle 4 pagina's (`#pro` bestaat niet meer na laden). | Feit | hoog | gezien |
| A6 | Koopknop: `utm_medium=na-knippen`, utm_source per pagina (splittool, splittool-a1-mini, splittool-ender-3), umami `koop-gumroad-split-pro`, pagina juist, plek `na-knippen`. | Feit | hoog | gezien |
| A7 | Tekening van het eigen snijvlak met pengaten en nummer klopt met het model (rond voor het zwaard, vierkant voor de balk). | Feit | hoog | `main1366zwaard_kaart.png`, `a1balk300_kaart.png` |
| A8 | **Fout in de samengevoegde stand:** de link "paste your license key" in de kaart opent `#prokeybox`, maar die zit sinds tak 2 in het ingeklapte `<details id="prodetails">`. Na de klik blijft het Split Pro-vak dicht, het sleutelveld is niet te zien en krijgt geen focus (activeElement leeg). Een koper die net betaald heeft ziet dus niets gebeuren. | Feit | hoog | `a1balk300_sleutel.png`: vak dicht na klik |
| A9 | Tak 2: op 1366x800 staan laadvak (y 366), voorbeeldlink (y 482) en "Split to fit" (y 751 tot 795) in het eerste scherm, op alle 4 pagina's; Pro-vak ingeklapt onder de knop (y 845). H1 en meta description ongewijzigd (vergeleken met main). De weggehaalde lange lede staat nu bovenaan "How it splits", dus de tekst voor zoekmachines blijft op de pagina. | Feit | hoog | `main_1366_eerste.png` en printerpagina's |
| A10 | De refactor van `engraveJoint` naar `labelSpot` breekt het graveren niet: `test/pro-labels.mjs` op de samengevoegde knip.js: alles OK (staaf, smal staafje, zwaard met pennen, magneten, plat, waterdicht). | Feit | hoog | testlog |
| A11 | Gumroad-tekst stap 3 zegt: "In the tool, click "I have a license key"". Na tak 2 is die knop pas zichtbaar als je eerst het ingeklapte vak "Split Pro" onder "Split to fit" openklikt. | Feit | hoog | `main_1366_eerste.png`, HTML regel 178 |
| A12 | Overige beloften van de Gumroad-tekst kloppen met de code: nummers op beide vlakken gelijk aan bestandsnamen en bouwvolgorde (knip.js 533 tot 546), magneetgaten twee per snede waar ze passen (knip.js 222), aantal magneten genoemd (app.js 252, 435), vlak zonder plek genoemd in pagina en README (app.js 398, 437), plat leggen, niets geüpload (alleen de sleutel gaat naar Gumroad, pro.js). | Feit | hoog | code gelezen, labels getest |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen bewering dat wij printten; Gumroad-tekst zegt "print two small parts first and check". Bijschrift kaart: "drawn from this split", eerlijk. Extra beeld pro-labels.png is uitvoer van de tool, geen print, geen AI. | Feit | hoog | regel 5 |
| B2 | Kaart belooft niet meer dan getest: alleen verbindingen waar het echte graveren ook plek vindt; geen magneetaantal. | Feit | hoog | regel 5 |
| B3 | Bestandsgrootte: app.js 384 naar 463 regels, knip.js 580 naar 609 (beide al boven 400 op main, nu verder). | Feit | hoog | bestanden onder ±400 regels |
| B4 | Geen persoonsgegevens in de diffs. | Feit | hoog | regel 2 |
| B5 | Cijfers in de plaatsrij met GEZIEN gemerkt. | Feit | hoog | regel 5 |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | De kaart is sterk: je ziet je eigen snijvlak met "1-2" erop, dat is overtuigender dan een algemeen voorbeeldbeeld. | zo laten | |
| C2 | Op 390 breed staat bij het zwaard het nummer gedraaid (leest van onder naar boven), wie snel kijkt leest "2-1". | tekening voor de kaart zo draaien dat het nummer horizontaal staat | klein |
| C3 | Op 390x844 valt "Split to fit" net onder het eerste scherm (y 833, scherm 844); op een laptop 1366x768 met browserbalk (ongeveer 650 hoog) ook. | witruimte boven de knop (lege `#size`-regel) kleiner | klein |
| C4 | De kaart staat onder de bestandenlijst; op 1366 moet je na het knippen scrollen om hem te zien. | eventueel de kaart direct onder de downloadknoppen | klein |
| C5 | Concurrent split3mf.com/fit-to-printer (curl, tekst): nummert ook beide snijvlakken ("piece number-joint number") en laat Pro-gereedschap gratis proberen, pas downloaden kost Pro. Onze kaart (eigen vlak tekenen, dan kopen) is dezelfde gedachte: laat zien wat je krijgt op je eigen model. | later: een gegraveerd deel als voorbeeld-download laten zien | groot |

## Deel C: is het goed genoeg?
| Vraag | Cijfer | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 | Kaart en eerste scherm netjes en rustig, eigen model in beeld; split3mf.com heeft meer opties maar een drukke pagina vol knoppen. Tekening is klein en eenvoudig. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | Ja: direct na het knippen zie ik wat Pro voor precies mijn delen doet, met prijs en één knop. Maar na betalen werkt de sleutellink niet (A8): dat haalt het onderuit tot het gerepareerd is. |
| Zou Thijs er trots op zijn? | 8 | Echte getallen, eerlijk, gemeten met eigen utm. |

## Moet (blokkeert akkoord)
1. **Tak 1, `tools/split/app.js` regel 321 op de tak (324 na merge):** de klik op "paste your license key" moet ook het buitenste vak openen, anders blijft het sleutelveld verborgen in de samengevoegde stand. Bijvoorbeeld eerst `if ($("prodetails")) $("prodetails").open = true;` voor `$("prokeybox").open = true`. Daarna opnieuw testen: na de klik is `#prokey` zichtbaar en heeft focus.
2. **Gumroad-tekst, `commercie/plaatsrij/2026-12-09-splitpro.md` regel 29:** stap 3 aanpassen aan tak 2, bijvoorbeeld: `In the tool, open "Split Pro" under the Split to fit button, click "I have a license key", paste it, tick what you want and split again.`

## Kan (mag later)
- C2 nummer in de tekening horizontaal; C3 knop ook op 390 en 1366x768 in het eerste scherm; C4 kaart hoger.
- B3 app.js en knip.js opsplitsen (kaart en tekening naar een eigen bestand, bijv. `procard.js`).
- Het umami-event `split-pro-vak-open` op de summary telt ook het dichtklappen; filter of tel alleen bij openen.
- De kaart zegt "use holes for disc magnets instead of pins" ook bij een heel dun model waar een magneet van 6 mm niet past; bij 0 passende labels kan de magneetzin ook weg.

Nakeuring: alleen moet 1 en 2 opnieuw bekijken.

## Nakeuring (8 dec 2026, aparte keurder, alleen moet 1 en 2)
**Akkoord tak 1 `splitpro-na-knippen` (6a2c179): ja**
**Akkoord tak 2 `split-boven-vouw`: ja** (ongewijzigd)
**Akkoord Gumroad-tekst: ja**

- Moet 1: opgelost. Samengevoegde stand opnieuw gemaakt (origin/main + splitpro-na-knippen 6a2c179 + split-boven-vouw), merge zonder conflict. app.js regel 324 opent nu eerst `#prodetails`. Getest in Chromium op A1 mini-pagina 1366x800 en hoofdpagina 390x844 met balk 40x40x300: na klik op "paste your license key" is het Split Pro-vak open, `#prokeybox` open, `#prokey` zichtbaar (checkVisibility) en heeft focus. GEZIEN, schermafbeelding `scratchpad\keur\shots\nk_a1_sleutel.png`.
- Moet 2: opgelost. `commercie/plaatsrij/2026-12-09-splitpro.md` regel 29: "In the tool, open "Split Pro" under the Split to fit button, click "I have a license key", paste it, tick what you want and split again." Klopt met de pagina.
- Kan-punten uit de eerste keuring blijven staan voor later.
