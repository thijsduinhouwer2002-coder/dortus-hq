# Kansenradar: rapport

Gemaakt 2026-12-06 09:30 UTC. Gemeten: **372,0 uur** in 74 run(s). Cijfers zijn GEZIEN (eigen metingen uit openbare API's), behalve waar GOK staat. Uitleg: `onderzoek/ai-handel/radar/README.md`.

## Het antwoord tot nu toe

- **A, nieuwe noteringen:** 135 nieuwe munten gezien, 54 echte prijsverschillen daarna; met één pot van €150 had je 26 keer kunnen instappen, samen €46,36.
- **B, funding-pieken:** 14698 pieken afgerond met spot en perp, waarvan 634 met winst na alle kosten bij €150; met één pot van €150 had je 75 keer kunnen instappen, samen -€18,25 (van €150 gaat €100 in de positie, GOK).
- **C1, stablecoin tussen beurzen:** 2485 echte momenten; met één pot van €150 had je 285 keer kunnen instappen, samen €39,19.
- **C2, stablecoin naast zijn gewone prijs:** 1918 momenten met winst na kosten; met één pot van €150 had je 295 keer kunnen instappen, samen €165,14. Dit is geen arbitrage: je wint alleen als de koers terugkomt.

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
| €100 | 35 / 0 | 19 | 2 | 26 | €0,92 | €35,59 | €16,07 |
| €150 | 35 / 0 | 19 | 2 | 26 | €1,09 | €46,36 | €20,94 |
| €200 | 35 / 0 | 19 | 2 | 26 | €1,10 | €50,77 | €22,93 |
| €500 | 54 / 0 | 19 | 3 | 26 | €1,10 | €64,01 | €28,91 |
| €2.000 | 54 / 0 | 19 | 3 | 26 | €1,10 | €64,01 | €28,91 |
| €5.000 | 54 / 0 | 19 | 3 | 26 | €1,10 | €64,01 | €28,91 |

Met één pot: je pakt een moment als je geld vrij is, bij gelijke start het beste. "Tegelijk open" zegt hoeveel potten je nodig had om alles te pakken. Bij €100 tot €200 doet een moment alleen mee als de minimale bedragen bekend zijn en eronder liggen; vanaf €500 telt onbekend mee (meestal €1 tot €10).

## B. Funding-pieken

Positieve pieken (boven 0,1% per 8 uur, uit onder 0,05% na minstens één verrekening): **14698 afgerond en te rekenen**. Verder: spotkoers onbekend 1, andere munt met dezelfde naam 519, geen spotmarkt 5441, onderbroken door een te lang gat tussen runs 261; negatieve pieken 27622 (dan moet je spot shorten, dat kan een particulier meestal niet). Open pieken gaan mee naar de volgende run, dus een piek betaalt maar één keer de kosten.

Som per piek: verrekende funding, min 4 keer takerkosten (spot in en uit, perp in en uit), plus of min het prijsverschil tussen spot en perp, min één keer overmaken (opname van USDT of USDC) als spot en perp op twee beurzen zitten. Inleg = 2/3 spot en 1/3 onderpand voor de short bij 2x hefboom (GOK). Bij 2x kan een sprong van ±50% de short liquideren; dat zit niet in de som.

| Begin | Perp | Munt | Spot | Hoogste funding per 8 uur | Ontvangen funding | Kosten | Prijsverschil | Overmaken | Netto | Winst bij €150 | Duur | Handel per dag |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 12-02 08:04 | bingx | MEME | bingx | 3,68% | -1,80% (1 keer) | 0,30% | 58,36% | €0,00 | **56,26%** | €56,26 | 3,9 uur | $0,0 mln |
| 12-02 08:02 | gate | MEME | gate | 4,00% | -2,00% (1 keer) | 0,55% | 56,06% | €0,00 | **53,51%** | €53,51 | 4,0 uur | $0,0 mln |
| 11-24 12:40 | hyperliquid | ACE | mexc | 4,00% | 8,35% (18 keer) | 0,19% | 12,03% | €0,01 | **20,19%** | €20,18 | 17,5 uur | $2,9 mln |
| 12-03 14:42 | gate | BULLA | mexc | 15,95% | 16,98% (42 keer) | 0,31% | 0,02% | €0,01 | **16,69%** | €16,68 | 57,3 uur | $1,6 mln |
| 11-27 18:13 | kucoin | THE | mexc | 3,42% | -1,67% (1 keer) | 0,28% | 12,78% | €0,01 | **10,83%** | €10,82 | 108 min | $0,0 mln |
| 11-25 10:00 | gate | GUA | gate | 0,23% | 0,06% (1 keer) | 0,55% | 9,98% | €0,00 | **9,49%** | €9,49 | 2,1 uur | $4,4 mln |
| 11-20 16:08 | kraken | MNT | kraken | 4,00% | 7,22% (15 keer) | 1,70% | 2,71% | €0,00 | **8,23%** | €8,23 | 15,1 uur | $0,0 mln |
| 11-30 00:01 | gate | EUL | gate | 4,00% | -1,30% (1 keer) | 0,55% | 9,13% | €0,00 | **7,29%** | €7,29 | 4,2 uur | $0,1 mln |
| 11-23 13:16 | gate | 牛逼 | mexc | 0,17% | 0,00% (1 keer) | 0,31% | 7,33% | €0,01 | **7,02%** | €7,01 | 62 min | $0,1 mln |
| 11-27 12:35 | bingx | MONTRA | mexc | 0,16% | -0,02% (1 keer) | 0,26% | 6,91% | €0,01 | **6,63%** | €6,62 | 3,4 uur | $0,0 mln |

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
| 2026-12-03 | 1073 / 709 / 364 | -€3,90 | 63 min |
| 2026-12-04 | 1178 / 740 / 438 | -€3,80 | 60 min |
| 2026-12-05 | 1121 / 718 / 403 | -€3,90 | 82 min |
| 2026-12-06 | 312 / 207 / 105 | -€4,13 | 100 min |

| Inleg | Kan meedoen (alle / MiCA) | Minimum onbekend | Tegelijk open (hoogst) | Met één pot gepakt | Mediane winst per keer | Winst met één pot | Per week (GOK) |
|---|---|---|---|---|---|---|---|
| €100 | 4951 / 4156 | 9707 | 130 | 76 | -€0,30 | -€12,50 | -€5,65 |
| €150 | 4976 / 4177 | 9707 | 130 | 75 | -€0,45 | -€18,25 | -€8,24 |
| €200 | 4979 / 4180 | 9707 | 130 | 74 | -€0,59 | -€22,60 | -€10,21 |
| €500 | 14698 / 9430 | 9707 | 217 | 123 | -€1,53 | -€144,08 | -€65,07 |
| €2.000 | 14698 / 9430 | 9707 | 217 | 123 | -€6,12 | -€574,68 | -€259,55 |
| €5.000 | 14698 / 9430 | 9707 | 217 | 123 | -€15,30 | -€1.435,79 | -€648,46 |

Met één pot: je pakt een moment als je geld vrij is, bij gelijke start het beste. "Tegelijk open" zegt hoeveel potten je nodig had om alles te pakken. Bij €100 tot €200 doet een moment alleen mee als de minimale bedragen bekend zijn en eronder liggen; vanaf €500 telt onbekend mee (meestal €1 tot €10).

Vergund bij B: perp- en spotbeurs hebben een MiCA-vergunning voor spot. Of de EU-dochter perps aan Nederlandse particulieren geeft, is niet nagekeken (GOK, vaak niet of beperkt). De som is lineair in de inleg (GOK): bij een dunne perp kost een grotere order meer dan de laatste prijs.

## C. Stablecoins

**C1, tussen beurzen** (dezelfde stablecoin goedkoper kopen dan elders verkopen, na alle kosten): 8710 momenten, waarvan **2485 echt**.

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
| 2026-12-06 | 4 / 0 / 4 | -€0,51 | 15 s |

| Inleg | Kan meedoen (alle / MiCA) | Minimum onbekend | Tegelijk open (hoogst) | Met één pot gepakt | Mediane winst per keer | Winst met één pot | Per week (GOK) |
|---|---|---|---|---|---|---|---|
| €100 | 1505 / 707 | 980 | 12 | 285 | €0,00 | €4,61 | €2,08 |
| €150 | 1505 / 707 | 980 | 12 | 285 | €0,01 | €39,19 | €17,70 |
| €200 | 1505 / 707 | 980 | 12 | 285 | €0,02 | €73,67 | €33,27 |
| €500 | 2485 / 892 | 980 | 12 | 319 | €0,08 | €290,14 | €131,04 |
| €2.000 | 2485 / 892 | 980 | 12 | 319 | €0,35 | €1.208,97 | €546,02 |
| €5.000 | 2485 / 892 | 980 | 12 | 319 | €0,49 | €2.841,44 | €1.283,30 |

Met één pot: je pakt een moment als je geld vrij is, bij gelijke start het beste. "Tegelijk open" zegt hoeveel potten je nodig had om alles te pakken. Bij €100 tot €200 doet een moment alleen mee als de minimale bedragen bekend zijn en eronder liggen; vanaf €500 telt onbekend mee (meestal €1 tot €10).

**C2, naast de gewone prijs** (minstens 0,3% naast de basislijn: de mediaan per dag over de laatste 45 dagen): 4027 momenten met basislijn, waarvan 2959 met minstens €100 op het boek en **1918 met winst na 2 keer takerkosten** (bij de eerste meting). Zonder basislijn (munt te nieuw of geen bron, niet geteld): 72. Geen arbitrage: je wint alleen als de koers naar zijn gewone prijs terugkomt (GOK).

Meest gezien: USDQ-USD op kraken (duur) 648 keer, USDT-EUR op bitget (duur) 386 keer, EURQ-EUR op kraken (duur) 286 keer, EURQ-USD op kraken (duur) 271 keer, USDC-USD op bitfinex (duur) 182 keer, USDC-EUR op bitget (duur) 151 keer, USDT-EUR op kucoin (duur) 132 keer, FDUSD-USDT op gate (goedkoop) 125 keer.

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
| 2026-12-06 | 9 / 5 / 4 | €1,08 | 45 s |

| Inleg | Kan meedoen (alle / MiCA) | Minimum onbekend | Tegelijk open (hoogst) | Met één pot gepakt | Mediane winst per keer | Winst met één pot | Per week (GOK) |
|---|---|---|---|---|---|---|---|
| €100 | 1912 / 1088 | 6 | 16 | 273 | €0,11 | €104,25 | €47,08 |
| €150 | 1912 / 1088 | 6 | 16 | 295 | €0,16 | €165,14 | €74,58 |
| €200 | 1912 / 1088 | 6 | 16 | 313 | €0,21 | €212,70 | €96,06 |
| €500 | 1918 / 1088 | 6 | 16 | 337 | €0,52 | €445,23 | €201,08 |
| €2.000 | 1918 / 1088 | 6 | 16 | 337 | €2,02 | €1.581,55 | €714,29 |
| €5.000 | 1918 / 1088 | 6 | 16 | 342 | €4,53 | €3.576,34 | €1.615,21 |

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

