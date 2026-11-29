# Schaduwbot Polymarket: rapport

Denkbeeldige makerbot in jonge temperatuurmarkten. Geen account, geen geld, niets geplaatst. Beloning = GOK (formule van Polymarket; voor de concurrentie een ondergrens en een hoge schatting). Vullingen en verlies = GEZIEN (echte trades en gemeten midden), behalve waar GOK staat.

**Met €150: netto $-1.54 tot $1.96 per dag (GOK)**, in 2 gemiddelde markten tegelijk (variant 1c, ondergrens tot hoge schatting van de beloning, min het verlies op vullingen).

Gemeten: 43 runs, 14438 minuten (240.6 uur) (GEZIEN). Markten in de data: 6207. Uitslag bekend voor 4958 markten.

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
| 2026-11-26 | 1435 | 205 | $3,842 | $9,065 | $377 tot $805 | 5217 / 3336 | $19,178 | $-654 (32 nog zonder prijs) | $-724 (4984 van 5217 beslist) | $-277 tot $151 |
| 2026-11-27 | 1433 | 209 | $3,926 | $10,055 | $394 tot $831 | 4933 / 3176 | $18,346 | $-571 (41 nog zonder prijs) | $-93.80 (3366 van 4933 beslist) | $-177 tot $259 |
| 2026-11-28 | 1431 | 201 | $3,765 | $10,333 | $366 tot $785 | 5255 / 3510 | $19,446 | $-641 (32 nog zonder prijs) | $-150 (246 van 5255 beslist) | $-275 tot $144 |
| 2026-11-29 | 683 | 196 | $3,677 | $9,702 | $156 tot $339 | 2203 / 1412 | $7,615 | $-179 (255 nog zonder prijs) | $0.00 (0 van 2203 beslist) | $-23.41 tot $159 |
| **Totaal** | 14438 | | $3,795 | $10,333 | $3,717 tot $7,754 | 48260 / 33143 | $165,427 | $-4,858 | $-4,247 | $-1,141 tot $2,896 |

Resultaat vullingen 5 minuten later (vroege aanwijzing, GEZIEN): $-3,957 over 48167 vullingen en $165,101, dus -2.40% per gevulde dollar.

Verlies per gevulde dollar, 1 uur later: -2.97% over $163,583 (GEZIEN; B mat −1,05% voor alle makers binnen 1 cent, D −0,1 tot −0,3% voor alle makers in temperatuurmarkten). Alleen strenge vullingen: -3.94%.

**Opgeschaald (GOK):** per dag $-119 (ondergrens) tot $283 (hoge schatting) netto (gemeten minuten × 1440 / 14438).

733 van de 48260 vullingen ($1,845) hebben nog geen prijs 1 uur later. Die tellen niet als 0: hun verlies is geschat met het verlies per dollar van de andere vullingen (1 uur later, -2.97%): $-54.78 (GOK).

Geld dat de bot nodig had: gemiddeld $3,795 in open orders plus de hoogste stand van $10,333 vastzittend in gevulde voorraad tot de uitslag (JA en NEE per markt tegen elkaar weggestreept; vrij ±30 uur na het begin van de dag, GOK) = **$14,128**. De voorraad groeit tot de eerste markten beslist zijn (2 tot 3 dagen na de start), dus tot dan is dit getal te laag.

| Inleg | Te gebruiken (× 1.0 $/€, hooguit orders plus voorraad) | Netto over 90 dagen (GOK) |
|---|---|---|
| €2,000 | $2,000 | $-1,520 tot $3,611 |
| €5,000 | $5,000 | $-3,799 tot $9,027 |

Opschalen gaat lineair met het geld dat de bot nodig had (orders plus voorraad), en nooit daarboven: meer geld in dezelfde markten geeft geen evenredig grotere beloning (je deelt de pot). Kansspelbelasting (37,8%, mogelijk) en het verbod in Nederland staan hier niet in; zie README.

Tegen de uitslag (de bot houdt zijn voorraad tot de uitslag): $-4,247 over 39203 vullingen en $132,079, dus -3.22% per gevulde dollar (GEZIEN).

- Hoogste temperatuur: 5 minuten later -2.29% per dollar over 45600 vullingen, 1 uur later -2.88% over 44939 (GEZIEN).
- Laagste temperatuur: 5 minuten later -4.24% per dollar over 2567 vullingen, 1 uur later -4.46% over 2510 (GEZIEN).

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
| 2026-11-26 | 1435 | 205 | $3,808 | $4,844 | $92.00 tot $246 | 1183 / 787 | $4,920 | $-147 (6 nog zonder prijs) | $109 (1121 van 1183 beslist) | $-54.54 tot $99.60 |
| 2026-11-27 | 1433 | 209 | $3,897 | $5,156 | $99.95 tot $264 | 1113 / 755 | $4,501 | $-117 (5 nog zonder prijs) | $-85.81 (661 van 1113 beslist) | $-17.44 tot $146 |
| 2026-11-28 | 1431 | 201 | $3,735 | $4,894 | $93.23 tot $247 | 1266 / 793 | $4,982 | $-107 (3 nog zonder prijs) | $5.72 (61 van 1266 beslist) | $-14.12 tot $139 |
| 2026-11-29 | 683 | 196 | $3,659 | $4,201 | $36.86 tot $98.76 | 481 / 298 | $1,734 | $-37.17 (56 nog zonder prijs) | $0.00 (0 van 481 beslist) | $-0.30 tot $61.59 |
| **Totaal** | 14438 | | $3,747 | $5,156 | $914 tot $2,421 | 10453 / 6773 | $40,757 | $-945 | $-371 | $-31.07 tot $1,476 |

Resultaat vullingen 5 minuten later (vroege aanwijzing, GEZIEN): $-1,111 over 10426 vullingen en $40,649, dus -2.73% per gevulde dollar.

Verlies per gevulde dollar, 1 uur later: -2.34% over $40,365 (GEZIEN; B mat −1,05% voor alle makers binnen 1 cent, D −0,1 tot −0,3% voor alle makers in temperatuurmarkten). Alleen strenge vullingen: -3.71%.

**Opgeschaald (GOK):** per dag $-4.01 (ondergrens) tot $146 (hoge schatting) netto (gemeten minuten × 1440 / 14438).

153 van de 10453 vullingen ($392) hebben nog geen prijs 1 uur later. Die tellen niet als 0: hun verlies is geschat met het verlies per dollar van de andere vullingen (1 uur later, -2.34%): $-9.18 (GOK).

Geld dat de bot nodig had: gemiddeld $3,747 in open orders plus de hoogste stand van $5,156 vastzittend in gevulde voorraad tot de uitslag (JA en NEE per markt tegen elkaar weggestreept; vrij ±30 uur na het begin van de dag, GOK) = **$8,903**. De voorraad groeit tot de eerste markten beslist zijn (2 tot 3 dagen na de start), dus tot dan is dit getal te laag.

| Inleg | Te gebruiken (× 1.0 $/€, hooguit orders plus voorraad) | Netto over 90 dagen (GOK) |
|---|---|---|
| €2,000 | $2,000 | $-81.16 tot $2,958 |
| €5,000 | $5,000 | $-203 tot $7,395 |

Opschalen gaat lineair met het geld dat de bot nodig had (orders plus voorraad), en nooit daarboven: meer geld in dezelfde markten geeft geen evenredig grotere beloning (je deelt de pot). Kansspelbelasting (37,8%, mogelijk) en het verbod in Nederland staan hier niet in; zie README.

Tegen de uitslag (de bot houdt zijn voorraad tot de uitslag): $-371 over 8245 vullingen en $32,085, dus -1.16% per gevulde dollar (GEZIEN).

- Hoogste temperatuur: 5 minuten later -2.74% per dollar over 9714 vullingen, 1 uur later -2.26% over 9583 (GEZIEN).
- Laagste temperatuur: 5 minuten later -2.60% per dollar over 712 vullingen, 1 uur later -3.29% over 696 (GEZIEN).

## Met weinig geld: €100, €150 en €200 (variant 1c, GOK)

Een kleine inleg staat maar in een paar markten tegelijk. Per markt is nodig: de orders zelf (minimale grootte van die markt, vaak 20 aandelen, soms 100, afgerond op de tick van de markt, zoals gemeten) plus ruimte voor voorraad tot de rem (2 keer de ordergrootte aan de duurste kant). Markten die meer vragen dan de hele inleg vallen af. Gerekend over 2615 markten met minstens 60 gemeten minuten.

| Inleg | Gemiddelde markten: aantal | Beloning per dag | Netto per dag | Achteraf beste markten: aantal | Beloning per dag | Netto per dag |
|---|---|---|---|---|---|---|
| €100 | 1 | $1.61 tot $3.37 | $-0.77 tot $0.98 | 2 | $39.81 tot $79.69 | $-42.37 tot $-2.50 |
| €150 | 2 | $3.22 tot $6.73 | $-1.54 tot $1.96 | 3 | $53.32 tot $106 | $-44.95 tot $7.45 |
| €200 | 3 | $4.83 tot $10.10 | $-2.32 tot $2.95 | 4 | $66.30 tot $133 | $-83.14 tot $-16.84 |

Lees zo: per dag = gemeten opbrengst per markt-minuut × 1440 × aantal markten (GOK). "Achteraf beste" kiest de markten die in deze data het meest opleverden per dollar; dat is te mooi, want vooraf weet je niet welke dat zijn. Netto = beloning min het verlies op vullingen 1 uur later; vullingen zonder prijs 1 uur later zijn geschat met het verlies per dollar van de rest (-2.97%). Polymarket betaalt pas uit vanaf $1 beloning per dag (docs Liquidity Rewards); daaronder krijg je niets, maar het verlies op vullingen blijft. Geen belasting of verbod in Nederland meegerekend.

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
| highest nyc-on-november-30 62-63°F | 2170 | $2.76 tot $6.03 | 37 | $-26.05 | $0.00 |
| highest helsinki-on-november-28 1°C or higher | 1641 | $5.50 tot $10.67 | 64 | $-28.13 | $-83.64 |
| highest dallas-on-november-22 64-65°F | 2463 | $2.93 tot $6.04 | 36 | $-24.15 | $-54.33 |
| ... | | | | | |
| highest nyc-on-november-28 52-53°F | 4360 | $10.69 tot $20.85 | 42 | $0.65 | $-8.12 |
| lowest hong-kong-on-november-29 20°C | 1514 | $8.15 tot $14.82 | 34 | $3.52 | $0.00 |
| highest shanghai-on-november-24 13°C | 1688 | $4.18 tot $8.74 | 69 | $7.87 | $3.57 |
| highest helsinki-on-november-20 5°C | 740 | $1.97 tot $3.93 | 35 | $10.10 | $-2.39 |
| highest london-on-november-29 11°C | 2418 | $2.56 tot $6.26 | 56 | $9.77 | $0.00 |
| highest seoul-on-november-24 6°C | 1617 | $3.16 tot $6.36 | 96 | $10.08 | $6.78 |
| highest warsaw-on-november-30 0°C | 2542 | $4.23 tot $8.60 | 18 | $9.79 | $0.00 |
| highest helsinki-on-november-25 0°C | 1679 | $5.71 tot $10.92 | 69 | $8.72 | $37.98 |
| highest nyc-on-november-26 58-59°F | 6461 | $14.00 tot $24.94 | 66 | $13.88 | $7.47 |
| highest warsaw-on-november-25 5°C | 4353 | $5.15 tot $10.21 | 43 | $115 | $-22.38 |

## Per stad (variant 1c)

| Stad | Beloning ondergrens tot hoge schatting (GOK) | Vullingen | 1 uur later | Netto ondergrens |
|---|---|---|---|---|
| warsaw (highest) | $83.54 tot $166 | 642 | $18.22 | $102 |
| chengdu (highest) | $70.98 tot $157 | 811 | $-20.76 | $50.22 |
| miami (lowest) | $61.73 tot $107 | 173 | $-25.17 | $36.56 |
| london (lowest) | $66.90 tot $122 | 439 | $-37.88 | $29.02 |
| paris (lowest) | $74.11 tot $136 | 315 | $-47.29 | $26.83 |
| london (highest) | $82.02 tot $180 | 1762 | $-59.24 | $22.78 |
| beijing (highest) | $55.79 tot $122 | 857 | $-42.50 | $13.29 |
| singapore (highest) | $69.06 tot $150 | 911 | $-56.94 | $12.12 |
| munich (highest) | $99.01 tot $226 | 1403 | $-89.53 | $9.48 |
| shanghai (lowest) | $34.74 tot $65.00 | 166 | $-25.80 | $8.94 |
| seoul (lowest) | $44.74 tot $86.16 | 254 | $-41.45 | $3.29 |
| kuala-lumpur (highest) | $42.88 tot $84.54 | 544 | $-40.25 | $2.63 |
| sao-paulo (highest) | $48.29 tot $96.73 | 589 | $-46.85 | $1.45 |
| nyc (lowest) | $51.28 tot $88.04 | 308 | $-52.45 | $-1.17 |
| buenos-aires (highest) | $98.17 tot $218 | 1044 | $-100 | $-2.15 |
| milan (highest) | $77.89 tot $159 | 1040 | $-81.73 | $-3.85 |
| taipei (highest) | $51.41 tot $97.64 | 590 | $-55.78 | $-4.37 |
| los-angeles (highest) | $79.10 tot $172 | 1278 | $-83.79 | $-4.69 |
| manila (highest) | $38.86 tot $79.24 | 487 | $-44.01 | $-5.15 |
| karachi (highest) | $46.99 tot $92.76 | 463 | $-52.66 | $-5.67 |
| shenzhen (highest) | $53.79 tot $115 | 836 | $-59.61 | $-5.81 |
| chongqing (highest) | $69.27 tot $148 | 654 | $-75.20 | $-5.94 |
| seoul (highest) | $104 tot $236 | 1595 | $-111 | $-6.97 |
| mexico-city (highest) | $59.88 tot $116 | 593 | $-68.81 | $-8.93 |
| jeddah (highest) | $36.96 tot $74.56 | 303 | $-47.27 | $-10.32 |
| ankara (highest) | $48.75 tot $96.31 | 707 | $-63.90 | $-15.15 |
| chicago (highest) | $70.53 tot $134 | 1198 | $-86.56 | $-16.03 |
| hong-kong (lowest) | $89.48 tot $192 | 739 | $-107 | $-17.69 |
| qingdao (highest) | $38.49 tot $77.43 | 514 | $-56.54 | $-18.04 |
| miami (highest) | $87.34 tot $185 | 1384 | $-107 | $-19.75 |
| wuhan (highest) | $72.15 tot $153 | 768 | $-94.28 | $-22.13 |
| nyc (highest) | $106 tot $213 | 1221 | $-132 | $-25.58 |
| tokyo (lowest) | $31.30 tot $57.94 | 177 | $-57.72 | $-26.43 |
| moscow (highest) | $47.34 tot $95.00 | 649 | $-76.77 | $-29.43 |
| austin (highest) | $93.81 tot $194 | 1176 | $-127 | $-32.97 |
| amsterdam (highest) | $77.98 tot $167 | 1237 | $-114 | $-35.69 |
| san-francisco (highest) | $59.19 tot $115 | 862 | $-99.38 | $-40.19 |
| tel-aviv (highest) | $87.77 tot $186 | 871 | $-131 | $-43.10 |
| houston (highest) | $102 tot $211 | 1530 | $-148 | $-45.56 |
| busan (highest) | $110 tot $239 | 1138 | $-158 | $-48.34 |
| guangzhou (highest) | $70.51 tot $148 | 1047 | $-124 | $-53.19 |
| lucknow (highest) | $81.32 tot $168 | 913 | $-136 | $-54.53 |
| shanghai (highest) | $69.56 tot $150 | 1357 | $-125 | $-55.07 |
| madrid (highest) | $74.50 tot $162 | 1132 | $-137 | $-62.41 |
| tokyo (highest) | $105 tot $244 | 1643 | $-172 | $-66.79 |
| hong-kong (highest) | $55.08 tot $118 | 1367 | $-122 | $-67.10 |
| dallas (highest) | $91.80 tot $197 | 1408 | $-175 | $-83.01 |
| toronto (highest) | $44.79 tot $90.92 | 824 | $-132 | $-87.34 |
| wellington (highest) | $68.73 tot $150 | 1122 | $-163 | $-94.42 |
| helsinki (highest) | $104 tot $213 | 1416 | $-198 | $-94.48 |
| paris (highest) | $139 tot $318 | 2101 | $-256 | $-118 |
| atlanta (highest) | $88.99 tot $188 | 1702 | $-211 | $-122 |

Grenzen: de beloning is een schatting (het echte aangepaste midden en de scores per maker zijn niet openbaar); een vulling telt 'los' als een trade op of door onze prijs gaat en 'streng' als hij erdoorheen gaat (de wachtrij is onbekend); trades staan 1 tot 2 minuten later in de Data API, dus de voorraadrem reageert iets te laat. Dit is meten, geen advies.
