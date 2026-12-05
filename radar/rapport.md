# Kansenradar: rapport

Gemaakt 2026-12-05 13:44 UTC. Gemeten: **352,7 uur** in 71 run(s). Cijfers zijn GEZIEN (eigen metingen uit openbare API's), behalve waar GOK staat. Uitleg: `onderzoek/ai-handel/radar/README.md`.

## Het antwoord tot nu toe

- **A, nieuwe noteringen:** 135 nieuwe munten gezien, 54 echte prijsverschillen daarna; met één pot van €150 had je 26 keer kunnen instappen, samen €46,36.
- **B, funding-pieken:** 13803 pieken afgerond met spot en perp, waarvan 600 met winst na alle kosten bij €150; met één pot van €150 had je 69 keer kunnen instappen, samen -€17,28 (van €150 gaat €100 in de positie, GOK).
- **C1, stablecoin tussen beurzen:** 2460 echte momenten; met één pot van €150 had je 282 keer kunnen instappen, samen €28,50.
- **C2, stablecoin naast zijn gewone prijs:** 1864 momenten met winst na kosten; met één pot van €150 had je 296 keer kunnen instappen, samen €155,93. Dit is geen arbitrage: je wint alleen als de koers terugkomt.

Alle sommen zijn een **bovengrens (GOK)**: we kijken elke 15 seconden tot 3 minuten, snelle partijen elke milliseconde. Wat we zien, is vaak al deels weg voor een gewone gebruiker zijn order plaatst. Apart gezet en niet geteld: 823 regels uit de eerste uren (oude code of het oude Kraken-tarief, zie onderaan).

## A. Nieuwe noteringen

Nieuwe munten op een beurs: **135** (waarvan 4 bij de eerste vergelijking na de start: die kunnen in het gat tussen twee runs genoteerd zijn); 79 stonden al op een andere beurs met dezelfde quote. Prijsverschillen daarna: 582, waarvan **54 echt**.

| Tijd | Beurs | Munt | Al op | Opnemen / storten op de nieuwe beurs |
|---|---|---|---|---|
| 12-02 10:31 | htx (grijs) | PAXG-USDT | bitget, gate, kucoin, okx, bingx, cryptocom, poloniex, xt | dicht / open |
| 12-02 11:52 | mexc (grijs) | TRB-USDT | bitget, gate, kucoin, okx, bingx, cryptocom, htx, poloniex, xt | onbekend / onbekend |
| 12-03 07:31 | poloniex (grijs) | GT-USDT | gate, htx, xt | dicht / open |
| 12-03 07:46 | poloniex (grijs) | CAETH-USDT | - | dicht / open |
| 12-03 07:52 | poloniex (grijs) | MX-USDT | bitget, mexc, htx | dicht / open |
| 12-03 08:01 | poloniex (grijs) | ELA-USDT | gate, kucoin, htx | dicht / open |
| 12-03 08:31 | poloniex (grijs) | PRO-USDT | gate, kucoin, mexc | dicht / open |
| 12-03 09:02 | kucoin | PWT-USDT | bitget | dicht / open |
| 12-03 09:02 | poloniex (grijs) | CLAUDIA-USDT | mexc | dicht / open |
| 12-03 09:14 | mexc (grijs) | QI-USDT | kucoin, poloniex | onbekend / onbekend |
| 12-03 14:42 | htx (grijs) | KMNO-USDT | bitget, gate, kucoin, mexc, okx, bingx, poloniex | dicht / open |
| 12-04 07:31 | poloniex (grijs) | ZAMA-USDT | bitget, gate, kucoin, mexc, okx, bingx, htx, xt | dicht / open |
| 12-04 08:01 | poloniex (grijs) | ATH-USDT | bitget, gate, kucoin, mexc, okx, bingx, htx, xt | dicht / open |
| 12-04 08:36 | poloniex (grijs) | SOPHON-USDT | - | dicht / dicht |
| 12-04 10:24 | mexc (grijs) | POIS-USDT | - | onbekend / onbekend |

**Echte momenten A, per dag**

| Dag | Aantal (alle / MiCA / grijs) | Mediane winst bij €500 | Mediane duur |
|---|---|---|---|
| 2026-11-25 | 43 / 0 / 43 | €0,98 | 3 min |
| 2026-12-03 | 11 / 0 / 11 | €1,80 | 2 min |

| Inleg | Kan meedoen (alle / MiCA) | Minimum onbekend | Tegelijk open (hoogst) | Met één pot gepakt | Mediane winst per keer | Winst met één pot | Per week (GOK) |
|---|---|---|---|---|---|---|---|
| €100 | 35 / 0 | 19 | 2 | 26 | €0,92 | €35,59 | €16,95 |
| €150 | 35 / 0 | 19 | 2 | 26 | €1,09 | €46,36 | €22,08 |
| €200 | 35 / 0 | 19 | 2 | 26 | €1,10 | €50,77 | €24,18 |
| €500 | 54 / 0 | 19 | 3 | 26 | €1,10 | €64,01 | €30,49 |
| €2.000 | 54 / 0 | 19 | 3 | 26 | €1,10 | €64,01 | €30,49 |
| €5.000 | 54 / 0 | 19 | 3 | 26 | €1,10 | €64,01 | €30,49 |

Met één pot: je pakt een moment als je geld vrij is, bij gelijke start het beste. "Tegelijk open" zegt hoeveel potten je nodig had om alles te pakken. Bij €100 tot €200 doet een moment alleen mee als de minimale bedragen bekend zijn en eronder liggen; vanaf €500 telt onbekend mee (meestal €1 tot €10).

## B. Funding-pieken

Positieve pieken (boven 0,1% per 8 uur, uit onder 0,05% na minstens één verrekening): **13803 afgerond en te rekenen**. Verder: spotkoers onbekend 1, andere munt met dezelfde naam 471, geen spotmarkt 5228, onderbroken door een te lang gat tussen runs 261; negatieve pieken 25589 (dan moet je spot shorten, dat kan een particulier meestal niet). Open pieken gaan mee naar de volgende run, dus een piek betaalt maar één keer de kosten.

Som per piek: verrekende funding, min 4 keer takerkosten (spot in en uit, perp in en uit), plus of min het prijsverschil tussen spot en perp, min één keer overmaken (opname van USDT of USDC) als spot en perp op twee beurzen zitten. Inleg = 2/3 spot en 1/3 onderpand voor de short bij 2x hefboom (GOK). Bij 2x kan een sprong van ±50% de short liquideren; dat zit niet in de som.

| Begin | Perp | Munt | Spot | Hoogste funding per 8 uur | Ontvangen funding | Kosten | Prijsverschil | Overmaken | Netto | Winst bij €150 | Duur | Handel per dag |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 12-02 08:04 | bingx | MEME | bingx | 3,68% | -1,80% (1 keer) | 0,30% | 58,36% | €0,00 | **56,26%** | €56,26 | 3,9 uur | $0,0 mln |
| 12-02 08:02 | gate | MEME | gate | 4,00% | -2,00% (1 keer) | 0,55% | 56,06% | €0,00 | **53,51%** | €53,51 | 4,0 uur | $0,0 mln |
| 11-24 12:40 | hyperliquid | ACE | mexc | 4,00% | 8,35% (18 keer) | 0,19% | 12,03% | €0,01 | **20,19%** | €20,18 | 17,5 uur | $2,9 mln |
| 11-27 18:13 | kucoin | THE | mexc | 3,42% | -1,67% (1 keer) | 0,28% | 12,78% | €0,01 | **10,83%** | €10,82 | 108 min | $0,0 mln |
| 11-25 10:00 | gate | GUA | gate | 0,23% | 0,06% (1 keer) | 0,55% | 9,98% | €0,00 | **9,49%** | €9,49 | 2,1 uur | $4,4 mln |
| 11-20 16:08 | kraken | MNT | kraken | 4,00% | 7,22% (15 keer) | 1,70% | 2,71% | €0,00 | **8,23%** | €8,23 | 15,1 uur | $0,0 mln |
| 11-30 00:01 | gate | EUL | gate | 4,00% | -1,30% (1 keer) | 0,55% | 9,13% | €0,00 | **7,29%** | €7,29 | 4,2 uur | $0,1 mln |
| 11-23 13:16 | gate | 牛逼 | mexc | 0,17% | 0,00% (1 keer) | 0,31% | 7,33% | €0,01 | **7,02%** | €7,01 | 62 min | $0,1 mln |
| 11-27 12:35 | bingx | MONTRA | mexc | 0,16% | -0,02% (1 keer) | 0,26% | 6,91% | €0,01 | **6,63%** | €6,62 | 3,4 uur | $0,0 mln |
| 11-21 14:02 | kucoin | SPORTFUN | bingx | 0,24% | 0,05% (1 keer) | 0,32% | 6,74% | €0,01 | **6,48%** | €6,47 | 2,6 uur | $0,0 mln |

**Afgeronde pieken B, per dag**

| Dag | Aantal (alle / MiCA / grijs) | Mediane winst bij €500 | Mediane duur |
|---|---|---|---|
| 2026-11-19 | 231 / 127 / 104 | -€3,28 | 74 min |
| 2026-11-20 | 910 / 562 / 348 | -€3,57 | 94 min |
| 2026-11-21 | 910 / 565 / 345 | -€3,87 | 64 min |
| 2026-11-22 | 876 / 573 / 303 | -€3,55 | 2,1 uur |
| 2026-11-23 | 924 / 570 / 354 | -€3,82 | 60 min |
| 2026-11-24 | 811 / 531 / 280 | -€3,58 | 92 min |
| 2026-11-25 | 850 / 552 / 298 | -€3,15 | 119 min |
| 2026-11-26 | 874 / 608 / 266 | -€3,54 | 92 min |
| 2026-11-27 | 950 / 604 / 346 | -€3,41 | 66 min |
| 2026-11-28 | 538 / 384 / 154 | -€4,16 | 68 min |
| 2026-11-29 | 677 / 398 / 279 | -€3,25 | 2,6 uur |
| 2026-11-30 | 1005 / 620 / 385 | -€3,42 | 86 min |
| 2026-12-01 | 964 / 645 / 319 | -€4,19 | 60 min |
| 2026-12-02 | 494 / 317 / 177 | -€3,67 | 88 min |
| 2026-12-03 | 1072 / 709 / 363 | -€3,91 | 62 min |
| 2026-12-04 | 1177 / 740 / 437 | -€3,80 | 60 min |
| 2026-12-05 | 540 / 344 / 196 | -€3,94 | 62 min |

| Inleg | Kan meedoen (alle / MiCA) | Minimum onbekend | Tegelijk open (hoogst) | Met één pot gepakt | Mediane winst per keer | Winst met één pot | Per week (GOK) |
|---|---|---|---|---|---|---|---|
| €100 | 4594 / 3882 | 9170 | 130 | 70 | -€0,30 | -€11,85 | -€5,64 |
| €150 | 4619 / 3903 | 9170 | 130 | 69 | -€0,45 | -€17,28 | -€8,23 |
| €200 | 4622 / 3906 | 9170 | 130 | 68 | -€0,59 | -€21,29 | -€10,14 |
| €500 | 13803 / 8849 | 9170 | 216 | 137 | -€1,54 | -€218,81 | -€104,22 |
| €2.000 | 13803 / 8849 | 9170 | 216 | 137 | -€6,16 | -€873,32 | -€415,95 |
| €5.000 | 13803 / 8849 | 9170 | 216 | 137 | -€15,41 | -€2.182,30 | -€1.039,41 |

Met één pot: je pakt een moment als je geld vrij is, bij gelijke start het beste. "Tegelijk open" zegt hoeveel potten je nodig had om alles te pakken. Bij €100 tot €200 doet een moment alleen mee als de minimale bedragen bekend zijn en eronder liggen; vanaf €500 telt onbekend mee (meestal €1 tot €10).

Vergund bij B: perp- en spotbeurs hebben een MiCA-vergunning voor spot. Of de EU-dochter perps aan Nederlandse particulieren geeft, is niet nagekeken (GOK, vaak niet of beperkt). De som is lineair in de inleg (GOK): bij een dunne perp kost een grotere order meer dan de laatste prijs.

## C. Stablecoins

**C1, tussen beurzen** (dezelfde stablecoin goedkoper kopen dan elders verkopen, na alle kosten): 8499 momenten, waarvan **2460 echt**.

**Echte momenten C1, per dag**

| Dag | Aantal (alle / MiCA / grijs) | Mediane winst bij €500 | Mediane duur |
|---|---|---|---|
| 2026-11-20 | 173 / 99 / 74 | €0,03 | 2 min |
| 2026-11-21 | 188 / 109 / 79 | €0,04 | 3 min |
| 2026-11-22 | 189 / 0 / 189 | €0,11 | 1 min |
| 2026-11-23 | 37 / 0 / 37 | €0,05 | 1 min |
| 2026-11-24 | 75 / 1 / 74 | €0,03 | 45 s |
| 2026-11-25 | 140 / 0 / 140 | €0,02 | 2 min |
| 2026-11-26 | 190 / 0 / 190 | €0,03 | 2 min |
| 2026-11-27 | 123 / 0 / 123 | €0,02 | 5 min |
| 2026-11-28 | 197 / 157 / 40 | -€0,26 | 2 min |
| 2026-11-29 | 408 / 357 / 51 | -€1,09 | 1 min |
| 2026-11-30 | 176 / 20 / 156 | €0,03 | 2 min |
| 2026-12-01 | 79 / 20 / 59 | €0,02 | 13 min |
| 2026-12-02 | 23 / 15 / 8 | €7,55 | 5,4 uur |
| 2026-12-03 | 130 / 5 / 125 | €0,01 | 1 min |
| 2026-12-04 | 277 / 92 / 185 | -€0,03 | 3 min |
| 2026-12-05 | 55 / 17 / 38 | €1,04 | 2 min |

| Inleg | Kan meedoen (alle / MiCA) | Minimum onbekend | Tegelijk open (hoogst) | Met één pot gepakt | Mediane winst per keer | Winst met één pot | Per week (GOK) |
|---|---|---|---|---|---|---|---|
| €100 | 1492 / 707 | 968 | 12 | 282 | €0,00 | -€2,50 | -€1,19 |
| €150 | 1492 / 707 | 968 | 12 | 282 | €0,01 | €28,50 | €13,58 |
| €200 | 1492 / 707 | 968 | 12 | 282 | €0,02 | €59,44 | €28,31 |
| €500 | 2460 / 892 | 968 | 12 | 316 | €0,08 | €254,62 | €121,27 |
| €2.000 | 2460 / 892 | 968 | 12 | 316 | €0,34 | €1.066,60 | €508,01 |
| €5.000 | 2460 / 892 | 968 | 12 | 316 | €0,46 | €2.496,08 | €1.188,86 |

Met één pot: je pakt een moment als je geld vrij is, bij gelijke start het beste. "Tegelijk open" zegt hoeveel potten je nodig had om alles te pakken. Bij €100 tot €200 doet een moment alleen mee als de minimale bedragen bekend zijn en eronder liggen; vanaf €500 telt onbekend mee (meestal €1 tot €10).

**C2, naast de gewone prijs** (minstens 0,3% naast de basislijn: de mediaan per dag over de laatste 45 dagen): 3722 momenten met basislijn, waarvan 2873 met minstens €100 op het boek en **1864 met winst na 2 keer takerkosten** (bij de eerste meting). Zonder basislijn (munt te nieuw of geen bron, niet geteld): 69. Geen arbitrage: je wint alleen als de koers naar zijn gewone prijs terugkomt (GOK).

Meest gezien: USDQ-USD op kraken (duur) 646 keer, USDT-EUR op bitget (duur) 383 keer, EURQ-EUR op kraken (duur) 281 keer, EURQ-USD op kraken (duur) 268 keer, USDC-USD op bitfinex (duur) 181 keer, USDC-EUR op bitget (duur) 148 keer, USDT-EUR op kucoin (duur) 132 keer, USDT-EUR op kucoin (goedkoop) 107 keer.

**C2 met winst na kosten, per dag**

| Dag | Aantal (alle / MiCA / grijs) | Mediane winst bij €500 | Mediane duur |
|---|---|---|---|
| 2026-11-19 | 5 / 4 / 1 | €0,81 | 5 min |
| 2026-11-20 | 167 / 97 / 70 | €0,59 | 45 s |
| 2026-11-21 | 313 / 99 / 214 | €1,54 | 15 s |
| 2026-11-22 | 100 / 77 / 23 | €0,11 | 4 min |
| 2026-11-23 | 46 / 40 / 6 | €0,07 | 11 min |
| 2026-11-24 | 31 / 25 / 6 | €0,41 | 4 min |
| 2026-11-25 | 162 / 144 / 18 | €0,18 | 1 min |
| 2026-11-26 | 83 / 17 / 66 | €0,50 | 2 min |
| 2026-11-27 | 56 / 13 / 43 | €0,51 | 3 min |
| 2026-11-28 | 269 / 220 / 49 | €0,61 | 1 min |
| 2026-11-29 | 52 / 20 / 32 | €0,52 | 12 min |
| 2026-11-30 | 121 / 19 / 102 | €0,51 | 1 min |
| 2026-12-01 | 78 / 26 / 52 | €0,51 | 2 min |
| 2026-12-02 | 41 / 39 / 2 | €1,83 | 6 min |
| 2026-12-03 | 76 / 47 / 29 | €0,52 | 16 min |
| 2026-12-04 | 179 / 101 / 78 | €0,52 | 2 min |
| 2026-12-05 | 85 / 63 / 22 | €1,46 | 10 min |

| Inleg | Kan meedoen (alle / MiCA) | Minimum onbekend | Tegelijk open (hoogst) | Met één pot gepakt | Mediane winst per keer | Winst met één pot | Per week (GOK) |
|---|---|---|---|---|---|---|---|
| €100 | 1858 / 1051 | 6 | 16 | 274 | €0,11 | €98,17 | €46,76 |
| €150 | 1858 / 1051 | 6 | 16 | 296 | €0,16 | €155,93 | €74,27 |
| €200 | 1858 / 1051 | 6 | 16 | 314 | €0,21 | €200,37 | €95,43 |
| €500 | 1864 / 1051 | 6 | 16 | 338 | €0,51 | €414,14 | €197,25 |
| €2.000 | 1864 / 1051 | 6 | 16 | 338 | €2,01 | €1.454,46 | €692,75 |
| €5.000 | 1864 / 1051 | 6 | 16 | 343 | €4,52 | €3.260,01 | €1.552,71 |

Met één pot: je pakt een moment als je geld vrij is, bij gelijke start het beste. "Tegelijk open" zegt hoeveel potten je nodig had om alles te pakken. Bij €100 tot €200 doet een moment alleen mee als de minimale bedragen bekend zijn en eronder liggen; vanaf €500 telt onbekend mee (meestal €1 tot €10).

## Apart gezet (niet in de sommen)

- Oude Kraken-tarief (0,40% gerekend waar het 0,80% is, of 0,40/0,80% op een stablecoin-paar waar het 0,20% is): A 0, B 0, C1 0, C2 0.
- Funding-pieken uit de eerste code (doorgeknipt bij het einde van een run, zonder overmaken): 790 (waarvan 153 positief), waarvan 789 doorgeknipt. Die zijn niet na te rekenen (de rest van de piek is niet gevolgd) en tellen niet mee.
- C2 uit de eerste code (gemeten tegen 1 dollar of 1 euro, zonder basislijn; vooral EURQ, die al weken rond 0,97 euro staat): 33.

## Hoe eerlijk zijn de sommen

- A en C1: de winst bij elke inleg komt uit het echte orderboek op dat moment. Je hebt wel voorraad op beide beurzen nodig, of je moet overmaken, en dan is het gat vaak weg.
- B: lineair in de inleg, met de vaste kosten van overmaken. Bij €100 tot €200 wegen die zwaar.
- C2: uit het boek, maar een gok op terugkeer naar de gewone prijs.
- Per week = winst met één pot maal 168 uur gedeeld door de gemeten uren (pas vanaf 3 uur). Na een paar uur is dat een ruwe GOK; na 7 dagen een week aan metingen.

