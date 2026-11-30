# Schaduwbot Polymarket: rapport

Denkbeeldige makerbot in jonge temperatuurmarkten. Geen account, geen geld, niets geplaatst. Beloning = GOK (formule van Polymarket; voor de concurrentie een ondergrens en een hoge schatting). Vullingen en verlies = GEZIEN (echte trades en gemeten midden), behalve waar GOK staat.

**Met €150: netto $-1.82 tot $1.53 per dag (GOK)**, in 2 gemiddelde markten tegelijk (variant 1c, ondergrens tot hoge schatting van de beloning, min het verlies op vullingen).

Gemeten: 48 runs, 16117 minuten (268.6 uur) (GEZIEN). Markten in de data: 6760. Uitslag bekend voor 5609 markten.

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
| 2026-11-28 | 1431 | 201 | $3,765 | $10,333 | $366 tot $785 | 5255 / 3510 | $19,446 | $-641 (32 nog zonder prijs) | $-610 (3842 van 5255 beslist) | $-275 tot $144 |
| 2026-11-29 | 1427 | 204 | $3,817 | $10,037 | $333 tot $718 | 5147 / 3319 | $17,595 | $-572 (48 nog zonder prijs) | $3.30 (583 van 5147 beslist) | $-239 tot $146 |
| 2026-11-30 | 935 | 236 | $4,405 | $9,569 | $186 tot $414 | 3974 / 2468 | $13,800 | $-334 (339 nog zonder prijs) | $0.00 (0 van 3974 beslist) | $-148 tot $79.78 |
| **Totaal** | 16117 | | $3,838 | $10,333 | $4,080 tot $8,548 | 55178 / 37518 | $189,208 | $-5,585 | $-4,952 | $-1,505 tot $2,963 |

Resultaat vullingen 5 minuten later (vroege aanwijzing, GEZIEN): $-4,398 over 55067 vullingen en $188,816, dus -2.33% per gevulde dollar.

Verlies per gevulde dollar, 1 uur later: -2.99% over $186,933 (GEZIEN; B mat −1,05% voor alle makers binnen 1 cent, D −0,1 tot −0,3% voor alle makers in temperatuurmarkten). Alleen strenge vullingen: -3.98%.

**Opgeschaald (GOK):** per dag $-140 (ondergrens) tot $259 (hoge schatting) netto (gemeten minuten × 1440 / 16117).

865 van de 55178 vullingen ($2,275) hebben nog geen prijs 1 uur later. Die tellen niet als 0: hun verlies is geschat met het verlies per dollar van de andere vullingen (1 uur later, -2.99%): $-67.96 (GOK).

Geld dat de bot nodig had: gemiddeld $3,838 in open orders plus de hoogste stand van $10,333 vastzittend in gevulde voorraad tot de uitslag (JA en NEE per markt tegen elkaar weggestreept; vrij ±30 uur na het begin van de dag, GOK) = **$14,170**. De voorraad groeit tot de eerste markten beslist zijn (2 tot 3 dagen na de start), dus tot dan is dit getal te laag.

| Inleg | Te gebruiken (× 1.0 $/€, hooguit orders plus voorraad) | Netto over 90 dagen (GOK) |
|---|---|---|
| €2,000 | $2,000 | $-1,785 tot $3,286 |
| €5,000 | $5,000 | $-4,462 tot $8,214 |

Opschalen gaat lineair met het geld dat de bot nodig had (orders plus voorraad), en nooit daarboven: meer geld in dezelfde markten geeft geen evenredig grotere beloning (je deelt de pot). Kansspelbelasting (37,8%, mogelijk) en het verbod in Nederland staan hier niet in; zie README.

Tegen de uitslag (de bot houdt zijn voorraad tot de uitslag): $-4,952 over 45227 vullingen en $154,719, dus -3.20% per gevulde dollar (GEZIEN).

- Hoogste temperatuur: 5 minuten later -2.21% per dollar over 51845 vullingen, 1 uur later -2.86% over 51070 (GEZIEN).
- Laagste temperatuur: 5 minuten later -4.33% per dollar over 3222 vullingen, 1 uur later -5.07% over 3144 (GEZIEN).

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
| 2026-11-28 | 1431 | 201 | $3,735 | $4,894 | $93.23 tot $247 | 1266 / 793 | $4,982 | $-107 (3 nog zonder prijs) | $265 (844 van 1266 beslist) | $-14.12 tot $139 |
| 2026-11-29 | 1427 | 204 | $3,792 | $4,285 | $80.22 tot $215 | 1053 / 656 | $3,889 | $-125 (8 nog zonder prijs) | $73.97 (103 van 1053 beslist) | $-44.47 tot $89.93 |
| 2026-11-30 | 935 | 236 | $4,400 | $4,004 | $41.92 tot $111 | 693 / 438 | $2,757 | $-37.37 (47 nog zonder prijs) | $0.00 (0 van 693 beslist) | $4.55 tot $74.01 |
| **Totaal** | 16117 | | $3,793 | $5,156 | $999 tot $2,648 | 11718 / 7569 | $45,669 | $-1,069 | $-104 | $-70.69 tot $1,578 |

Resultaat vullingen 5 minuten later (vroege aanwijzing, GEZIEN): $-1,239 over 11689 vullingen en $45,558, dus -2.72% per gevulde dollar.

Verlies per gevulde dollar, 1 uur later: -2.37% over $45,210 (GEZIEN; B mat −1,05% voor alle makers binnen 1 cent, D −0,1 tot −0,3% voor alle makers in temperatuurmarkten). Alleen strenge vullingen: -3.78%.

**Opgeschaald (GOK):** per dag $-7.29 (ondergrens) tot $140 (hoge schatting) netto (gemeten minuten × 1440 / 16117).

152 van de 11718 vullingen ($459) hebben nog geen prijs 1 uur later. Die tellen niet als 0: hun verlies is geschat met het verlies per dollar van de andere vullingen (1 uur later, -2.37%): $-10.86 (GOK).

Geld dat de bot nodig had: gemiddeld $3,793 in open orders plus de hoogste stand van $5,156 vastzittend in gevulde voorraad tot de uitslag (JA en NEE per markt tegen elkaar weggestreept; vrij ±30 uur na het begin van de dag, GOK) = **$8,949**. De voorraad groeit tot de eerste markten beslist zijn (2 tot 3 dagen na de start), dus tot dan is dit getal te laag.

| Inleg | Te gebruiken (× 1.0 $/€, hooguit orders plus voorraad) | Netto over 90 dagen (GOK) |
|---|---|---|
| €2,000 | $2,000 | $-147 tot $2,817 |
| €5,000 | $5,000 | $-366 tot $7,043 |

Opschalen gaat lineair met het geld dat de bot nodig had (orders plus voorraad), en nooit daarboven: meer geld in dezelfde markten geeft geen evenredig grotere beloning (je deelt de pot). Kansspelbelasting (37,8%, mogelijk) en het verbod in Nederland staan hier niet in; zie README.

Tegen de uitslag (de bot houdt zijn voorraad tot de uitslag): $-104 over 9653 vullingen en $37,813, dus -0.27% per gevulde dollar (GEZIEN).

- Hoogste temperatuur: 5 minuten later -2.74% per dollar over 10811 vullingen, 1 uur later -2.28% over 10679 (GEZIEN).
- Laagste temperatuur: 5 minuten later -2.45% per dollar over 878 vullingen, 1 uur later -3.26% over 862 (GEZIEN).

## Met weinig geld: €100, €150 en €200 (variant 1c, GOK)

Een kleine inleg staat maar in een paar markten tegelijk. Per markt is nodig: de orders zelf (minimale grootte van die markt, vaak 20 aandelen, soms 100, afgerond op de tick van de markt, zoals gemeten) plus ruimte voor voorraad tot de rem (2 keer de ordergrootte aan de duurste kant). Markten die meer vragen dan de hele inleg vallen af. Gerekend over 2938 markten met minstens 60 gemeten minuten.

| Inleg | Gemiddelde markten: aantal | Beloning per dag | Netto per dag | Achteraf beste markten: aantal | Beloning per dag | Netto per dag |
|---|---|---|---|---|---|---|
| €100 | 1 | $1.52 tot $3.19 | $-0.91 tot $0.76 | 2 | $39.52 tot $62.94 | $5.50 tot $28.92 |
| €150 | 2 | $3.04 tot $6.39 | $-1.82 tot $1.53 | 3 | $53.02 tot $88.97 | $2.92 tot $38.87 |
| €200 | 3 | $4.56 tot $9.58 | $-2.73 tot $2.29 | 4 | $66.00 tot $116 | $-35.27 tot $14.58 |

Lees zo: per dag = gemeten opbrengst per markt-minuut × 1440 × aantal markten (GOK). "Achteraf beste" kiest de markten die in deze data het meest opleverden per dollar; dat is te mooi, want vooraf weet je niet welke dat zijn. Netto = beloning min het verlies op vullingen 1 uur later; vullingen zonder prijs 1 uur later zijn geschat met het verlies per dollar van de rest (-2.99%). Polymarket betaalt pas uit vanaf $1 beloning per dag (docs Liquidity Rewards); daaronder krijg je niets, maar het verlies op vullingen blijft. Geen belasting of verbod in Nederland meegerekend.

## Per markt (variant 1c)

Slechtste 10 en beste 10 op netto (beloning ondergrens plus resultaat 1 uur later).

| Markt | Minuten | Beloning ondergrens tot hoge schatting (GOK) | Vullingen | 1 uur later | Tegen uitslag |
|---|---|---|---|---|---|
| highest paris-on-november-30 7°C | 2421 | $3.16 tot $7.71 | 44 | $-56.18 | $0.00 |
| highest tokyo-on-november-29 15°C | 1948 | $6.61 tot $15.59 | 121 | $-51.29 | $-8.32 |
| highest warsaw-on-november-28 -1°C | 3598 | $11.88 tot $22.23 | 73 | $-53.91 | $-50.30 |
| highest wellington-on-november-23 19°C | 1574 | $4.66 tot $9.54 | 70 | $-35.02 | $-59.48 |
| highest dallas-on-november-22 68-69°F | 2374 | $3.83 tot $7.62 | 52 | $-31.50 | $-104 |
| highest seoul-on-november-28 11°C | 1947 | $3.71 tot $8.77 | 98 | $-29.95 | $-28.48 |
| highest paris-on-november-26 6°C | 2083 | $8.96 tot $20.03 | 90 | $-34.19 | $-52.26 |
| highest tokyo-on-november-29 16°C | 1905 | $6.98 tot $15.23 | 93 | $-31.67 | $-45.14 |
| highest helsinki-on-november-28 1°C or higher | 1641 | $5.50 tot $10.67 | 64 | $-28.13 | $-83.64 |
| highest dallas-on-november-22 64-65°F | 2463 | $2.93 tot $6.04 | 36 | $-24.15 | $-54.33 |
| ... | | | | | |
| highest shanghai-on-november-24 13°C | 1688 | $4.18 tot $8.74 | 69 | $7.87 | $3.57 |
| highest helsinki-on-november-20 5°C | 740 | $1.97 tot $3.93 | 35 | $10.10 | $-2.39 |
| highest london-on-november-29 11°C | 2418 | $2.56 tot $6.26 | 56 | $9.77 | $52.00 |
| highest seoul-on-november-24 6°C | 1617 | $3.16 tot $6.36 | 96 | $10.08 | $6.78 |
| highest helsinki-on-november-25 0°C | 1679 | $5.71 tot $10.92 | 69 | $8.72 | $37.98 |
| highest warsaw-on-november-30 0°C | 4052 | $8.09 tot $16.85 | 45 | $14.54 | $0.00 |
| highest nyc-on-december-2 52-53°F | 638 | $1.26 tot $2.63 | 16 | $21.69 | $0.00 |
| highest nyc-on-november-26 58-59°F | 6461 | $14.00 tot $24.94 | 66 | $13.88 | $7.47 |
| highest warsaw-on-december-1 2°C | 3499 | $4.58 tot $9.74 | 49 | $50.35 | $0.00 |
| highest warsaw-on-november-25 5°C | 4353 | $5.15 tot $10.21 | 43 | $115 | $-22.38 |

## Per stad (variant 1c)

| Stad | Beloning ondergrens tot hoge schatting (GOK) | Vullingen | 1 uur later | Netto ondergrens |
|---|---|---|---|---|
| warsaw (highest) | $91.98 tot $184 | 718 | $73.31 | $165 |
| chengdu (highest) | $77.23 tot $171 | 950 | $-26.98 | $50.25 |
| miami (lowest) | $67.08 tot $117 | 227 | $-37.24 | $29.84 |
| paris (lowest) | $79.20 tot $147 | 358 | $-57.34 | $21.86 |
| london (lowest) | $73.28 tot $135 | 550 | $-57.37 | $15.90 |
| munich (highest) | $107 tot $247 | 1623 | $-94.39 | $13.11 |
| london (highest) | $87.92 tot $194 | 1948 | $-75.20 | $12.72 |
| singapore (highest) | $75.54 tot $164 | 1047 | $-65.00 | $10.54 |
| beijing (highest) | $61.95 tot $136 | 1014 | $-52.81 | $9.14 |
| nyc (highest) | $118 tot $237 | 1357 | $-111 | $6.97 |
| kuala-lumpur (highest) | $49.52 tot $95.70 | 615 | $-45.91 | $3.61 |
| nyc (lowest) | $59.53 tot $105 | 366 | $-57.39 | $2.14 |
| sao-paulo (highest) | $51.34 tot $103 | 649 | $-50.05 | $1.29 |
| manila (highest) | $42.37 tot $86.54 | 567 | $-42.38 | $-0.01 |
| taipei (highest) | $55.27 tot $106 | 655 | $-58.91 | $-3.65 |
| shanghai (lowest) | $40.43 tot $76.02 | 236 | $-45.41 | $-4.98 |
| shenzhen (highest) | $58.44 tot $125 | 911 | $-63.78 | $-5.34 |
| milan (highest) | $86.67 tot $178 | 1176 | $-92.21 | $-5.55 |
| karachi (highest) | $51.28 tot $102 | 546 | $-57.50 | $-6.22 |
| chongqing (highest) | $76.33 tot $164 | 772 | $-89.79 | $-13.46 |
| jeddah (highest) | $40.01 tot $80.91 | 395 | $-54.64 | $-14.63 |
| los-angeles (highest) | $87.36 tot $189 | 1422 | $-104 | $-16.63 |
| mexico-city (highest) | $65.48 tot $126 | 685 | $-85.35 | $-19.87 |
| qingdao (highest) | $41.55 tot $83.54 | 572 | $-61.70 | $-20.15 |
| seoul (lowest) | $50.57 tot $96.91 | 310 | $-74.14 | $-23.58 |
| wuhan (highest) | $79.02 tot $167 | 864 | $-104 | $-24.65 |
| ankara (highest) | $52.72 tot $104 | 773 | $-82.44 | $-29.71 |
| miami (highest) | $94.85 tot $202 | 1610 | $-125 | $-30.55 |
| seoul (highest) | $115 tot $262 | 1936 | $-147 | $-32.50 |
| chicago (highest) | $75.73 tot $146 | 1336 | $-108 | $-32.61 |
| hong-kong (lowest) | $110 tot $237 | 901 | $-143 | $-33.62 |
| buenos-aires (highest) | $122 tot $271 | 1306 | $-158 | $-35.53 |
| moscow (highest) | $51.05 tot $103 | 732 | $-87.99 | $-36.95 |
| austin (highest) | $103 tot $214 | 1332 | $-143 | $-40.39 |
| tokyo (lowest) | $36.45 tot $68.26 | 281 | $-77.88 | $-41.43 |
| amsterdam (highest) | $86.09 tot $185 | 1469 | $-130 | $-43.97 |
| san-francisco (highest) | $63.13 tot $124 | 950 | $-112 | $-48.68 |
| busan (highest) | $118 tot $260 | 1262 | $-169 | $-50.28 |
| guangzhou (highest) | $76.55 tot $162 | 1174 | $-127 | $-50.90 |
| madrid (highest) | $80.42 tot $176 | 1265 | $-136 | $-55.79 |
| houston (highest) | $111 tot $229 | 1716 | $-170 | $-58.67 |
| shanghai (highest) | $77.38 tot $167 | 1579 | $-144 | $-66.78 |
| tel-aviv (highest) | $98.27 tot $208 | 1065 | $-166 | $-67.24 |
| lucknow (highest) | $86.82 tot $181 | 1034 | $-157 | $-70.55 |
| hong-kong (highest) | $59.81 tot $129 | 1518 | $-135 | $-74.76 |
| tokyo (highest) | $116 tot $270 | 1872 | $-196 | $-80.70 |
| dallas (highest) | $97.46 tot $210 | 1532 | $-182 | $-84.64 |
| toronto (highest) | $48.43 tot $98.30 | 909 | $-139 | $-90.48 |
| helsinki (highest) | $108 tot $222 | 1528 | $-210 | $-102 |
| wellington (highest) | $72.83 tot $159 | 1242 | $-175 | $-102 |
| atlanta (highest) | $96.10 tot $203 | 1952 | $-226 | $-130 |
| paris (highest) | $148 tot $342 | 2371 | $-346 | $-198 |

Grenzen: de beloning is een schatting (het echte aangepaste midden en de scores per maker zijn niet openbaar); een vulling telt 'los' als een trade op of door onze prijs gaat en 'streng' als hij erdoorheen gaat (de wachtrij is onbekend); trades staan 1 tot 2 minuten later in de Data API, dus de voorraadrem reageert iets te laat. Dit is meten, geen advies.
