# Kansenradar: rapport

Gemaakt 2026-12-08 13:59 UTC. Gemeten: **419,7 uur** in 83 run(s). Cijfers zijn GEZIEN (eigen metingen uit openbare API's), behalve waar GOK staat. Uitleg: `onderzoek/ai-handel/radar/README.md`.

## Het antwoord tot nu toe

- **A, nieuwe noteringen:** 138 nieuwe munten gezien, 54 echte prijsverschillen daarna; met één pot van €150 had je 26 keer kunnen instappen, samen €46,36.
- **B, funding-pieken:** 16642 pieken afgerond met spot en perp, waarvan 706 met winst na alle kosten bij €150; met één pot van €150 had je 73 keer kunnen instappen, samen -€9,77 (van €150 gaat €100 in de positie, GOK).
- **C1, stablecoin tussen beurzen:** 2595 echte momenten; met één pot van €150 had je 294 keer kunnen instappen, samen €60,38.
- **C2, stablecoin naast zijn gewone prijs:** 2387 momenten met winst na kosten; met één pot van €150 had je 336 keer kunnen instappen, samen €191,35. Dit is geen arbitrage: je wint alleen als de koers terugkomt.

Alle sommen zijn een **bovengrens (GOK)**: we kijken elke 15 seconden tot 3 minuten, snelle partijen elke milliseconde. Wat we zien, is vaak al deels weg voor een gewone gebruiker zijn order plaatst. Apart gezet en niet geteld: 823 regels uit de eerste uren (oude code of het oude Kraken-tarief, zie onderaan).

## A. Nieuwe noteringen

Nieuwe munten op een beurs: **138** (waarvan 4 bij de eerste vergelijking na de start: die kunnen in het gat tussen twee runs genoteerd zijn); 80 stonden al op een andere beurs met dezelfde quote. Prijsverschillen daarna: 582, waarvan **54 echt**.

| Tijd | Beurs | Munt | Al op | Opnemen / storten op de nieuwe beurs |
|---|---|---|---|---|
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
| 12-08 10:03 | bingx | ADI-USDT | kucoin, mexc | onbekend / onbekend |

**Echte momenten A, per dag**

| Dag | Aantal (alle / MiCA / grijs) | Mediane winst bij €500 | Mediane duur |
|---|---|---|---|
| 2026-11-25 | 43 / 0 / 43 | €0,98 | 3 min |
| 2026-12-03 | 11 / 0 / 11 | €1,80 | 2 min |

| Inleg | Kan meedoen (alle / MiCA) | Minimum onbekend | Tegelijk open (hoogst) | Met één pot gepakt | Mediane winst per keer | Winst met één pot | Per week (GOK) |
|---|---|---|---|---|---|---|---|
| €100 | 35 / 0 | 19 | 2 | 26 | €0,92 | €35,59 | €14,25 |
| €150 | 35 / 0 | 19 | 2 | 26 | €1,09 | €46,36 | €18,55 |
| €200 | 35 / 0 | 19 | 2 | 26 | €1,10 | €50,77 | €20,32 |
| €500 | 54 / 0 | 19 | 3 | 26 | €1,10 | €64,01 | €25,62 |
| €2.000 | 54 / 0 | 19 | 3 | 26 | €1,10 | €64,01 | €25,62 |
| €5.000 | 54 / 0 | 19 | 3 | 26 | €1,10 | €64,01 | €25,62 |

Met één pot: je pakt een moment als je geld vrij is, bij gelijke start het beste. "Tegelijk open" zegt hoeveel potten je nodig had om alles te pakken. Bij €100 tot €200 doet een moment alleen mee als de minimale bedragen bekend zijn en eronder liggen; vanaf €500 telt onbekend mee (meestal €1 tot €10).

## B. Funding-pieken

Positieve pieken (boven 0,1% per 8 uur, uit onder 0,05% na minstens één verrekening): **16642 afgerond en te rekenen**. Verder: spotkoers onbekend 1, andere munt met dezelfde naam 580, geen spotmarkt 6007, onderbroken door een te lang gat tussen runs 379; negatieve pieken 31874 (dan moet je spot shorten, dat kan een particulier meestal niet). Open pieken gaan mee naar de volgende run, dus een piek betaalt maar één keer de kosten.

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
| 2026-12-07 | 809 / 504 / 305 | -€3,30 | 66 min |
| 2026-12-08 | 483 / 294 / 189 | -€3,96 | 61 min |

| Inleg | Kan meedoen (alle / MiCA) | Minimum onbekend | Tegelijk open (hoogst) | Met één pot gepakt | Mediane winst per keer | Winst met één pot | Per week (GOK) |
|---|---|---|---|---|---|---|---|
| €100 | 5675 / 4708 | 10921 | 138 | 74 | -€0,30 | -€6,86 | -€2,75 |
| €150 | 5701 / 4730 | 10921 | 138 | 73 | -€0,45 | -€9,77 | -€3,91 |
| €200 | 5704 / 4733 | 10921 | 138 | 72 | -€0,60 | -€11,31 | -€4,53 |
| €500 | 16642 / 10601 | 10921 | 219 | 128 | -€1,54 | -€136,89 | -€54,79 |
| €2.000 | 16642 / 10601 | 10921 | 219 | 128 | -€6,14 | -€545,85 | -€218,47 |
| €5.000 | 16642 / 10601 | 10921 | 219 | 128 | -€15,36 | -€1.363,69 | -€545,80 |

Met één pot: je pakt een moment als je geld vrij is, bij gelijke start het beste. "Tegelijk open" zegt hoeveel potten je nodig had om alles te pakken. Bij €100 tot €200 doet een moment alleen mee als de minimale bedragen bekend zijn en eronder liggen; vanaf €500 telt onbekend mee (meestal €1 tot €10).

Vergund bij B: perp- en spotbeurs hebben een MiCA-vergunning voor spot. Of de EU-dochter perps aan Nederlandse particulieren geeft, is niet nagekeken (GOK, vaak niet of beperkt). De som is lineair in de inleg (GOK): bij een dunne perp kost een grotere order meer dan de laatste prijs.

## C. Stablecoins

**C1, tussen beurzen** (dezelfde stablecoin goedkoper kopen dan elders verkopen, na alle kosten): 9268 momenten, waarvan **2595 echt**.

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
| 2026-12-08 | 14 / 0 / 14 | €8,15 | 5,4 uur |

| Inleg | Kan meedoen (alle / MiCA) | Minimum onbekend | Tegelijk open (hoogst) | Met één pot gepakt | Mediane winst per keer | Winst met één pot | Per week (GOK) |
|---|---|---|---|---|---|---|---|
| €100 | 1542 / 709 | 1053 | 12 | 294 | €0,00 | €18,68 | €7,48 |
| €150 | 1542 / 709 | 1053 | 12 | 294 | €0,01 | €60,38 | €24,17 |
| €200 | 1542 / 709 | 1053 | 12 | 294 | €0,02 | €101,97 | €40,81 |
| €500 | 2595 / 931 | 1053 | 12 | 328 | €0,08 | €363,18 | €145,36 |
| €2.000 | 2595 / 931 | 1053 | 12 | 328 | €0,37 | €1.500,76 | €600,66 |
| €5.000 | 2595 / 931 | 1053 | 12 | 328 | €0,53 | €3.559,54 | €1.424,67 |

Met één pot: je pakt een moment als je geld vrij is, bij gelijke start het beste. "Tegelijk open" zegt hoeveel potten je nodig had om alles te pakken. Bij €100 tot €200 doet een moment alleen mee als de minimale bedragen bekend zijn en eronder liggen; vanaf €500 telt onbekend mee (meestal €1 tot €10).

**C2, naast de gewone prijs** (minstens 0,3% naast de basislijn: de mediaan per dag over de laatste 45 dagen): 5151 momenten met basislijn, waarvan 3490 met minstens €100 op het boek en **2387 met winst na 2 keer takerkosten** (bij de eerste meting). Zonder basislijn (munt te nieuw of geen bron, niet geteld): 81. Geen arbitrage: je wint alleen als de koers naar zijn gewone prijs terugkomt (GOK).

Meest gezien: USDQ-USD op kraken (duur) 648 keer, EURQ-USD op kraken (duur) 480 keer, USDT-EUR op bitget (duur) 395 keer, EURQ-EUR op kraken (duur) 298 keer, USDP-USDT op gate (duur) 209 keer, USDC-USD op bitfinex (duur) 182 keer, USDT-EUR op kucoin (duur) 176 keer, USDC-EUR op bitget (duur) 160 keer.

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
| 2026-12-08 | 247 / 242 / 5 | €0,57 | 2 min |

| Inleg | Kan meedoen (alle / MiCA) | Minimum onbekend | Tegelijk open (hoogst) | Met één pot gepakt | Mediane winst per keer | Winst met één pot | Per week (GOK) |
|---|---|---|---|---|---|---|---|
| €100 | 2381 / 1528 | 6 | 16 | 314 | €0,11 | €122,24 | €48,92 |
| €150 | 2381 / 1528 | 6 | 16 | 336 | €0,16 | €191,35 | €76,59 |
| €200 | 2381 / 1528 | 6 | 16 | 354 | €0,21 | €246,77 | €98,77 |
| €500 | 2387 / 1528 | 6 | 16 | 378 | €0,51 | €525,90 | €210,49 |
| €2.000 | 2387 / 1528 | 6 | 16 | 378 | €2,01 | €1.894,72 | €758,34 |
| €5.000 | 2387 / 1528 | 6 | 16 | 383 | €4,46 | €4.341,51 | €1.737,64 |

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

