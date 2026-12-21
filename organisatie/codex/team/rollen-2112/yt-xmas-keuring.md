# Keuring Superhive-kerstregel op dortus.com/yt/, ma 21 dec 13:16 NL, keurder (los van rol 2)
Wat ik keurde: `yt-xmas.patch` en `yt-xmas.md` (map rollen-2112), tegen verse curl https://dortus.com/yt/ (12:14 UTC, HTTP 200, 6789 bytes, 0 CR).
Akkoord: ja

| # | Vraag | JA/NEE | Bewijs |
|---|---|---|---|
| 1 | Tekst gelijk aan gekeurde v2-regel | JA | "Christmas sale, Superhive only: Click Joints Pro is 30% off, Dec 22 to Dec 26." en "See it on Superhive": letterlijk gelijk aan `superhive-banner.patch` v2. Alleen klasse `small` in plaats van `note` (die bestaat hier niet). |
| 2 | Plek en leesbaarheid | JA | Hero, direct onder de vat-note (r48), onder de knoppen, boven het beeld. Hero is op deze site lavendel ruitjespapier (styles.css r1785), `.world-hero .small` krijgt `var(--ink-2)` (r1808): donkere tekst op licht, leesbaar. Zelfde grootte als de vat-note, dus bescheiden, past bij de pagina. |
| 3 | Geen tegenstrijdige prijs | JA | Op /yt/ staat $19 alleen bij Gumroad: knop "Get Click Joints Pro, $19" (Gumroad-link, r44) en "Personal license $19 once" (r70) met knop "on Gumroad" (r72). Geen Superhive-knop met $19, dus niets aan te passen. "Superhive only" maakt duidelijk dat Gumroad $19 blijft. |
| 4 | Link, utm, Umami | JA | Superhive-producturl gelijk aan dortus-pagina. `utm_source=youtube&utm_medium=short` zoals de Gumroad-links op /yt/; eigen campaign `superhive-xmas-30` en content `yt-note`. Umami `koop-superhive-pro`, `pagina=yt`, `plek=xmas-30`: apart van de click-joints-regel te tellen. Umami-script staat op de pagina (r23). `utm-door.js` herschrijft alleen gumroad.com-links, raakt deze link niet. |
| 5 | apply --check en -R --check | JA | Lege map buiten repo, verse kopie als `yt/index.html`: `git -c core.autocrlf=false apply --check -v` exit 0; na toepassen `apply -R --check` exit 0. In dortus-site (met de ongecommitte wijziging van een ander, 2 regels) ook `--check` exit 0. |
| 6 | Wijziging van een ander ongemoeid | JA | De hunk start op r46; context r46 tot r48, r44 en r72 vallen erbuiten. Patch past op live en op de bron. |
| 7 | Terugdraaien | JA | Wie (hoofdchat), wanneer (zo 27 dec 07:00 NL, wekker, eerder als de actie niet aangaat), hoe (`apply -R`) en controle (`superhive-xmas-30` en `Christmas sale` 0 keer). Live alleen na `on_sale` true om 00:30, samen met de click-joints-patch. |
| 8 | Taal en regels | JA | Kort Engels, geen gedachtestreepjes, geen "we printed", "it clicks" of AI, geen bedrag dat niet gezien is. |

## Cijfers
| | Cijfer | Waarom |
|---|---|---|
| Duidelijkheid | 8 | Eén regel, botst met niets op de pagina. |
| Eerlijkheid | 9 | Data kloppen met de campagne, geen ongezien bedrag, Gumroad-prijs blijft juist. |
| Verkoopkracht | 6 | Klein grijs regeltje onder de knoppen; wie van YouTube komt ziet vooral de Gumroad-knop van $19. Past bij de opdracht (één regel), daarom geen blokkade. |

## Moet
Geen.

## Mag
1. Bij Studio op $49 (controle 00:30) hier, net als op /click-joints/, "Pro Personal is 30% off".
2. Wie meer wil: een tweede knop "Get it on Superhive, 30% off" naast de Gumroad-knop tijdens de actie. Buiten deze opdracht.

## Eindoordeel
AKKOORD.
