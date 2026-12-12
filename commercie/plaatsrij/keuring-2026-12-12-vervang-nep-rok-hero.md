# Keuring vervangbeelden hero dortus.com/click-joints (nep-rok), 12 dec 2026, aparte keurder
Wat ik keurde: `dortus-uitgaven/recept-video/vervang/droom-poster.jpg` (1280x720) en `og-droom-1200.jpg` (1200x630), naast de live versies (`concurrentie/2026-12-12/nep-rok/live/`), `oud-nieuw-hero.jpg` en de ruwe render `still4/p0000.png` (1600x900). Alles met de Read-tool bekeken, ook uitsneden van gezicht, armen, rok en benen op ware grootte. Live pagina gelezen met curl.
Akkoord: **nee**

Kort: als eerlijkheidsfix is het nieuwe beeld beter dan wat nu live staat (de rok zit echt in de delen). Als hoofdbeeld haalt het de lat niet: houding van armen en handen, een grijze vlek over het onderste deel van het gezicht, geen zichtbare laaglijnen, en er is geen blinde test. Plus: de video `droom.mp4` die boven deze poster speelt, is nog de oude.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Rok staat in beeld als geplooide rok met eigen vorm, geen donkere band meer. Bouwlog: "Thin clothing kept: 48 thin pieces (skirt, cape or frill) got 0.76 mm thickness", 9 gewrichten, 10 delen. | Feit (log en beeld) | hoog | `toets_kleding.py` uitslag KLEDING OK naast het .blend leggen (heb ik niet zelf gedraaid) |
| A2 | De twee happen van de heupscharnieren in de voorzoom zijn zichtbaar en niet weggewerkt (links van midden en boven de rechterdij). | Feit | hoog | |
| A3 | Label "Render" staat linksonder in beide beelden, wit op zwart, leesbaar. Klein (ca. 100x34 px op 1280), maar duidelijk. | Feit | hoog | |
| A4 | Geen tekst die zegt of suggereert dat het geprint of getest is. Tekst gelijk aan het origineel: "Your avatar. / In your hand. / Click Joints Pro / No Blender experience needed". | Feit | hoog | |
| A5 | Naam en maat gelijk: droom-poster.jpg 1280x720, og-droom-1200.jpg 1200x630, RGB, zelfde namen als live (`poster="droom-poster.jpg"`, `og:image .../og-droom-1200.jpg`). Site hoeft alleen te wisselen. | Feit (PIL en curl) | hoog | |
| A6 | Recept: bureau met snijmat (raster), kopje en toetsenbord voor schaal: ja. Geen T-pose: ja. | Feit | hoog | |
| A7 | Recept "PLA-look met laaglijnen": op ware grootte (uitsnede 4x) zie ik geen laaglijnen op benen, sokken, vest of rok. Het ziet eruit als mat geverfd plastic met facetten, niet als FDM-print. | Feit (beeld) | hoog | Shader of normal-map met laaglijnen in `figuur_kern.py` en een uitsnede waar ze zichtbaar zijn |
| A8 | De hero is een `<video src="droom.mp4" poster="droom-poster.jpg">`. De poster wisselt, maar droom.mp4 is volgens `nep-rok-check.md` ook aangetast. Na het laden springt het beeld van bureau-met-snijmat naar de oude video met beige muur en nep-rok. De fout blijft dus live, en de overgang oogt slordig. | Feit (curl op de pagina) plus vermoeden (inhoud van de video heb ik niet kunnen uitpakken) | hoog voor de sprong, midden voor de nep-rok in de video | Eerste en middelste beeld van de live droom.mp4 bekijken |
| A9 | `og:image:alt` en het aria-label van de video beschrijven "waves, walks and strikes a pose", passend bij de oude video, niet bij deze poster. Klopt pas als de video mee wisselt. | Feit | midden | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen AI-beeld of AI-persoon: VRoid-voorbeeldavatar (CC0), gerenderd in Blender. | Feit (log, pagina) | hoog | harde regel 5 |
| B2 | Geen kleding die niet in de delen zit; de vervangen kleurtruc is weg. Eerlijker dan het live beeld. | Feit | hoog | harde regel 5 |
| B3 | Er is geen blinde test voor dit nieuwe beeld (`organisatie/blindtest/uitslag/` heeft alleen `dortus-click-joints-droom-hero-2026-12-11-1925`, en dat was het oude beeld). Volgens het formulier: zonder GESLAAGD altijd nee. | Feit | hoog | skill keuren, blindtest/LEESMIJ |
| B4 | Geen persoonsgegevens in beeld. | Feit | hoog | harde regel 2 |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Armen: bovenarmen staan bijna horizontaal uit de mouw, ellebogen knikken scherp naar beneden, handen hangen open en gespreid. Leest als marionet of zombie, niet als bewuste pose. | Een echte actiepose: één hand op de heup, één arm omhoog of zwaaiend, vingers dicht. Of handen ontspannen langs het lijf met lichte knik. | midden |
| C2 | Grijze, doorschijnende vlek over kin, mond en hals (zichtbaar op 1280 en in de og). Lijkt een mondkapje of een gat waar de nekkogel doorschemert. Het gezicht is het eerste waar een koper naar kijkt. | Hals en kin nakijken in het .blend (normaal, dubbele vlakken of nekkogel); gezicht schoon renderen. | klein tot midden |
| C3 | Facetten op vest en rok: grote vlakke driehoeken met harde lichtsprongen, vooral op het vest. Ziet er goedkoop uit naast een glad geprinte figuur. | Smooth shading of een fijnere voxelstap alleen voor de render; of licht zachter zetten zodat facetten minder spreken. | midden |
| C4 | Houding van de benen: staat op één voet met de andere half opgetild, maar het lijf toont geen beweging. Oogt alsof hij omvalt. | Beide voeten op de mat, of een duidelijke stap met meedraaiend bovenlijf. | klein |
| C5 | Figuur staat rechts, half op de mat, en is ca. 55% van de beeldhoogte. Op de mobiele site wordt hij klein. | Camera dichterbij, figuur groter en meer naar het midden van de rechterhelft. | klein |
| C6 | Tekst leest goed: wit en geel met zwarte rand op een wazige achtergrond, de crèmekleurige knop valt op. Geen probleem. | | |
| C7 | og 1200x630: figuur blijft heel van haar tot schoen; het potje rechts is afgesneden (niet erg). | | |
| C8 | Achtergrond (bureau, kopje, toetsenbord, wazige schilderijen) is een duidelijke stap vooruit tegenover de lege beige muur van het oude beeld. Voelt als iemands hobbyplek. | Behouden. | |

## Deel C: is het goed genoeg?
Vergeleken met: productfoto's van de 3D-geprinte T13 Action Figure (Lucius Tan, thingiverse/MyMiniFactory-galerij) en Bandai S.H.Figuarts-productfoto's (tamashiiweb.com), uit mijn kennis van die beelden; ik heb ze in deze run niet met curl opgehaald en niet naast elkaar met Read bekeken. Bij die foto's: een sterke, bedoelde pose, schone glanzende of gladde oppervlakken, de figuur vult het beeld.

| Vraag | Cijfer 1 tot 10 | Waarom |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 6 | De omgeving is goed en geloofwaardig. De figuur zelf verliest het van T13 en S.H.Figuarts op pose (C1), gezicht (C2) en facetten (C3). Laaglijnen ontbreken. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 6 | De belofte "Your avatar. In your hand." komt over, en het herkenbare anime-meisje op een snijmat werkt. Maar de stijve armen en het grijze gezicht maken het minder begeerlijk. |
| Zou Thijs er trots op zijn? | 6 | Hij is trots op de eerlijkheid. Het beeld zelf voelt nog als een tussenstap. |

Elk cijfer onder 8, dus Akkoord: nee.

## Moet (blokkeert akkoord)
1. **Gezicht schoon**: de grijze vlek over kin, mond en hals weg (C2).
2. **Pose van armen en handen**: geen horizontale bovenarmen met hangende open handen; een bedoelde, rustige of actieve pose (C1). Liefst ook beide voeten stevig neer of een echte stap (C4).
3. **Laaglijnen zichtbaar** volgens het recept (A7), op zijn minst op benen en rok, op ware grootte te zien.
4. **Video mee**: droom.mp4 tegelijk vervangen (of tijdelijk weghalen, zodat alleen de poster staat). Anders blijft de nep-rok live en springt het beeld bij het laden naar een andere scène (A8). Pas het aria-label en `og:image:alt` aan als de video verandert (A9).
5. **Blinde test** voor het nieuwe beeld, GESLAAGD, daarna Daan (B3).

## Kan (mag later)
- Facetten op het vest verzachten (C3).
- Figuur groter en meer naar het midden van de rechterhelft (C5).
- Label "Render" iets groter (A3).

## Voor de hoofdchat
De oude poster en og tonen kleding die niet in de delen zit (harde regel 5). Dat weegt zwaarder dan de kwaliteit. Kiest de hoofdchat ervoor om nu al te wisselen als noodfix, dan is dit beeld eerlijker dan het huidige. Maar alleen samen met moet-punt 4 (video), anders verandert er voor wie de pagina opent bijna niets. Dit is geen akkoord op kwaliteit; de moet-punten 1, 2, 3 en 5 blijven staan voor de definitieve hero.

## Nakeuring
Wat ik keurde: de nieuwe `droom-poster.jpg` (1280x720) en `og-droom-1200.jpg` (1200x630) in `recept-video/vervang/`, met de Read-tool bekeken, plus `zoom_gezicht5.png`. Maten nagemeten met PIL; ze kloppen. Ik keek alleen naar de moet-punten.
Akkoord: **nee**, alleen omdat de blinde test nog geen uitslag heeft. Wat aan het beeld zelf moest, is opgelost of terecht betwist.

| # | Moet-punt | Oordeel |
|---|---|---|
| 1 | Gezicht | **Opgelost.** Kin, mond en hals hebben nu huidtint; de grijze vlek is weg, ook op 1280 en in de og. Er staat nog een dun wit randje haar rechts naast de hals (los plukje), maar dat valt op hero-maat niet op. |
| 2 | Pose | **Opgelost.** Met handen op de heupen, het hoofd scheef en beide voeten op de mat oogt ze als een bewuste, zelfverzekerde pose en niet meer als een marionet. De uitleg klopt met de bouwlog (schouderkogel ±20 tot 25 graden), en de pose blijft binnen de echte grens van de delen. Dat is eerlijk. |
| 3 | Laaglijnen | **Betwisting aanvaard.** Bij ongeveer 0,75 mm per pixel valt een laag van 0,16 mm weg, ook op een foto van een echte print. Laaglijnen aandikken zou overdrijven zijn, en dat botst met harde regel 5. Voor een hero vervalt dit punt; in een close-up van de delen horen ze wel zichtbaar te zijn. |
| 4 | Video | **Opgelost op voorwaarde.** De hoofdchat haalt `droom.mp4` weg en zet deze still ervoor in de plaats. Tot dat live staat en met curl is gecontroleerd (geen `<video src="droom.mp4">` meer, aria-label en `og:image:alt` passend bij het stilstaande beeld), blijft de nep-rok live. |
| 5 | Blinde test | **Open.** De set `organisatie/blindtest/sets/click-joints-hero-vervang-nep-rok.json` staat er, maar in `uitslag/` staat nog geen uitslag (lokaal niet en op origin/main niet). Daarna nog Daan. |

Cijfers (deel C), vergeleken met dezelfde lat (T13, S.H.Figuarts; uit mijn kennis, niet naast elkaar opgehaald):
| Vraag | Cijfer | Waarom |
|---|---|---|
| Niveau van de beste in de winkel | 7 | Schoon gezicht en een goede pose. De facetten op het vest en de kleine figuur in beeld houden het onder de top. |
| Zou ik het kopen of bekijken | 7 | Het droombeeld klopt: je eigen anime-figuur op je bureau. |
| Thijs trots | 7 | Het is eerlijk, en het ziet er voor het eerst uit als een figuurtje dat je wilt hebben. |

Elk cijfer is onder 8, dus volgens het formulier blijft het nee. Voor de hoofdchat: als eerlijkheidsfix voor de nep-rok mag dit beeld nu live, samen met het weghalen van de video (punt 4). Het is duidelijk beter dan beide eerdere versies. Voor een definitief akkoord zijn nog twee dingen nodig: de blinde test GESLAAGD plus Daan, en de facetten op het vest verzachten (kan-punt) zodat de 8 gehaald wordt.

## Daan
# Keuring hero dortus.com/click-joints (vervanging nep-rok, site-wijziging), 12 dec 2026 20:30, Daan
Wat ik keurde: de ongepushte wijziging in `dortus-site` (HEAD 9fc75dd): `click-joints/index.html` (video `droom.mp4` wordt `<img id="droom-hero" src="droom-poster.jpg">`, nieuwe alt en `og:image:alt`), `droom.mp4` verwijderd, nieuwe `droom-poster.jpg` en `og-droom-1200.jpg`. Beelden met de Read-tool bekeken op 1280, op 1200x630, op telefoonmaat (390 px breed) en in uitsneden van 4x uit `still5/p0000.png`; naast `oud-nieuw-hero.jpg`. md5 van de site-poster is gelijk aan het beeld uit de blinde test. Live pagina met curl gelezen: daar staat nog de oude video (klopt, niet gepusht).
Akkoord: **nee** op kwaliteit (cijfers onder 8), **wel ja om dit nu live te zetten** als eerlijkheidsfix, na moet-punt 1.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Label "Render" linksonder in poster en og, wit op zwart. Op telefoonmaat klein maar nog leesbaar; de figcaption zegt bovendien "Render, not a print." | Feit | hoog | |
| A2 | Niets zegt of suggereert print of test: tekst is "Your avatar. In your hand. / Click Joints Pro / No Blender experience needed"; alt en og-alt zeggen "Render". | Feit | hoog | |
| A3 | Geen kleding die niet in de delen zit: de rok is een eigen geplooid deel met dikte, de happen van de heupscharnieren zitten zichtbaar in de zoom (eerlijk). Vest, bloes, sokken en schoenen volgen het lijf. | Feit (beeld, bouwlog uit eerdere keuring) | hoog | |
| A4 | Past in de pagina: `<img>` met width 1280 height 720 (zelfde verhouding als het bestand, PIL: 1280x720 RGB), `width:100%; height:auto`, in dezelfde `figure.frame > span.frame-media` als de video. CSS `.frame-media img` doet `object-fit: contain`, dus geen afsnijding of sprong. CSP staat `img-src 'self'` toe. og 1200x630 klopt. | Feit (html, css, PIL) | hoog | Na push: curl op de pagina en op `droom-poster.jpg` |
| A5 | Alt-tekst klopt met het beeld (handen op de heupen, snijmat, bureau) en geeft de tekst in het beeld mee. `og:image:alt` idem, zonder de beeldtekst; prima. | Feit | hoog | |
| A6 | Geen verwijzing meer naar `droom.mp4`: grep in heel `dortus-site` en in `dortus-hq` (naar `click-joints/droom.mp4`) geeft niets. Het bestand staat als verwijderd in de index. | Feit | hoog | |
| A7 | `click-joints/landing.js` regel 25 tot 30 zoekt nog `droom-hero` als video en roept bij prefers-reduced-motion `v.pause()` en `v.load()` aan. Op een `<img>` bestaan die niet: een TypeError in de console bij wie minder beweging heeft ingesteld. Het beeld blijft gewoon staan, dus de klant ziet niets. | Feit (code), gevolg vermoeden | hoog | Pagina openen met reduced motion aan en de console lezen |
| A8 | `index.html` staat in de werkmap met CRLF-regeleinden, in HEAD met LF (`core.autocrlf=false`). `git diff` toont daardoor alle 555 regels als gewijzigd; met `--ignore-cr-at-eol` zijn het er 2. Wordt zo gecommit, dan wordt het hele bestand herschreven en is de geschiedenis onleesbaar. | Feit | hoog | `file click-joints/index.html` na het terugzetten naar LF |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Blinde test GESLAAGD, Gemini plek 1 in beide rondes, op precies dit beeld (md5 gelijk). Kanttekening: Mistral deed niet mee (HTTP 402), dus er is maar één rechter. Beide rondes vragen om een foto van een echte print. | Feit | hoog | skill keuren, blindtest |
| B2 | Eerlijker dan wat live staat: de live pagina toont nog de video en poster met de nep-rok. Dit haalt een overtreding van harde regel 5 weg. | Feit (curl) | hoog | harde regel 5 |
| B3 | Geen AI-beeld of AI-persoon (VRoid-voorbeeldavatar CC0, Blender-render); geen persoonsgegevens. | Feit | hoog | harde regels 2 en 5 |
| B4 | Besluit Thijs "geen video's tot het goed kan" wordt hiermee uitgevoerd. | Feit | hoog | opdracht |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Facetten op het vest: in de 4x-uitsnede grote vlakke driehoeken met harde lichtsprongen over borst en buik; ook op hero-maat zichtbaar als "low poly". Benen en sokken hebben lange vlakke banen. Ziet er minder af uit dan een glad geprinte figuur. | Smooth shading (of een fijnere stap) alleen voor de render, of zachter licht op het vest. | midden |
| C2 | Figuur is ca. 60 procent van de beeldhoogte en staat rechts; op telefoonmaat (390 px) is het gezicht een paar pixels. De droom "in your hand" komt daar minder binnen. | Camera dichterbij, figuur 75 tot 80 procent van de hoogte. | klein |
| C3 | Zoom van de rok is grillig door de scharnierhappen: eerlijk, maar oogt als een gescheurde rok. | Laten zo (eerlijk); later in v1.3 mooier oplossen, niet wegpoetsen. | |
| C4 | Pose (handen op de heupen, hoofd scheef), schoon gezicht, bureau met snijmat, kopje en toetsenbord: geloofwaardig en sympathiek, een duidelijke stap vooruit op de lege beige muur. Tekst leest goed, ook op telefoon. | Behouden. | |
| C5 | Zonder video geen beweging meer in de hero; de belofte "poseable" moet nu uit één still komen. | Later (als video weer mag) een korte loop met echte delen, of nu een tweede still met een andere pose in de galerij. | midden |

## Deel C: is het goed genoeg?
Vergeleken met de drie concurrenten uit de blinde test (JointLab, NB Figure Joints, Cut Flex op Superhive; het model zette ons twee keer op 1) en met mijn kennis van T13 Action Figure en S.H.Figuarts-productfoto's (niet in deze run naast elkaar opgehaald).
| Vraag | Cijfer 1 tot 10 | Waarom |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 7 | Beter dan de Blender-concurrenten op Superhive, maar de facetten op het vest en de kleine figuur houden het onder het niveau van een echte figuurfoto. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | Het droombeeld klopt: je eigen anime-figuur op je bureau, en de blinde test bevestigt dat. |
| Zou Thijs er trots op zijn? | 7 | Eerlijk en verzorgd; het vest verraadt nog dat het een render van ruwe delen is. |

Een cijfer onder 8, dus Akkoord: nee op kwaliteit. Dat weegt hier minder zwaar dan harde regel 5: wat nu live staat is oneerlijk, dit niet.

## Moet (blokkeert het live zetten)
1. **Regeleinden terug naar LF** in `click-joints/index.html` voor de commit, zodat de diff 2 regels is en niet 555 (A8).
2. **Na de push met curl controleren**: geen `droom.mp4` in de pagina, `<img id="droom-hero"` aanwezig, `droom-poster.jpg` en `og-droom-1200.jpg` geven 200 en de nieuwe grootte (176689 en 150963 bytes).

## Moet (blokkeert een definitief akkoord als hero, niet het live zetten)
3. **Facetten op het vest weg of veel zachter** (C1).
4. **Figuur groter in beeld** (C2).
Daarna nakeuring door Daan op alleen deze twee punten; een nieuwe blinde test is dan nodig als de compositie verandert.

## Kan (mag later)
- `landing.js`: het blok "Hoofdvideo" (regel 25 tot 30) weghalen of laten controleren op `v.tagName === "VIDEO"`, zodat er geen consolefout komt bij reduced motion (A7).
- Blinde test opnieuw met een tweede rechter zodra Mistral weer werkt (B1).
- Een echte printfoto van een koper als tweede beeld, zodra die er is: Gemini vroeg er in beide rondes om.
