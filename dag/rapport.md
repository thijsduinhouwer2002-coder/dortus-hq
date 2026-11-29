# Schaduwbot Polymarket: rapport

Denkbeeldige makerbot in jonge temperatuurmarkten. Geen account, geen geld, niets geplaatst. Beloning = GOK (formule van Polymarket; voor de concurrentie een ondergrens en een hoge schatting). Vullingen en verlies = GEZIEN (echte trades en gemeten midden), behalve waar GOK staat.

**Met €150: netto $-1.57 tot $1.91 per dag (GOK)**, in 2 gemiddelde markten tegelijk (variant 1c, ondergrens tot hoge schatting van de beloning, min het verlies op vullingen).

Gemeten: 44 runs, 14774 minuten (246.2 uur) (GEZIEN). Markten in de data: 6208. Uitslag bekend voor 5156 markten.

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
| 2026-11-27 | 1433 | 209 | $3,926 | $10,055 | $394 tot $831 | 4933 / 3176 | $18,346 | $-571 (41 nog zonder prijs) | $-94.85 (4021 van 4933 beslist) | $-177 tot $259 |
| 2026-11-28 | 1431 | 201 | $3,765 | $10,333 | $366 tot $785 | 5255 / 3510 | $19,446 | $-641 (32 nog zonder prijs) | $-364 (1257 van 5255 beslist) | $-275 tot $144 |
| 2026-11-29 | 1019 | 203 | $3,790 | $9,702 | $242 tot $524 | 3561 / 2301 | $12,203 | $-317 (218 nog zonder prijs) | $0.00 (0 van 3561 beslist) | $-74.40 tot $207 |
| **Totaal** | 14774 | | $3,800 | $10,333 | $3,803 tot $7,939 | 49618 / 34032 | $170,015 | $-4,995 | $-4,462 | $-1,192 tot $2,944 |

Resultaat vullingen 5 minuten later (vroege aanwijzing, GEZIEN): $-4,037 over 49519 vullingen en $169,672, dus -2.38% per gevulde dollar.

Verlies per gevulde dollar, 1 uur later: -2.97% over $168,282 (GEZIEN; B mat −1,05% voor alle makers binnen 1 cent, D −0,1 tot −0,3% voor alle makers in temperatuurmarkten). Alleen strenge vullingen: -3.94%.

**Opgeschaald (GOK):** per dag $-121 (ondergrens) tot $282 (hoge schatting) netto (gemeten minuten × 1440 / 14774).

696 van de 49618 vullingen ($1,733) hebben nog geen prijs 1 uur later. Die tellen niet als 0: hun verlies is geschat met het verlies per dollar van de andere vullingen (1 uur later, -2.97%): $-51.45 (GOK).

Geld dat de bot nodig had: gemiddeld $3,800 in open orders plus de hoogste stand van $10,333 vastzittend in gevulde voorraad tot de uitslag (JA en NEE per markt tegen elkaar weggestreept; vrij ±30 uur na het begin van de dag, GOK) = **$14,133**. De voorraad groeit tot de eerste markten beslist zijn (2 tot 3 dagen na de start), dus tot dan is dit getal te laag.

| Inleg | Te gebruiken (× 1.0 $/€, hooguit orders plus voorraad) | Netto over 90 dagen (GOK) |
|---|---|---|
| €2,000 | $2,000 | $-1,544 tot $3,591 |
| €5,000 | $5,000 | $-3,859 tot $8,977 |

Opschalen gaat lineair met het geld dat de bot nodig had (orders plus voorraad), en nooit daarboven: meer geld in dezelfde markten geeft geen evenredig grotere beloning (je deelt de pot). Kansspelbelasting (37,8%, mogelijk) en het verbod in Nederland staan hier niet in; zie README.

Tegen de uitslag (de bot houdt zijn voorraad tot de uitslag): $-4,462 over 40869 vullingen en $138,204, dus -3.23% per gevulde dollar (GEZIEN).

- Hoogste temperatuur: 5 minuten later -2.27% per dollar over 46815 vullingen, 1 uur later -2.85% over 46182 (GEZIEN).
- Laagste temperatuur: 5 minuten later -4.26% per dollar over 2704 vullingen, 1 uur later -4.89% over 2657 (GEZIEN).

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
| 2026-11-27 | 1433 | 209 | $3,897 | $5,156 | $99.95 tot $264 | 1113 / 755 | $4,501 | $-117 (5 nog zonder prijs) | $-196 (854 van 1113 beslist) | $-17.44 tot $146 |
| 2026-11-28 | 1431 | 201 | $3,735 | $4,894 | $93.23 tot $247 | 1266 / 793 | $4,982 | $-107 (3 nog zonder prijs) | $77.34 (281 van 1266 beslist) | $-14.12 tot $139 |
| 2026-11-29 | 1019 | 203 | $3,778 | $4,201 | $60.01 tot $159 | 762 / 482 | $2,739 | $-53.77 (46 nog zonder prijs) | $0.00 (0 van 762 beslist) | $6.24 tot $105 |
| **Totaal** | 14774 | | $3,754 | $5,156 | $937 tot $2,481 | 10734 / 6957 | $41,762 | $-961 | $-410 | $-24.53 tot $1,520 |

Resultaat vullingen 5 minuten later (vroege aanwijzing, GEZIEN): $-1,123 over 10708 vullingen en $41,665, dus -2.70% per gevulde dollar.

Verlies per gevulde dollar, 1 uur later: -2.32% over $41,372 (GEZIEN; B mat −1,05% voor alle makers binnen 1 cent, D −0,1 tot −0,3% voor alle makers in temperatuurmarkten). Alleen strenge vullingen: -3.68%.

**Opgeschaald (GOK):** per dag $-3.27 (ondergrens) tot $147 (hoge schatting) netto (gemeten minuten × 1440 / 14774).

143 van de 10734 vullingen ($390) hebben nog geen prijs 1 uur later. Die tellen niet als 0: hun verlies is geschat met het verlies per dollar van de andere vullingen (1 uur later, -2.32%): $-9.07 (GOK).

Geld dat de bot nodig had: gemiddeld $3,754 in open orders plus de hoogste stand van $5,156 vastzittend in gevulde voorraad tot de uitslag (JA en NEE per markt tegen elkaar weggestreept; vrij ±30 uur na het begin van de dag, GOK) = **$8,909**. De voorraad groeit tot de eerste markten beslist zijn (2 tot 3 dagen na de start), dus tot dan is dit getal te laag.

| Inleg | Te gebruiken (× 1.0 $/€, hooguit orders plus voorraad) | Netto over 90 dagen (GOK) |
|---|---|---|
| €2,000 | $2,000 | $-66.16 tot $2,975 |
| €5,000 | $5,000 | $-165 tot $7,437 |

Opschalen gaat lineair met het geld dat de bot nodig had (orders plus voorraad), en nooit daarboven: meer geld in dezelfde markten geeft geen evenredig grotere beloning (je deelt de pot). Kansspelbelasting (37,8%, mogelijk) en het verbod in Nederland staan hier niet in; zie README.

Tegen de uitslag (de bot houdt zijn voorraad tot de uitslag): $-410 over 8658 vullingen en $33,692, dus -1.22% per gevulde dollar (GEZIEN).

- Hoogste temperatuur: 5 minuten later -2.71% per dollar over 9954 vullingen, 1 uur later -2.23% over 9826 (GEZIEN).
- Laagste temperatuur: 5 minuten later -2.52% per dollar over 754 vullingen, 1 uur later -3.52% over 742 (GEZIEN).

## Met weinig geld: €100, €150 en €200 (variant 1c, GOK)

Een kleine inleg staat maar in een paar markten tegelijk. Per markt is nodig: de orders zelf (minimale grootte van die markt, vaak 20 aandelen, soms 100, afgerond op de tick van de markt, zoals gemeten) plus ruimte voor voorraad tot de rem (2 keer de ordergrootte aan de duurste kant). Markten die meer vragen dan de hele inleg vallen af. Gerekend over 2665 markten met minstens 60 gemeten minuten.

| Inleg | Gemiddelde markten: aantal | Beloning per dag | Netto per dag | Achteraf beste markten: aantal | Beloning per dag | Netto per dag |
|---|---|---|---|---|---|---|
| €100 | 1 | $1.60 tot $3.35 | $-0.79 tot $0.96 | 2 | $40.60 tot $68.44 | $3.92 tot $31.75 |
| €150 | 2 | $3.21 tot $6.69 | $-1.57 tot $1.91 | 3 | $54.10 tot $94.46 | $1.34 tot $41.70 |
| €200 | 3 | $4.81 tot $10.04 | $-2.36 tot $2.87 | 4 | $67.08 tot $121 | $-36.85 tot $17.41 |

Lees zo: per dag = gemeten opbrengst per markt-minuut × 1440 × aantal markten (GOK). "Achteraf beste" kiest de markten die in deze data het meest opleverden per dollar; dat is te mooi, want vooraf weet je niet welke dat zijn. Netto = beloning min het verlies op vullingen 1 uur later; vullingen zonder prijs 1 uur later zijn geschat met het verlies per dollar van de rest (-2.97%). Polymarket betaalt pas uit vanaf $1 beloning per dag (docs Liquidity Rewards); daaronder krijg je niets, maar het verlies op vullingen blijft. Geen belasting of verbod in Nederland meegerekend.

## Per markt (variant 1c)

Slechtste 10 en beste 10 op netto (beloning ondergrens plus resultaat 1 uur later).

| Markt | Minuten | Beloning ondergrens tot hoge schatting (GOK) | Vullingen | 1 uur later | Tegen uitslag |
|---|---|---|---|---|---|
| highest tokyo-on-november-29 15°C | 1948 | $6.61 tot $15.59 | 121 | $-51.29 | $-8.32 |
| highest warsaw-on-november-28 -1°C | 3598 | $11.88 tot $22.23 | 73 | $-53.91 | $-50.30 |
| highest wellington-on-november-23 19°C | 1574 | $4.66 tot $9.54 | 70 | $-35.02 | $-59.48 |
| highest dallas-on-november-22 68-69°F | 2374 | $3.83 tot $7.62 | 52 | $-31.50 | $-104 |
| highest seoul-on-november-28 11°C | 1947 | $3.71 tot $8.77 | 98 | $-29.95 | $-28.48 |
| highest paris-on-november-26 6°C | 2083 | $8.96 tot $20.03 | 90 | $-34.19 | $-52.26 |
| highest nyc-on-november-30 62-63°F | 3142 | $3.96 tot $8.66 | 48 | $-29.16 | $0.00 |
| highest tokyo-on-november-29 16°C | 1905 | $6.98 tot $15.23 | 93 | $-31.67 | $-45.14 |
| highest helsinki-on-november-28 1°C or higher | 1641 | $5.50 tot $10.67 | 64 | $-28.13 | $-83.64 |
| highest dallas-on-november-22 64-65°F | 2463 | $2.93 tot $6.04 | 36 | $-24.15 | $-54.33 |
| ... | | | | | |
| highest nyc-on-november-28 52-53°F | 4360 | $10.69 tot $20.85 | 42 | $0.65 | $-8.12 |
| lowest hong-kong-on-november-29 20°C | 1514 | $8.15 tot $14.82 | 34 | $3.52 | $0.00 |
| highest shanghai-on-november-24 13°C | 1688 | $4.18 tot $8.74 | 69 | $7.87 | $3.57 |
| highest helsinki-on-november-20 5°C | 740 | $1.97 tot $3.93 | 35 | $10.10 | $-2.39 |
| highest london-on-november-29 11°C | 2418 | $2.56 tot $6.26 | 56 | $9.77 | $0.00 |
| highest seoul-on-november-24 6°C | 1617 | $3.16 tot $6.36 | 96 | $10.08 | $6.78 |
| highest helsinki-on-november-25 0°C | 1679 | $5.71 tot $10.92 | 69 | $8.72 | $37.98 |
| highest warsaw-on-november-30 0°C | 3199 | $6.02 tot $12.59 | 32 | $15.69 | $0.00 |
| highest nyc-on-november-26 58-59°F | 6461 | $14.00 tot $24.94 | 66 | $13.88 | $7.47 |
| highest warsaw-on-november-25 5°C | 4353 | $5.15 tot $10.21 | 43 | $115 | $-22.38 |

## Per stad (variant 1c)

| Stad | Beloning ondergrens tot hoge schatting (GOK) | Vullingen | 1 uur later | Netto ondergrens |
|---|---|---|---|---|
| warsaw (highest) | $85.35 tot $170 | 656 | $24.11 | $109 |
| chengdu (highest) | $72.72 tot $161 | 846 | $-20.10 | $52.63 |
| miami (lowest) | $63.01 tot $109 | 185 | $-24.16 | $38.85 |
| london (lowest) | $67.98 tot $125 | 452 | $-37.83 | $30.15 |
| paris (lowest) | $75.04 tot $138 | 318 | $-47.25 | $27.79 |
| london (highest) | $83.18 tot $183 | 1787 | $-58.60 | $24.58 |
| singapore (highest) | $71.43 tot $155 | 935 | $-59.24 | $12.19 |
| beijing (highest) | $57.79 tot $127 | 905 | $-47.25 | $10.55 |
| munich (highest) | $101 tot $232 | 1449 | $-91.70 | $9.70 |
| sao-paulo (highest) | $48.92 tot $97.97 | 595 | $-46.42 | $2.50 |
| shanghai (lowest) | $36.74 tot $68.09 | 189 | $-34.99 | $1.74 |
| kuala-lumpur (highest) | $45.67 tot $89.33 | 570 | $-44.51 | $1.16 |
| buenos-aires (highest) | $105 tot $231 | 1090 | $-104 | $0.44 |
| manila (highest) | $39.78 tot $81.06 | 515 | $-41.28 | $-1.50 |
| taipei (highest) | $52.43 tot $99.68 | 607 | $-53.97 | $-1.54 |
| los-angeles (highest) | $80.09 tot $174 | 1296 | $-81.76 | $-1.67 |
| milan (highest) | $79.34 tot $162 | 1057 | $-83.03 | $-3.69 |
| karachi (highest) | $47.64 tot $94.15 | 473 | $-51.80 | $-4.16 |
| nyc (lowest) | $52.72 tot $90.90 | 311 | $-57.13 | $-4.41 |
| shenzhen (highest) | $55.03 tot $117 | 857 | $-61.89 | $-6.86 |
| seoul (highest) | $106 tot $240 | 1662 | $-113 | $-6.89 |
| jeddah (highest) | $37.70 tot $76.04 | 318 | $-46.78 | $-9.08 |
| ankara (highest) | $49.60 tot $97.93 | 717 | $-60.44 | $-10.84 |
| mexico-city (highest) | $61.05 tot $118 | 623 | $-72.33 | $-11.28 |
| chongqing (highest) | $72.06 tot $154 | 703 | $-84.50 | $-12.44 |
| miami (highest) | $88.98 tot $189 | 1421 | $-107 | $-17.94 |
| qingdao (highest) | $39.07 tot $78.52 | 524 | $-57.92 | $-18.84 |
| chicago (highest) | $71.38 tot $136 | 1218 | $-90.56 | $-19.18 |
| seoul (lowest) | $46.40 tot $89.05 | 283 | $-68.62 | $-22.23 |
| wuhan (highest) | $73.88 tot $156 | 800 | $-97.11 | $-23.23 |
| tokyo (lowest) | $32.09 tot $59.48 | 185 | $-57.55 | $-25.46 |
| moscow (highest) | $47.84 tot $96.14 | 656 | $-77.12 | $-29.28 |
| hong-kong (lowest) | $97.50 tot $208 | 785 | $-128 | $-30.68 |
| nyc (highest) | $108 tot $216 | 1233 | $-143 | $-34.81 |
| austin (highest) | $95.17 tot $198 | 1200 | $-133 | $-38.10 |
| san-francisco (highest) | $59.83 tot $117 | 866 | $-102 | $-41.74 |
| amsterdam (highest) | $80.24 tot $172 | 1284 | $-124 | $-43.33 |
| houston (highest) | $103 tot $212 | 1544 | $-150 | $-46.94 |
| tel-aviv (highest) | $90.91 tot $193 | 929 | $-138 | $-47.28 |
| busan (highest) | $112 tot $244 | 1165 | $-160 | $-48.38 |
| guangzhou (highest) | $71.99 tot $151 | 1077 | $-126 | $-54.04 |
| lucknow (highest) | $82.75 tot $172 | 937 | $-137 | $-54.23 |
| madrid (highest) | $75.81 tot $165 | 1157 | $-137 | $-61.63 |
| shanghai (highest) | $71.35 tot $154 | 1403 | $-133 | $-61.65 |
| tokyo (highest) | $108 tot $250 | 1696 | $-173 | $-65.53 |
| hong-kong (highest) | $56.14 tot $120 | 1398 | $-122 | $-65.72 |
| dallas (highest) | $93.25 tot $200 | 1432 | $-175 | $-81.84 |
| toronto (highest) | $45.60 tot $92.37 | 828 | $-131 | $-85.62 |
| helsinki (highest) | $105 tot $215 | 1430 | $-196 | $-91.33 |
| wellington (highest) | $69.45 tot $151 | 1153 | $-162 | $-92.08 |
| paris (highest) | $140 tot $322 | 2146 | $-255 | $-115 |
| atlanta (highest) | $90.56 tot $192 | 1752 | $-214 | $-123 |

Grenzen: de beloning is een schatting (het echte aangepaste midden en de scores per maker zijn niet openbaar); een vulling telt 'los' als een trade op of door onze prijs gaat en 'streng' als hij erdoorheen gaat (de wachtrij is onbekend); trades staan 1 tot 2 minuten later in de Data API, dus de voorraadrem reageert iets te laat. Dit is meten, geen advies.
