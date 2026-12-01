# Schaduwbot Polymarket: rapport

Denkbeeldige makerbot in jonge temperatuurmarkten. Geen account, geen geld, niets geplaatst. Beloning = GOK (formule van Polymarket; voor de concurrentie een ondergrens en een hoge schatting). Vullingen en verlies = GEZIEN (echte trades en gemeten midden), behalve waar GOK staat.

**Met €150: netto $-1.00 tot $2.32 per dag (GOK)**, in 2 gemiddelde markten tegelijk (variant 1c, ondergrens tot hoge schatting van de beloning, min het verlies op vullingen).

Gemeten: 52 runs, 17457 minuten (290.9 uur) (GEZIEN). Markten in de data: 6812. Uitslag bekend voor 6106 markten.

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
| 2026-11-28 | 1431 | 201 | $3,765 | $10,333 | $366 tot $785 | 5255 / 3510 | $19,446 | $-641 (32 nog zonder prijs) | $-1,385 (5255 van 5255 beslist) | $-275 tot $144 |
| 2026-11-29 | 1427 | 204 | $3,817 | $10,037 | $333 tot $718 | 5147 / 3319 | $17,595 | $-572 (48 nog zonder prijs) | $-236 (3489 van 5147 beslist) | $-239 tot $146 |
| 2026-11-30 | 1431 | 235 | $4,417 | $10,228 | $275 tot $614 | 6114 / 3779 | $21,325 | $-566 (61 nog zonder prijs) | $131 (304 van 6114 beslist) | $-291 tot $47.56 |
| 2026-12-01 | 844 | 218 | $4,012 | $9,329 | $234 tot $483 | 3681 / 2265 | $13,221 | $304 (277 nog zonder prijs) | $0.00 (0 van 3681 beslist) | $537 tot $787 |
| **Totaal** | 17457 | | $3,863 | $10,333 | $4,402 tot $9,230 | 60999 / 41094 | $209,953 | $-5,513 | $-5,836 | $-1,111 tot $3,717 |

Resultaat vullingen 5 minuten later (vroege aanwijzing, GEZIEN): $-4,203 over 60857 vullingen en $209,492, dus -2.01% per gevulde dollar.

Verlies per gevulde dollar, 1 uur later: -2.65% over $207,746 (GEZIEN; B mat −1,05% voor alle makers binnen 1 cent, D −0,1 tot −0,3% voor alle makers in temperatuurmarkten). Alleen strenge vullingen: -3.60%.

**Opgeschaald (GOK):** per dag $-96.44 (ondergrens) tot $302 (hoge schatting) netto (gemeten minuten × 1440 / 17457).

864 van de 60999 vullingen ($2,208) hebben nog geen prijs 1 uur later. Die tellen niet als 0: hun verlies is geschat met het verlies per dollar van de andere vullingen (1 uur later, -2.65%): $-58.58 (GOK).

Geld dat de bot nodig had: gemiddeld $3,863 in open orders plus de hoogste stand van $10,333 vastzittend in gevulde voorraad tot de uitslag (JA en NEE per markt tegen elkaar weggestreept; vrij ±30 uur na het begin van de dag, GOK) = **$14,196**. De voorraad groeit tot de eerste markten beslist zijn (2 tot 3 dagen na de start), dus tot dan is dit getal te laag.

| Inleg | Te gebruiken (× 1.0 $/€, hooguit orders plus voorraad) | Netto over 90 dagen (GOK) |
|---|---|---|
| €2,000 | $2,000 | $-1,223 tot $3,827 |
| €5,000 | $5,000 | $-3,057 tot $9,567 |

Opschalen gaat lineair met het geld dat de bot nodig had (orders plus voorraad), en nooit daarboven: meer geld in dezelfde markten geeft geen evenredig grotere beloning (je deelt de pot). Kansspelbelasting (37,8%, mogelijk) en het verbod in Nederland staan hier niet in; zie README.

Tegen de uitslag (de bot houdt zijn voorraad tot de uitslag): $-5,836 over 49850 vullingen en $170,752, dus -3.42% per gevulde dollar (GEZIEN).

- Hoogste temperatuur: 5 minuten later -1.87% per dollar over 57211 vullingen, 1 uur later -2.57% over 56426 (GEZIEN).
- Laagste temperatuur: 5 minuten later -4.16% per dollar over 3646 vullingen, 1 uur later -4.49% over 3583 (GEZIEN).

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
| 2026-11-28 | 1431 | 201 | $3,735 | $4,894 | $93.23 tot $247 | 1266 / 793 | $4,982 | $-107 (3 nog zonder prijs) | $272 (1266 van 1266 beslist) | $-14.12 tot $139 |
| 2026-11-29 | 1427 | 204 | $3,792 | $4,285 | $80.22 tot $215 | 1053 / 656 | $3,889 | $-125 (8 nog zonder prijs) | $0.64 (673 van 1053 beslist) | $-44.47 tot $89.93 |
| 2026-11-30 | 1431 | 235 | $4,391 | $4,475 | $60.35 tot $162 | 1093 / 701 | $4,222 | $-74.43 (6 nog zonder prijs) | $10.85 (32 van 1093 beslist) | $-14.08 tot $87.68 |
| 2026-12-01 | 844 | 218 | $4,055 | $4,197 | $70.27 tot $153 | 671 / 428 | $2,803 | $59.70 (58 nog zonder prijs) | $0.00 (0 van 671 beslist) | $130 tot $213 |
| **Totaal** | 17457 | | $3,822 | $5,156 | $1,087 tot $2,852 | 12789 / 8260 | $49,937 | $-1,047 | $-159 | $40.66 tot $1,805 |

Resultaat vullingen 5 minuten later (vroege aanwijzing, GEZIEN): $-1,214 over 12754 vullingen en $49,808, dus -2.44% per gevulde dollar.

Verlies per gevulde dollar, 1 uur later: -2.12% over $49,483 (GEZIEN; B mat −1,05% voor alle makers binnen 1 cent, D −0,1 tot −0,3% voor alle makers in temperatuurmarkten). Alleen strenge vullingen: -3.57%.

**Opgeschaald (GOK):** per dag $2.56 (ondergrens) tot $148 (hoge schatting) netto (gemeten minuten × 1440 / 17457).

169 van de 12789 vullingen ($454) hebben nog geen prijs 1 uur later. Die tellen niet als 0: hun verlies is geschat met het verlies per dollar van de andere vullingen (1 uur later, -2.12%): $-9.60 (GOK).

Geld dat de bot nodig had: gemiddeld $3,822 in open orders plus de hoogste stand van $5,156 vastzittend in gevulde voorraad tot de uitslag (JA en NEE per markt tegen elkaar weggestreept; vrij ±30 uur na het begin van de dag, GOK) = **$8,978**. De voorraad groeit tot de eerste markten beslist zijn (2 tot 3 dagen na de start), dus tot dan is dit getal te laag.

| Inleg | Te gebruiken (× 1.0 $/€, hooguit orders plus voorraad) | Netto over 90 dagen (GOK) |
|---|---|---|
| €2,000 | $2,000 | $51.36 tot $2,970 |
| €5,000 | $5,000 | $128 tot $7,424 |

Opschalen gaat lineair met het geld dat de bot nodig had (orders plus voorraad), en nooit daarboven: meer geld in dezelfde markten geeft geen evenredig grotere beloning (je deelt de pot). Kansspelbelasting (37,8%, mogelijk) en het verbod in Nederland staan hier niet in; zie README.

Tegen de uitslag (de bot houdt zijn voorraad tot de uitslag): $-159 over 10677 vullingen en $41,636, dus -0.38% per gevulde dollar (GEZIEN).

- Hoogste temperatuur: 5 minuten later -2.39% per dollar over 11801 vullingen, 1 uur later -2.02% over 11652 (GEZIEN).
- Laagste temperatuur: 5 minuten later -3.11% per dollar over 953 vullingen, 1 uur later -3.18% over 940 (GEZIEN).

## Met weinig geld: €100, €150 en €200 (variant 1c, GOK)

Een kleine inleg staat maar in een paar markten tegelijk. Per markt is nodig: de orders zelf (minimale grootte van die markt, vaak 20 aandelen, soms 100, afgerond op de tick van de markt, zoals gemeten) plus ruimte voor voorraad tot de rem (2 keer de ordergrootte aan de duurste kant). Markten die meer vragen dan de hele inleg vallen af. Gerekend over 3056 markten met minstens 60 gemeten minuten.

| Inleg | Gemiddelde markten: aantal | Beloning per dag | Netto per dag | Achteraf beste markten: aantal | Beloning per dag | Netto per dag |
|---|---|---|---|---|---|---|
| €100 | 1 | $1.52 tot $3.18 | $-0.50 tot $1.16 | 2 | $38.50 tot $73.23 | $-11.60 tot $23.13 |
| €150 | 2 | $3.04 tot $6.36 | $-1.00 tot $2.32 | 3 | $51.48 tot $100 | $-49.79 tot $-1.16 |
| €200 | 3 | $4.56 tot $9.54 | $-1.50 tot $3.48 | 4 | $61.17 tot $117 | $-37.86 tot $17.76 |

Lees zo: per dag = gemeten opbrengst per markt-minuut × 1440 × aantal markten (GOK). "Achteraf beste" kiest de markten die in deze data het meest opleverden per dollar; dat is te mooi, want vooraf weet je niet welke dat zijn. Netto = beloning min het verlies op vullingen 1 uur later; vullingen zonder prijs 1 uur later zijn geschat met het verlies per dollar van de rest (-2.65%). Polymarket betaalt pas uit vanaf $1 beloning per dag (docs Liquidity Rewards); daaronder krijg je niets, maar het verlies op vullingen blijft. Geen belasting of verbod in Nederland meegerekend.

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
| highest miami-on-december-3 90-91°F | 1075 | $3.31 tot $6.30 | 30 | $32.47 | $0.00 |
| highest shanghai-on-december-3 22°C | 849 | $2.94 tot $5.06 | 41 | $33.34 | $0.00 |
| highest singapore-on-december-3 33°C | 822 | $2.82 tot $4.50 | 34 | $33.62 | $0.00 |
| highest london-on-december-3 12°C | 937 | $2.85 tot $5.25 | 28 | $35.19 | $0.00 |
| highest guangzhou-on-december-3 32°C | 554 | $1.55 tot $2.75 | 30 | $42.47 | $0.00 |
| highest nyc-on-december-2 50-51°F | 3532 | $5.21 tot $11.53 | 66 | $44.17 | $0.00 |
| highest wellington-on-december-3 21°C | 702 | $2.64 tot $4.14 | 31 | $55.03 | $0.00 |
| highest karachi-on-december-3 32°C | 487 | $0.69 tot $1.32 | 28 | $66.59 | $0.00 |
| highest warsaw-on-december-1 1°C | 4563 | $6.23 tot $13.30 | 75 | $78.26 | $0.00 |
| highest warsaw-on-november-25 5°C | 4353 | $5.15 tot $10.21 | 43 | $115 | $-22.38 |

## Per stad (variant 1c)

| Stad | Beloning ondergrens tot hoge schatting (GOK) | Vullingen | 1 uur later | Netto ondergrens |
|---|---|---|---|---|
| warsaw (highest) | $99.35 tot $199 | 805 | $130 | $230 |
| karachi (highest) | $54.98 tot $109 | 634 | $4.93 | $59.91 |
| london (highest) | $94.11 tot $208 | 2074 | $-39.53 | $54.58 |
| singapore (highest) | $80.44 tot $173 | 1132 | $-33.57 | $46.88 |
| chengdu (highest) | $83.67 tot $185 | 1043 | $-43.04 | $40.63 |
| munich (highest) | $120 tot $275 | 1848 | $-81.10 | $38.74 |
| paris (lowest) | $82.58 tot $154 | 402 | $-46.17 | $36.40 |
| nyc (highest) | $127 tot $257 | 1450 | $-92.39 | $34.68 |
| beijing (highest) | $69.01 tot $150 | 1136 | $-36.56 | $32.45 |
| miami (lowest) | $72.91 tot $128 | 268 | $-50.90 | $22.01 |
| nyc (lowest) | $64.88 tot $115 | 428 | $-50.56 | $14.32 |
| milan (highest) | $94.35 tot $194 | 1340 | $-84.02 | $10.33 |
| miami (highest) | $102 tot $217 | 1776 | $-93.92 | $7.96 |
| london (lowest) | $77.73 tot $144 | 639 | $-71.00 | $6.73 |
| kuala-lumpur (highest) | $53.74 tot $104 | 670 | $-52.23 | $1.51 |
| sao-paulo (highest) | $54.14 tot $109 | 718 | $-55.17 | $-1.04 |
| manila (highest) | $45.63 tot $93.03 | 653 | $-47.04 | $-1.41 |
| shanghai (lowest) | $44.31 tot $83.33 | 277 | $-46.31 | $-2.01 |
| shenzhen (highest) | $64.09 tot $137 | 991 | $-68.48 | $-4.38 |
| wuhan (highest) | $85.96 tot $182 | 974 | $-95.89 | $-9.93 |
| guangzhou (highest) | $81.26 tot $172 | 1281 | $-91.25 | $-9.99 |
| hong-kong (lowest) | $122 tot $264 | 1001 | $-133 | $-11.41 |
| austin (highest) | $113 tot $234 | 1470 | $-131 | $-17.68 |
| ankara (highest) | $57.33 tot $113 | 875 | $-75.12 | $-17.79 |
| chongqing (highest) | $82.29 tot $176 | 854 | $-104 | $-21.55 |
| taipei (highest) | $58.75 tot $112 | 747 | $-80.43 | $-21.67 |
| seoul (lowest) | $53.77 tot $104 | 342 | $-75.51 | $-21.74 |
| los-angeles (highest) | $95.09 tot $206 | 1589 | $-117 | $-22.21 |
| mexico-city (highest) | $70.10 tot $136 | 761 | $-96.92 | $-26.81 |
| moscow (highest) | $55.40 tot $111 | 800 | $-88.68 | $-33.28 |
| jeddah (highest) | $43.07 tot $87.26 | 489 | $-82.10 | $-39.03 |
| shanghai (highest) | $83.46 tot $179 | 1797 | $-123 | $-39.09 |
| qingdao (highest) | $44.80 tot $89.56 | 599 | $-84.37 | $-39.57 |
| busan (highest) | $125 tot $275 | 1358 | $-165 | $-40.73 |
| tokyo (lowest) | $38.49 tot $72.41 | 296 | $-79.89 | $-41.40 |
| houston (highest) | $118 tot $243 | 1845 | $-162 | $-44.82 |
| seoul (highest) | $127 tot $289 | 2140 | $-176 | $-48.67 |
| lucknow (highest) | $92.04 tot $191 | 1118 | $-143 | $-50.72 |
| hong-kong (highest) | $64.87 tot $139 | 1631 | $-119 | $-54.23 |
| tokyo (highest) | $124 tot $290 | 2021 | $-180 | $-55.64 |
| san-francisco (highest) | $67.28 tot $132 | 1041 | $-123 | $-55.91 |
| wellington (highest) | $77.88 tot $169 | 1350 | $-138 | $-59.95 |
| madrid (highest) | $87.36 tot $190 | 1387 | $-151 | $-63.40 |
| chicago (highest) | $81.62 tot $157 | 1535 | $-146 | $-63.90 |
| amsterdam (highest) | $91.06 tot $196 | 1608 | $-155 | $-64.32 |
| tel-aviv (highest) | $107 tot $226 | 1232 | $-177 | $-70.46 |
| buenos-aires (highest) | $136 tot $303 | 1577 | $-207 | $-71.23 |
| dallas (highest) | $106 tot $228 | 1678 | $-187 | $-80.81 |
| toronto (highest) | $52.23 tot $107 | 984 | $-146 | $-94.12 |
| helsinki (highest) | $113 tot $233 | 1631 | $-231 | $-118 |
| atlanta (highest) | $103 tot $218 | 2113 | $-254 | $-150 |
| paris (highest) | $161 tot $369 | 2591 | $-338 | $-178 |

Grenzen: de beloning is een schatting (het echte aangepaste midden en de scores per maker zijn niet openbaar); een vulling telt 'los' als een trade op of door onze prijs gaat en 'streng' als hij erdoorheen gaat (de wachtrij is onbekend); trades staan 1 tot 2 minuten later in de Data API, dus de voorraadrem reageert iets te laat. Dit is meten, geen advies.
