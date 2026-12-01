# Schaduwbot Polymarket: rapport

Denkbeeldige makerbot in jonge temperatuurmarkten. Geen account, geen geld, niets geplaatst. Beloning = GOK (formule van Polymarket; voor de concurrentie een ondergrens en een hoge schatting). Vullingen en verlies = GEZIEN (echte trades en gemeten midden), behalve waar GOK staat.

**Met €150: netto $-1.18 tot $2.14 per dag (GOK)**, in 2 gemiddelde markten tegelijk (variant 1c, ondergrens tot hoge schatting van de beloning, min het verlies op vullingen).

Gemeten: 53 runs, 17793 minuten (296.6 uur) (GEZIEN). Markten in de data: 6812. Uitslag bekend voor 6326 markten.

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
| 2026-11-29 | 1427 | 204 | $3,817 | $10,037 | $333 tot $718 | 5147 / 3319 | $17,595 | $-572 (48 nog zonder prijs) | $-323 (4247 van 5147 beslist) | $-239 tot $146 |
| 2026-11-30 | 1431 | 235 | $4,417 | $10,228 | $275 tot $614 | 6114 / 3779 | $21,325 | $-566 (61 nog zonder prijs) | $214 (1501 van 6114 beslist) | $-291 tot $47.56 |
| 2026-12-01 | 1180 | 222 | $4,108 | $9,329 | $363 tot $744 | 4952 / 3093 | $17,386 | $280 (209 nog zonder prijs) | $0.00 (0 van 4952 beslist) | $643 tot $1,024 |
| **Totaal** | 17793 | | $3,872 | $10,333 | $4,532 tot $9,491 | 62270 / 41922 | $214,118 | $-5,537 | $-5,840 | $-1,005 tot $3,955 |

Resultaat vullingen 5 minuten later (vroege aanwijzing, GEZIEN): $-4,183 over 62126 vullingen en $213,651, dus -1.96% per gevulde dollar.

Verlies per gevulde dollar, 1 uur later: -2.61% over $212,237 (GEZIEN; B mat −1,05% voor alle makers binnen 1 cent, D −0,1 tot −0,3% voor alle makers in temperatuurmarkten). Alleen strenge vullingen: -3.54%.

**Opgeschaald (GOK):** per dag $-85.30 (ondergrens) tot $316 (hoge schatting) netto (gemeten minuten × 1440 / 17793).

796 van de 62270 vullingen ($1,881) hebben nog geen prijs 1 uur later. Die tellen niet als 0: hun verlies is geschat met het verlies per dollar van de andere vullingen (1 uur later, -2.61%): $-49.06 (GOK).

Geld dat de bot nodig had: gemiddeld $3,872 in open orders plus de hoogste stand van $10,333 vastzittend in gevulde voorraad tot de uitslag (JA en NEE per markt tegen elkaar weggestreept; vrij ±30 uur na het begin van de dag, GOK) = **$14,205**. De voorraad groeit tot de eerste markten beslist zijn (2 tot 3 dagen na de start), dus tot dan is dit getal te laag.

| Inleg | Te gebruiken (× 1.0 $/€, hooguit orders plus voorraad) | Netto over 90 dagen (GOK) |
|---|---|---|
| €2,000 | $2,000 | $-1,081 tot $4,005 |
| €5,000 | $5,000 | $-2,702 tot $10,013 |

Opschalen gaat lineair met het geld dat de bot nodig had (orders plus voorraad), en nooit daarboven: meer geld in dezelfde markten geeft geen evenredig grotere beloning (je deelt de pot). Kansspelbelasting (37,8%, mogelijk) en het verbod in Nederland staan hier niet in; zie README.

Tegen de uitslag (de bot houdt zijn voorraad tot de uitslag): $-5,840 over 51805 vullingen en $177,665, dus -3.29% per gevulde dollar (GEZIEN).

- Hoogste temperatuur: 5 minuten later -1.80% per dollar over 58400 vullingen, 1 uur later -2.50% over 57671 (GEZIEN).
- Laagste temperatuur: 5 minuten later -4.41% per dollar over 3726 vullingen, 1 uur later -4.77% over 3670 (GEZIEN).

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
| 2026-11-29 | 1427 | 204 | $3,792 | $4,285 | $80.22 tot $215 | 1053 / 656 | $3,889 | $-125 (8 nog zonder prijs) | $32.35 (844 van 1053 beslist) | $-44.47 tot $89.93 |
| 2026-11-30 | 1431 | 235 | $4,391 | $4,475 | $60.35 tot $162 | 1093 / 701 | $4,222 | $-74.43 (6 nog zonder prijs) | $76.98 (252 van 1093 beslist) | $-14.08 tot $87.68 |
| 2026-12-01 | 1180 | 222 | $4,129 | $4,197 | $105 tot $236 | 911 / 574 | $3,757 | $75.41 (45 nog zonder prijs) | $0.00 (0 van 911 beslist) | $180 tot $311 |
| **Totaal** | 17793 | | $3,831 | $5,156 | $1,122 tot $2,934 | 13029 / 8406 | $50,892 | $-1,031 | $-61.12 | $90.92 tot $1,903 |

Resultaat vullingen 5 minuten later (vroege aanwijzing, GEZIEN): $-1,217 over 12994 vullingen en $50,762, dus -2.40% per gevulde dollar.

Verlies per gevulde dollar, 1 uur later: -2.04% over $50,472 (GEZIEN; B mat −1,05% voor alle makers binnen 1 cent, D −0,1 tot −0,3% voor alle makers in temperatuurmarkten). Alleen strenge vullingen: -3.53%.

**Opgeschaald (GOK):** per dag $6.66 (ondergrens) tot $153 (hoge schatting) netto (gemeten minuten × 1440 / 17793).

156 van de 13029 vullingen ($420) hebben nog geen prijs 1 uur later. Die tellen niet als 0: hun verlies is geschat met het verlies per dollar van de andere vullingen (1 uur later, -2.04%): $-8.58 (GOK).

Geld dat de bot nodig had: gemiddeld $3,831 in open orders plus de hoogste stand van $5,156 vastzittend in gevulde voorraad tot de uitslag (JA en NEE per markt tegen elkaar weggestreept; vrij ±30 uur na het begin van de dag, GOK) = **$8,987**. De voorraad groeit tot de eerste markten beslist zijn (2 tot 3 dagen na de start), dus tot dan is dit getal te laag.

| Inleg | Te gebruiken (× 1.0 $/€, hooguit orders plus voorraad) | Netto over 90 dagen (GOK) |
|---|---|---|
| €2,000 | $2,000 | $133 tot $3,071 |
| €5,000 | $5,000 | $334 tot $7,678 |

Opschalen gaat lineair met het geld dat de bot nodig had (orders plus voorraad), en nooit daarboven: meer geld in dezelfde markten geeft geen evenredig grotere beloning (je deelt de pot). Kansspelbelasting (37,8%, mogelijk) en het verbod in Nederland staan hier niet in; zie README.

Tegen de uitslag (de bot houdt zijn voorraad tot de uitslag): $-61.12 over 11068 vullingen en $43,135, dus -0.14% per gevulde dollar (GEZIEN).

- Hoogste temperatuur: 5 minuten later -2.33% per dollar over 12026 vullingen, 1 uur later -1.92% over 11885 (GEZIEN).
- Laagste temperatuur: 5 minuten later -3.30% per dollar over 968 vullingen, 1 uur later -3.45% over 956 (GEZIEN).

## Met weinig geld: €100, €150 en €200 (variant 1c, GOK)

Een kleine inleg staat maar in een paar markten tegelijk. Per markt is nodig: de orders zelf (minimale grootte van die markt, vaak 20 aandelen, soms 100, afgerond op de tick van de markt, zoals gemeten) plus ruimte voor voorraad tot de rem (2 keer de ordergrootte aan de duurste kant). Markten die meer vragen dan de hele inleg vallen af. Gerekend over 3060 markten met minstens 60 gemeten minuten.

| Inleg | Gemiddelde markten: aantal | Beloning per dag | Netto per dag | Achteraf beste markten: aantal | Beloning per dag | Netto per dag |
|---|---|---|---|---|---|---|
| €100 | 1 | $1.52 tot $3.18 | $-0.59 tot $1.07 | 2 | $38.50 tot $73.23 | $-11.60 tot $23.13 |
| €150 | 2 | $3.03 tot $6.35 | $-1.18 tot $2.14 | 3 | $51.48 tot $100 | $-49.79 tot $-1.16 |
| €200 | 3 | $4.55 tot $9.53 | $-1.77 tot $3.21 | 4 | $61.17 tot $117 | $-37.86 tot $17.76 |

Lees zo: per dag = gemeten opbrengst per markt-minuut × 1440 × aantal markten (GOK). "Achteraf beste" kiest de markten die in deze data het meest opleverden per dollar; dat is te mooi, want vooraf weet je niet welke dat zijn. Netto = beloning min het verlies op vullingen 1 uur later; vullingen zonder prijs 1 uur later zijn geschat met het verlies per dollar van de rest (-2.61%). Polymarket betaalt pas uit vanaf $1 beloning per dag (docs Liquidity Rewards); daaronder krijg je niets, maar het verlies op vullingen blijft. Geen belasting of verbod in Nederland meegerekend.

## Per markt (variant 1c)

Slechtste 10 en beste 10 op netto (beloning ondergrens plus resultaat 1 uur later).

| Markt | Minuten | Beloning ondergrens tot hoge schatting (GOK) | Vullingen | 1 uur later | Tegen uitslag |
|---|---|---|---|---|---|
| highest paris-on-november-30 7°C | 2421 | $3.16 tot $7.71 | 44 | $-56.18 | $-91.82 |
| highest tokyo-on-november-29 15°C | 1948 | $6.61 tot $15.59 | 121 | $-51.29 | $-8.32 |
| highest warsaw-on-november-28 -1°C | 3598 | $11.88 tot $22.23 | 73 | $-53.91 | $-50.30 |
| highest wellington-on-november-23 19°C | 1574 | $4.66 tot $9.54 | 70 | $-35.02 | $-59.48 |
| highest dallas-on-november-22 68-69°F | 2374 | $3.83 tot $7.62 | 52 | $-31.50 | $-104 |
| highest seoul-on-december-1 13°C | 1953 | $4.50 tot $10.92 | 113 | $-31.77 | $1.35 |
| highest seoul-on-november-28 11°C | 1947 | $3.71 tot $8.77 | 98 | $-29.95 | $-28.48 |
| highest qingdao-on-december-3 13°C | 641 | $1.76 tot $2.89 | 17 | $-27.71 | $0.00 |
| highest paris-on-november-26 6°C | 2083 | $8.96 tot $20.03 | 90 | $-34.19 | $-52.26 |
| highest tokyo-on-november-29 16°C | 1905 | $6.98 tot $15.23 | 93 | $-31.67 | $-45.14 |
| ... | | | | | |
| highest austin-on-december-3 84-85°F | 2920 | $5.95 tot $10.10 | 33 | $30.11 | $0.00 |
| highest warsaw-on-december-2 1°C | 3110 | $4.14 tot $8.95 | 44 | $33.29 | $0.00 |
| highest buenos-aires-on-december-3 29°C or higher | 1325 | $10.94 tot $19.36 | 38 | $32.96 | $0.00 |
| highest shanghai-on-december-3 22°C | 1989 | $4.79 tot $8.67 | 58 | $41.89 | $0.00 |
| highest guangzhou-on-december-3 32°C | 1381 | $3.83 tot $7.18 | 48 | $49.55 | $0.00 |
| highest london-on-december-3 12°C | 1747 | $4.41 tot $8.43 | 44 | $55.34 | $0.00 |
| highest wellington-on-december-3 21°C | 1710 | $3.75 tot $6.80 | 37 | $57.94 | $0.00 |
| highest karachi-on-december-3 32°C | 1212 | $1.30 tot $2.59 | 31 | $75.21 | $0.00 |
| highest warsaw-on-december-1 1°C | 4563 | $6.23 tot $13.30 | 75 | $78.26 | $0.00 |
| highest warsaw-on-november-25 5°C | 4353 | $5.15 tot $10.21 | 43 | $115 | $-22.38 |

## Per stad (variant 1c)

| Stad | Beloning ondergrens tot hoge schatting (GOK) | Vullingen | 1 uur later | Netto ondergrens |
|---|---|---|---|---|
| warsaw (highest) | $102 tot $205 | 831 | $146 | $248 |
| london (highest) | $96.17 tot $212 | 2100 | $-19.04 | $77.13 |
| karachi (highest) | $56.20 tot $112 | 642 | $12.96 | $69.15 |
| beijing (highest) | $71.25 tot $155 | 1162 | $-27.60 | $43.64 |
| singapore (highest) | $82.56 tot $178 | 1149 | $-41.42 | $41.14 |
| munich (highest) | $125 tot $287 | 1897 | $-84.08 | $40.57 |
| paris (lowest) | $84.84 tot $157 | 407 | $-47.77 | $37.07 |
| chengdu (highest) | $86.06 tot $190 | 1084 | $-55.02 | $31.04 |
| kuala-lumpur (highest) | $55.41 tot $107 | 689 | $-29.61 | $25.80 |
| miami (lowest) | $74.10 tot $130 | 271 | $-52.18 | $21.93 |
| sao-paulo (highest) | $56.27 tot $113 | 733 | $-40.78 | $15.49 |
| nyc (lowest) | $67.19 tot $119 | 438 | $-54.17 | $13.02 |
| milan (highest) | $97.55 tot $200 | 1364 | $-87.41 | $10.13 |
| london (lowest) | $79.05 tot $147 | 644 | $-70.70 | $8.35 |
| nyc (highest) | $131 tot $265 | 1470 | $-126 | $4.81 |
| guangzhou (highest) | $83.90 tot $177 | 1302 | $-83.72 | $0.18 |
| shanghai (lowest) | $45.78 tot $86.10 | 293 | $-46.18 | $-0.39 |
| manila (highest) | $46.17 tot $94.08 | 659 | $-48.03 | $-1.86 |
| miami (highest) | $104 tot $221 | 1820 | $-107 | $-3.06 |
| wuhan (highest) | $88.40 tot $187 | 1000 | $-92.57 | $-4.17 |
| austin (highest) | $117 tot $242 | 1509 | $-127 | $-9.26 |
| ankara (highest) | $59.84 tot $118 | 917 | $-70.48 | $-10.65 |
| mexico-city (highest) | $70.78 tot $137 | 780 | $-85.67 | $-14.89 |
| shenzhen (highest) | $66.86 tot $142 | 1003 | $-82.08 | $-15.22 |
| seoul (lowest) | $54.80 tot $105 | 346 | $-74.64 | $-19.84 |
| taipei (highest) | $60.16 tot $115 | 756 | $-81.07 | $-20.91 |
| chongqing (highest) | $84.07 tot $180 | 871 | $-108 | $-24.22 |
| los-angeles (highest) | $97.54 tot $211 | 1606 | $-125 | $-27.34 |
| shanghai (highest) | $85.82 tot $184 | 1821 | $-117 | $-30.92 |
| jeddah (highest) | $44.46 tot $90.22 | 504 | $-77.67 | $-33.21 |
| moscow (highest) | $57.47 tot $115 | 829 | $-92.53 | $-35.06 |
| hong-kong (lowest) | $126 tot $274 | 1032 | $-162 | $-35.70 |
| buenos-aires (highest) | $146 tot $322 | 1631 | $-184 | $-37.45 |
| busan (highest) | $127 tot $282 | 1379 | $-167 | $-40.18 |
| qingdao (highest) | $45.49 tot $91.00 | 605 | $-90.65 | $-45.15 |
| san-francisco (highest) | $69.56 tot $136 | 1074 | $-121 | $-50.94 |
| seoul (highest) | $130 tot $296 | 2160 | $-181 | $-51.37 |
| tel-aviv (highest) | $110 tot $233 | 1262 | $-162 | $-51.45 |
| hong-kong (highest) | $67.06 tot $144 | 1661 | $-119 | $-52.01 |
| tokyo (lowest) | $39.39 tot $74.06 | 302 | $-91.79 | $-52.40 |
| lucknow (highest) | $93.60 tot $195 | 1150 | $-149 | $-55.68 |
| wellington (highest) | $78.99 tot $172 | 1356 | $-135 | $-55.94 |
| houston (highest) | $120 tot $247 | 1877 | $-178 | $-58.17 |
| amsterdam (highest) | $93.21 tot $200 | 1624 | $-154 | $-61.23 |
| chicago (highest) | $83.98 tot $162 | 1583 | $-149 | $-64.56 |
| madrid (highest) | $90.91 tot $197 | 1451 | $-158 | $-66.94 |
| tokyo (highest) | $127 tot $295 | 2068 | $-200 | $-73.76 |
| dallas (highest) | $108 tot $234 | 1703 | $-183 | $-74.42 |
| toronto (highest) | $53.41 tot $109 | 1000 | $-144 | $-91.00 |
| helsinki (highest) | $116 tot $238 | 1658 | $-224 | $-108 |
| atlanta (highest) | $107 tot $224 | 2141 | $-253 | $-146 |
| paris (highest) | $167 tot $384 | 2656 | $-337 | $-169 |

Grenzen: de beloning is een schatting (het echte aangepaste midden en de scores per maker zijn niet openbaar); een vulling telt 'los' als een trade op of door onze prijs gaat en 'streng' als hij erdoorheen gaat (de wachtrij is onbekend); trades staan 1 tot 2 minuten later in de Data API, dus de voorraadrem reageert iets te laat. Dit is meten, geen advies.
