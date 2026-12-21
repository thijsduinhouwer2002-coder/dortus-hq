# Keuring Superhive-kerstregel dortus.com/click-joints/, ma 21 dec 12:44 NL, keurder (los van rol 2)
Wat ik keurde: `superhive-banner.patch` en `superhive-banner.md` (map rollen-2112), tegen live https://dortus.com/click-joints/ (curl 11:43 UTC, HTTP 200, 31841 bytes).
Akkoord: nee (één moet-punt, klein werk)

## De zes vragen
| # | Vraag | JA/NEE | Bewijs |
|---|---|---|---|
| 1 | Claim klopt met bron (30%, Pro, Superhive, data) | JA | geplaatst.md r878: campagne 2151, alleen Click Joints Pro, 30%, start 21 dec 17:00, eind 26 dec 23:59 Central. In NL loopt hij van 22 dec 00:00 (of 21 dec 23:00) tot 27 dec ±06:00/07:00. "Dec 22 to Dec 26" is dus nooit te ruim: Europa krijgt er hooguit uren bij, de VS precies de genoemde dagen. Eerlijk. |
| 2 | Is '$19' op de knop erboven eerlijk en duidelijk | NEE | Regel 118 live: `Get it on Superhive, $19`. Tijdens de actie kost Pro op Superhive geen $19 (verwacht $13.30, GOK tot 00:30 gezien). Direct daarboven staat dan "Superhive, $19" en eronder "30% off on Superhive". De opmerking in banner.md ("normale prijs, geen fout") klopt niet: die knop noemt de Superhive-prijs, niet de Gumroad-prijs. Te duur noemen schaadt de koper niet, maar het verwart en verstopt het goedkoopste aanbod achter een te hoog bedrag. Ook de note erboven ("$19 once ... Already on Superhive? Buy it there, same Pro") suggereert dezelfde prijs. |
| 3 | Link, utm, Umami consistent | JA | `superhivemarket.com/products/click-joints-pro` zoals alle 5 Superhive-links op de pagina. Event `koop-superhive-pro` en `pagina=click-joints` gelijk aan r96, r118, r232, r247; `plek=xmas-30` is uniek, dus apart te tellen. `utm_campaign=superhive-xmas-30`, `utm_content=hero-note`: eigen, geen botsing (andere: hero, compare, pro). `&amp;` correct. |
| 4 | `git -c core.autocrlf=false apply --check` op verse curl-kopie in lege map buiten repo | JA | mktemp-map, `git init`, kopie als click-joints/index.html (0 CR-tekens): "Checking patch click-joints/index.html..." exit 0. |
| 5 | Engels kort, geen gedachtestreepjes, geen verboden claims | JA | Eén zin plus linktekst; geen streepjes, geen "we printed", "it clicks" of AI. |
| 6 | Terugdraaien 27 dec helder | JA, met kanttekening | Stap, controle (grep 0 keer) en logregel staan er. Mist: wie het doet en een wekker; en wat te doen als de actie om 00:30 niet live is (staat wel bij "Let op", hoort ook bij de terugdraaistappen). |

## Cijfers
| | Cijfer | Waarom |
|---|---|---|
| Duidelijkheid | 6 | Regel zelf helder, maar botst met "$19" op de Superhive-knop direct erboven. |
| Eerlijkheid | 8 | Data en omvang kloppen, geen ongeziene bedragen. Alleen de knopprijs is tijdens de actie te hoog. |
| Verkoopkracht | 5 | Kleine grijze note onder de knoppen, zonder bedrag of besparing; de knop erboven zegt het oude bedrag. Bezoeker ziet de korting pas als hij tot de kleine letters leest. |

## Moet (blokkeert akkoord)
1. De Superhive-hero-knop (r118) mag tijdens de actie niet "$19" zeggen. Kies één: knoptekst tijdelijk `Get it on Superhive, 30% off` (zelfde patch, ook terugdraaien op 27 dec), of pas na de 00:30-controle met GEZIEN prijs `Get it on Superhive, $13.30`. Het bedrag pas noemen als het op Superhive gezien is.

## Mag (later of naar keuze)
1. Regel laten beginnen met de Gumroad-scheiding, zodat duidelijk is dat Gumroad $19 blijft, bv. "Christmas sale on Superhive only: ...". De kaart (plaatsrij r84) zegt "Applied automatically on Gumroad and Superhive"; als Gumroad niets heeft, mag die kaarttekst nergens live.
2. "Click Joints Pro is 30% off": of Studio ook korting krijgt is GOK (A12). Blijkt Studio $49 te blijven, dan "Pro Personal is 30% off".
3. Terugdraaien: naam van wie het doet en een wekker op zo 27 dec 08:00 NL in de nakijklijst.
4. Bestaand meetgat r96 (`utm_source=blender` op dortus-pagina) los oplossen, niet in deze patch.

## Eindoordeel
NIET AKKOORD. Na moet-punt 1 (knoptekst mee in de patch, en mee terug op 27 dec) is één nakeuring van alleen dat punt genoeg.

## Nakeuring v2, ma 21 dec 12:47 NL, zelfde keurder
Wat ik keurde: `superhive-banner.patch` v2 en `superhive-banner.md` v2, tegen verse curl https://dortus.com/click-joints/ (11:46 UTC, 200, 31841 bytes).

| Punt | JA/NEE | Bewijs |
|---|---|---|
| Moet 1: hero-knop r118 | JA | Wordt `Get it on Superhive, 30% off`; href, utm en Umami ongewijzigd. Geen ongezien bedrag. |
| Knop r96 (from-blender, hidden) | JA | Zelfde fout, zelfde fix, alles verder gelijk. Terecht meegenomen. |
| Regel | JA | "Christmas sale, Superhive only: Click Joints Pro is 30% off, Dec 22 to Dec 26." Gumroad-knop en note "$19 once ... on Gumroad" kloppen nu naast de actie. Geen streepjes, geen verboden claims. |
| apply --check | JA | Lege map buiten repo, `git -c core.autocrlf=false apply --check -v`: exit 0. |
| apply -R --check | JA | Na toepassen `-R --check`: exit 0. |
| Terugdraaien wie en wanneer | JA | Hoofdchat, zo 27 dec 07:00 NL met wekker, eerder als de actie niet aangaat; controlegetallen kloppen met de huidige pagina (nu: `30% off` 0 keer, `Get it on Superhive, $19` 2 keer). |

Open, geen blokkade: mag-punt 2 (Studio) staat als voorwaarde voor 00:30 in de .md; niet plaatsen als `on_sale` dan niet true is (staat erin).

Eindoordeel nakeuring: **AKKOORD**.
