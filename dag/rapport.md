# Schaduwbot Polymarket: rapport

Denkbeeldige makerbot in jonge temperatuurmarkten. Geen account, geen geld, niets geplaatst. Beloning = GOK (formule van Polymarket; voor de concurrentie een ondergrens en een hoge schatting). Vullingen en verlies = GEZIEN (echte trades en gemeten midden), behalve waar GOK staat.

**Met €150: netto $-1.84 tot $1.45 per dag (GOK)**, in 2 gemiddelde markten tegelijk (variant 1c, ondergrens tot hoge schatting van de beloning, min het verlies op vullingen).

Gemeten: 50 runs, 16787 minuten (279.8 uur) (GEZIEN). Markten in de data: 6760. Uitslag bekend voor 5929 markten.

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
| 2026-11-28 | 1431 | 201 | $3,765 | $10,333 | $366 tot $785 | 5255 / 3510 | $19,446 | $-641 (32 nog zonder prijs) | $-1,169 (4907 van 5255 beslist) | $-275 tot $144 |
| 2026-11-29 | 1427 | 204 | $3,817 | $10,037 | $333 tot $718 | 5147 / 3319 | $17,595 | $-572 (48 nog zonder prijs) | $-92.02 (2347 van 5147 beslist) | $-239 tot $146 |
| 2026-11-30 | 1431 | 235 | $4,417 | $10,228 | $275 tot $614 | 6114 / 3779 | $21,325 | $-566 (61 nog zonder prijs) | $10.59 (2 van 6114 beslist) | $-291 tot $47.56 |
| 2026-12-01 | 174 | 205 | $3,729 | $9,329 | $24.95 tot $55.17 | 611 / 391 | $2,206 | $-49.02 (209 nog zonder prijs) | $0.00 (0 van 611 beslist) | $-24.07 tot $6.15 |
| **Totaal** | 16787 | | $3,854 | $10,333 | $4,194 tot $8,803 | 57929 / 39220 | $198,938 | $-5,866 | $-5,596 | $-1,672 tot $2,937 |

Resultaat vullingen 5 minuten later (vroege aanwijzing, GEZIEN): $-4,589 over 57810 vullingen en $198,517, dus -2.31% per gevulde dollar.

Verlies per gevulde dollar, 1 uur later: -2.98% over $196,949 (GEZIEN; B mat −1,05% voor alle makers binnen 1 cent, D −0,1 tot −0,3% voor alle makers in temperatuurmarkten). Alleen strenge vullingen: -3.99%.

**Opgeschaald (GOK):** per dag $-149 (ondergrens) tot $247 (hoge schatting) netto (gemeten minuten × 1440 / 16787).

796 van de 57929 vullingen ($1,989) hebben nog geen prijs 1 uur later. Die tellen niet als 0: hun verlies is geschat met het verlies per dollar van de andere vullingen (1 uur later, -2.98%): $-59.25 (GOK).

Geld dat de bot nodig had: gemiddeld $3,854 in open orders plus de hoogste stand van $10,333 vastzittend in gevulde voorraad tot de uitslag (JA en NEE per markt tegen elkaar weggestreept; vrij ±30 uur na het begin van de dag, GOK) = **$14,187**. De voorraad groeit tot de eerste markten beslist zijn (2 tot 3 dagen na de start), dus tot dan is dit getal te laag.

| Inleg | Te gebruiken (× 1.0 $/€, hooguit orders plus voorraad) | Netto over 90 dagen (GOK) |
|---|---|---|
| €2,000 | $2,000 | $-1,884 tot $3,132 |
| €5,000 | $5,000 | $-4,710 tot $7,830 |

Opschalen gaat lineair met het geld dat de bot nodig had (orders plus voorraad), en nooit daarboven: meer geld in dezelfde markten geeft geen evenredig grotere beloning (je deelt de pot). Kansspelbelasting (37,8%, mogelijk) en het verbod in Nederland staan hier niet in; zie README.

Tegen de uitslag (de bot houdt zijn voorraad tot de uitslag): $-5,596 over 48058 vullingen en $164,169, dus -3.41% per gevulde dollar (GEZIEN).

- Hoogste temperatuur: 5 minuten later -2.19% per dollar over 54382 vullingen, 1 uur later -2.84% over 53664 (GEZIEN).
- Laagste temperatuur: 5 minuten later -4.30% per dollar over 3428 vullingen, 1 uur later -5.10% over 3366 (GEZIEN).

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
| 2026-11-28 | 1431 | 201 | $3,735 | $4,894 | $93.23 tot $247 | 1266 / 793 | $4,982 | $-107 (3 nog zonder prijs) | $301 (1144 van 1266 beslist) | $-14.12 tot $139 |
| 2026-11-29 | 1427 | 204 | $3,792 | $4,285 | $80.22 tot $215 | 1053 / 656 | $3,889 | $-125 (8 nog zonder prijs) | $42.12 (421 van 1053 beslist) | $-44.47 tot $89.93 |
| 2026-11-30 | 1431 | 235 | $4,391 | $4,475 | $60.35 tot $162 | 1093 / 701 | $4,222 | $-74.43 (6 nog zonder prijs) | $0.00 (0 van 1093 beslist) | $-14.08 tot $87.68 |
| 2026-12-01 | 174 | 205 | $3,819 | $4,040 | $5.29 tot $14.98 | 115 / 67 | $537 | $-5.83 (38 nog zonder prijs) | $0.00 (0 van 115 beslist) | $-0.54 tot $9.15 |
| **Totaal** | 16787 | | $3,810 | $5,156 | $1,023 tot $2,714 | 12233 / 7899 | $47,671 | $-1,112 | $-100 | $-89.86 tot $1,601 |

Resultaat vullingen 5 minuten later (vroege aanwijzing, GEZIEN): $-1,284 over 12203 vullingen en $47,559, dus -2.70% per gevulde dollar.

Verlies per gevulde dollar, 1 uur later: -2.35% over $47,272 (GEZIEN; B mat −1,05% voor alle makers binnen 1 cent, D −0,1 tot −0,3% voor alle makers in temperatuurmarkten). Alleen strenge vullingen: -3.77%.

**Opgeschaald (GOK):** per dag $-8.51 (ondergrens) tot $137 (hoge schatting) netto (gemeten minuten × 1440 / 16787).

149 van de 12233 vullingen ($399) hebben nog geen prijs 1 uur later. Die tellen niet als 0: hun verlies is geschat met het verlies per dollar van de andere vullingen (1 uur later, -2.35%): $-9.38 (GOK).

Geld dat de bot nodig had: gemiddeld $3,810 in open orders plus de hoogste stand van $5,156 vastzittend in gevulde voorraad tot de uitslag (JA en NEE per markt tegen elkaar weggestreept; vrij ±30 uur na het begin van de dag, GOK) = **$8,966**. De voorraad groeit tot de eerste markten beslist zijn (2 tot 3 dagen na de start), dus tot dan is dit getal te laag.

| Inleg | Te gebruiken (× 1.0 $/€, hooguit orders plus voorraad) | Netto over 90 dagen (GOK) |
|---|---|---|
| €2,000 | $2,000 | $-171 tot $2,741 |
| €5,000 | $5,000 | $-427 tot $6,853 |

Opschalen gaat lineair met het geld dat de bot nodig had (orders plus voorraad), en nooit daarboven: meer geld in dezelfde markten geeft geen evenredig grotere beloning (je deelt de pot). Kansspelbelasting (37,8%, mogelijk) en het verbod in Nederland staan hier niet in; zie README.

Tegen de uitslag (de bot houdt zijn voorraad tot de uitslag): $-100 over 10271 vullingen en $40,118, dus -0.25% per gevulde dollar (GEZIEN).

- Hoogste temperatuur: 5 minuten later -2.70% per dollar over 11291 vullingen, 1 uur later -2.28% over 11158 (GEZIEN).
- Laagste temperatuur: 5 minuten later -2.66% per dollar over 912 vullingen, 1 uur later -3.06% over 901 (GEZIEN).

## Met weinig geld: €100, €150 en €200 (variant 1c, GOK)

Een kleine inleg staat maar in een paar markten tegelijk. Per markt is nodig: de orders zelf (minimale grootte van die markt, vaak 20 aandelen, soms 100, afgerond op de tick van de markt, zoals gemeten) plus ruimte voor voorraad tot de rem (2 keer de ordergrootte aan de duurste kant). Markten die meer vragen dan de hele inleg vallen af. Gerekend over 3001 markten met minstens 60 gemeten minuten.

| Inleg | Gemiddelde markten: aantal | Beloning per dag | Netto per dag | Achteraf beste markten: aantal | Beloning per dag | Netto per dag |
|---|---|---|---|---|---|---|
| €100 | 1 | $1.49 tot $3.13 | $-0.92 tot $0.72 | 2 | $38.50 tot $73.23 | $-11.60 tot $23.13 |
| €150 | 2 | $2.98 tot $6.26 | $-1.84 tot $1.45 | 3 | $51.48 tot $100 | $-49.79 tot $-1.16 |
| €200 | 3 | $4.46 tot $9.39 | $-2.76 tot $2.17 | 4 | $61.17 tot $117 | $-37.86 tot $17.76 |

Lees zo: per dag = gemeten opbrengst per markt-minuut × 1440 × aantal markten (GOK). "Achteraf beste" kiest de markten die in deze data het meest opleverden per dollar; dat is te mooi, want vooraf weet je niet welke dat zijn. Netto = beloning min het verlies op vullingen 1 uur later; vullingen zonder prijs 1 uur later zijn geschat met het verlies per dollar van de rest (-2.98%). Polymarket betaalt pas uit vanaf $1 beloning per dag (docs Liquidity Rewards); daaronder krijg je niets, maar het verlies op vullingen blijft. Geen belasting of verbod in Nederland meegerekend.

## Per markt (variant 1c)

Slechtste 10 en beste 10 op netto (beloning ondergrens plus resultaat 1 uur later).

| Markt | Minuten | Beloning ondergrens tot hoge schatting (GOK) | Vullingen | 1 uur later | Tegen uitslag |
|---|---|---|---|---|---|
| highest paris-on-november-30 7°C | 2421 | $3.16 tot $7.71 | 44 | $-56.18 | $-91.82 |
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
| highest warsaw-on-november-30 0°C | 4052 | $8.09 tot $16.85 | 45 | $14.54 | $-9.27 |
| highest nyc-on-november-26 58-59°F | 6461 | $14.00 tot $24.94 | 66 | $13.88 | $7.47 |
| highest nyc-on-december-2 52-53°F | 2283 | $3.15 tot $6.92 | 36 | $38.56 | $0.00 |
| highest warsaw-on-december-1 1°C | 4563 | $6.23 tot $13.30 | 75 | $78.26 | $0.00 |
| highest warsaw-on-november-25 5°C | 4353 | $5.15 tot $10.21 | 43 | $115 | $-22.38 |

## Per stad (variant 1c)

| Stad | Beloning ondergrens tot hoge schatting (GOK) | Vullingen | 1 uur later | Netto ondergrens |
|---|---|---|---|---|
| warsaw (highest) | $94.04 tot $189 | 746 | $102 | $196 |
| chengdu (highest) | $78.76 tot $175 | 985 | $-29.34 | $49.42 |
| miami (lowest) | $71.05 tot $124 | 255 | $-42.57 | $28.47 |
| nyc (highest) | $122 tot $247 | 1398 | $-97.12 | $25.21 |
| london (highest) | $90.08 tot $199 | 2007 | $-74.63 | $15.45 |
| munich (highest) | $110 tot $254 | 1730 | $-94.71 | $15.39 |
| paris (lowest) | $80.66 tot $150 | 388 | $-66.31 | $14.35 |
| london (lowest) | $75.91 tot $141 | 600 | $-64.14 | $11.77 |
| beijing (highest) | $63.25 tot $139 | 1055 | $-51.94 | $11.31 |
| singapore (highest) | $76.45 tot $166 | 1067 | $-66.34 | $10.11 |
| kuala-lumpur (highest) | $50.36 tot $97.51 | 628 | $-47.16 | $3.20 |
| sao-paulo (highest) | $53.17 tot $107 | 691 | $-54.79 | $-1.62 |
| nyc (lowest) | $62.31 tot $110 | 399 | $-64.38 | $-2.07 |
| manila (highest) | $43.32 tot $88.54 | 614 | $-47.47 | $-4.16 |
| milan (highest) | $90.40 tot $186 | 1275 | $-95.04 | $-4.64 |
| shenzhen (highest) | $60.20 tot $129 | 952 | $-66.28 | $-6.07 |
| karachi (highest) | $53.05 tot $105 | 573 | $-59.97 | $-6.92 |
| shanghai (lowest) | $41.71 tot $78.76 | 253 | $-50.13 | $-8.42 |
| taipei (highest) | $56.85 tot $109 | 703 | $-69.01 | $-12.17 |
| chongqing (highest) | $77.72 tot $167 | 792 | $-92.40 | $-14.68 |
| jeddah (highest) | $41.84 tot $84.73 | 459 | $-62.51 | $-20.67 |
| qingdao (highest) | $42.16 tot $84.86 | 581 | $-63.00 | $-20.84 |
| seoul (lowest) | $51.67 tot $99.36 | 321 | $-75.38 | $-23.72 |
| los-angeles (highest) | $91.42 tot $198 | 1515 | $-116 | $-24.59 |
| mexico-city (highest) | $68.20 tot $132 | 742 | $-95.71 | $-27.51 |
| miami (highest) | $97.04 tot $207 | 1703 | $-127 | $-30.00 |
| wuhan (highest) | $80.71 tot $171 | 917 | $-116 | $-35.38 |
| hong-kong (lowest) | $113 tot $246 | 931 | $-149 | $-35.61 |
| ankara (highest) | $54.14 tot $107 | 832 | $-90.41 | $-36.26 |
| austin (highest) | $107 tot $223 | 1395 | $-147 | $-39.80 |
| chicago (highest) | $78.50 tot $151 | 1434 | $-120 | $-41.33 |
| tokyo (lowest) | $37.24 tot $70.01 | 286 | $-79.43 | $-42.18 |
| moscow (highest) | $52.49 tot $106 | 757 | $-94.81 | $-42.32 |
| amsterdam (highest) | $88.51 tot $190 | 1562 | $-135 | $-46.60 |
| san-francisco (highest) | $64.82 tot $127 | 990 | $-114 | $-49.47 |
| busan (highest) | $119 tot $263 | 1286 | $-170 | $-51.13 |
| guangzhou (highest) | $78.06 tot $165 | 1212 | $-129 | $-51.20 |
| seoul (highest) | $117 tot $267 | 2001 | $-182 | $-65.30 |
| shanghai (highest) | $78.62 tot $170 | 1652 | $-145 | $-66.22 |
| houston (highest) | $114 tot $236 | 1789 | $-181 | $-66.75 |
| madrid (highest) | $82.45 tot $181 | 1330 | $-152 | $-69.12 |
| tel-aviv (highest) | $102 tot $215 | 1159 | $-174 | $-72.04 |
| hong-kong (highest) | $60.93 tot $131 | 1549 | $-135 | $-74.28 |
| buenos-aires (highest) | $131 tot $291 | 1486 | $-206 | $-75.33 |
| lucknow (highest) | $88.44 tot $184 | 1066 | $-164 | $-75.59 |
| tokyo (highest) | $116 tot $272 | 1894 | $-197 | $-80.28 |
| dallas (highest) | $102 tot $219 | 1626 | $-193 | $-91.19 |
| toronto (highest) | $50.97 tot $104 | 962 | $-146 | $-94.61 |
| helsinki (highest) | $110 tot $226 | 1583 | $-209 | $-99.30 |
| wellington (highest) | $74.14 tot $162 | 1292 | $-189 | $-115 |
| atlanta (highest) | $98.93 tot $209 | 2035 | $-233 | $-134 |
| paris (highest) | $150 tot $347 | 2471 | $-344 | $-194 |

Grenzen: de beloning is een schatting (het echte aangepaste midden en de scores per maker zijn niet openbaar); een vulling telt 'los' als een trade op of door onze prijs gaat en 'streng' als hij erdoorheen gaat (de wachtrij is onbekend); trades staan 1 tot 2 minuten later in de Data API, dus de voorraadrem reageert iets te laat. Dit is meten, geen advies.
