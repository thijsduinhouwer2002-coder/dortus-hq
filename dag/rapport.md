# Schaduwbot Polymarket: rapport

Denkbeeldige makerbot in jonge temperatuurmarkten. Geen account, geen geld, niets geplaatst. Beloning = GOK (formule van Polymarket; voor de concurrentie een ondergrens en een hoge schatting). Vullingen en verlies = GEZIEN (echte trades en gemeten midden), behalve waar GOK staat.

**Met €150: netto $-1.66 tot $1.77 per dag (GOK)**, in 2 gemiddelde markten tegelijk (variant 1c, ondergrens tot hoge schatting van de beloning, min het verlies op vullingen).

Gemeten: 42 runs, 14103 minuten (235.1 uur) (GEZIEN). Markten in de data: 6054. Uitslag bekend voor 4825 markten.

## Variant 1c (orders op 1 cent van het midden)

| Dag (UTC) | Minuten gemeten | Markten gem. | Orders op het boek gem. | Hoogste stand voorraadgeld | Beloning ondergrens tot hoge schatting (GOK) | Vullingen los / streng | Gevuld | Resultaat vullingen 1 uur later | Tegen uitslag | Netto (ondergrens tot hoge schatting, alleen vullingen met prijs 1 uur later) |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-19 | 895 | 245 | $4,642 | $4,694 | $220 tot $466 | 2987 / 2103 | $9,892 | $-203 (14 nog zonder prijs) | $-543 (2987 van 2987 beslist) | $16.92 tot $262 |
| 2026-11-20 | 1420 | 254 | $4,828 | $9,026 | $410 tot $843 | 4074 / 2965 | $13,129 | $-370 (114 nog zonder prijs) | $-325 (4074 van 4074 beslist) | $40.19 tot $473 |
| 2026-11-21 | 1410 | 216 | $4,096 | $10,171 | $343 tot $704 | 4798 / 3271 | $15,012 | $-538 (97 nog zonder prijs) | $-427 (4798 van 4798 beslist) | $-195 tot $166 |
| 2026-11-22 | 1432 | 191 | $3,616 | $9,582 | $352 tot $709 | 4422 / 3346 | $14,301 | $-490 (36 nog zonder prijs) | $-380 (4422 van 4422 beslist) | $-138 tot $220 |
| 2026-11-23 | 1432 | 168 | $3,195 | $8,779 | $329 tot $661 | 4847 / 3681 | $15,405 | $-400 (38 nog zonder prijs) | $-243 (4847 van 4847 beslist) | $-71.36 tot $261 |
| 2026-11-24 | 1434 | 162 | $3,042 | $7,728 | $301 tot $621 | 4307 / 3017 | $14,667 | $-298 (35 nog zonder prijs) | $-255 (4307 van 4307 beslist) | $3.18 tot $324 |
| 2026-11-25 | 1433 | 181 | $3,388 | $8,264 | $468 tot $990 | 5217 / 3326 | $18,436 | $-513 (39 nog zonder prijs) | $-1,107 (5172 van 5217 beslist) | $-45.16 tot $476 |
| 2026-11-26 | 1435 | 205 | $3,842 | $9,065 | $377 tot $805 | 5217 / 3336 | $19,178 | $-654 (32 nog zonder prijs) | $-710 (4763 van 5217 beslist) | $-277 tot $151 |
| 2026-11-27 | 1433 | 209 | $3,926 | $10,055 | $394 tot $831 | 4933 / 3176 | $18,346 | $-571 (41 nog zonder prijs) | $-39.06 (2525 van 4933 beslist) | $-177 tot $259 |
| 2026-11-28 | 1431 | 201 | $3,765 | $10,333 | $366 tot $785 | 5255 / 3510 | $19,446 | $-641 (32 nog zonder prijs) | $11.30 (44 van 5255 beslist) | $-275 tot $144 |
| 2026-11-29 | 348 | 187 | $3,496 | $9,702 | $66.94 tot $144 | 1014 / 667 | $3,485 | $-70.90 (169 nog zonder prijs) | $0.00 (0 van 1014 beslist) | $-3.96 tot $72.69 |
| **Totaal** | 14103 | | $3,794 | $10,333 | $3,628 tot $7,559 | 47071 / 32398 | $161,297 | $-4,749 | $-4,017 | $-1,122 tot $2,810 |

Resultaat vullingen 5 minuten later (vroege aanwijzing, GEZIEN): $-3,826 over 46969 vullingen en $160,947, dus -2.38% per gevulde dollar.

Verlies per gevulde dollar, 1 uur later: -2.98% over $159,618 (GEZIEN; B mat −1,05% voor alle makers binnen 1 cent, D −0,1 tot −0,3% voor alle makers in temperatuurmarkten). Alleen strenge vullingen: -3.96%.

**Opgeschaald (GOK):** per dag $-120 (ondergrens) tot $282 (hoge schatting) netto (gemeten minuten × 1440 / 14103).

647 van de 47071 vullingen ($1,680) hebben nog geen prijs 1 uur later. Die tellen niet als 0: hun verlies is geschat met het verlies per dollar van de andere vullingen (1 uur later, -2.98%): $-49.97 (GOK).

Geld dat de bot nodig had: gemiddeld $3,794 in open orders plus de hoogste stand van $10,333 vastzittend in gevulde voorraad tot de uitslag (JA en NEE per markt tegen elkaar weggestreept; vrij ±30 uur na het begin van de dag, GOK) = **$14,126**. De voorraad groeit tot de eerste markten beslist zijn (2 tot 3 dagen na de start), dus tot dan is dit getal te laag.

| Inleg | Te gebruiken (× 1.0 $/€, hooguit orders plus voorraad) | Netto over 90 dagen (GOK) |
|---|---|---|
| €2,000 | $2,000 | $-1,524 tot $3,591 |
| €5,000 | $5,000 | $-3,811 tot $8,977 |

Opschalen gaat lineair met het geld dat de bot nodig had (orders plus voorraad), en nooit daarboven: meer geld in dezelfde markten geeft geen evenredig grotere beloning (je deelt de pot). Kansspelbelasting (37,8%, mogelijk) en het verbod in Nederland staan hier niet in; zie README.

Tegen de uitslag (de bot houdt zijn voorraad tot de uitslag): $-4,017 over 37939 vullingen en $127,198, dus -3.16% per gevulde dollar (GEZIEN).

- Hoogste temperatuur: 5 minuten later -2.28% per dollar over 44501 vullingen, 1 uur later -2.90% over 43928 (GEZIEN).
- Laagste temperatuur: 5 minuten later -4.13% per dollar over 2468 vullingen, 1 uur later -4.30% over 2423 (GEZIEN).

## Variant 3c (orders op 3 cent van het midden)

| Dag (UTC) | Minuten gemeten | Markten gem. | Orders op het boek gem. | Hoogste stand voorraadgeld | Beloning ondergrens tot hoge schatting (GOK) | Vullingen los / streng | Gevuld | Resultaat vullingen 1 uur later | Tegen uitslag | Netto (ondergrens tot hoge schatting, alleen vullingen met prijs 1 uur later) |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-19 | 895 | 245 | $4,576 | $1,364 | $51.06 tot $127 | 490 / 352 | $1,800 | $-52.50 (6 nog zonder prijs) | $-84.53 (490 van 490 beslist) | $-1.45 tot $74.53 |
| 2026-11-20 | 1420 | 254 | $4,737 | $3,186 | $98.64 tot $260 | 751 / 478 | $2,718 | $-74.90 (31 nog zonder prijs) | $145 (751 van 751 beslist) | $23.74 tot $185 |
| 2026-11-21 | 1410 | 216 | $4,034 | $4,020 | $86.17 tot $230 | 966 / 606 | $3,482 | $-94.48 (14 nog zonder prijs) | $-66.21 (966 van 966 beslist) | $-8.31 tot $135 |
| 2026-11-22 | 1432 | 191 | $3,551 | $3,943 | $88.97 tot $234 | 867 / 549 | $3,240 | $-71.94 (11 nog zonder prijs) | $-284 (867 van 867 beslist) | $17.03 tot $162 |
| 2026-11-23 | 1432 | 168 | $3,136 | $3,949 | $83.83 tot $220 | 1159 / 776 | $4,375 | $-98.61 (6 nog zonder prijs) | $111 (1159 van 1159 beslist) | $-14.78 tot $122 |
| 2026-11-24 | 1434 | 162 | $3,013 | $3,774 | $73.70 tot $200 | 994 / 591 | $4,078 | $-43.91 (8 nog zonder prijs) | $378 (994 van 994 beslist) | $29.78 tot $156 |
| 2026-11-25 | 1433 | 181 | $3,353 | $4,190 | $109 tot $295 | 1183 / 788 | $4,927 | $-99.80 (7 nog zonder prijs) | $-600 (1175 van 1183 beslist) | $9.30 tot $195 |
| 2026-11-26 | 1435 | 205 | $3,808 | $4,844 | $92.00 tot $246 | 1183 / 787 | $4,920 | $-147 (6 nog zonder prijs) | $124 (1053 van 1183 beslist) | $-54.54 tot $99.60 |
| 2026-11-27 | 1433 | 209 | $3,897 | $5,156 | $99.95 tot $264 | 1113 / 755 | $4,501 | $-117 (5 nog zonder prijs) | $-9.77 (511 van 1113 beslist) | $-17.44 tot $146 |
| 2026-11-28 | 1431 | 201 | $3,735 | $4,894 | $93.23 tot $247 | 1266 / 793 | $4,982 | $-107 (3 nog zonder prijs) | $3.77 (12 van 1266 beslist) | $-14.12 tot $139 |
| 2026-11-29 | 348 | 187 | $3,480 | $4,201 | $16.53 tot $44.98 | 209 / 124 | $721 | $-1.81 (36 nog zonder prijs) | $0.00 (0 van 209 beslist) | $14.72 tot $43.17 |
| **Totaal** | 14103 | | $3,745 | $5,156 | $893 tot $2,367 | 10181 / 6599 | $39,744 | $-909 | $-282 | $-16.05 tot $1,458 |

Resultaat vullingen 5 minuten later (vroege aanwijzing, GEZIEN): $-1,098 over 10152 vullingen en $39,632, dus -2.77% per gevulde dollar.

Verlies per gevulde dollar, 1 uur later: -2.31% over $39,399 (GEZIEN; B mat −1,05% voor alle makers binnen 1 cent, D −0,1 tot −0,3% voor alle makers in temperatuurmarkten). Alleen strenge vullingen: -3.66%.

**Opgeschaald (GOK):** per dag $-2.45 (ondergrens) tot $148 (hoge schatting) netto (gemeten minuten × 1440 / 14103).

133 van de 10181 vullingen ($345) hebben nog geen prijs 1 uur later. Die tellen niet als 0: hun verlies is geschat met het verlies per dollar van de andere vullingen (1 uur later, -2.31%): $-7.97 (GOK).

Geld dat de bot nodig had: gemiddeld $3,745 in open orders plus de hoogste stand van $5,156 vastzittend in gevulde voorraad tot de uitslag (JA en NEE per markt tegen elkaar weggestreept; vrij ±30 uur na het begin van de dag, GOK) = **$8,901**. De voorraad groeit tot de eerste markten beslist zijn (2 tot 3 dagen na de start), dus tot dan is dit getal te laag.

| Inleg | Te gebruiken (× 1.0 $/€, hooguit orders plus voorraad) | Netto over 90 dagen (GOK) |
|---|---|---|
| €2,000 | $2,000 | $-49.60 tot $2,993 |
| €5,000 | $5,000 | $-124 tot $7,483 |

Opschalen gaat lineair met het geld dat de bot nodig had (orders plus voorraad), en nooit daarboven: meer geld in dezelfde markten geeft geen evenredig grotere beloning (je deelt de pot). Kansspelbelasting (37,8%, mogelijk) en het verbod in Nederland staan hier niet in; zie README.

Tegen de uitslag (de bot houdt zijn voorraad tot de uitslag): $-282 over 7978 vullingen en $31,001, dus -0.91% per gevulde dollar (GEZIEN).

- Hoogste temperatuur: 5 minuten later -2.78% per dollar over 9463 vullingen, 1 uur later -2.23% over 9346 (GEZIEN).
- Laagste temperatuur: 5 minuten later -2.61% per dollar over 689 vullingen, 1 uur later -3.36% over 681 (GEZIEN).

## Met weinig geld: €100, €150 en €200 (variant 1c, GOK)

Een kleine inleg staat maar in een paar markten tegelijk. Per markt is nodig: de orders zelf (minimale grootte van die markt, vaak 20 aandelen, soms 100, afgerond op de tick van de markt, zoals gemeten) plus ruimte voor voorraad tot de rem (2 keer de ordergrootte aan de duurste kant). Markten die meer vragen dan de hele inleg vallen af. Gerekend over 2513 markten met minstens 60 gemeten minuten.

| Inleg | Gemiddelde markten: aantal | Beloning per dag | Netto per dag | Achteraf beste markten: aantal | Beloning per dag | Netto per dag |
|---|---|---|---|---|---|---|
| €100 | 1 | $1.58 tot $3.29 | $-0.83 tot $0.88 | 2 | $38.50 tot $73.23 | $-11.60 tot $23.13 |
| €150 | 2 | $3.16 tot $6.59 | $-1.66 tot $1.77 | 3 | $51.48 tot $100 | $-49.79 tot $-1.16 |
| €200 | 3 | $4.74 tot $9.88 | $-2.49 tot $2.65 | 4 | $61.17 tot $117 | $-37.86 tot $17.76 |

Lees zo: per dag = gemeten opbrengst per markt-minuut × 1440 × aantal markten (GOK). "Achteraf beste" kiest de markten die in deze data het meest opleverden per dollar; dat is te mooi, want vooraf weet je niet welke dat zijn. Netto = beloning min het verlies op vullingen 1 uur later; vullingen zonder prijs 1 uur later zijn geschat met het verlies per dollar van de rest (-2.98%). Polymarket betaalt pas uit vanaf $1 beloning per dag (docs Liquidity Rewards); daaronder krijg je niets, maar het verlies op vullingen blijft. Geen belasting of verbod in Nederland meegerekend.

## Per markt (variant 1c)

Slechtste 10 en beste 10 op netto (beloning ondergrens plus resultaat 1 uur later).

| Markt | Minuten | Beloning ondergrens tot hoge schatting (GOK) | Vullingen | 1 uur later | Tegen uitslag |
|---|---|---|---|---|---|
| highest tokyo-on-november-29 15°C | 1948 | $6.61 tot $15.59 | 121 | $-51.29 | $0.00 |
| highest warsaw-on-november-28 -1°C | 3598 | $11.88 tot $22.23 | 73 | $-53.91 | $-50.30 |
| highest wellington-on-november-23 19°C | 1574 | $4.66 tot $9.54 | 70 | $-35.02 | $-59.48 |
| highest dallas-on-november-22 68-69°F | 2374 | $3.83 tot $7.62 | 52 | $-31.50 | $-104 |
| highest seoul-on-november-28 11°C | 1947 | $3.71 tot $8.77 | 98 | $-29.95 | $-28.48 |
| highest paris-on-november-26 6°C | 2083 | $8.96 tot $20.03 | 90 | $-34.19 | $-52.26 |
| highest tokyo-on-november-29 16°C | 1905 | $6.98 tot $15.23 | 93 | $-31.67 | $0.00 |
| highest nyc-on-november-30 62-63°F | 1241 | $1.30 tot $2.76 | 17 | $-24.03 | $0.00 |
| highest helsinki-on-november-28 1°C or higher | 1641 | $5.50 tot $10.67 | 64 | $-28.13 | $-83.64 |
| highest dallas-on-november-22 64-65°F | 2463 | $2.93 tot $6.04 | 36 | $-24.15 | $-54.33 |
| ... | | | | | |
| highest nyc-on-november-28 52-53°F | 4360 | $10.69 tot $20.85 | 42 | $0.65 | $0.00 |
| highest warsaw-on-november-30 0°C | 1478 | $2.34 tot $4.90 | 15 | $9.04 | $0.00 |
| lowest hong-kong-on-november-29 20°C | 1514 | $8.15 tot $14.82 | 34 | $3.52 | $0.00 |
| highest shanghai-on-november-24 13°C | 1688 | $4.18 tot $8.74 | 69 | $7.87 | $3.57 |
| highest helsinki-on-november-20 5°C | 740 | $1.97 tot $3.93 | 35 | $10.10 | $-2.39 |
| highest london-on-november-29 11°C | 2418 | $2.56 tot $6.26 | 56 | $9.77 | $0.00 |
| highest seoul-on-november-24 6°C | 1617 | $3.16 tot $6.36 | 96 | $10.08 | $6.78 |
| highest helsinki-on-november-25 0°C | 1679 | $5.71 tot $10.92 | 69 | $8.72 | $37.98 |
| highest nyc-on-november-26 58-59°F | 6461 | $14.00 tot $24.94 | 66 | $13.88 | $7.47 |
| highest warsaw-on-november-25 5°C | 4353 | $5.15 tot $10.21 | 43 | $115 | $-22.38 |

## Per stad (variant 1c)

| Stad | Beloning ondergrens tot hoge schatting (GOK) | Vullingen | 1 uur later | Netto ondergrens |
|---|---|---|---|---|
| warsaw (highest) | $81.66 tot $163 | 639 | $17.47 | $99.13 |
| chengdu (highest) | $69.79 tot $154 | 774 | $-21.78 | $48.01 |
| miami (lowest) | $61.58 tot $107 | 172 | $-25.17 | $36.41 |
| london (lowest) | $65.19 tot $119 | 428 | $-37.35 | $27.85 |
| paris (lowest) | $72.20 tot $132 | 310 | $-45.99 | $26.21 |
| shanghai (lowest) | $32.92 tot $61.36 | 150 | $-18.13 | $14.79 |
| munich (highest) | $94.17 tot $214 | 1356 | $-79.83 | $14.34 |
| beijing (highest) | $54.09 tot $119 | 816 | $-41.47 | $12.62 |
| singapore (highest) | $67.36 tot $146 | 884 | $-55.26 | $12.11 |
| london (highest) | $79.82 tot $176 | 1720 | $-69.82 | $10.00 |
| sao-paulo (highest) | $47.65 tot $95.51 | 577 | $-45.58 | $2.08 |
| kuala-lumpur (highest) | $42.18 tot $83.12 | 534 | $-40.20 | $1.98 |
| seoul (lowest) | $42.96 tot $82.38 | 239 | $-41.90 | $1.06 |
| milan (highest) | $76.62 tot $156 | 1025 | $-76.15 | $0.47 |
| karachi (highest) | $46.20 tot $91.15 | 445 | $-47.62 | $-1.42 |
| nyc (lowest) | $49.40 tot $84.41 | 299 | $-51.31 | $-1.91 |
| manila (highest) | $38.06 tot $77.64 | 450 | $-40.15 | $-2.09 |
| los-angeles (highest) | $77.41 tot $168 | 1259 | $-79.50 | $-2.09 |
| buenos-aires (highest) | $97.35 tot $216 | 1044 | $-100 | $-2.98 |
| taipei (highest) | $50.73 tot $96.21 | 573 | $-56.48 | $-5.76 |
| chongqing (highest) | $67.32 tot $143 | 633 | $-73.29 | $-5.97 |
| mexico-city (highest) | $58.89 tot $114 | 564 | $-65.94 | $-7.05 |
| shenzhen (highest) | $52.84 tot $112 | 824 | $-60.75 | $-7.91 |
| seoul (highest) | $101 tot $227 | 1553 | $-110 | $-9.12 |
| jeddah (highest) | $36.20 tot $73.11 | 301 | $-46.96 | $-10.76 |
| tokyo (lowest) | $30.05 tot $55.34 | 165 | $-44.55 | $-14.50 |
| ankara (highest) | $48.15 tot $95.09 | 698 | $-64.17 | $-16.02 |
| qingdao (highest) | $37.84 tot $76.21 | 503 | $-55.75 | $-17.91 |
| hong-kong (lowest) | $85.07 tot $181 | 709 | $-103 | $-18.08 |
| chicago (highest) | $69.85 tot $133 | 1180 | $-88.10 | $-18.26 |
| miami (highest) | $86.22 tot $182 | 1363 | $-105 | $-18.64 |
| wuhan (highest) | $70.89 tot $150 | 750 | $-93.92 | $-23.03 |
| nyc (highest) | $104 tot $209 | 1201 | $-130 | $-25.47 |
| moscow (highest) | $46.94 tot $94.12 | 631 | $-76.74 | $-29.81 |
| austin (highest) | $92.13 tot $191 | 1154 | $-124 | $-31.68 |
| amsterdam (highest) | $76.38 tot $163 | 1208 | $-109 | $-32.34 |
| houston (highest) | $101 tot $209 | 1515 | $-135 | $-33.18 |
| san-francisco (highest) | $57.99 tot $113 | 838 | $-98.80 | $-40.81 |
| tel-aviv (highest) | $86.42 tot $183 | 850 | $-131 | $-44.30 |
| lucknow (highest) | $79.55 tot $165 | 884 | $-127 | $-47.52 |
| shanghai (highest) | $67.16 tot $145 | 1319 | $-115 | $-47.58 |
| busan (highest) | $106 tot $230 | 1095 | $-159 | $-53.33 |
| guangzhou (highest) | $69.38 tot $146 | 1029 | $-124 | $-54.34 |
| madrid (highest) | $73.67 tot $160 | 1118 | $-134 | $-60.67 |
| hong-kong (highest) | $53.93 tot $116 | 1340 | $-120 | $-65.88 |
| tokyo (highest) | $97.57 tot $226 | 1549 | $-168 | $-70.89 |
| toronto (highest) | $44.16 tot $89.68 | 819 | $-132 | $-87.47 |
| dallas (highest) | $90.78 tot $195 | 1390 | $-184 | $-92.97 |
| helsinki (highest) | $102 tot $209 | 1381 | $-196 | $-93.96 |
| wellington (highest) | $66.04 tot $144 | 1091 | $-164 | $-97.50 |
| atlanta (highest) | $87.43 tot $185 | 1684 | $-202 | $-115 |
| paris (highest) | $133 tot $304 | 2038 | $-254 | $-121 |

Grenzen: de beloning is een schatting (het echte aangepaste midden en de scores per maker zijn niet openbaar); een vulling telt 'los' als een trade op of door onze prijs gaat en 'streng' als hij erdoorheen gaat (de wachtrij is onbekend); trades staan 1 tot 2 minuten later in de Data API, dus de voorraadrem reageert iets te laat. Dit is meten, geen advies.
