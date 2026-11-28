# Schaduwbot Polymarket: rapport

Denkbeeldige makerbot in jonge temperatuurmarkten. Geen account, geen geld, niets geplaatst. Beloning = GOK (formule van Polymarket; voor de concurrentie een ondergrens en een hoge schatting). Vullingen en verlies = GEZIEN (echte trades en gemeten midden), behalve waar GOK staat.

**Met €150: netto $-1.63 tot $1.87 per dag (GOK)**, in 2 gemiddelde markten tegelijk (variant 1c, ondergrens tot hoge schatting van de beloning, min het verlies op vullingen).

Gemeten: 40 runs, 13433 minuten (223.9 uur) (GEZIEN). Markten in de data: 5656. Uitslag bekend voor 4626 markten.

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
| 2026-11-26 | 1435 | 205 | $3,842 | $9,065 | $377 tot $805 | 5217 / 3336 | $19,178 | $-654 (32 nog zonder prijs) | $-688 (3996 van 5217 beslist) | $-277 tot $151 |
| 2026-11-27 | 1433 | 209 | $3,926 | $10,055 | $394 tot $831 | 4933 / 3176 | $18,346 | $-571 (41 nog zonder prijs) | $-59.77 (1244 van 4933 beslist) | $-177 tot $259 |
| 2026-11-28 | 1109 | 202 | $3,767 | $10,053 | $292 tot $623 | 4080 / 2720 | $15,193 | $-482 (221 nog zonder prijs) | $0.00 (0 van 4080 beslist) | $-190 tot $141 |
| **Totaal** | 13433 | | $3,802 | $10,171 | $3,486 tot $7,254 | 44882 / 30941 | $153,559 | $-4,519 | $-4,027 | $-1,033 tot $2,734 |

Resultaat vullingen 5 minuten later (vroege aanwijzing, GEZIEN): $-3,697 over 44801 vullingen en $153,297, dus -2.41% per gevulde dollar.

Verlies per gevulde dollar, 1 uur later: -2.98% over $151,772 (GEZIEN; B mat −1,05% voor alle makers binnen 1 cent, D −0,1 tot −0,3% voor alle makers in temperatuurmarkten). Alleen strenge vullingen: -3.96%.

**Opgeschaald (GOK):** per dag $-116 (ondergrens) tot $287 (hoge schatting) netto (gemeten minuten × 1440 / 13433).

667 van de 44882 vullingen ($1,787) hebben nog geen prijs 1 uur later. Die tellen niet als 0: hun verlies is geschat met het verlies per dollar van de andere vullingen (1 uur later, -2.98%): $-53.22 (GOK).

Geld dat de bot nodig had: gemiddeld $3,802 in open orders plus de hoogste stand van $10,171 vastzittend in gevulde voorraad tot de uitslag (JA en NEE per markt tegen elkaar weggestreept; vrij ±30 uur na het begin van de dag, GOK) = **$13,973**. De voorraad groeit tot de eerste markten beslist zijn (2 tot 3 dagen na de start), dus tot dan is dit getal te laag.

| Inleg | Te gebruiken (× 1.0 $/€, hooguit orders plus voorraad) | Netto over 90 dagen (GOK) |
|---|---|---|
| €2,000 | $2,000 | $-1,500 tot $3,703 |
| €5,000 | $5,000 | $-3,750 tot $9,257 |

Opschalen gaat lineair met het geld dat de bot nodig had (orders plus voorraad), en nooit daarboven: meer geld in dezelfde markten geeft geen evenredig grotere beloning (je deelt de pot). Kansspelbelasting (37,8%, mogelijk) en het verbod in Nederland staan hier niet in; zie README.

Tegen de uitslag (de bot houdt zijn voorraad tot de uitslag): $-4,027 over 35847 vullingen en $119,584, dus -3.37% per gevulde dollar (GEZIEN).

- Hoogste temperatuur: 5 minuten later -2.32% per dollar over 42442 vullingen, 1 uur later -2.90% over 41830 (GEZIEN).
- Laagste temperatuur: 5 minuten later -4.09% per dollar over 2359 vullingen, 1 uur later -4.27% over 2322 (GEZIEN).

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
| 2026-11-26 | 1435 | 205 | $3,808 | $4,844 | $92.00 tot $246 | 1183 / 787 | $4,920 | $-147 (6 nog zonder prijs) | $37.74 (834 van 1183 beslist) | $-54.54 tot $99.60 |
| 2026-11-27 | 1433 | 209 | $3,897 | $5,156 | $99.95 tot $264 | 1113 / 755 | $4,501 | $-117 (5 nog zonder prijs) | $27.19 (261 van 1113 beslist) | $-17.44 tot $146 |
| 2026-11-28 | 1109 | 202 | $3,749 | $4,761 | $73.59 tot $195 | 964 / 602 | $3,772 | $-81.13 (28 nog zonder prijs) | $0.00 (0 van 964 beslist) | $-7.54 tot $114 |
| **Totaal** | 13433 | | $3,753 | $5,156 | $857 tot $2,270 | 9670 / 6284 | $37,814 | $-881 | $-335 | $-24.19 tot $1,389 |

Resultaat vullingen 5 minuten later (vroege aanwijzing, GEZIEN): $-1,057 over 9646 vullingen en $37,722, dus -2.80% per gevulde dollar.

Verlies per gevulde dollar, 1 uur later: -2.35% over $37,506 (GEZIEN; B mat −1,05% voor alle makers binnen 1 cent, D −0,1 tot −0,3% voor alle makers in temperatuurmarkten). Alleen strenge vullingen: -3.62%.

**Opgeschaald (GOK):** per dag $-3.37 (ondergrens) tot $148 (hoge schatting) netto (gemeten minuten × 1440 / 13433).

122 van de 9670 vullingen ($308) hebben nog geen prijs 1 uur later. Die tellen niet als 0: hun verlies is geschat met het verlies per dollar van de andere vullingen (1 uur later, -2.35%): $-7.23 (GOK).

Geld dat de bot nodig had: gemiddeld $3,753 in open orders plus de hoogste stand van $5,156 vastzittend in gevulde voorraad tot de uitslag (JA en NEE per markt tegen elkaar weggestreept; vrij ±30 uur na het begin van de dag, GOK) = **$8,909**. De voorraad groeit tot de eerste markten beslist zijn (2 tot 3 dagen na de start), dus tot dan is dit getal te laag.

| Inleg | Te gebruiken (× 1.0 $/€, hooguit orders plus voorraad) | Netto over 90 dagen (GOK) |
|---|---|---|
| €2,000 | $2,000 | $-68.06 tot $2,993 |
| €5,000 | $5,000 | $-170 tot $7,482 |

Opschalen gaat lineair met het geld dat de bot nodig had (orders plus voorraad), en nooit daarboven: meer geld in dezelfde markten geeft geen evenredig grotere beloning (je deelt de pot). Kansspelbelasting (37,8%, mogelijk) en het verbod in Nederland staan hier niet in; zie README.

Tegen de uitslag (de bot houdt zijn voorraad tot de uitslag): $-335 over 7497 vullingen en $29,022, dus -1.15% per gevulde dollar (GEZIEN).

- Hoogste temperatuur: 5 minuten later -2.83% per dollar over 8983 vullingen, 1 uur later -2.27% over 8871 (GEZIEN).
- Laagste temperatuur: 5 minuten later -2.49% per dollar over 663 vullingen, 1 uur later -3.26% over 657 (GEZIEN).

## Met weinig geld: €100, €150 en €200 (variant 1c, GOK)

Een kleine inleg staat maar in een paar markten tegelijk. Per markt is nodig: de orders zelf (minimale grootte van die markt, vaak 20 aandelen, soms 100, afgerond op de tick van de markt, zoals gemeten) plus ruimte voor voorraad tot de rem (2 keer de ordergrootte aan de duurste kant). Markten die meer vragen dan de hele inleg vallen af. Gerekend over 2466 markten met minstens 60 gemeten minuten.

| Inleg | Gemiddelde markten: aantal | Beloning per dag | Netto per dag | Achteraf beste markten: aantal | Beloning per dag | Netto per dag |
|---|---|---|---|---|---|---|
| €100 | 1 | $1.62 tot $3.37 | $-0.82 tot $0.93 | 2 | $38.50 tot $73.23 | $-11.60 tot $23.13 |
| €150 | 2 | $3.24 tot $6.74 | $-1.63 tot $1.87 | 3 | $51.48 tot $100 | $-49.79 tot $-1.16 |
| €200 | 3 | $4.86 tot $10.11 | $-2.45 tot $2.80 | 5 | $62.34 tot $119 | $-122 tot $-65.67 |

Lees zo: per dag = gemeten opbrengst per markt-minuut × 1440 × aantal markten (GOK). "Achteraf beste" kiest de markten die in deze data het meest opleverden per dollar; dat is te mooi, want vooraf weet je niet welke dat zijn. Netto = beloning min het verlies op vullingen 1 uur later; vullingen zonder prijs 1 uur later zijn geschat met het verlies per dollar van de rest (-2.98%). Polymarket betaalt pas uit vanaf $1 beloning per dag (docs Liquidity Rewards); daaronder krijg je niets, maar het verlies op vullingen blijft. Geen belasting of verbod in Nederland meegerekend.

## Per markt (variant 1c)

Slechtste 10 en beste 10 op netto (beloning ondergrens plus resultaat 1 uur later).

| Markt | Minuten | Beloning ondergrens tot hoge schatting (GOK) | Vullingen | 1 uur later | Tegen uitslag |
|---|---|---|---|---|---|
| highest tokyo-on-november-29 15°C | 1948 | $6.61 tot $15.59 | 121 | $-51.29 | $0.00 |
| highest warsaw-on-november-28 -1°C | 3598 | $11.88 tot $22.23 | 73 | $-53.91 | $0.00 |
| highest wellington-on-november-23 19°C | 1574 | $4.66 tot $9.54 | 70 | $-35.02 | $-59.48 |
| highest dallas-on-november-22 68-69°F | 2374 | $3.83 tot $7.62 | 52 | $-31.50 | $-104 |
| highest seoul-on-november-28 11°C | 1947 | $3.71 tot $8.77 | 98 | $-29.95 | $-28.48 |
| highest paris-on-november-26 6°C | 2083 | $8.96 tot $20.03 | 90 | $-34.19 | $-52.26 |
| highest tokyo-on-november-29 16°C | 1905 | $6.98 tot $15.23 | 93 | $-31.67 | $0.00 |
| highest helsinki-on-november-28 1°C or higher | 1641 | $5.50 tot $10.67 | 64 | $-28.13 | $0.00 |
| highest dallas-on-november-22 64-65°F | 2463 | $2.93 tot $6.04 | 36 | $-24.15 | $-54.33 |
| highest nyc-on-november-25 48-49°F | 3278 | $9.66 tot $17.36 | 62 | $-29.88 | $-29.11 |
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
| warsaw (highest) | $78.32 tot $156 | 612 | $27.97 | $106 |
| chengdu (highest) | $68.08 tot $150 | 745 | $-21.73 | $46.36 |
| miami (lowest) | $60.20 tot $105 | 167 | $-23.88 | $36.32 |
| paris (lowest) | $70.23 tot $128 | 298 | $-38.99 | $31.23 |
| london (lowest) | $62.18 tot $114 | 396 | $-35.06 | $27.12 |
| munich (highest) | $90.23 tot $204 | 1289 | $-72.43 | $17.80 |
| shanghai (lowest) | $31.01 tot $57.41 | 133 | $-16.37 | $14.64 |
| beijing (highest) | $52.57 tot $115 | 787 | $-39.97 | $12.60 |
| singapore (highest) | $64.90 tot $140 | 850 | $-54.17 | $10.73 |
| jeddah (highest) | $34.06 tot $69.00 | 262 | $-28.99 | $5.08 |
| kuala-lumpur (highest) | $40.83 tot $80.36 | 512 | $-36.09 | $4.73 |
| manila (highest) | $36.08 tot $73.70 | 425 | $-31.89 | $4.19 |
| london (highest) | $77.84 tot $171 | 1634 | $-75.55 | $2.29 |
| milan (highest) | $73.47 tot $150 | 981 | $-72.44 | $1.04 |
| karachi (highest) | $44.59 tot $87.82 | 404 | $-43.95 | $0.64 |
| seoul (lowest) | $42.09 tot $80.74 | 239 | $-41.90 | $0.19 |
| sao-paulo (highest) | $45.51 tot $91.00 | 549 | $-45.48 | $0.03 |
| buenos-aires (highest) | $91.77 tot $202 | 977 | $-93.69 | $-1.92 |
| los-angeles (highest) | $72.85 tot $158 | 1174 | $-76.64 | $-3.78 |
| nyc (lowest) | $44.05 tot $76.74 | 286 | $-49.31 | $-5.26 |
| shenzhen (highest) | $51.18 tot $109 | 804 | $-57.32 | $-6.13 |
| chongqing (highest) | $64.97 tot $138 | 594 | $-71.77 | $-6.79 |
| taipei (highest) | $49.30 tot $93.11 | 557 | $-57.18 | $-7.87 |
| seoul (highest) | $98.45 tot $220 | 1507 | $-107 | $-8.99 |
| mexico-city (highest) | $56.89 tot $110 | 537 | $-65.99 | $-9.09 |
| chicago (highest) | $67.59 tot $128 | 1117 | $-81.11 | $-13.52 |
| miami (highest) | $82.60 tot $173 | 1251 | $-97.89 | $-15.30 |
| tokyo (lowest) | $28.50 tot $52.21 | 157 | $-44.43 | $-15.93 |
| ankara (highest) | $46.71 tot $92.01 | 674 | $-65.32 | $-18.61 |
| qingdao (highest) | $36.46 tot $73.35 | 492 | $-55.36 | $-18.90 |
| hong-kong (lowest) | $81.77 tot $173 | 687 | $-103 | $-21.66 |
| wuhan (highest) | $68.92 tot $146 | 740 | $-91.29 | $-22.37 |
| houston (highest) | $96.44 tot $199 | 1412 | $-119 | $-22.47 |
| nyc (highest) | $99.90 tot $199 | 1177 | $-123 | $-23.25 |
| moscow (highest) | $45.50 tot $91.17 | 591 | $-75.93 | $-30.43 |
| amsterdam (highest) | $73.55 tot $157 | 1165 | $-107 | $-33.74 |
| austin (highest) | $85.41 tot $178 | 1111 | $-120 | $-34.23 |
| tel-aviv (highest) | $82.93 tot $176 | 793 | $-120 | $-37.28 |
| lucknow (highest) | $77.29 tot $160 | 851 | $-120 | $-43.15 |
| san-francisco (highest) | $54.13 tot $105 | 798 | $-97.64 | $-43.51 |
| shanghai (highest) | $66.13 tot $143 | 1295 | $-115 | $-48.53 |
| busan (highest) | $104 tot $225 | 1068 | $-156 | $-52.33 |
| guangzhou (highest) | $67.66 tot $142 | 994 | $-123 | $-55.60 |
| madrid (highest) | $70.54 tot $154 | 1068 | $-131 | $-60.16 |
| hong-kong (highest) | $52.70 tot $113 | 1316 | $-116 | $-63.44 |
| tokyo (highest) | $92.67 tot $214 | 1477 | $-162 | $-69.65 |
| toronto (highest) | $41.53 tot $84.10 | 747 | $-119 | $-77.84 |
| dallas (highest) | $86.29 tot $184 | 1263 | $-170 | $-83.37 |
| helsinki (highest) | $99.71 tot $204 | 1338 | $-184 | $-84.59 |
| wellington (highest) | $63.76 tot $139 | 1059 | $-162 | $-97.82 |
| atlanta (highest) | $82.69 tot $175 | 1586 | $-185 | $-102 |
| paris (highest) | $129 tot $294 | 1936 | $-244 | $-115 |

Grenzen: de beloning is een schatting (het echte aangepaste midden en de scores per maker zijn niet openbaar); een vulling telt 'los' als een trade op of door onze prijs gaat en 'streng' als hij erdoorheen gaat (de wachtrij is onbekend); trades staan 1 tot 2 minuten later in de Data API, dus de voorraadrem reageert iets te laat. Dit is meten, geen advies.
