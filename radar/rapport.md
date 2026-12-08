# Kansenradar: rapport

Gemaakt 2026-12-08 08:24 UTC. Gemeten: **414,3 uur** in 82 run(s). Cijfers zijn GEZIEN (eigen metingen uit openbare API's), behalve waar GOK staat. Uitleg: `onderzoek/ai-handel/radar/README.md`.

## Het antwoord tot nu toe

- **A, nieuwe noteringen:** 137 nieuwe munten gezien, 54 echte prijsverschillen daarna; met één pot van €150 had je 26 keer kunnen instappen, samen €46,36.
- **B, funding-pieken:** 16428 pieken afgerond met spot en perp, waarvan 693 met winst na alle kosten bij €150; met één pot van €150 had je 72 keer kunnen instappen, samen -€10,26 (van €150 gaat €100 in de positie, GOK).
- **C1, stablecoin tussen beurzen:** 2588 echte momenten; met één pot van €150 had je 293 keer kunnen instappen, samen €57,80.
- **C2, stablecoin naast zijn gewone prijs:** 2253 momenten met winst na kosten; met één pot van €150 had je 335 keer kunnen instappen, samen €188,64. Dit is geen arbitrage: je wint alleen als de koers terugkomt.

Alle sommen zijn een **bovengrens (GOK)**: we kijken elke 15 seconden tot 3 minuten, snelle partijen elke milliseconde. Wat we zien, is vaak al deels weg voor een gewone gebruiker zijn order plaatst. Apart gezet en niet geteld: 823 regels uit de eerste uren (oude code of het oude Kraken-tarief, zie onderaan).

## A. Nieuwe noteringen

Nieuwe munten op een beurs: **137** (waarvan 4 bij de eerste vergelijking na de start: die kunnen in het gat tussen twee runs genoteerd zijn); 79 stonden al op een andere beurs met dezelfde quote. Prijsverschillen daarna: 582, waarvan **54 echt**.

| Tijd | Beurs | Munt | Al op | Opnemen / storten op de nieuwe beurs |
|---|---|---|---|---|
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
| 12-07 08:02 | mexc (grijs) | OFT-USDT | - | onbekend / onbekend |
| 12-07 08:02 | mexc (grijs) | OHO-USDT | - | onbekend / onbekend |

**Echte momenten A, per dag**

| Dag | Aantal (alle / MiCA / grijs) | Mediane winst bij €500 | Mediane duur |
|---|---|---|---|
| 2026-11-25 | 43 / 0 / 43 | €0,98 | 3 min |
| 2026-12-03 | 11 / 0 / 11 | €1,80 | 2 min |

| Inleg | Kan meedoen (alle / MiCA) | Minimum onbekend | Tegelijk open (hoogst) | Met één pot gepakt | Mediane winst per keer | Winst met één pot | Per week (GOK) |
|---|---|---|---|---|---|---|---|
| €100 | 35 / 0 | 19 | 2 | 26 | €0,92 | €35,59 | €14,43 |
| €150 | 35 / 0 | 19 | 2 | 26 | €1,09 | €46,36 | €18,80 |
| €200 | 35 / 0 | 19 | 2 | 26 | €1,10 | €50,77 | €20,59 |
| €500 | 54 / 0 | 19 | 3 | 26 | €1,10 | €64,01 | €25,95 |
| €2.000 | 54 / 0 | 19 | 3 | 26 | €1,10 | €64,01 | €25,95 |
| €5.000 | 54 / 0 | 19 | 3 | 26 | €1,10 | €64,01 | €25,95 |

Met één pot: je pakt een moment als je geld vrij is, bij gelijke start het beste. "Tegelijk open" zegt hoeveel potten je nodig had om alles te pakken. Bij €100 tot €200 doet een moment alleen mee als de minimale bedragen bekend zijn en eronder liggen; vanaf €500 telt onbekend mee (meestal €1 tot €10).

## B. Funding-pieken

Positieve pieken (boven 0,1% per 8 uur, uit onder 0,05% na minstens één verrekening): **16428 afgerond en te rekenen**. Verder: spotkoers onbekend 1, andere munt met dezelfde naam 576, geen spotmarkt 5956, onderbroken door een te lang gat tussen runs 379; negatieve pieken 31468 (dan moet je spot shorten, dat kan een particulier meestal niet). Open pieken gaan mee naar de volgende run, dus een piek betaalt maar één keer de kosten.

Som per piek: verrekende funding, min 4 keer takerkosten (spot in en uit, perp in en uit), plus of min het prijsverschil tussen spot en perp, min één keer overmaken (opname van USDT of USDC) als spot en perp op twee beurzen zitten. Inleg = 2/3 spot en 1/3 onderpand voor de short bij 2x hefboom (GOK). Bij 2x kan een sprong van ±50% de short liquideren; dat zit niet in de som.

| Begin | Perp | Munt | Spot | Hoogste funding per 8 uur | Ontvangen funding | Kosten | Prijsverschil | Overmaken | Netto | Winst bij €150 | Duur | Handel per dag |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 12-02 08:04 | bingx | MEME | bingx | 3,68% | -1,80% (1 keer) | 0,30% | 58,36% | €0,00 | **56,26%** | €56,26 | 3,9 uur | $0,0 mln |
| 12-02 08:02 | gate | MEME | gate | 4,00% | -2,00% (1 keer) | 0,55% | 56,06% | €0,00 | **53,51%** | €53,51 | 4,0 uur | $0,0 mln |
| 11-24 12:40 | hyperliquid | ACE | mexc | 4,00% | 8,35% (18 keer) | 0,19% | 12,03% | €0,01 | **20,19%** | €20,18 | 17,5 uur | $2,9 mln |
| 12-03 14:42 | mexc | BULLA | mexc | 11,00% | 17,55% (55 keer) | 0,20% | 0,03% | €0,00 | **17,38%** | €17,38 | 70,7 uur | $1,3 mln |
| 12-03 14:42 | gate | BULLA | mexc | 15,95% | 16,98% (42 keer) | 0,31% | 0,02% | €0,01 | **16,69%** | €16,68 | 57,3 uur | $1,6 mln |
| 12-03 14:42 | bingx | BULLA | mexc | 9,87% | 16,64% (55 keer) | 0,26% | 0,07% | €0,01 | **16,45%** | €16,44 | 70,8 uur | $0,8 mln |
| 11-27 18:13 | kucoin | THE | mexc | 3,42% | -1,67% (1 keer) | 0,28% | 12,78% | €0,01 | **10,83%** | €10,82 | 108 min | $0,0 mln |
| 11-25 10:00 | gate | GUA | gate | 0,23% | 0,06% (1 keer) | 0,55% | 9,98% | €0,00 | **9,49%** | €9,49 | 2,1 uur | $4,4 mln |
| 11-20 16:08 | kraken | MNT | kraken | 4,00% | 7,22% (15 keer) | 1,70% | 2,71% | €0,00 | **8,23%** | €8,23 | 15,1 uur | $0,0 mln |
| 12-08 00:16 | kraken | EWY | htx | 4,00% | 0,02% (1 keer) | 0,50% | 8,08% | €0,01 | **7,61%** | €7,60 | 46 min | $0,1 mln |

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
| 2026-12-03 | 1075 / 709 / 366 | -€3,90 | 63 min |
| 2026-12-04 | 1179 / 741 / 438 | -€3,80 | 60 min |
| 2026-12-05 | 1134 / 724 / 410 | -€3,84 | 91 min |
| 2026-12-06 | 948 / 573 / 375 | -€3,41 | 2,5 uur |
| 2026-12-07 | 805 / 502 / 303 | -€3,33 | 64 min |
| 2026-12-08 | 273 / 183 / 90 | -€3,98 | 58 min |

| Inleg | Kan meedoen (alle / MiCA) | Minimum onbekend | Tegelijk open (hoogst) | Met één pot gepakt | Mediane winst per keer | Winst met één pot | Per week (GOK) |
|---|---|---|---|---|---|---|---|
| €100 | 5601 / 4659 | 10782 | 138 | 73 | -€0,30 | -€7,19 | -€2,92 |
| €150 | 5626 / 4680 | 10782 | 138 | 72 | -€0,46 | -€10,26 | -€4,16 |
| €200 | 5629 / 4683 | 10782 | 138 | 71 | -€0,60 | -€11,96 | -€4,85 |
| €500 | 16428 / 10488 | 10782 | 219 | 126 | -€1,54 | -€132,37 | -€53,67 |
| €2.000 | 16428 / 10488 | 10782 | 219 | 126 | -€6,14 | -€527,80 | -€214,01 |
| €5.000 | 16428 / 10488 | 10782 | 219 | 126 | -€15,36 | -€1.318,57 | -€534,65 |

Met één pot: je pakt een moment als je geld vrij is, bij gelijke start het beste. "Tegelijk open" zegt hoeveel potten je nodig had om alles te pakken. Bij €100 tot €200 doet een moment alleen mee als de minimale bedragen bekend zijn en eronder liggen; vanaf €500 telt onbekend mee (meestal €1 tot €10).

Vergund bij B: perp- en spotbeurs hebben een MiCA-vergunning voor spot. Of de EU-dochter perps aan Nederlandse particulieren geeft, is niet nagekeken (GOK, vaak niet of beperkt). De som is lineair in de inleg (GOK): bij een dunne perp kost een grotere order meer dan de laatste prijs.

## C. Stablecoins

**C1, tussen beurzen** (dezelfde stablecoin goedkoper kopen dan elders verkopen, na alle kosten): 9232 momenten, waarvan **2588 echt**.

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
| 2026-12-05 | 76 / 17 / 59 | €2,42 | 16 min |
| 2026-12-06 | 48 / 11 / 37 | €6,29 | 5,4 uur |
| 2026-12-07 | 52 / 28 / 24 | €0,16 | 3 min |
| 2026-12-08 | 7 / 0 / 7 | €8,25 | 5,4 uur |

| Inleg | Kan meedoen (alle / MiCA) | Minimum onbekend | Tegelijk open (hoogst) | Met één pot gepakt | Mediane winst per keer | Winst met één pot | Per week (GOK) |
|---|---|---|---|---|---|---|---|
| €100 | 1539 / 709 | 1049 | 12 | 293 | €0,00 | €16,97 | €6,88 |
| €150 | 1539 / 709 | 1049 | 12 | 293 | €0,01 | €57,80 | €23,44 |
| €200 | 1539 / 709 | 1049 | 12 | 293 | €0,02 | €98,53 | €39,95 |
| €500 | 2588 / 931 | 1049 | 12 | 327 | €0,08 | €354,56 | €143,76 |
| €2.000 | 2588 / 931 | 1049 | 12 | 327 | €0,37 | €1.466,23 | €594,52 |
| €5.000 | 2588 / 931 | 1049 | 12 | 327 | €0,52 | €3.474,75 | €1.408,92 |

Met één pot: je pakt een moment als je geld vrij is, bij gelijke start het beste. "Tegelijk open" zegt hoeveel potten je nodig had om alles te pakken. Bij €100 tot €200 doet een moment alleen mee als de minimale bedragen bekend zijn en eronder liggen; vanaf €500 telt onbekend mee (meestal €1 tot €10).

**C2, naast de gewone prijs** (minstens 0,3% naast de basislijn: de mediaan per dag over de laatste 45 dagen): 4972 momenten met basislijn, waarvan 3356 met minstens €100 op het boek en **2253 met winst na 2 keer takerkosten** (bij de eerste meting). Zonder basislijn (munt te nieuw of geen bron, niet geteld): 80. Geen arbitrage: je wint alleen als de koers naar zijn gewone prijs terugkomt (GOK).

Meest gezien: USDQ-USD op kraken (duur) 648 keer, EURQ-USD op kraken (duur) 419 keer, USDT-EUR op bitget (duur) 394 keer, EURQ-EUR op kraken (duur) 297 keer, USDC-USD op bitfinex (duur) 182 keer, USDT-EUR op kucoin (duur) 176 keer, USDC-EUR op bitget (duur) 159 keer, FDUSD-USDT op gate (goedkoop) 143 keer.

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
| 2026-12-05 | 130 / 95 / 35 | €0,96 | 11 min |
| 2026-12-06 | 55 / 36 / 19 | €0,91 | 41 min |
| 2026-12-07 | 176 / 167 / 9 | €0,21 | 1 min |
| 2026-12-08 | 113 / 110 / 3 | €0,82 | 1 min |

| Inleg | Kan meedoen (alle / MiCA) | Minimum onbekend | Tegelijk open (hoogst) | Met één pot gepakt | Mediane winst per keer | Winst met één pot | Per week (GOK) |
|---|---|---|---|---|---|---|---|
| €100 | 2247 / 1396 | 6 | 16 | 313 | €0,11 | €120,43 | €48,83 |
| €150 | 2247 / 1396 | 6 | 16 | 335 | €0,16 | €188,64 | €76,49 |
| €200 | 2247 / 1396 | 6 | 16 | 353 | €0,21 | €243,16 | €98,59 |
| €500 | 2253 / 1396 | 6 | 16 | 377 | €0,51 | €516,87 | €209,58 |
| €2.000 | 2253 / 1396 | 6 | 16 | 377 | €2,01 | €1.858,61 | €753,62 |
| €5.000 | 2253 / 1396 | 6 | 16 | 382 | €4,46 | €4.251,53 | €1.723,89 |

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

