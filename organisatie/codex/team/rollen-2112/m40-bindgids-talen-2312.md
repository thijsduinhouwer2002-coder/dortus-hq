# M40: hulppagina Bone Heat in het Koreaans en vereenvoudigd Chinees (23 dec 2026)

**Uitslag: twee pagina's en patch klaar voor keuring. Niets geplaatst.** Patch: `m40-bindgids-talen-2312/m40-bindgids-talen.patch`, op site-HEAD 5775ac3 (de site stond al verder dan d25dcd6; daarop past hij niet).

## Waarom deze twee talen (zoekaanvullingen, GEZIEN 23 dec; aantallen zoekers onbekend)
| Taal | Aanvullingen in de eigen taal |
|---|---|
| Chinees | Baidu: melding letterlijk, 骨骼热权重错误怎么解决 (hoe los ik het op), 骨骼热权重报错, 自动权重 met 出错, 没反应 en 崩溃. Google: ook de traditionele melding |
| Koreaans | Google: melding uit 4.2 letterlijk, 자동 웨이트 오류, 자동 웨이트 안됨, 리깅 오류, 리깅 안됨, 본 안움직임 |
| Spaans (derde) | Google: melding letterlijk, plus "... español" en "... blender" |
| Russisch | Google: melding letterlijk. Yandex: Engelse melding met "как исправить". Kopen via Gumroad daar niet nagekeken |
| Portugees / Frans, Duits | alleen de melding letterlijk / niets in eigen taal |

Bestaande pagina's (WebSearch, ziet vooral de VS): Chinees en Koreaans alleen een vertaalde gids van Cinevva en losse Bilibili-stukken; Spaans een draad op foro3d. Naver niet bekeken.

## Wat erin zit
- Melding en menunamen uit de taalbestanden van Blender 5.3.0 en 4.2.23, elk nagezocht met een script. Koreaans verschilt per versie: kop heeft de melding uit 4.2 (die wordt gezocht), die van 5.3 staat eronder; Engelse namen erachter.
- Drie stappen die in de proef hielpen: losse delen, dubbele punten, voxelkopie. De Japanse pagina heeft als derde de normalen; die losten de melding niet op en staan hier apart.
- hreflang en/ja/ko/zh-Hans/x-default op alle vier, sitemap, llms.txt, link vanaf `/ko/avatar/`, `/ko/click-joints/` en `/zh-hans/avatar/`.
- Meetlink: `ko-gids-bone-heat` en `zh-hans-gids-bone-heat`, medium gids, campagne click-bind, content tekst of knop. Prijs $14.99 GEZIEN op Gumroad.
- Getest: HTML, JSON, links, ankers, sitemap; bekeken op 1200 en 500 breed. **Niet gedaan:** gelezen door een Koreaan of Chinees, bereik van dortus.com en Gumroad in China.

## Vertaling van zinnen die niet letterlijk uit het Engels komen (beide talen, tenzij erbij staat)
| Plek | Nederlands |
|---|---|
| Titel, kop | KO: Automatische gewichten geven een fout in Blender: Bone Heat Weighting oplossen / "[melding]". ZH: Blender geeft "[melding]", hoe los je het op |
| Beschrijving | Mislukt "Met automatische gewichten" en volgt je mesh de botten niet? Gratis manieren op volgorde, alleen met Blender zelf. |
| Inleiding | Komt deze fout na Ctrl+P, dan zijn er misschien geen gewichten gezet en volgt de mesh de botten niet. Probeer eerst de gratis manieren. Bewaar eerst een kopie. |
| Namen | In het Engels heet het "...". Het is dezelfde fout. KO ook: in 5.3 staat er "...". Menunamen verschillen iets per versie, daarom staat het Engels erbij. |
| Opnieuw | Ga elke keer met Ctrl+Z terug tot voor het koppelen. Kies de mesh, Shift+klik als laatste het skelet, dan Ctrl+P. |
| Stap 1 | Losse delen zoals knopen of kleren over elkaar kunnen de oorzaak zijn. Splits ze, kies alles, koppel opnieuw. Nog een fout? Probeer ze een voor een, eerst het lichaam. Bij beide eenvoudige testmodellen (5.3.0 en 4.2.23) verdween de fout door alleen splitsen. Daarna met Ctrl+J weer een mesh. |
| Tekening | Als een mesh: het lichaam zit tussen knoop en bot. Na splitsen: lichaam en knoop bereiken het bot. Doorsnede van een arm, de zwarte punt is het bot. |
| Stap 2 | Nog gesplitst? Eerst Ctrl+J, want punten van losse objecten smelten niet samen. Begin met een kleine afstand, anders plakken oogleden en lippen. Bij het model met open naden was dit genoeg; bij het andere viel niets samen te voegen en bleef de fout. |
| Stap 3 | Meeste werk, werkte op beide modellen. Maak een gesloten kopie, bereken daar de gewichten, zet alleen die over. Vorm, UV en materialen blijven. Zes punten: kopie (bij animatie altijd in een kopie van het bestand), remesh, resten binnenin wissen, kopie wegen, origineel met lege groepen, overzetten en kopie verbergen. Details in stap 6 van de Engelse gids. |
| Schaal | KO: En schaal en normalen? ZH: Helpt de "schaal" uit de melding? De Chinese melding raadt aan dubbele punten en schaal na te kijken. Beide: schaal toepassen, 10 keer groter en normalen naar buiten haalden de fout op deze twee modellen niet weg. Een ander, binnenstebuiten model gaf geen fout maar scheve gewichten; Shift+N herstelde dat grotendeels. Het waren eenvoudige modellen, bij jou kan het anders zijn. |
| Slot | Fout weg? Til een arm op en buig een knie. Zijn de gewichten goed, dan heb je geen add-on nodig. |
| Click Bind | Geen zin in stap 3 met de hand? Onze betaalde add-on (4.2 of nieuwer, $14.99) doet kopie, gewichten en overzetten met een knop. Rest is de Engelse tekst, korter. |
| Knoppen | Click Bind kopen, $14.99 / Wat het wel en niet kan (Engels). De add-on is in het Engels, betalen in dollars. |
| Links op andere pagina's | Geeft "Met automatische gewichten" een fout en volgt je personage de botten niet? Zie: zo los je de fout op. |
