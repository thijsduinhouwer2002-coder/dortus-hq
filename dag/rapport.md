# Schaduwbot Polymarket: rapport

Denkbeeldige makerbot in jonge temperatuurmarkten. Geen account, geen geld, niets geplaatst. Beloning = GOK (formule van Polymarket; voor de concurrentie een ondergrens en een hoge schatting). Vullingen en verlies = GEZIEN (echte trades en gemeten midden), behalve waar GOK staat.

**Met €150: netto $-1.59 tot $1.72 per dag (GOK)**, in 2 gemiddelde markten tegelijk (variant 1c, ondergrens tot hoge schatting van de beloning, min het verlies op vullingen).

Gemeten: 51 runs, 17122 minuten (285.4 uur) (GEZIEN). Markten in de data: 6806. Uitslag bekend voor 6062 markten.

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
| 2026-11-28 | 1431 | 201 | $3,765 | $10,333 | $366 tot $785 | 5255 / 3510 | $19,446 | $-641 (32 nog zonder prijs) | $-1,337 (5176 van 5255 beslist) | $-275 tot $144 |
| 2026-11-29 | 1427 | 204 | $3,817 | $10,037 | $333 tot $718 | 5147 / 3319 | $17,595 | $-572 (48 nog zonder prijs) | $-106 (3222 van 5147 beslist) | $-239 tot $146 |
| 2026-11-30 | 1431 | 235 | $4,417 | $10,228 | $275 tot $614 | 6114 / 3779 | $21,325 | $-566 (61 nog zonder prijs) | $65.74 (242 van 6114 beslist) | $-291 tot $47.56 |
| 2026-12-01 | 509 | 204 | $3,775 | $9,329 | $94.39 tot $205 | 1950 / 1220 | $7,132 | $-82.85 (368 nog zonder prijs) | $0.00 (0 van 1950 beslist) | $11.54 tot $122 |
| **Totaal** | 17122 | | $3,853 | $10,333 | $4,263 tot $8,952 | 59268 / 40049 | $203,864 | $-5,899 | $-5,723 | $-1,636 tot $3,053 |

Resultaat vullingen 5 minuten later (vroege aanwijzing, GEZIEN): $-4,380 over 59119 vullingen en $203,395, dus -2.15% per gevulde dollar.

Verlies per gevulde dollar, 1 uur later: -2.93% over $201,365 (GEZIEN; B mat −1,05% voor alle makers binnen 1 cent, D −0,1 tot −0,3% voor alle makers in temperatuurmarkten). Alleen strenge vullingen: -3.91%.

**Opgeschaald (GOK):** per dag $-144 (ondergrens) tot $251 (hoge schatting) netto (gemeten minuten × 1440 / 17122).

955 van de 59268 vullingen ($2,499) hebben nog geen prijs 1 uur later. Die tellen niet als 0: hun verlies is geschat met het verlies per dollar van de andere vullingen (1 uur later, -2.93%): $-73.22 (GOK).

Geld dat de bot nodig had: gemiddeld $3,853 in open orders plus de hoogste stand van $10,333 vastzittend in gevulde voorraad tot de uitslag (JA en NEE per markt tegen elkaar weggestreept; vrij ±30 uur na het begin van de dag, GOK) = **$14,186**. De voorraad groeit tot de eerste markten beslist zijn (2 tot 3 dagen na de start), dus tot dan is dit getal te laag.

| Inleg | Te gebruiken (× 1.0 $/€, hooguit orders plus voorraad) | Netto over 90 dagen (GOK) |
|---|---|---|
| €2,000 | $2,000 | $-1,824 tot $3,180 |
| €5,000 | $5,000 | $-4,561 tot $7,949 |

Opschalen gaat lineair met het geld dat de bot nodig had (orders plus voorraad), en nooit daarboven: meer geld in dezelfde markten geeft geen evenredig grotere beloning (je deelt de pot). Kansspelbelasting (37,8%, mogelijk) en het verbod in Nederland staan hier niet in; zie README.

Tegen de uitslag (de bot houdt zijn voorraad tot de uitslag): $-5,723 over 49442 vullingen en $169,208, dus -3.38% per gevulde dollar (GEZIEN).

- Hoogste temperatuur: 5 minuten later -2.02% per dollar over 55582 vullingen, 1 uur later -2.80% over 54739 (GEZIEN).
- Laagste temperatuur: 5 minuten later -4.30% per dollar over 3537 vullingen, 1 uur later -4.96% over 3470 (GEZIEN).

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
| 2026-11-28 | 1431 | 201 | $3,735 | $4,894 | $93.23 tot $247 | 1266 / 793 | $4,982 | $-107 (3 nog zonder prijs) | $292 (1235 van 1266 beslist) | $-14.12 tot $139 |
| 2026-11-29 | 1427 | 204 | $3,792 | $4,285 | $80.22 tot $215 | 1053 / 656 | $3,889 | $-125 (8 nog zonder prijs) | $64.30 (609 van 1053 beslist) | $-44.47 tot $89.93 |
| 2026-11-30 | 1431 | 235 | $4,391 | $4,475 | $60.35 tot $162 | 1093 / 701 | $4,222 | $-74.43 (6 nog zonder prijs) | $-11.38 (24 van 1093 beslist) | $-14.08 tot $87.68 |
| 2026-12-01 | 509 | 204 | $3,796 | $4,124 | $22.07 tot $55.43 | 350 / 216 | $1,515 | $-13.13 (74 nog zonder prijs) | $0.00 (0 van 350 beslist) | $8.94 tot $42.31 |
| **Totaal** | 17122 | | $3,810 | $5,156 | $1,039 tot $2,754 | 12468 / 8048 | $48,649 | $-1,120 | $-98.29 | $-80.37 tot $1,634 |

Resultaat vullingen 5 minuten later (vroege aanwijzing, GEZIEN): $-1,303 over 12436 vullingen en $48,527, dus -2.69% per gevulde dollar.

Verlies per gevulde dollar, 1 uur later: -2.33% over $48,136 (GEZIEN; B mat −1,05% voor alle makers binnen 1 cent, D −0,1 tot −0,3% voor alle makers in temperatuurmarkten). Alleen strenge vullingen: -3.79%.

**Opgeschaald (GOK):** per dag $-7.76 (ondergrens) tot $136 (hoge schatting) netto (gemeten minuten × 1440 / 17122).

185 van de 12468 vullingen ($513) hebben nog geen prijs 1 uur later. Die tellen niet als 0: hun verlies is geschat met het verlies per dollar van de andere vullingen (1 uur later, -2.33%): $-11.94 (GOK).

Geld dat de bot nodig had: gemiddeld $3,810 in open orders plus de hoogste stand van $5,156 vastzittend in gevulde voorraad tot de uitslag (JA en NEE per markt tegen elkaar weggestreept; vrij ±30 uur na het begin van de dag, GOK) = **$8,966**. De voorraad groeit tot de eerste markten beslist zijn (2 tot 3 dagen na de start), dus tot dan is dit getal te laag.

| Inleg | Te gebruiken (× 1.0 $/€, hooguit orders plus voorraad) | Netto over 90 dagen (GOK) |
|---|---|---|
| €2,000 | $2,000 | $-156 tot $2,740 |
| €5,000 | $5,000 | $-390 tot $6,849 |

Opschalen gaat lineair met het geld dat de bot nodig had (orders plus voorraad), en nooit daarboven: meer geld in dezelfde markten geeft geen evenredig grotere beloning (je deelt de pot). Kansspelbelasting (37,8%, mogelijk) en het verbod in Nederland staan hier niet in; zie README.

Tegen de uitslag (de bot houdt zijn voorraad tot de uitslag): $-98.29 over 10574 vullingen en $41,243, dus -0.24% per gevulde dollar (GEZIEN).

- Hoogste temperatuur: 5 minuten later -2.68% per dollar over 11501 vullingen, 1 uur later -2.24% over 11336 (GEZIEN).
- Laagste temperatuur: 5 minuten later -2.71% per dollar over 935 vullingen, 1 uur later -3.12% over 921 (GEZIEN).

## Met weinig geld: €100, €150 en €200 (variant 1c, GOK)

Een kleine inleg staat maar in een paar markten tegelijk. Per markt is nodig: de orders zelf (minimale grootte van die markt, vaak 20 aandelen, soms 100, afgerond op de tick van de markt, zoals gemeten) plus ruimte voor voorraad tot de rem (2 keer de ordergrootte aan de duurste kant). Markten die meer vragen dan de hele inleg vallen af. Gerekend over 3047 markten met minstens 60 gemeten minuten.

| Inleg | Gemiddelde markten: aantal | Beloning per dag | Netto per dag | Achteraf beste markten: aantal | Beloning per dag | Netto per dag |
|---|---|---|---|---|---|---|
| €100 | 1 | $1.51 tot $3.17 | $-0.80 tot $0.86 | 2 | $38.50 tot $73.23 | $-11.60 tot $23.13 |
| €150 | 2 | $3.02 tot $6.34 | $-1.59 tot $1.72 | 3 | $51.48 tot $100 | $-49.79 tot $-1.16 |
| €200 | 3 | $4.54 tot $9.50 | $-2.39 tot $2.57 | 4 | $61.17 tot $117 | $-37.86 tot $17.76 |

Lees zo: per dag = gemeten opbrengst per markt-minuut × 1440 × aantal markten (GOK). "Achteraf beste" kiest de markten die in deze data het meest opleverden per dollar; dat is te mooi, want vooraf weet je niet welke dat zijn. Netto = beloning min het verlies op vullingen 1 uur later; vullingen zonder prijs 1 uur later zijn geschat met het verlies per dollar van de rest (-2.93%). Polymarket betaalt pas uit vanaf $1 beloning per dag (docs Liquidity Rewards); daaronder krijg je niets, maar het verlies op vullingen blijft. Geen belasting of verbod in Nederland meegerekend.

## Per markt (variant 1c)

Slechtste 10 en beste 10 op netto (beloning ondergrens plus resultaat 1 uur later).

| Markt | Minuten | Beloning ondergrens tot hoge schatting (GOK) | Vullingen | 1 uur later | Tegen uitslag |
|---|---|---|---|---|---|
| highest paris-on-november-30 7°C | 2421 | $3.16 tot $7.71 | 44 | $-56.18 | $-91.82 |
| highest tokyo-on-november-29 15°C | 1948 | $6.61 tot $15.59 | 121 | $-51.29 | $-8.32 |
| highest warsaw-on-november-28 -1°C | 3598 | $11.88 tot $22.23 | 73 | $-53.91 | $-50.30 |
| highest wellington-on-november-23 19°C | 1574 | $4.66 tot $9.54 | 70 | $-35.02 | $-59.48 |
| highest helsinki-on-december-3 10°C or higher | 201 | $0.57 tot $1.00 | 11 | $-30.85 | $0.00 |
| highest dallas-on-november-22 68-69°F | 2374 | $3.83 tot $7.62 | 52 | $-31.50 | $-104 |
| highest seoul-on-december-1 13°C | 1953 | $4.50 tot $10.92 | 113 | $-31.77 | $0.00 |
| highest seoul-on-november-28 11°C | 1947 | $3.71 tot $8.77 | 98 | $-29.95 | $-28.48 |
| highest paris-on-november-26 6°C | 2083 | $8.96 tot $20.03 | 90 | $-34.19 | $-52.26 |
| highest tokyo-on-november-29 16°C | 1905 | $6.98 tot $15.23 | 93 | $-31.67 | $-45.14 |
| ... | | | | | |
| highest seoul-on-november-24 6°C | 1617 | $3.16 tot $6.36 | 96 | $10.08 | $6.78 |
| highest lucknow-on-december-3 28°C | 260 | $0.73 tot $1.26 | 7 | $13.15 | $0.00 |
| highest helsinki-on-november-25 0°C | 1679 | $5.71 tot $10.92 | 69 | $8.72 | $37.98 |
| highest warsaw-on-november-30 0°C | 4052 | $8.09 tot $16.85 | 45 | $14.54 | $-9.27 |
| highest hong-kong-on-december-3 32°C | 311 | $0.97 tot $1.58 | 13 | $26.04 | $0.00 |
| highest nyc-on-november-26 58-59°F | 6461 | $14.00 tot $24.94 | 66 | $13.88 | $7.47 |
| highest nyc-on-december-2 50-51°F | 2879 | $4.15 tot $9.15 | 56 | $42.59 | $0.00 |
| highest karachi-on-december-3 30°C | 205 | $0.52 tot $1.00 | 22 | $60.35 | $0.00 |
| highest warsaw-on-december-1 1°C | 4563 | $6.23 tot $13.30 | 75 | $78.26 | $0.00 |
| highest warsaw-on-november-25 5°C | 4353 | $5.15 tot $10.21 | 43 | $115 | $-22.38 |

## Per stad (variant 1c)

| Stad | Beloning ondergrens tot hoge schatting (GOK) | Vullingen | 1 uur later | Netto ondergrens |
|---|---|---|---|---|
| warsaw (highest) | $95.50 tot $192 | 761 | $110 | $206 |
| karachi (highest) | $54.07 tot $107 | 613 | $-0.20 | $53.86 |
| chengdu (highest) | $80.24 tot $178 | 1019 | $-42.20 | $38.04 |
| nyc (highest) | $124 tot $251 | 1423 | $-96.84 | $27.47 |
| miami (lowest) | $72.25 tot $126 | 265 | $-50.39 | $21.86 |
| munich (highest) | $112 tot $259 | 1783 | $-98.32 | $13.78 |
| paris (lowest) | $81.21 tot $151 | 396 | $-67.63 | $13.58 |
| beijing (highest) | $64.76 tot $142 | 1091 | $-51.30 | $13.46 |
| singapore (highest) | $77.27 tot $167 | 1084 | $-66.41 | $10.86 |
| kuala-lumpur (highest) | $51.43 tot $99.75 | 642 | $-41.77 | $9.66 |
| london (lowest) | $76.73 tot $142 | 622 | $-67.17 | $9.56 |
| london (highest) | $91.40 tot $202 | 2028 | $-85.85 | $5.55 |
| nyc (lowest) | $63.48 tot $113 | 422 | $-58.19 | $5.29 |
| sao-paulo (highest) | $53.59 tot $108 | 705 | $-54.96 | $-1.37 |
| milan (highest) | $91.47 tot $188 | 1292 | $-92.85 | $-1.38 |
| manila (highest) | $44.19 tot $90.29 | 634 | $-49.74 | $-5.55 |
| shenzhen (highest) | $61.13 tot $131 | 958 | $-67.07 | $-5.95 |
| shanghai (lowest) | $42.90 tot $80.83 | 262 | $-50.95 | $-8.04 |
| jeddah (highest) | $42.34 tot $85.81 | 471 | $-53.43 | $-11.08 |
| taipei (highest) | $57.53 tot $110 | 720 | $-70.34 | $-12.81 |
| chongqing (highest) | $78.89 tot $170 | 815 | $-95.43 | $-16.54 |
| seoul (lowest) | $52.76 tot $102 | 330 | $-75.51 | $-22.76 |
| los-angeles (highest) | $93.36 tot $203 | 1557 | $-118 | $-24.84 |
| mexico-city (highest) | $69.30 tot $134 | 756 | $-96.73 | $-27.43 |
| miami (highest) | $98.55 tot $210 | 1733 | $-127 | $-28.23 |
| ankara (highest) | $55.51 tot $110 | 851 | $-85.59 | $-30.08 |
| hong-kong (lowest) | $117 tot $254 | 958 | $-147 | $-30.57 |
| wuhan (highest) | $81.61 tot $173 | 936 | $-115 | $-33.58 |
| qingdao (highest) | $43.14 tot $86.71 | 584 | $-79.20 | $-36.06 |
| busan (highest) | $122 tot $269 | 1323 | $-161 | $-39.23 |
| tokyo (lowest) | $37.64 tot $70.91 | 289 | $-79.38 | $-41.74 |
| moscow (highest) | $53.23 tot $107 | 769 | $-98.58 | $-45.35 |
| austin (highest) | $109 tot $227 | 1436 | $-155 | $-46.47 |
| hong-kong (highest) | $62.63 tot $134 | 1591 | $-110 | $-47.65 |
| chicago (highest) | $79.91 tot $154 | 1483 | $-130 | $-49.74 |
| amsterdam (highest) | $89.09 tot $191 | 1578 | $-140 | $-50.62 |
| san-francisco (highest) | $66.33 tot $131 | 1021 | $-122 | $-55.35 |
| seoul (highest) | $121 tot $276 | 2057 | $-180 | $-58.71 |
| guangzhou (highest) | $79.11 tot $167 | 1250 | $-141 | $-61.61 |
| houston (highest) | $115 tot $238 | 1822 | $-184 | $-68.73 |
| lucknow (highest) | $90.06 tot $188 | 1087 | $-160 | $-69.55 |
| shanghai (highest) | $79.58 tot $172 | 1700 | $-152 | $-72.29 |
| tel-aviv (highest) | $103 tot $218 | 1172 | $-176 | $-72.88 |
| madrid (highest) | $83.42 tot $183 | 1357 | $-157 | $-73.66 |
| tokyo (highest) | $118 tot $277 | 1946 | $-197 | $-78.55 |
| dallas (highest) | $104 tot $223 | 1663 | $-189 | $-85.28 |
| buenos-aires (highest) | $132 tot $295 | 1523 | $-218 | $-85.79 |
| toronto (highest) | $51.82 tot $106 | 975 | $-147 | $-95.19 |
| wellington (highest) | $75.01 tot $164 | 1315 | $-182 | $-107 |
| helsinki (highest) | $111 tot $228 | 1601 | $-240 | $-129 |
| atlanta (highest) | $100 tot $213 | 2075 | $-238 | $-138 |
| paris (highest) | $152 tot $352 | 2524 | $-348 | $-196 |

Grenzen: de beloning is een schatting (het echte aangepaste midden en de scores per maker zijn niet openbaar); een vulling telt 'los' als een trade op of door onze prijs gaat en 'streng' als hij erdoorheen gaat (de wachtrij is onbekend); trades staan 1 tot 2 minuten later in de Data API, dus de voorraadrem reageert iets te laat. Dit is meten, geen advies.
