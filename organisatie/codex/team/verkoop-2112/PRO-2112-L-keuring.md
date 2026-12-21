# PRO-2112-L keuring: bron dortus-vrchat-figure in meters/bronnen.py (ma 21 dec 2026)

Gekeurd: `organisatie/codex/team/verkoop-2112/vrchat-bron.md`. Keurder: onafhankelijke keurder (Claude). Ik heb niets gebouwd, niets aan de meter veranderd en niets gedownload. De webpagina heb ik alleen met curl gelezen. Alles is getest op kopieën van HEAD (cfcc0bf1e3, `meters/bronnen.py` blob 16aaeff) in een kladmap buiten de repo.

## Per punt

| # | Vraag | Oordeel | Bewijs |
|---|---|---|---|
| 1 | Past de diff op HEAD met de originele regeleinden? | JA | Diff-blok als bytes uit vrchat-bron.md geknipt (8 CR's) en met `git -c core.autocrlf=false apply` toegepast: check en toepassen schoon. Met python geteld: `meters/bronnen.py` heeft in HEAD 351 regels, alle 351 CRLF; na toepassen 353, alle 353 CRLF. Inhoudelijk verschil: alleen de commentaarregel en de BRONNEN-regel (r59 en r60). |
| 2 | Valt dortus-vrchat-figure nu onder "andere bron", en de andere VRChat-knop al goed? | JA | Op `https://dortus.com/avatar/gids/vrchat-avatar-figure/` (curl, 200) staan drie links. (a) De Pro-kaart gaat rechtstreeks naar Gumroad Pro met `utm_source=dortus-vrchat-figure&utm_medium=avatar&utm_campaign=gids-vrchat-figure`. (b) De tweede Pro-knop gebruikt `utm_source=dortus-gids-vrchat-figure&utm_medium=gids&utm_campaign=pro`. (c) De gratis knop naar extensions.blender.org gebruikt `dortus-gids-vrchat-figure-gratis`. `soort()` in HEAD (zelf gedraaid) geeft voor (a) "andere bron (niet door ons gezet of ouder)" met bestemming dortus. (b) en (c) vallen via het voorvoegsel `dortus-gids-` onder de gidsen, met bestemming gumroad. |
| 3 | Klopt de bestemming gumroad? | JA | De kaartlink landt op duinhouwer8.gumroad.com, dus Amami ziet geen bezoek met deze bron. "n.v.t." is daarom juist en "onbekend" was misleidend. Zelfde aanpak als `gids-ai3d` en `gids-mixamo`. utm-door.js op de pagina verandert de link alleen als de bezoeker zelf met een utm binnenkwam; anders blijft `dortus-vrchat-figure` staan (script gelezen met curl). |
| 4 | Proef met twee fictieve verkopen: totaal en omzet gelijk, geen verzonnen bezoek? | JA | Eén verkoop via elke VRChat-knop, elk 19.00. Oud en nieuw allebei: 2 verkopen, omzet 38.0, 0 bezoekregels, 3 rijen voor dortus-vrchat-figure. |
| 5 | Verandert maak_md "Per bron" alleen waar bedoeld? | JA | Met de echte bronnen.csv eronder, oud tegen nieuw. Met verkopen verandert precies één regel: dortus-vrchat-figure gaat van "andere bron, bezoek onbekend" naar "dortus.com gids VRChat-figuur, Pro-kaart (7 dec)" met bezoek "n.v.t.", en dezelfde 1 verkoop en 19.00. Zonder verkopen komt er precies één regel bij, met 0 verkopen en "n.v.t.". Andere regels veranderen niet. |
| 6 | Herkomst-, codes- en groei-toetsen oud en nieuw? | JA | Oud en nieuw gelijk: herkomst 15 OK, codes 5 OK, licentiemeting 12 gevallen geslaagd, deelretour 16 goed, free_pro geslaagd (zip uit de kladmap, niet opnieuw gedownload), verkoopdag 14 goed met dezelfde 4 afwijkingen die al bestonden. Bij bronretour gaat het aantal metingen van 56 naar 58; dat is de bedoelde bijwerking van punt 7, verder is de uitvoer gelijk. |
| 7 | Is de bijwerking van 24 nulrijen in bronnen.csv aanvaardbaar? | JA | Elke bron in BRONNEN krijgt per dag een rij "verkopen Gumroad" en een rij "omzet Gumroad USD", ook als die 0 is. Zelf gedraaid: 2 rijen per dag erbij, dus bij 12 dagen sinds 10 dec 24 rijen. Het zijn echte nullen (GEZIEN uit Gumroad, geen verkoop), geen verzonnen bezoek. "Per dag" in bronnen.md toont geen nullen. `meters/bronnen.py` is het enige script dat bronnen.csv leest (grep), dus er is geen andere lezer die erdoor in de war raakt. |

## Moet
Geen.

## Mag
- In het stuk de zin "staat in git als CRLF (353 van 353 regels)" verbeteren. HEAD heeft 351 regels, alle CRLF; 353 is na toepassen.
- In het stuk "toets_bronretour: dezelfde uitvoer" verbeteren naar "56 naar 58 metingen, de bedoelde nulrijen".
- Op dezelfde pagina hangt de gratis knop (`dortus-gids-vrchat-figure-gratis`, naar extensions.blender.org) via het voorvoegsel onder de gidsen, met bestemming gumroad. Een verkoop kan daar niet uit komen en bezoek is er ook niet, dus het kan geen fout cijfer geven. Het valt buiten dit voorstel.

## Eindoordeel
AKKOORD. Eén regel in BRONNEN zet de Pro-kaart van de VRChat-gids op de juiste plek ("n.v.t." in plaats van "onbekend" voor bezoek). De diff past met de originele CRLF-regeleinden. Totalen, omzet en toetsen blijven gelijk. De 24 nulrijen zijn de normale werking voor een bekende bron.
