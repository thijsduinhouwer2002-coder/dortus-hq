# Kansenradar: rapport

Gemaakt 2026-12-01 10:04 UTC. Gemeten: **271,4 uur** in 55 run(s). Cijfers zijn GEZIEN (eigen metingen uit openbare API's), behalve waar GOK staat. Uitleg: `onderzoek/ai-handel/radar/README.md`.

## Het antwoord tot nu toe

- **A, nieuwe noteringen:** 118 nieuwe munten gezien, 43 echte prijsverschillen daarna; met één pot van €150 had je 19 keer kunnen instappen, samen €22,05.
- **B, funding-pieken:** 9914 pieken afgerond met spot en perp, waarvan 433 met winst na alle kosten bij €150; met één pot van €150 had je 55 keer kunnen instappen, samen -€17,20 (van €150 gaat €100 in de positie, GOK).
- **C1, stablecoin tussen beurzen:** 1929 echte momenten; met één pot van €150 had je 239 keer kunnen instappen, samen -€0,65.
- **C2, stablecoin naast zijn gewone prijs:** 1440 momenten met winst na kosten; met één pot van €150 had je 266 keer kunnen instappen, samen €114,56. Dit is geen arbitrage: je wint alleen als de koers terugkomt.

Alle sommen zijn een **bovengrens (GOK)**: we kijken elke 15 seconden tot 3 minuten, snelle partijen elke milliseconde. Wat we zien, is vaak al deels weg voor een gewone gebruiker zijn order plaatst. Apart gezet en niet geteld: 823 regels uit de eerste uren (oude code of het oude Kraken-tarief, zie onderaan).

## A. Nieuwe noteringen

Nieuwe munten op een beurs: **118** (waarvan 2 bij de eerste vergelijking na de start: die kunnen in het gat tussen twee runs genoteerd zijn); 67 stonden al op een andere beurs met dezelfde quote. Prijsverschillen daarna: 500, waarvan **43 echt**.

| Tijd | Beurs | Munt | Al op | Opnemen / storten op de nieuwe beurs |
|---|---|---|---|---|
| 11-30 09:03 | mexc (grijs) | 奶蛙-USDT | - | onbekend / onbekend |
| 11-30 10:30 | poloniex (grijs) | M-USDT | bitget, gate, mexc, htx | dicht / open |
| 11-30 10:42 | poloniex (grijs) | NIGHT-USDT | bitget, gate, kucoin, mexc, okx, htx, xt | dicht / open |
| 11-30 11:39 | mexc (grijs) | XTEN-USDT | - | onbekend / onbekend |
| 11-30 15:00 | kraken | XTEN-USD | - | open / open |
| 11-30 15:00 | gate | XTEN-USDT | mexc | dicht / open |
| 11-30 15:09 | bitvavo | XTEN-EUR | - | open / open |
| 12-01 05:57 | bitget (grijs) | RARTY-USDT | - | open / open |
| 12-01 06:00 | bitget (grijs) | RANTD-USDT | - | open / open |
| 12-01 06:00 | bitget (grijs) | RANTO-USDT | - | open / open |
| 12-01 07:00 | bingx | SELF-USDT | - | onbekend / onbekend |
| 12-01 10:02 | bitvavo | CLEAR-EUR | - | open / open |
| 12-01 10:02 | kucoin | GOOGLX-USDT | gate, mexc, bingx, xt | dicht / open |
| 12-01 10:02 | kucoin | QQQX-USDT | gate, xt | dicht / open |
| 12-01 10:02 | kucoin | SPYX-USDT | gate, mexc, bingx | dicht / open |

**Echte momenten A, per dag**

| Dag | Aantal (alle / MiCA / grijs) | Mediane winst bij €500 | Mediane duur |
|---|---|---|---|
| 2026-11-25 | 43 / 0 / 43 | €0,98 | 3 min |

| Inleg | Kan meedoen (alle / MiCA) | Minimum onbekend | Tegelijk open (hoogst) | Met één pot gepakt | Mediane winst per keer | Winst met één pot | Per week (GOK) |
|---|---|---|---|---|---|---|---|
| €100 | 27 / 0 | 16 | 2 | 19 | €0,80 | €16,66 | €10,31 |
| €150 | 27 / 0 | 16 | 2 | 19 | €1,04 | €22,05 | €13,65 |
| €200 | 27 / 0 | 16 | 2 | 19 | €1,04 | €22,46 | €13,91 |
| €500 | 43 / 0 | 16 | 3 | 19 | €1,04 | €23,84 | €14,76 |
| €2.000 | 43 / 0 | 16 | 3 | 19 | €1,04 | €23,84 | €14,76 |
| €5.000 | 43 / 0 | 16 | 3 | 19 | €1,04 | €23,84 | €14,76 |

Met één pot: je pakt een moment als je geld vrij is, bij gelijke start het beste. "Tegelijk open" zegt hoeveel potten je nodig had om alles te pakken. Bij €100 tot €200 doet een moment alleen mee als de minimale bedragen bekend zijn en eronder liggen; vanaf €500 telt onbekend mee (meestal €1 tot €10).

## B. Funding-pieken

Positieve pieken (boven 0,1% per 8 uur, uit onder 0,05% na minstens één verrekening): **9914 afgerond en te rekenen**. Verder: spotkoers onbekend 0, andere munt met dezelfde naam 355, geen spotmarkt 4150, onderbroken door een te lang gat tussen runs 0; negatieve pieken 18685 (dan moet je spot shorten, dat kan een particulier meestal niet). Open pieken gaan mee naar de volgende run, dus een piek betaalt maar één keer de kosten.

Som per piek: verrekende funding, min 4 keer takerkosten (spot in en uit, perp in en uit), plus of min het prijsverschil tussen spot en perp, min één keer overmaken (opname van USDT of USDC) als spot en perp op twee beurzen zitten. Inleg = 2/3 spot en 1/3 onderpand voor de short bij 2x hefboom (GOK). Bij 2x kan een sprong van ±50% de short liquideren; dat zit niet in de som.

| Begin | Perp | Munt | Spot | Hoogste funding per 8 uur | Ontvangen funding | Kosten | Prijsverschil | Overmaken | Netto | Winst bij €150 | Duur | Handel per dag |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 11-24 12:40 | hyperliquid | ACE | mexc | 4,00% | 8,35% (18 keer) | 0,19% | 12,03% | €0,01 | **20,19%** | €20,18 | 17,5 uur | $2,9 mln |
| 11-27 18:13 | kucoin | THE | mexc | 3,42% | -1,67% (1 keer) | 0,28% | 12,78% | €0,01 | **10,83%** | €10,82 | 108 min | $0,0 mln |
| 11-25 10:00 | gate | GUA | gate | 0,23% | 0,06% (1 keer) | 0,55% | 9,98% | €0,00 | **9,49%** | €9,49 | 2,1 uur | $4,4 mln |
| 11-20 16:08 | kraken | MNT | kraken | 4,00% | 7,22% (15 keer) | 1,70% | 2,71% | €0,00 | **8,23%** | €8,23 | 15,1 uur | $0,0 mln |
| 11-30 00:01 | gate | EUL | gate | 4,00% | -1,30% (1 keer) | 0,55% | 9,13% | €0,00 | **7,29%** | €7,29 | 4,2 uur | $0,1 mln |
| 11-23 13:16 | gate | 牛逼 | mexc | 0,17% | 0,00% (1 keer) | 0,31% | 7,33% | €0,01 | **7,02%** | €7,01 | 62 min | $0,1 mln |
| 11-27 12:35 | bingx | MONTRA | mexc | 0,16% | -0,02% (1 keer) | 0,26% | 6,91% | €0,01 | **6,63%** | €6,62 | 3,4 uur | $0,0 mln |
| 11-21 14:02 | kucoin | SPORTFUN | bingx | 0,24% | 0,05% (1 keer) | 0,32% | 6,74% | €0,01 | **6,48%** | €6,47 | 2,6 uur | $0,0 mln |
| 11-30 05:05 | kucoin | XMR | kucoin | 0,21% | 0,21% (1 keer) | 0,32% | 6,33% | €0,00 | **6,22%** | €6,22 | 6,5 uur | $23,0 mln |
| 11-29 15:05 | kraken | ZIG | kraken | 2,39% | 0,14% (1 keer) | 1,70% | 5,58% | €0,00 | **4,02%** | €4,02 | 56 min | $0,0 mln |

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
| 2026-11-29 | 676 / 397 / 279 | -€3,25 | 2,6 uur |
| 2026-11-30 | 997 / 618 / 379 | -€3,44 | 80 min |
| 2026-12-01 | 367 / 255 / 112 | -€4,38 | 56 min |

| Inleg | Kan meedoen (alle / MiCA) | Minimum onbekend | Tegelijk open (hoogst) | Met één pot gepakt | Mediane winst per keer | Winst met één pot | Per week (GOK) |
|---|---|---|---|---|---|---|---|
| €100 | 3428 / 2931 | 6460 | 130 | 56 | -€0,30 | -€11,79 | -€7,30 |
| €150 | 3448 / 2947 | 6460 | 130 | 55 | -€0,45 | -€17,20 | -€10,65 |
| €200 | 3451 / 2950 | 6460 | 130 | 54 | -€0,60 | -€21,23 | -€13,14 |
| €500 | 9914 / 6346 | 6460 | 200 | 101 | -€1,47 | -€154,86 | -€95,87 |
| €2.000 | 9914 / 6346 | 6460 | 200 | 101 | -€5,88 | -€618,09 | -€382,65 |
| €5.000 | 9914 / 6346 | 6460 | 200 | 101 | -€14,70 | -€1.544,53 | -€956,19 |

Met één pot: je pakt een moment als je geld vrij is, bij gelijke start het beste. "Tegelijk open" zegt hoeveel potten je nodig had om alles te pakken. Bij €100 tot €200 doet een moment alleen mee als de minimale bedragen bekend zijn en eronder liggen; vanaf €500 telt onbekend mee (meestal €1 tot €10).

Vergund bij B: perp- en spotbeurs hebben een MiCA-vergunning voor spot. Of de EU-dochter perps aan Nederlandse particulieren geeft, is niet nagekeken (GOK, vaak niet of beperkt). De som is lineair in de inleg (GOK): bij een dunne perp kost een grotere order meer dan de laatste prijs.

## C. Stablecoins

**C1, tussen beurzen** (dezelfde stablecoin goedkoper kopen dan elders verkopen, na alle kosten): 6838 momenten, waarvan **1929 echt**.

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
| 2026-12-01 | 33 / 5 / 28 | €0,02 | 10 min |

| Inleg | Kan meedoen (alle / MiCA) | Minimum onbekend | Tegelijk open (hoogst) | Met één pot gepakt | Mediane winst per keer | Winst met één pot | Per week (GOK) |
|---|---|---|---|---|---|---|---|
| €100 | 1116 / 574 | 813 | 12 | 239 | €0,00 | -€21,01 | -€13,01 |
| €150 | 1116 / 574 | 813 | 12 | 239 | €0,01 | -€0,65 | -€0,40 |
| €200 | 1116 / 574 | 813 | 12 | 239 | €0,02 | €19,64 | €12,16 |
| €500 | 1929 / 748 | 813 | 12 | 274 | €0,08 | €149,73 | €92,70 |
| €2.000 | 1929 / 748 | 813 | 12 | 274 | €0,31 | €632,16 | €391,36 |
| €5.000 | 1929 / 748 | 813 | 12 | 274 | €0,38 | €1.453,88 | €900,07 |

Met één pot: je pakt een moment als je geld vrij is, bij gelijke start het beste. "Tegelijk open" zegt hoeveel potten je nodig had om alles te pakken. Bij €100 tot €200 doet een moment alleen mee als de minimale bedragen bekend zijn en eronder liggen; vanaf €500 telt onbekend mee (meestal €1 tot €10).

**C2, naast de gewone prijs** (minstens 0,3% naast de basislijn: de mediaan per dag over de laatste 45 dagen): 3023 momenten met basislijn, waarvan 2294 met minstens €100 op het boek en **1440 met winst na 2 keer takerkosten** (bij de eerste meting). Zonder basislijn (munt te nieuw of geen bron, niet geteld): 53. Geen arbitrage: je wint alleen als de koers naar zijn gewone prijs terugkomt (GOK).

Meest gezien: USDQ-USD op kraken (duur) 569 keer, USDT-EUR op bitget (duur) 341 keer, EURQ-EUR op kraken (duur) 270 keer, EURQ-USD op kraken (duur) 224 keer, USDC-USD op bitfinex (duur) 170 keer, USDT-EUR op kucoin (duur) 130 keer, EURQ-USDT op xt (goedkoop) 93 keer, USDT-EUR op kucoin (goedkoop) 77 keer.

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
| 2026-12-01 | 35 / 8 / 27 | €0,52 | 2 min |

| Inleg | Kan meedoen (alle / MiCA) | Minimum onbekend | Tegelijk open (hoogst) | Met één pot gepakt | Mediane winst per keer | Winst met één pot | Per week (GOK) |
|---|---|---|---|---|---|---|---|
| €100 | 1434 / 783 | 6 | 16 | 244 | €0,10 | €69,99 | €43,33 |
| €150 | 1434 / 783 | 6 | 16 | 266 | €0,16 | €114,56 | €70,92 |
| €200 | 1434 / 783 | 6 | 16 | 284 | €0,21 | €145,95 | €90,36 |
| €500 | 1440 / 783 | 6 | 16 | 291 | €0,51 | €272,60 | €168,76 |
| €2.000 | 1440 / 783 | 6 | 16 | 304 | €2,00 | €1.001,96 | €620,29 |
| €5.000 | 1440 / 783 | 6 | 16 | 305 | €4,46 | €2.217,60 | €1.372,88 |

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

