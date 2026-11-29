# Schaduwbot Polymarket: rapport

Denkbeeldige makerbot in jonge temperatuurmarkten. Geen account, geen geld, niets geplaatst. Beloning = GOK (formule van Polymarket; voor de concurrentie een ondergrens en een hoge schatting). Vullingen en verlies = GEZIEN (echte trades en gemeten midden), behalve waar GOK staat.

**Met €150: netto $-1.71 tot $1.73 per dag (GOK)**, in 2 gemiddelde markten tegelijk (variant 1c, ondergrens tot hoge schatting van de beloning, min het verlies op vullingen).

Gemeten: 45 runs, 15109 minuten (251.8 uur) (GEZIEN). Markten in de data: 6208. Uitslag bekend voor 5233 markten.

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
| 2026-11-27 | 1433 | 209 | $3,926 | $10,055 | $394 tot $831 | 4933 / 3176 | $18,346 | $-571 (41 nog zonder prijs) | $-163 (4206 van 4933 beslist) | $-177 tot $259 |
| 2026-11-28 | 1431 | 201 | $3,765 | $10,333 | $366 tot $785 | 5255 / 3510 | $19,446 | $-641 (32 nog zonder prijs) | $-520 (1612 van 5255 beslist) | $-275 tot $144 |
| 2026-11-29 | 1354 | 204 | $3,819 | $10,037 | $318 tot $686 | 4867 / 3144 | $16,656 | $-463 (268 nog zonder prijs) | $0.00 (0 van 4867 beslist) | $-145 tot $223 |
| **Totaal** | 15109 | | $3,803 | $10,333 | $3,879 tot $8,102 | 50924 / 34875 | $174,468 | $-5,142 | $-4,686 | $-1,263 tot $2,960 |

Resultaat vullingen 5 minuten later (vroege aanwijzing, GEZIEN): $-4,116 over 50821 vullingen en $174,113, dus -2.36% per gevulde dollar.

Verlies per gevulde dollar, 1 uur later: -2.98% over $172,483 (GEZIEN; B mat −1,05% voor alle makers binnen 1 cent, D −0,1 tot −0,3% voor alle makers in temperatuurmarkten). Alleen strenge vullingen: -3.95%.

**Opgeschaald (GOK):** per dag $-126 (ondergrens) tot $276 (hoge schatting) netto (gemeten minuten × 1440 / 15109).

746 van de 50924 vullingen ($1,985) hebben nog geen prijs 1 uur later. Die tellen niet als 0: hun verlies is geschat met het verlies per dollar van de andere vullingen (1 uur later, -2.98%): $-59.16 (GOK).

Geld dat de bot nodig had: gemiddeld $3,803 in open orders plus de hoogste stand van $10,333 vastzittend in gevulde voorraad tot de uitslag (JA en NEE per markt tegen elkaar weggestreept; vrij ±30 uur na het begin van de dag, GOK) = **$14,136**. De voorraad groeit tot de eerste markten beslist zijn (2 tot 3 dagen na de start), dus tot dan is dit getal te laag.

| Inleg | Te gebruiken (× 1.0 $/€, hooguit orders plus voorraad) | Netto over 90 dagen (GOK) |
|---|---|---|
| €2,000 | $2,000 | $-1,605 tot $3,521 |
| €5,000 | $5,000 | $-4,012 tot $8,801 |

Opschalen gaat lineair met het geld dat de bot nodig had (orders plus voorraad), en nooit daarboven: meer geld in dezelfde markten geeft geen evenredig grotere beloning (je deelt de pot). Kansspelbelasting (37,8%, mogelijk) en het verbod in Nederland staan hier niet in; zie README.

Tegen de uitslag (de bot houdt zijn voorraad tot de uitslag): $-4,686 over 41409 vullingen en $140,599, dus -3.33% per gevulde dollar (GEZIEN).

- Hoogste temperatuur: 5 minuten later -2.25% per dollar over 48008 vullingen, 1 uur later -2.86% over 47341 (GEZIEN).
- Laagste temperatuur: 5 minuten later -4.31% per dollar over 2813 vullingen, 1 uur later -5.01% over 2747 (GEZIEN).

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
| 2026-11-27 | 1433 | 209 | $3,897 | $5,156 | $99.95 tot $264 | 1113 / 755 | $4,501 | $-117 (5 nog zonder prijs) | $-214 (919 van 1113 beslist) | $-17.44 tot $146 |
| 2026-11-28 | 1431 | 201 | $3,735 | $4,894 | $93.23 tot $247 | 1266 / 793 | $4,982 | $-107 (3 nog zonder prijs) | $78.94 (357 van 1266 beslist) | $-14.12 tot $139 |
| 2026-11-29 | 1354 | 204 | $3,801 | $4,285 | $77.20 tot $206 | 1006 / 627 | $3,718 | $-85.02 (54 nog zonder prijs) | $0.00 (0 van 1006 beslist) | $-7.82 tot $121 |
| **Totaal** | 15109 | | $3,756 | $5,156 | $954 tot $2,528 | 10978 / 7102 | $42,741 | $-992 | $-427 | $-38.59 tot $1,536 |

Resultaat vullingen 5 minuten later (vroege aanwijzing, GEZIEN): $-1,172 over 10951 vullingen en $42,636, dus -2.75% per gevulde dollar.

Verlies per gevulde dollar, 1 uur later: -2.35% over $42,295 (GEZIEN; B mat −1,05% voor alle makers binnen 1 cent, D −0,1 tot −0,3% voor alle makers in temperatuurmarkten). Alleen strenge vullingen: -3.70%.

**Opgeschaald (GOK):** per dag $-4.67 (ondergrens) tot $145 (hoge schatting) netto (gemeten minuten × 1440 / 15109).

151 van de 10978 vullingen ($445) hebben nog geen prijs 1 uur later. Die tellen niet als 0: hun verlies is geschat met het verlies per dollar van de andere vullingen (1 uur later, -2.35%): $-10.45 (GOK).

Geld dat de bot nodig had: gemiddeld $3,756 in open orders plus de hoogste stand van $5,156 vastzittend in gevulde voorraad tot de uitslag (JA en NEE per markt tegen elkaar weggestreept; vrij ±30 uur na het begin van de dag, GOK) = **$8,912**. De voorraad groeit tot de eerste markten beslist zijn (2 tot 3 dagen na de start), dus tot dan is dit getal te laag.

| Inleg | Te gebruiken (× 1.0 $/€, hooguit orders plus voorraad) | Netto over 90 dagen (GOK) |
|---|---|---|
| €2,000 | $2,000 | $-94.40 tot $2,936 |
| €5,000 | $5,000 | $-236 tot $7,341 |

Opschalen gaat lineair met het geld dat de bot nodig had (orders plus voorraad), en nooit daarboven: meer geld in dezelfde markten geeft geen evenredig grotere beloning (je deelt de pot). Kansspelbelasting (37,8%, mogelijk) en het verbod in Nederland staan hier niet in; zie README.

Tegen de uitslag (de bot houdt zijn voorraad tot de uitslag): $-427 over 8799 vullingen en $34,349, dus -1.24% per gevulde dollar (GEZIEN).

- Hoogste temperatuur: 5 minuten later -2.76% per dollar over 10165 vullingen, 1 uur later -2.25% over 10036 (GEZIEN).
- Laagste temperatuur: 5 minuten later -2.57% per dollar over 786 vullingen, 1 uur later -3.60% over 768 (GEZIEN).

## Met weinig geld: €100, €150 en €200 (variant 1c, GOK)

Een kleine inleg staat maar in een paar markten tegelijk. Per markt is nodig: de orders zelf (minimale grootte van die markt, vaak 20 aandelen, soms 100, afgerond op de tick van de markt, zoals gemeten) plus ruimte voor voorraad tot de rem (2 keer de ordergrootte aan de duurste kant). Markten die meer vragen dan de hele inleg vallen af. Gerekend over 2728 markten met minstens 60 gemeten minuten.

| Inleg | Gemiddelde markten: aantal | Beloning per dag | Netto per dag | Achteraf beste markten: aantal | Beloning per dag | Netto per dag |
|---|---|---|---|---|---|---|
| €100 | 1 | $1.58 tot $3.30 | $-0.86 tot $0.86 | 2 | $38.50 tot $73.23 | $-11.60 tot $23.13 |
| €150 | 2 | $3.16 tot $6.60 | $-1.71 tot $1.73 | 3 | $51.48 tot $100 | $-49.79 tot $-1.16 |
| €200 | 3 | $4.74 tot $9.91 | $-2.57 tot $2.59 | 4 | $61.17 tot $117 | $-37.86 tot $17.76 |

Lees zo: per dag = gemeten opbrengst per markt-minuut × 1440 × aantal markten (GOK). "Achteraf beste" kiest de markten die in deze data het meest opleverden per dollar; dat is te mooi, want vooraf weet je niet welke dat zijn. Netto = beloning min het verlies op vullingen 1 uur later; vullingen zonder prijs 1 uur later zijn geschat met het verlies per dollar van de rest (-2.98%). Polymarket betaalt pas uit vanaf $1 beloning per dag (docs Liquidity Rewards); daaronder krijg je niets, maar het verlies op vullingen blijft. Geen belasting of verbod in Nederland meegerekend.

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
| highest tokyo-on-november-29 16°C | 1905 | $6.98 tot $15.23 | 93 | $-31.67 | $-45.14 |
| highest helsinki-on-november-28 1°C or higher | 1641 | $5.50 tot $10.67 | 64 | $-28.13 | $-83.64 |
| highest dallas-on-november-22 64-65°F | 2463 | $2.93 tot $6.04 | 36 | $-24.15 | $-54.33 |
| highest nyc-on-november-25 48-49°F | 3278 | $9.66 tot $17.36 | 62 | $-29.88 | $-29.11 |
| ... | | | | | |
| highest nyc-on-november-28 52-53°F | 4360 | $10.69 tot $20.85 | 42 | $0.65 | $-8.12 |
| lowest hong-kong-on-november-29 20°C | 1514 | $8.15 tot $14.82 | 34 | $3.52 | $0.00 |
| highest shanghai-on-november-24 13°C | 1688 | $4.18 tot $8.74 | 69 | $7.87 | $3.57 |
| highest helsinki-on-november-20 5°C | 740 | $1.97 tot $3.93 | 35 | $10.10 | $-2.39 |
| highest london-on-november-29 11°C | 2418 | $2.56 tot $6.26 | 56 | $9.77 | $0.00 |
| highest seoul-on-november-24 6°C | 1617 | $3.16 tot $6.36 | 96 | $10.08 | $6.78 |
| highest helsinki-on-november-25 0°C | 1679 | $5.71 tot $10.92 | 69 | $8.72 | $37.98 |
| highest warsaw-on-november-30 0°C | 4026 | $8.06 tot $16.79 | 44 | $14.54 | $0.00 |
| highest nyc-on-november-26 58-59°F | 6461 | $14.00 tot $24.94 | 66 | $13.88 | $7.47 |
| highest warsaw-on-november-25 5°C | 4353 | $5.15 tot $10.21 | 43 | $115 | $-22.38 |

## Per stad (variant 1c)

| Stad | Beloning ondergrens tot hoge schatting (GOK) | Vullingen | 1 uur later | Netto ondergrens |
|---|---|---|---|---|
| warsaw (highest) | $87.56 tot $175 | 668 | $22.96 | $111 |
| chengdu (highest) | $73.91 tot $164 | 855 | $-20.33 | $53.58 |
| miami (lowest) | $64.18 tot $111 | 192 | $-29.57 | $34.62 |
| paris (lowest) | $76.41 tot $140 | 338 | $-49.47 | $26.94 |
| london (lowest) | $69.39 tot $127 | 491 | $-44.09 | $25.30 |
| london (highest) | $84.62 tot $186 | 1829 | $-62.80 | $21.82 |
| munich (highest) | $104 tot $238 | 1500 | $-92.46 | $11.62 |
| singapore (highest) | $71.95 tot $156 | 940 | $-60.45 | $11.51 |
| beijing (highest) | $58.44 tot $128 | 924 | $-47.92 | $10.51 |
| shanghai (lowest) | $37.18 tot $69.07 | 189 | $-34.99 | $2.19 |
| sao-paulo (highest) | $49.40 tot $98.98 | 610 | $-47.47 | $1.93 |
| kuala-lumpur (highest) | $46.37 tot $90.78 | 577 | $-44.86 | $1.50 |
| taipei (highest) | $53.32 tot $102 | 617 | $-54.02 | $-0.69 |
| manila (highest) | $40.58 tot $82.72 | 527 | $-41.98 | $-1.41 |
| buenos-aires (highest) | $112 tot $246 | 1142 | $-114 | $-1.83 |
| milan (highest) | $82.33 tot $168 | 1093 | $-85.01 | $-2.68 |
| nyc (lowest) | $55.04 tot $95.42 | 328 | $-57.99 | $-2.96 |
| karachi (highest) | $48.97 tot $97.00 | 505 | $-54.12 | $-5.15 |
| seoul (highest) | $106 tot $241 | 1685 | $-113 | $-6.62 |
| shenzhen (highest) | $56.06 tot $119 | 872 | $-63.46 | $-7.40 |
| jeddah (highest) | $38.38 tot $77.41 | 334 | $-46.99 | $-8.61 |
| los-angeles (highest) | $81.04 tot $176 | 1329 | $-89.94 | $-8.90 |
| mexico-city (highest) | $62.10 tot $120 | 633 | $-73.57 | $-11.47 |
| chongqing (highest) | $73.04 tot $156 | 713 | $-85.18 | $-12.14 |
| qingdao (highest) | $39.74 tot $79.85 | 528 | $-60.90 | $-21.16 |
| chicago (highest) | $72.28 tot $138 | 1245 | $-93.68 | $-21.40 |
| seoul (lowest) | $47.11 tot $90.43 | 287 | $-70.50 | $-23.39 |
| wuhan (highest) | $75.15 tot $159 | 816 | $-98.78 | $-23.63 |
| miami (highest) | $90.62 tot $193 | 1468 | $-118 | $-27.48 |
| nyc (highest) | $112 tot $224 | 1272 | $-140 | $-28.50 |
| tokyo (lowest) | $33.31 tot $61.74 | 199 | $-61.98 | $-28.67 |
| ankara (highest) | $50.93 tot $101 | 736 | $-79.69 | $-28.76 |
| hong-kong (lowest) | $99.88 tot $214 | 794 | $-131 | $-30.97 |
| moscow (highest) | $49.00 tot $98.55 | 679 | $-83.80 | $-34.80 |
| austin (highest) | $97.33 tot $202 | 1238 | $-135 | $-37.77 |
| amsterdam (highest) | $82.50 tot $177 | 1359 | $-121 | $-38.36 |
| san-francisco (highest) | $60.78 tot $119 | 885 | $-103 | $-42.52 |
| busan (highest) | $113 tot $247 | 1186 | $-164 | $-51.08 |
| lucknow (highest) | $83.26 tot $173 | 956 | $-137 | $-53.45 |
| guangzhou (highest) | $72.70 tot $153 | 1089 | $-126 | $-53.76 |
| houston (highest) | $105 tot $218 | 1605 | $-159 | $-53.92 |
| tel-aviv (highest) | $93.95 tot $199 | 993 | $-150 | $-56.00 |
| madrid (highest) | $77.96 tot $170 | 1192 | $-135 | $-56.82 |
| shanghai (highest) | $72.33 tot $156 | 1430 | $-133 | $-60.98 |
| hong-kong (highest) | $56.95 tot $122 | 1406 | $-123 | $-65.84 |
| tokyo (highest) | $109 tot $253 | 1726 | $-175 | $-66.46 |
| dallas (highest) | $94.70 tot $203 | 1471 | $-179 | $-84.23 |
| toronto (highest) | $46.38 tot $93.82 | 833 | $-131 | $-84.93 |
| helsinki (highest) | $106 tot $217 | 1451 | $-205 | $-99.26 |
| wellington (highest) | $70.38 tot $153 | 1178 | $-172 | $-102 |
| paris (highest) | $142 tot $326 | 2213 | $-252 | $-110 |
| atlanta (highest) | $92.16 tot $195 | 1798 | $-212 | $-119 |

Grenzen: de beloning is een schatting (het echte aangepaste midden en de scores per maker zijn niet openbaar); een vulling telt 'los' als een trade op of door onze prijs gaat en 'streng' als hij erdoorheen gaat (de wachtrij is onbekend); trades staan 1 tot 2 minuten later in de Data API, dus de voorraadrem reageert iets te laat. Dit is meten, geen advies.
