# Keuring dortus.com/click-bind/, 16 dec 2026, keurder
Wat ik keurde: werkmap van dortus-site (niet gecommit): `click-bind/index.html` (nieuw, 202 regels) met `click-bind/media/` (6 jpg), de verwijzing in `index.html` (regel 184, onder "Works with the character you already have"), de verwijzing in `click-joints/index.html` (alinea na de Quick Start) en de regel in `sitemap.xml`. Lokaal bekeken via http://127.0.0.1:8765/ met headless Edge op 1440 en 500 breed, naast /click-joints/ en de home. Concurrent: https://superhivemarket.com/products/skinkit (curl, 16 dec) met zijn hoofdbeeld.
Akkoord: nee (een cijfer 7 bij "ziet het er top uit"; tekst, links en regels zijn in orde)

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Meetclaims kloppen met `winkel/meting/avatar-meting.json` en `binden-avatar-log.txt`: 25.152 punten, Automatic Weights 25.152 leeg, Click Bind 0 leeg in 11.9 s, rapport "111 of 121 bones used (+18 tip bones)", Blender 5.3.0, glTF met TEMPERANCE, drie keer de Bone Heat-waarschuwing ("Blender gave its warning three times" klopt met het log). | Feit | hoog | |
| A2 | CesiumMan "0 and 0" klopt met `cesium-meting.json`. "On our clean test models Click Bind did no better" klopt met de stopregel in `LEESMIJ.md`. | Feit | hoog | |
| A3 | Werking: voxel-huid, Blender's heat, gladstrijken, terugzetten, hooguit 4 botten per punt, Fine hands, weigeren bij gedeelde data, Mirror en vergrendelde groep, gewichten van vervormende botten vervangen: alles staat in `LEESMIJ.md` punt 0 tot 6. | Feit | hoog | |
| A4 | Undo, redo en het Adjust Last Operation-paneel getest in 5.3.0 en 4.2 LTS: klopt met de undo-test in `LEESMIJ.md` (16 van 16 goed). | Feit | hoog | |
| A5 | Blender 4.2, 4.3 en 5.3 getest: klopt (`LEESMIJ.md` 4.2.23 en 5.3.0, `testmodellen.md` 4.3.2). Tien andere modellen "KayKit and an early VRoid sample", poses niet bekeken: klopt met `testmodellen.md`. | Feit | hoog | |
| A6 | Grenzen eerlijk genoemd: schoen scheurt bij diepe kniebuiging, arm trekt lijf mee, kleding kan het verkeerde bot volgen, geen rig bouwen, Mixamo, Meshy en Tripo niet getest. Gelijk aan de gekeurde Gumroad-tekst. | Feit | hoog | |
| A7 | "It works offline": niet letterlijk in de bronnen, maar in `click_bind/*.py` geen netwerkcode (grep op http, urllib, socket, requests: alleen de website in het manifest). | Feit | midden | Een netwerktest in Blender |
| A8 | Koopknoppen: Gumroad (`utm_content=click-bind-gumroad`, onderaan `click-bind-gumroad-onder`), BOOTH (`click-bind-booth`), bundel (`click-bind-bundle`), alle drie `utm_source=dortus-com`. Curl op alle drie: 200. Gumroad-checkout geeft `price=1499` en `price=2700`, BOOTH toont ¥ 1,500. $14.99 + $19 = $33.99 klopt. Geen Superhive-link. | Feit | hoog | |
| A9 | Title (67 tekens): "Bone Heat Weighting failed to find solution? Click Bind for Blender", de zoekterm staat vooraan. Description (167 tekens) begint met "Automatic weights failed in Blender with "Bone Heat Weighting: failed to find solution"". Beide zoektermen zitten erin, vooraan. | Feit | hoog | |
| A10 | Alle lokale bestanden (6 beelden, css, js, privacy, terms, support, click-joints) geven 200. Sitemap-regel goed (lastmod 2026-12-16). Verwijzingen op home en /click-joints/ staan er, kort en met eigen umami-event. | Feit | hoog | |
| A11 | De 30-dagen-terugbetaling staat ook op de live Gumroad-pagina van Click Bind en de bundel (curl). Voor BOOTH-kopers zegt de pagina niets: de zin onder de BOOTH-knop noemt alleen het Gumroad-bonnetje. | Feit | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen AI in titel of tekst, geen AI-beelden: alle beelden zijn renders in Blender van VRoid AvatarSample_D en CesiumMan. | Feit | hoog | 5 |
| B2 | Image credits staan erin: AvatarSample_D (CC0, VRoid Project), CesiumMan (Cesium, Khronos, CC BY 4.0 met link, 200). | Feit | hoog | 5 |
| B3 | Persoonsgegevens: alleen thijs@dortus.com, dat al op de home staat. Geen adres of telefoon. | Feit | hoog | 2 |
| B4 | Geen "not print tested", geen beloftes over Mixamo, Meshy of Tripo; "does not guarantee a good pose" staat er juist bij. | Feit | hoog | 5 |
| B5 | Stijl gelijk aan /click-joints/: zelfde `body class="cj"`, `site-header`, dortus.css, lettertype, gele knoppen, footer met Blender-merkzin. Op 500 breed netjes onder elkaar, niets afgesneden. | Feit | hoog | |
| B6 | `index.html` staat in de werkmap helemaal anders: de regeleinden zijn van CRLF naar LF gegaan. `git diff` toont 469 regels, met `--ignore-cr-at-eol` is het 1 regel. Geen fout op de site, wel een rommelige commit. | Feit | hoog | |
| B7 | De footer noemt het merk Blender, niet VRoid (de home doet dat wel: "VRoid is a trademark of its owner"). | Feit | hoog | |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | De kop belooft "finally moves with its bones", maar nergens op de pagina beweegt het figuur echt: een T-pose met één arm omhoog, een hand, een gescheurde schoen. SkinKit laat als tweede figuur een natuurlijk geposeerd personage zien ("Posed") en heeft een video. De droom (mijn personage in een pose) ontbreekt. | De gekeurde clip `winkel/2-clip-arm-omhoog.mp4` (beide armen omhoog, 6,5 s, 174 KB, donkere stijl) in de proefsectie of onder de hero zetten (`media-src 'self'` staat al in de CSP). Beter nog: een render van AvatarSample_D na Click Bind in een gewone pose (armen omlaag, een stap). | klein (clip) / midden (pose-render) |
| C2 | Het hero-beeld herhaalt links "Click Bind, Blender add-on, For messy characters..." naast de H1 die al groot op de pagina staat. Op 1440 breed zijn de twee figuren daardoor maar ongeveer 100 px breed. | Op de site een uitsnede zonder het linkerdeel, zodat de vergelijking groter staat. | klein |
| C3 | Een BOOTH-koper ziet onder zijn knop alleen de Gumroad-regel voor terugbetaling. | Eén woord: "Not usable on your character? Ask for a full refund within 30 days." of BOOTH apart noemen. | klein |
| C4 | Navlabel "Test" is vaag. | "Proof" of "Before and after". | klein |
| C5 | SkinKit ($19) belooft meer: kleding volgt het lijf, Mixamo getest, Test Pose-knop, 5 s voor 25.000 punten. Wij zijn goedkoper ($14.99), noemen de foutzin letterlijk in kop en eerste regel, en zijn eerlijker over grenzen. Voor iemand die op de foutmelding zoekt is onze pagina direct raak; wie vergelijkt ziet bij SkinKit meer. | Mixamo-test zodra die er is; tot dan niets beloven. | groot |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 7 | Net en in de huisstijl, echte renders, sterke meetkaart. Naast https://superhivemarket.com/products/skinkit (hoofdbeeld met een geposeerd personage en een video) mist een bewegend of geposeerd figuur; de hero-figuren zijn klein (C1, C2). |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | Met deze foutmelding: ja. De foutzin staat in titel, kop en beeld, het bewijs is concreet (25.152 naar 0), prijs lager dan SkinKit, 30 dagen geld terug, grenzen eerlijk. |
| Zou Thijs er trots op zijn? | 8 | Eerlijk, getoetst, alle links meten. Met een pose of de clip erbij trots. |

## Moet (blokkeert akkoord)
1. **Laat het figuur bewegen** (C1): zet de al gekeurde clip `2-clip-arm-omhoog.mp4` op de pagina (autoplay, muted, loop, playsinline, met poster), of een render van AvatarSample_D na Click Bind in een gewone pose. Daarna alleen dit punt nakeuren.

## Kan (mag later)
- C2: hero-uitsnede zonder de herhaalde naam, figuren groter.
- C3: terugbetaling ook voor BOOTH-kopers noemen.
- C4: navlabel "Test" wordt "Proof".
- B6: `index.html` terugzetten naar CRLF voor de commit (bv. alleen de nieuwe regel toevoegen in een bestand met CRLF), zodat de diff 1 regel is.
- B7: VRoid-merkzin in de footer, zoals op de home.
- Description is 167 tekens; Google kapt rond 155 tot 160 af. De zoektermen staan vooraan, dus het slot ("so you can pose it") valt hooguit weg.

## Nakeuring 16 dec, keurder
Wat ik keurde: werkmap dortus-site, alleen moet-punt 1 en wat nieuw is. Opnieuw bekeken met headless Edge op 1440 en 500 breed, en `click-bind/media/pose-1600.jpg` (1600x800, 91 KB, lokaal 200) op volle maat met Read.
Akkoord: **ja**

| Punt | Uitslag |
|---|---|
| Moet 1, figuur laten bewegen | Opgelost. Bovenaan "Same character, same rig, two binds" staat nu "Pose the rig. The mesh follows.": drie stappen (T-pose, arm half, arm omhoog) waarin mouw en schouder zichtbaar met het bot meegaan. Echte renders, zelfde figuur als de hero, zonder "Free". Op 1440 breed groot genoeg; op 500 breed blijven kop en stappen leesbaar. Alt-tekst klopt met het beeld. |
| Navlabel | "Proof" staat erin. |
| index.html | `git diff --stat`: 1 regel erbij, CRLF is terug. |
| Verhouding pose-beeld | Na de inline `aspect-ratio: 2 / 1` opnieuw opgenomen (1440 en 500 breed): het beeld staat 2:1, niet uitgerekt, niets afgesneden, figuren in de juiste verhouding. Inline style mag binnen de CSP (`style-src 'unsafe-inline'`). |

Cijfers (top / kopen / trots): **8 / 8 / 8**. Top gaat van 7 naar 8: de pagina laat nu zien dat het figuur beweegt, niet alleen dat er gewichten zijn. SkinKit toont nog steeds een natuurlijker pose; dat blijft een kan-punt.

### Moet
Geen.

### Kan
- De creditregel rechtsonder in pose-1600.jpg is op 500 breed onleesbaar; het onderschrift eronder zegt al genoeg, dus geen fout.
- Een render na Click Bind in een gewone pose (armen omlaag, een stap, beide armen) zou de droom nog sterker maken, naast SkinKit.
- De eerdere kan-punten (refund voor BOOTH-kopers, hero-uitsnede, VRoid-merkzin, lengte description) staan nog open.
