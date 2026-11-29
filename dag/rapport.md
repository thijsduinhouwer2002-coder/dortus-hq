# Schaduwbot Polymarket: rapport

Denkbeeldige makerbot in jonge temperatuurmarkten. Geen account, geen geld, niets geplaatst. Beloning = GOK (formule van Polymarket; voor de concurrentie een ondergrens en een hoge schatting). Vullingen en verlies = GEZIEN (echte trades en gemeten midden), behalve waar GOK staat.

**Met €150: netto $-1.77 tot $1.69 per dag (GOK)**, in 2 gemiddelde markten tegelijk (variant 1c, ondergrens tot hoge schatting van de beloning, min het verlies op vullingen).

Gemeten: 41 runs, 13768 minuten (229.5 uur) (GEZIEN). Markten in de data: 5657. Uitslag bekend voor 4770 markten.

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
| 2026-11-26 | 1435 | 205 | $3,842 | $9,065 | $377 tot $805 | 5217 / 3336 | $19,178 | $-654 (32 nog zonder prijs) | $-817 (4533 van 5217 beslist) | $-277 tot $151 |
| 2026-11-27 | 1433 | 209 | $3,926 | $10,055 | $394 tot $831 | 4933 / 3176 | $18,346 | $-571 (41 nog zonder prijs) | $-82.64 (2111 van 4933 beslist) | $-177 tot $259 |
| 2026-11-28 | 1431 | 201 | $3,765 | $10,333 | $366 tot $785 | 5255 / 3510 | $19,446 | $-640 (159 nog zonder prijs) | $0.00 (0 van 5255 beslist) | $-273 tot $146 |
| 2026-11-29 | 13 | 193 | $3,483 | $9,510 | $2.36 tot $5.39 | 74 / 49 | $260 | $0.00 (74 nog zonder prijs) | $0.00 (0 van 74 beslist) | $2.36 tot $5.39 |
| **Totaal** | 13768 | | $3,801 | $10,333 | $3,563 tot $7,421 | 46131 / 31780 | $158,072 | $-4,677 | $-4,179 | $-1,114 tot $2,744 |

Resultaat vullingen 5 minuten later (vroege aanwijzing, GEZIEN): $-3,800 over 46049 vullingen en $157,799, dus -2.41% per gevulde dollar.

Verlies per gevulde dollar, 1 uur later: -2.99% over $156,241 (GEZIEN; B mat −1,05% voor alle makers binnen 1 cent, D −0,1 tot −0,3% voor alle makers in temperatuurmarkten). Alleen strenge vullingen: -3.98%.

**Opgeschaald (GOK):** per dag $-122 (ondergrens) tot $281 (hoge schatting) netto (gemeten minuten × 1440 / 13768).

679 van de 46131 vullingen ($1,831) hebben nog geen prijs 1 uur later. Die tellen niet als 0: hun verlies is geschat met het verlies per dollar van de andere vullingen (1 uur later, -2.99%): $-54.82 (GOK).

Geld dat de bot nodig had: gemiddeld $3,801 in open orders plus de hoogste stand van $10,333 vastzittend in gevulde voorraad tot de uitslag (JA en NEE per markt tegen elkaar weggestreept; vrij ±30 uur na het begin van de dag, GOK) = **$14,134**. De voorraad groeit tot de eerste markten beslist zijn (2 tot 3 dagen na de start), dus tot dan is dit getal te laag.

| Inleg | Te gebruiken (× 1.0 $/€, hooguit orders plus voorraad) | Netto over 90 dagen (GOK) |
|---|---|---|
| €2,000 | $2,000 | $-1,557 tot $3,582 |
| €5,000 | $5,000 | $-3,892 tot $8,955 |

Opschalen gaat lineair met het geld dat de bot nodig had (orders plus voorraad), en nooit daarboven: meer geld in dezelfde markten geeft geen evenredig grotere beloning (je deelt de pot). Kansspelbelasting (37,8%, mogelijk) en het verbod in Nederland staan hier niet in; zie README.

Tegen de uitslag (de bot houdt zijn voorraad tot de uitslag): $-4,179 over 37251 vullingen en $125,013, dus -3.34% per gevulde dollar (GEZIEN).

- Hoogste temperatuur: 5 minuten later -2.31% per dollar over 43631 vullingen, 1 uur later -2.91% over 43012 (GEZIEN).
- Laagste temperatuur: 5 minuten later -4.11% per dollar over 2418 vullingen, 1 uur later -4.34% over 2375 (GEZIEN).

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
| 2026-11-26 | 1435 | 205 | $3,808 | $4,844 | $92.00 tot $246 | 1183 / 787 | $4,920 | $-147 (6 nog zonder prijs) | $20.83 (990 van 1183 beslist) | $-54.54 tot $99.60 |
| 2026-11-27 | 1433 | 209 | $3,897 | $5,156 | $99.95 tot $264 | 1113 / 755 | $4,501 | $-117 (5 nog zonder prijs) | $-9.14 (425 van 1113 beslist) | $-17.44 tot $146 |
| 2026-11-28 | 1431 | 201 | $3,735 | $4,894 | $93.23 tot $247 | 1266 / 793 | $4,982 | $-101 (30 nog zonder prijs) | $0.00 (0 van 1266 beslist) | $-7.50 tot $146 |
| 2026-11-29 | 13 | 193 | $3,548 | $4,201 | $0.51 tot $1.49 | 15 / 10 | $52.11 | $0.00 (15 nog zonder prijs) | $0.00 (0 van 15 beslist) | $0.51 tot $1.49 |
| **Totaal** | 13768 | | $3,752 | $5,156 | $877 tot $2,323 | 9987 / 6485 | $39,075 | $-901 | $-388 | $-23.64 tot $1,423 |

Resultaat vullingen 5 minuten later (vroege aanwijzing, GEZIEN): $-1,087 over 9963 vullingen en $38,984, dus -2.79% per gevulde dollar.

Verlies per gevulde dollar, 1 uur later: -2.33% over $38,687 (GEZIEN; B mat −1,05% voor alle makers binnen 1 cent, D −0,1 tot −0,3% voor alle makers in temperatuurmarkten). Alleen strenge vullingen: -3.63%.

**Opgeschaald (GOK):** per dag $-3.42 (ondergrens) tot $148 (hoge schatting) netto (gemeten minuten × 1440 / 13768).

139 van de 9987 vullingen ($389) hebben nog geen prijs 1 uur later. Die tellen niet als 0: hun verlies is geschat met het verlies per dollar van de andere vullingen (1 uur later, -2.33%): $-9.05 (GOK).

Geld dat de bot nodig had: gemiddeld $3,752 in open orders plus de hoogste stand van $5,156 vastzittend in gevulde voorraad tot de uitslag (JA en NEE per markt tegen elkaar weggestreept; vrij ±30 uur na het begin van de dag, GOK) = **$8,907**. De voorraad groeit tot de eerste markten beslist zijn (2 tot 3 dagen na de start), dus tot dan is dit getal te laag.

| Inleg | Te gebruiken (× 1.0 $/€, hooguit orders plus voorraad) | Netto over 90 dagen (GOK) |
|---|---|---|
| €2,000 | $2,000 | $-69.09 tot $2,988 |
| €5,000 | $5,000 | $-173 tot $7,469 |

Opschalen gaat lineair met het geld dat de bot nodig had (orders plus voorraad), en nooit daarboven: meer geld in dezelfde markten geeft geen evenredig grotere beloning (je deelt de pot). Kansspelbelasting (37,8%, mogelijk) en het verbod in Nederland staan hier niet in; zie README.

Tegen de uitslag (de bot houdt zijn voorraad tot de uitslag): $-388 over 7817 vullingen en $30,384, dus -1.28% per gevulde dollar (GEZIEN).

- Hoogste temperatuur: 5 minuten later -2.80% per dollar over 9283 vullingen, 1 uur later -2.25% over 9157 (GEZIEN).
- Laagste temperatuur: 5 minuten later -2.62% per dollar over 680 vullingen, 1 uur later -3.24% over 670 (GEZIEN).

## Met weinig geld: €100, €150 en €200 (variant 1c, GOK)

Een kleine inleg staat maar in een paar markten tegelijk. Per markt is nodig: de orders zelf (minimale grootte van die markt, vaak 20 aandelen, soms 100, afgerond op de tick van de markt, zoals gemeten) plus ruimte voor voorraad tot de rem (2 keer de ordergrootte aan de duurste kant). Markten die meer vragen dan de hele inleg vallen af. Gerekend over 2498 markten met minstens 60 gemeten minuten.

| Inleg | Gemiddelde markten: aantal | Beloning per dag | Netto per dag | Achteraf beste markten: aantal | Beloning per dag | Netto per dag |
|---|---|---|---|---|---|---|
| €100 | 1 | $1.60 tot $3.33 | $-0.89 tot $0.84 | 2 | $38.50 tot $73.23 | $-11.60 tot $23.13 |
| €150 | 2 | $3.20 tot $6.66 | $-1.77 tot $1.69 | 3 | $51.48 tot $100 | $-49.79 tot $-1.16 |
| €200 | 3 | $4.80 tot $9.99 | $-2.66 tot $2.53 | 4 | $61.17 tot $117 | $-37.86 tot $17.76 |

Lees zo: per dag = gemeten opbrengst per markt-minuut × 1440 × aantal markten (GOK). "Achteraf beste" kiest de markten die in deze data het meest opleverden per dollar; dat is te mooi, want vooraf weet je niet welke dat zijn. Netto = beloning min het verlies op vullingen 1 uur later; vullingen zonder prijs 1 uur later zijn geschat met het verlies per dollar van de rest (-2.99%). Polymarket betaalt pas uit vanaf $1 beloning per dag (docs Liquidity Rewards); daaronder krijg je niets, maar het verlies op vullingen blijft. Geen belasting of verbod in Nederland meegerekend.

## Per markt (variant 1c)

Slechtste 10 en beste 10 op netto (beloning ondergrens plus resultaat 1 uur later).

| Markt | Minuten | Beloning ondergrens tot hoge schatting (GOK) | Vullingen | 1 uur later | Tegen uitslag |
|---|---|---|---|---|---|
| highest tokyo-on-november-29 15°C | 1948 | $6.61 tot $15.59 | 121 | $-51.29 | $0.00 |
| highest warsaw-on-november-28 -1°C | 3598 | $11.88 tot $22.23 | 73 | $-53.91 | $-50.30 |
| highest wellington-on-november-23 19°C | 1574 | $4.66 tot $9.54 | 70 | $-35.02 | $-59.48 |
| highest dallas-on-november-22 68-69°F | 2374 | $3.83 tot $7.62 | 52 | $-31.50 | $-104 |
| highest seoul-on-november-28 11°C | 1947 | $3.71 tot $8.77 | 98 | $-29.95 | $-28.48 |
| highest nyc-on-november-30 64-65°F | 753 | $0.75 tot $1.51 | 12 | $-26.78 | $0.00 |
| highest paris-on-november-26 6°C | 2083 | $8.96 tot $20.03 | 90 | $-34.19 | $-52.26 |
| highest tokyo-on-november-29 16°C | 1905 | $6.98 tot $15.23 | 93 | $-31.67 | $0.00 |
| highest helsinki-on-november-28 1°C or higher | 1641 | $5.50 tot $10.67 | 64 | $-28.13 | $-83.64 |
| highest dallas-on-november-22 64-65°F | 2463 | $2.93 tot $6.04 | 36 | $-24.15 | $-54.33 |
| ... | | | | | |
| highest london-on-november-22 9°C | 2445 | $3.23 tot $7.12 | 45 | $7.23 | $18.39 |
| highest milan-on-november-21 16°C | 2085 | $6.23 tot $9.85 | 31 | $4.59 | $15.46 |
| highest nyc-on-november-28 52-53°F | 4360 | $10.69 tot $20.85 | 42 | $0.65 | $0.00 |
| lowest hong-kong-on-november-29 20°C | 1514 | $8.15 tot $14.82 | 34 | $3.52 | $0.00 |
| highest shanghai-on-november-24 13°C | 1688 | $4.18 tot $8.74 | 69 | $7.87 | $3.57 |
| highest helsinki-on-november-20 5°C | 740 | $1.97 tot $3.93 | 35 | $10.10 | $-2.39 |
| highest seoul-on-november-24 6°C | 1617 | $3.16 tot $6.36 | 96 | $10.08 | $6.78 |
| highest helsinki-on-november-25 0°C | 1679 | $5.71 tot $10.92 | 69 | $8.72 | $37.98 |
| highest nyc-on-november-26 58-59°F | 6461 | $14.00 tot $24.94 | 66 | $13.88 | $7.47 |
| highest warsaw-on-november-25 5°C | 4353 | $5.15 tot $10.21 | 43 | $115 | $-22.38 |

## Per stad (variant 1c)

| Stad | Beloning ondergrens tot hoge schatting (GOK) | Vullingen | 1 uur later | Netto ondergrens |
|---|---|---|---|---|
| warsaw (highest) | $80.02 tot $159 | 631 | $4.23 | $84.24 |
| chengdu (highest) | $68.97 tot $152 | 762 | $-21.32 | $47.66 |
| miami (lowest) | $60.93 tot $106 | 169 | $-25.05 | $35.88 |
| paris (lowest) | $71.37 tot $130 | 307 | $-44.90 | $26.47 |
| london (lowest) | $64.05 tot $117 | 424 | $-37.88 | $26.17 |
| munich (highest) | $93.15 tot $212 | 1337 | $-76.02 | $17.13 |
| shanghai (lowest) | $31.90 tot $59.28 | 136 | $-16.67 | $15.22 |
| beijing (highest) | $53.24 tot $117 | 808 | $-40.94 | $12.31 |
| singapore (highest) | $66.14 tot $143 | 868 | $-55.89 | $10.25 |
| london (highest) | $79.37 tot $174 | 1691 | $-75.80 | $3.57 |
| milan (highest) | $75.53 tot $154 | 1014 | $-73.26 | $2.26 |
| kuala-lumpur (highest) | $41.45 tot $81.65 | 521 | $-39.40 | $2.05 |
| seoul (lowest) | $42.65 tot $81.71 | 239 | $-41.90 | $0.75 |
| sao-paulo (highest) | $46.53 tot $93.09 | 559 | $-46.15 | $0.38 |
| karachi (highest) | $45.61 tot $89.93 | 426 | $-45.33 | $0.28 |
| manila (highest) | $37.00 tot $75.47 | 439 | $-39.45 | $-2.45 |
| nyc (lowest) | $47.21 tot $81.14 | 292 | $-50.41 | $-3.19 |
| buenos-aires (highest) | $95.00 tot $210 | 1024 | $-100 | $-5.06 |
| los-angeles (highest) | $75.35 tot $164 | 1226 | $-81.13 | $-5.77 |
| taipei (highest) | $50.02 tot $94.62 | 559 | $-57.34 | $-7.32 |
| chongqing (highest) | $66.05 tot $140 | 624 | $-73.43 | $-7.38 |
| mexico-city (highest) | $57.84 tot $112 | 550 | $-65.27 | $-7.43 |
| jeddah (highest) | $35.17 tot $71.18 | 292 | $-42.93 | $-7.76 |
| shenzhen (highest) | $52.00 tot $110 | 818 | $-60.75 | $-8.75 |
| chicago (highest) | $68.15 tot $129 | 1144 | $-77.73 | $-9.58 |
| seoul (highest) | $100 tot $226 | 1536 | $-111 | $-10.99 |
| miami (highest) | $84.59 tot $178 | 1316 | $-99.03 | $-14.44 |
| tokyo (lowest) | $29.28 tot $53.69 | 159 | $-44.90 | $-15.63 |
| ankara (highest) | $47.54 tot $93.84 | 693 | $-64.23 | $-16.70 |
| qingdao (highest) | $36.94 tot $74.45 | 502 | $-55.73 | $-18.79 |
| houston (highest) | $99.31 tot $205 | 1449 | $-120 | $-21.07 |
| hong-kong (lowest) | $82.52 tot $175 | 696 | $-104 | $-21.61 |
| wuhan (highest) | $70.01 tot $148 | 747 | $-93.82 | $-23.81 |
| austin (highest) | $88.39 tot $184 | 1135 | $-118 | $-29.48 |
| moscow (highest) | $46.44 tot $93.13 | 623 | $-76.23 | $-29.79 |
| amsterdam (highest) | $75.90 tot $162 | 1194 | $-106 | $-29.81 |
| nyc (highest) | $102 tot $204 | 1188 | $-135 | $-32.37 |
| san-francisco (highest) | $55.98 tot $109 | 819 | $-98.60 | $-42.62 |
| lucknow (highest) | $78.49 tot $162 | 872 | $-122 | $-43.23 |
| tel-aviv (highest) | $85.32 tot $181 | 833 | $-131 | $-45.79 |
| shanghai (highest) | $66.70 tot $144 | 1307 | $-115 | $-48.20 |
| guangzhou (highest) | $68.53 tot $144 | 1000 | $-123 | $-54.42 |
| busan (highest) | $105 tot $228 | 1086 | $-160 | $-54.96 |
| madrid (highest) | $72.84 tot $159 | 1095 | $-134 | $-61.31 |
| hong-kong (highest) | $53.16 tot $114 | 1326 | $-116 | $-62.37 |
| tokyo (highest) | $95.19 tot $220 | 1519 | $-168 | $-73.30 |
| toronto (highest) | $42.56 tot $86.36 | 778 | $-120 | $-77.31 |
| dallas (highest) | $88.02 tot $188 | 1300 | $-171 | $-83.14 |
| helsinki (highest) | $102 tot $209 | 1373 | $-195 | $-93.41 |
| wellington (highest) | $64.81 tot $142 | 1080 | $-164 | $-99.33 |
| atlanta (highest) | $84.00 tot $178 | 1621 | $-191 | $-107 |
| paris (highest) | $132 tot $302 | 2024 | $-254 | $-122 |

Grenzen: de beloning is een schatting (het echte aangepaste midden en de scores per maker zijn niet openbaar); een vulling telt 'los' als een trade op of door onze prijs gaat en 'streng' als hij erdoorheen gaat (de wachtrij is onbekend); trades staan 1 tot 2 minuten later in de Data API, dus de voorraadrem reageert iets te laat. Dit is meten, geen advies.
