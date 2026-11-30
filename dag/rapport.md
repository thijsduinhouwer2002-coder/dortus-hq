# Schaduwbot Polymarket: rapport

Denkbeeldige makerbot in jonge temperatuurmarkten. Geen account, geen geld, niets geplaatst. Beloning = GOK (formule van Polymarket; voor de concurrentie een ondergrens en een hoge schatting). Vullingen en verlies = GEZIEN (echte trades en gemeten midden), behalve waar GOK staat.

**Met €150: netto $-1.91 tot $1.40 per dag (GOK)**, in 2 gemiddelde markten tegelijk (variant 1c, ondergrens tot hoge schatting van de beloning, min het verlies op vullingen).

Gemeten: 49 runs, 16452 minuten (274.2 uur) (GEZIEN). Markten in de data: 6760. Uitslag bekend voor 5763 markten.

## Variant 1c (orders op 1 cent van het midden)

| Dag (UTC) | Minuten gemeten | Markten gem. | Orders op het boek gem. | Hoogste stand voorraadgeld | Beloning ondergrens tot hoge schatting (GOK) | Vullingen los / streng | Gevuld | Resultaat vullingen 1 uur later | Tegen uitslag | Netto (ondergrens tot hoge schatting, alleen vullingen met prijs 1 uur later) |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-19 | 895 | 245 | $4,642 | $4,694 | $220 tot $466 | 2987 / 2103 | $9,892 | $-203 (14 nog zonder prijs) | $-543 (2987 van 2987 beslist) | $16.92 tot $262 |
| 2026-11-20 | 1420 | 254 | $4,828 | $9,026 | $410 tot $843 | 4074 / 2965 | $13,129 | $-370 (114 nog zonder prijs) | $-325 (4074 van 4074 beslist) | $40.19 tot $473 |
| 2026-11-21 | 1410 | 216 | $4,096 | $10,171 | $343 tot $704 | 4798 / 3271 | $15,012 | $-538 (97 nog zonder prijs) | $-427 (4798 van 4798 beslist) | $-195 tot $166 |
| 2026-11-22 | 1432 | 191 | $3,616 | $9,582 | $352 tot $709 | 4422 / 3346 | $14,301 | $-490 (36 nog zonder prijs) | $-380 (4422 van 4422 beslist) | $-138 tot $220 |
| 2026-11-23 | 1432 | 168 | $3,195 | $8,779 | $329 tot $661 | 4847 / 3681 | $15,405 | $-400 (38 nog zonder prijs) | $-243 (4847 van 4847 beslist) | $-71.36 tot $261 |
| 2026-11-24 | 1434 | 162 | $3,042 | $7,728 | $301 tot $621 | 4307 / 3017 | $14,667 | $-298 (35 nog zonder prijs) | $-255 (4307 van 4307 beslist) | $3.18 tot $324 |
| 2026-11-25 | 1433 | 181 | $3,388 | $8,264 | $468 tot $990 | 5217 / 3326 | $18,436 | $-513 (39 nog zonder prijs) | $-1,108 (5217 van 5217 beslist) | $-45.16 tot $476 |
| 2026-11-26 | 1435 | 205 | $3,842 | $9,065 | $377 tot $805 | 5217 / 3336 | $19,178 | $-654 (32 nog zonder prijs) | $-709 (5217 van 5217 beslist) | $-277 tot $151 |
| 2026-11-27 | 1433 | 209 | $3,926 | $10,055 | $394 tot $831 | 4933 / 3176 | $18,346 | $-571 (41 nog zonder prijs) | $-356 (4933 van 4933 beslist) | $-177 tot $259 |
| 2026-11-28 | 1431 | 201 | $3,765 | $10,333 | $366 tot $785 | 5255 / 3510 | $19,446 | $-641 (32 nog zonder prijs) | $-908 (4376 van 5255 beslist) | $-275 tot $144 |
| 2026-11-29 | 1427 | 204 | $3,817 | $10,037 | $333 tot $718 | 5147 / 3319 | $17,595 | $-572 (48 nog zonder prijs) | $-70.56 (1308 van 5147 beslist) | $-239 tot $146 |
| 2026-11-30 | 1270 | 237 | $4,439 | $10,228 | $246 tot $549 | 5461 / 3355 | $19,083 | $-485 (379 nog zonder prijs) | $0.00 (0 van 5461 beslist) | $-240 tot $63.34 |
| **Totaal** | 16452 | | $3,852 | $10,333 | $4,139 tot $8,682 | 56665 / 38405 | $194,491 | $-5,736 | $-5,325 | $-1,597 tot $2,947 |

Resultaat vullingen 5 minuten later (vroege aanwijzing, GEZIEN): $-4,519 over 56536 vullingen en $194,020, dus -2.33% per gevulde dollar.

Verlies per gevulde dollar, 1 uur later: -2.98% over $192,171 (GEZIEN; B mat −1,05% voor alle makers binnen 1 cent, D −0,1 tot −0,3% voor alle makers in temperatuurmarkten). Alleen strenge vullingen: -4.00%.

**Opgeschaald (GOK):** per dag $-146 (ondergrens) tot $252 (hoge schatting) netto (gemeten minuten × 1440 / 16452).

905 van de 56665 vullingen ($2,319) hebben nog geen prijs 1 uur later. Die tellen niet als 0: hun verlies is geschat met het verlies per dollar van de andere vullingen (1 uur later, -2.98%): $-69.22 (GOK).

Geld dat de bot nodig had: gemiddeld $3,852 in open orders plus de hoogste stand van $10,333 vastzittend in gevulde voorraad tot de uitslag (JA en NEE per markt tegen elkaar weggestreept; vrij ±30 uur na het begin van de dag, GOK) = **$14,185**. De voorraad groeit tot de eerste markten beslist zijn (2 tot 3 dagen na de start), dus tot dan is dit getal te laag.

| Inleg | Te gebruiken (× 1.0 $/€, hooguit orders plus voorraad) | Netto over 90 dagen (GOK) |
|---|---|---|
| €2,000 | $2,000 | $-1,850 tot $3,196 |
| €5,000 | $5,000 | $-4,626 tot $7,990 |

Opschalen gaat lineair met het geld dat de bot nodig had (orders plus voorraad), en nooit daarboven: meer geld in dezelfde markten geeft geen evenredig grotere beloning (je deelt de pot). Kansspelbelasting (37,8%, mogelijk) en het verbod in Nederland staan hier niet in; zie README.

Tegen de uitslag (de bot houdt zijn voorraad tot de uitslag): $-5,325 over 46486 vullingen en $158,737, dus -3.35% per gevulde dollar (GEZIEN).

- Hoogste temperatuur: 5 minuten later -2.20% per dollar over 53232 vullingen, 1 uur later -2.85% over 52425 (GEZIEN).
- Laagste temperatuur: 5 minuten later -4.39% per dollar over 3304 vullingen, 1 uur later -5.08% over 3236 (GEZIEN).

## Variant 3c (orders op 3 cent van het midden)

| Dag (UTC) | Minuten gemeten | Markten gem. | Orders op het boek gem. | Hoogste stand voorraadgeld | Beloning ondergrens tot hoge schatting (GOK) | Vullingen los / streng | Gevuld | Resultaat vullingen 1 uur later | Tegen uitslag | Netto (ondergrens tot hoge schatting, alleen vullingen met prijs 1 uur later) |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-19 | 895 | 245 | $4,576 | $1,364 | $51.06 tot $127 | 490 / 352 | $1,800 | $-52.50 (6 nog zonder prijs) | $-84.53 (490 van 490 beslist) | $-1.45 tot $74.53 |
| 2026-11-20 | 1420 | 254 | $4,737 | $3,186 | $98.64 tot $260 | 751 / 478 | $2,718 | $-74.90 (31 nog zonder prijs) | $145 (751 van 751 beslist) | $23.74 tot $185 |
| 2026-11-21 | 1410 | 216 | $4,034 | $4,020 | $86.17 tot $230 | 966 / 606 | $3,482 | $-94.48 (14 nog zonder prijs) | $-66.21 (966 van 966 beslist) | $-8.31 tot $135 |
| 2026-11-22 | 1432 | 191 | $3,551 | $3,943 | $88.97 tot $234 | 867 / 549 | $3,240 | $-71.94 (11 nog zonder prijs) | $-284 (867 van 867 beslist) | $17.03 tot $162 |
| 2026-11-23 | 1432 | 168 | $3,136 | $3,949 | $83.83 tot $220 | 1159 / 776 | $4,375 | $-98.61 (6 nog zonder prijs) | $111 (1159 van 1159 beslist) | $-14.78 tot $122 |
| 2026-11-24 | 1434 | 162 | $3,013 | $3,774 | $73.70 tot $200 | 994 / 591 | $4,078 | $-43.91 (8 nog zonder prijs) | $378 (994 van 994 beslist) | $29.78 tot $156 |
| 2026-11-25 | 1433 | 181 | $3,353 | $4,190 | $109 tot $295 | 1183 / 788 | $4,927 | $-99.80 (7 nog zonder prijs) | $-597 (1183 van 1183 beslist) | $9.30 tot $195 |
| 2026-11-26 | 1435 | 205 | $3,808 | $4,844 | $92.00 tot $246 | 1183 / 787 | $4,920 | $-147 (6 nog zonder prijs) | $153 (1183 van 1183 beslist) | $-54.54 tot $99.60 |
| 2026-11-27 | 1433 | 209 | $3,897 | $5,156 | $99.95 tot $264 | 1113 / 755 | $4,501 | $-117 (5 nog zonder prijs) | $-199 (1113 van 1113 beslist) | $-17.44 tot $146 |
| 2026-11-28 | 1431 | 201 | $3,735 | $4,894 | $93.23 tot $247 | 1266 / 793 | $4,982 | $-107 (3 nog zonder prijs) | $246 (1001 van 1266 beslist) | $-14.12 tot $139 |
| 2026-11-29 | 1427 | 204 | $3,792 | $4,285 | $80.22 tot $215 | 1053 / 656 | $3,889 | $-125 (8 nog zonder prijs) | $37.02 (251 van 1053 beslist) | $-44.47 tot $89.93 |
| 2026-11-30 | 1270 | 237 | $4,425 | $4,475 | $53.98 tot $145 | 974 / 621 | $3,748 | $-82.36 (84 nog zonder prijs) | $0.00 (0 van 974 beslist) | $-28.38 tot $62.96 |
| **Totaal** | 16452 | | $3,807 | $5,156 | $1,011 tot $2,682 | 11999 / 7752 | $46,661 | $-1,114 | $-160 | $-104 tot $1,567 |

Resultaat vullingen 5 minuten later (vroege aanwijzing, GEZIEN): $-1,261 over 11967 vullingen en $46,551, dus -2.71% per gevulde dollar.

Verlies per gevulde dollar, 1 uur later: -2.41% over $46,151 (GEZIEN; B mat −1,05% voor alle makers binnen 1 cent, D −0,1 tot −0,3% voor alle makers in temperatuurmarkten). Alleen strenge vullingen: -3.81%.

**Opgeschaald (GOK):** per dag $-10.15 (ondergrens) tot $136 (hoge schatting) netto (gemeten minuten × 1440 / 16452).

189 van de 11999 vullingen ($510) hebben nog geen prijs 1 uur later. Die tellen niet als 0: hun verlies is geschat met het verlies per dollar van de andere vullingen (1 uur later, -2.41%): $-12.32 (GOK).

Geld dat de bot nodig had: gemiddeld $3,807 in open orders plus de hoogste stand van $5,156 vastzittend in gevulde voorraad tot de uitslag (JA en NEE per markt tegen elkaar weggestreept; vrij ±30 uur na het begin van de dag, GOK) = **$8,963**. De voorraad groeit tot de eerste markten beslist zijn (2 tot 3 dagen na de start), dus tot dan is dit getal te laag.

| Inleg | Te gebruiken (× 1.0 $/€, hooguit orders plus voorraad) | Netto over 90 dagen (GOK) |
|---|---|---|
| €2,000 | $2,000 | $-204 tot $2,733 |
| €5,000 | $5,000 | $-509 tot $6,834 |

Opschalen gaat lineair met het geld dat de bot nodig had (orders plus voorraad), en nooit daarboven: meer geld in dezelfde markten geeft geen evenredig grotere beloning (je deelt de pot). Kansspelbelasting (37,8%, mogelijk) en het verbod in Nederland staan hier niet in; zie README.

Tegen de uitslag (de bot houdt zijn voorraad tot de uitslag): $-160 over 9958 vullingen en $38,896, dus -0.41% per gevulde dollar (GEZIEN).

- Hoogste temperatuur: 5 minuten later -2.71% per dollar over 11071 vullingen, 1 uur later -2.34% over 10906 (GEZIEN).
- Laagste temperatuur: 5 minuten later -2.63% per dollar over 896 vullingen, 1 uur later -3.12% over 879 (GEZIEN).

## Met weinig geld: €100, €150 en €200 (variant 1c, GOK)

Een kleine inleg staat maar in een paar markten tegelijk. Per markt is nodig: de orders zelf (minimale grootte van die markt, vaak 20 aandelen, soms 100, afgerond op de tick van de markt, zoals gemeten) plus ruimte voor voorraad tot de rem (2 keer de ordergrootte aan de duurste kant). Markten die meer vragen dan de hele inleg vallen af. Gerekend over 2980 markten met minstens 60 gemeten minuten.

| Inleg | Gemiddelde markten: aantal | Beloning per dag | Netto per dag | Achteraf beste markten: aantal | Beloning per dag | Netto per dag |
|---|---|---|---|---|---|---|
| €100 | 1 | $1.50 tot $3.16 | $-0.96 tot $0.70 | 2 | $38.50 tot $73.23 | $-11.60 tot $23.13 |
| €150 | 2 | $3.00 tot $6.32 | $-1.91 tot $1.40 | 3 | $51.48 tot $100 | $-49.79 tot $-1.16 |
| €200 | 3 | $4.50 tot $9.47 | $-2.87 tot $2.10 | 4 | $61.17 tot $117 | $-37.86 tot $17.76 |

Lees zo: per dag = gemeten opbrengst per markt-minuut × 1440 × aantal markten (GOK). "Achteraf beste" kiest de markten die in deze data het meest opleverden per dollar; dat is te mooi, want vooraf weet je niet welke dat zijn. Netto = beloning min het verlies op vullingen 1 uur later; vullingen zonder prijs 1 uur later zijn geschat met het verlies per dollar van de rest (-2.98%). Polymarket betaalt pas uit vanaf $1 beloning per dag (docs Liquidity Rewards); daaronder krijg je niets, maar het verlies op vullingen blijft. Geen belasting of verbod in Nederland meegerekend.

## Per markt (variant 1c)

Slechtste 10 en beste 10 op netto (beloning ondergrens plus resultaat 1 uur later).

| Markt | Minuten | Beloning ondergrens tot hoge schatting (GOK) | Vullingen | 1 uur later | Tegen uitslag |
|---|---|---|---|---|---|
| highest paris-on-november-30 7°C | 2421 | $3.16 tot $7.71 | 44 | $-56.18 | $0.00 |
| highest tokyo-on-november-29 15°C | 1948 | $6.61 tot $15.59 | 121 | $-51.29 | $-8.32 |
| highest warsaw-on-november-28 -1°C | 3598 | $11.88 tot $22.23 | 73 | $-53.91 | $-50.30 |
| highest wellington-on-november-23 19°C | 1574 | $4.66 tot $9.54 | 70 | $-35.02 | $-59.48 |
| highest dallas-on-november-22 68-69°F | 2374 | $3.83 tot $7.62 | 52 | $-31.50 | $-104 |
| highest seoul-on-december-1 13°C | 1953 | $4.50 tot $10.92 | 113 | $-31.77 | $0.00 |
| highest seoul-on-november-28 11°C | 1947 | $3.71 tot $8.77 | 98 | $-29.95 | $-28.48 |
| highest paris-on-november-26 6°C | 2083 | $8.96 tot $20.03 | 90 | $-34.19 | $-52.26 |
| highest tokyo-on-november-29 16°C | 1905 | $6.98 tot $15.23 | 93 | $-31.67 | $-45.14 |
| highest helsinki-on-november-28 1°C or higher | 1641 | $5.50 tot $10.67 | 64 | $-28.13 | $-83.64 |
| ... | | | | | |
| highest shanghai-on-november-24 13°C | 1688 | $4.18 tot $8.74 | 69 | $7.87 | $3.57 |
| highest helsinki-on-november-20 5°C | 740 | $1.97 tot $3.93 | 35 | $10.10 | $-2.39 |
| highest london-on-november-29 11°C | 2418 | $2.56 tot $6.26 | 56 | $9.77 | $52.00 |
| highest seoul-on-november-24 6°C | 1617 | $3.16 tot $6.36 | 96 | $10.08 | $6.78 |
| highest helsinki-on-november-25 0°C | 1679 | $5.71 tot $10.92 | 69 | $8.72 | $37.98 |
| highest warsaw-on-november-30 0°C | 4052 | $8.09 tot $16.85 | 45 | $14.54 | $0.00 |
| highest nyc-on-november-26 58-59°F | 6461 | $14.00 tot $24.94 | 66 | $13.88 | $7.47 |
| highest nyc-on-december-2 52-53°F | 1418 | $1.96 tot $4.38 | 20 | $29.59 | $0.00 |
| highest warsaw-on-december-1 1°C | 4429 | $5.90 tot $12.63 | 68 | $73.35 | $0.00 |
| highest warsaw-on-november-25 5°C | 4353 | $5.15 tot $10.21 | 43 | $115 | $-22.38 |

## Per stad (variant 1c)

| Stad | Beloning ondergrens tot hoge schatting (GOK) | Vullingen | 1 uur later | Netto ondergrens |
|---|---|---|---|---|
| warsaw (highest) | $93.30 tot $187 | 737 | $96.31 | $190 |
| chengdu (highest) | $78.14 tot $174 | 977 | $-30.39 | $47.75 |
| miami (lowest) | $68.85 tot $120 | 241 | $-41.41 | $27.44 |
| paris (lowest) | $80.03 tot $149 | 368 | $-57.04 | $22.98 |
| munich (highest) | $110 tot $252 | 1702 | $-90.33 | $19.18 |
| london (lowest) | $74.58 tot $138 | 568 | $-57.56 | $17.02 |
| nyc (highest) | $120 tot $242 | 1375 | $-107 | $12.86 |
| london (highest) | $89.09 tot $197 | 1978 | $-77.03 | $12.06 |
| singapore (highest) | $75.98 tot $165 | 1054 | $-65.63 | $10.35 |
| beijing (highest) | $62.77 tot $138 | 1041 | $-52.88 | $9.88 |
| kuala-lumpur (highest) | $49.97 tot $96.68 | 623 | $-46.78 | $3.19 |
| sao-paulo (highest) | $52.17 tot $105 | 671 | $-50.76 | $1.41 |
| nyc (lowest) | $60.78 tot $107 | 380 | $-62.92 | $-2.13 |
| manila (highest) | $42.82 tot $87.45 | 590 | $-49.27 | $-6.45 |
| karachi (highest) | $52.56 tot $104 | 564 | $-59.09 | $-6.52 |
| shenzhen (highest) | $59.42 tot $127 | 943 | $-66.14 | $-6.72 |
| milan (highest) | $88.77 tot $183 | 1222 | $-97.36 | $-8.58 |
| shanghai (lowest) | $41.08 tot $77.44 | 245 | $-50.26 | $-9.18 |
| taipei (highest) | $56.08 tot $107 | 685 | $-68.34 | $-12.26 |
| chongqing (highest) | $77.04 tot $165 | 787 | $-92.99 | $-15.95 |
| los-angeles (highest) | $88.91 tot $193 | 1464 | $-105 | $-16.54 |
| qingdao (highest) | $41.72 tot $83.89 | 576 | $-63.10 | $-21.38 |
| jeddah (highest) | $41.30 tot $83.56 | 436 | $-64.08 | $-22.79 |
| mexico-city (highest) | $66.34 tot $128 | 716 | $-89.50 | $-23.16 |
| seoul (lowest) | $51.14 tot $98.11 | 311 | $-75.40 | $-24.26 |
| wuhan (highest) | $79.97 tot $170 | 887 | $-106 | $-26.28 |
| miami (highest) | $95.91 tot $205 | 1664 | $-125 | $-29.19 |
| hong-kong (lowest) | $111 tot $241 | 915 | $-142 | $-30.94 |
| ankara (highest) | $53.21 tot $105 | 790 | $-84.57 | $-31.35 |
| chicago (highest) | $77.01 tot $148 | 1383 | $-116 | $-38.67 |
| austin (highest) | $105 tot $218 | 1358 | $-145 | $-40.02 |
| moscow (highest) | $52.01 tot $105 | 748 | $-94.19 | $-42.18 |
| tokyo (lowest) | $36.89 tot $69.24 | 284 | $-79.25 | $-42.35 |
| amsterdam (highest) | $87.47 tot $188 | 1518 | $-135 | $-47.98 |
| san-francisco (highest) | $63.75 tot $125 | 959 | $-115 | $-51.19 |
| guangzhou (highest) | $77.44 tot $164 | 1198 | $-130 | $-52.13 |
| busan (highest) | $119 tot $261 | 1273 | $-171 | $-52.27 |
| madrid (highest) | $81.20 tot $178 | 1299 | $-139 | $-57.42 |
| buenos-aires (highest) | $128 tot $285 | 1429 | $-187 | $-58.93 |
| seoul (highest) | $116 tot $264 | 1960 | $-176 | $-60.52 |
| shanghai (highest) | $78.13 tot $169 | 1633 | $-140 | $-62.11 |
| houston (highest) | $112 tot $233 | 1768 | $-178 | $-66.06 |
| tel-aviv (highest) | $100 tot $212 | 1101 | $-167 | $-66.56 |
| lucknow (highest) | $87.81 tot $183 | 1055 | $-159 | $-71.52 |
| hong-kong (highest) | $60.43 tot $130 | 1540 | $-136 | $-75.56 |
| tokyo (highest) | $116 tot $271 | 1879 | $-197 | $-80.84 |
| dallas (highest) | $99.94 tot $215 | 1587 | $-187 | $-86.99 |
| toronto (highest) | $49.47 tot $101 | 931 | $-142 | $-92.96 |
| helsinki (highest) | $109 tot $225 | 1564 | $-210 | $-101 |
| wellington (highest) | $73.33 tot $160 | 1269 | $-179 | $-106 |
| atlanta (highest) | $97.04 tot $205 | 1983 | $-226 | $-129 |
| paris (highest) | $150 tot $346 | 2436 | $-345 | $-195 |

Grenzen: de beloning is een schatting (het echte aangepaste midden en de scores per maker zijn niet openbaar); een vulling telt 'los' als een trade op of door onze prijs gaat en 'streng' als hij erdoorheen gaat (de wachtrij is onbekend); trades staan 1 tot 2 minuten later in de Data API, dus de voorraadrem reageert iets te laat. Dit is meten, geen advies.
