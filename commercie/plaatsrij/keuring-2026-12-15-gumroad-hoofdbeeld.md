# Keuring hoofdbeeld Click Joints Pro (droom eerst): Gumroad-cover en dortus.com-hero, 15 dec 2026, Daan
Wat ik keurde:
1. Gumroad-cover `commercie/plaatsrij/2026-12-15-gumroad-hoofdbeeld/gumroad-cover-1280x720.jpg` (verkleind uit `commercie/filmpjes/recept/vervang/winkels/2026-12-12-eerste-16x9-en-1920x1080.jpg`), naast `huidig-gumroad-pro-1.jpg`.
2. dortus.com/click-joints/ lokaal (dortus-site, niet gecommit: `click-joints/index.html`, `click-joints/landing.js`, `dortus.css`, `click-joints/media/droom-hero-960.webp`, `-1600.webp`, `-1280.jpg`), naast de live pagina.

Hoe: alle beelden met de Read-tool bekeken op ware grootte, op 320 px breed (Gumroad-kaart en telefoon) en een uitsnede van de figuur op 2x. Naast de drie concurrenten uit de lat gelegd (JointLab, NB Figure Joints, Cut Flex, met curl opgehaald). Eigen schermen met headless Chrome: lokaal 1366x768 en 1440x1400, live 1366x768. Schermen van de maker (hb15-desk, hb15-mob) ook bekeken. Blinde-testuitslag gelezen op origin/main.

| Onderdeel | Akkoord |
|---|---|
| 1. Gumroad-cover | **nee** (cijfers onder 8: facetten op vest en benen, open moet-punt van 12 dec; eerlijkheid in orde, blinde test GESLAAGD) |
| 2. dortus.com-hero | **nee** (knop "Get Click Joints Pro" valt op een laptop onder de vouw, dubbele kop, plus dezelfde facetten) |

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Gumroad-cover is 1280x720, zelfde beeld als het Superhive-hoofdbeeld en als cover 6 op Gumroad. Droom eerst: figuur op een bureau, "Your avatar. In your hand.", productnaam, "No Blender experience needed". | Feit (PIL, Read) | hoog | |
| A2 | Op 320 px (Gumroad-kaart) blijven kop en productnaam leesbaar; "No Blender experience needed" en het label Render zijn klein maar leesbaar. | Feit (Read op 320x180) | hoog | |
| A3 | Op het beeld is niet te zien dat de figuur gewrichten heeft of te poseren is: handen op de heupen, kniepinnen zijn een paar pixels. Een koper ziet een beeldje, niet "Click Joints". De rechter vroeg ook om "a close-up inset showing the joint mechanisms". | Feit (uitsnede 2x) | hoog | Inzet met een gewricht in close-up, of een tweede beeld direct erna. |
| A4 | Site: het droombeeld staat direct onder de h1, als picture met webp 960/1600 (48 en 89 KB) en jpg-terugval 1280 (119 KB), width/height, alt en onderschrift. fetchpriority high, geen lazy op het hoofdbeeld: goed. | Feit (diff, ls) | hoog | |
| A5 | Site op 1366x768 en 1440x900: de knop "Get Click Joints Pro, $19" staat op y ongeveer 1000, ruim onder de vouw. Live staat hij nu op y 447, wel in beeld. Met de browserbalken erbij (echte hoogte ±650 px) is zelfs het label Render op 1366x768 net weg. Op 390 px breed staat de knop op y ±720, op een telefoon nog in beeld. | Feit (daan15-site-1366x768.png, daan15-live-1366x768.png, hb15-desk.png) | hoog | |
| A6 | Dubbele kop: h1 "Your own character, as a figure you can hold and pose." en direct eronder in het beeld "Your avatar. In your hand." in een andere letter. Twee grote koppen onder elkaar die hetzelfde zeggen; het beeld met zijn eigen productkaartje "Click Joints Pro" leest als een advertentie in de pagina. | Feit (Read) | hoog | |
| A7 | Demovideo verhuisd naar Quick Start, preload none, speelt via IntersectionObserver bij 40 procent in beeld, poster demo-pro.jpg toont (in mijn 1440x1400-scherm zichtbaar). De zwarte video in hb15-mob is een headless-dingetje. Menuknop "How it works" wijst naar Quick Start. | Feit (diff, scherm) | midden | Op een echte telefoon kijken of de poster verschijnt. |
| A8 | Laadsnelheid: hoofdbeeld 48 tot 119 KB, video laadt niet meer bovenaan: de pagina wordt bovenaan lichter dan live. Live HTML 28 KB in 0,13 s. | Feit (curl, ls) | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Label "Render" zichtbaar in het beeld (linksonder), op de site ook het onderschrift "Render, not a print." en in de alt. | Feit | hoog | 5 |
| B2 | Geen bewering dat wij printten of dat het klikt. "In your hand" is de droom, met Render-label; mag. | Feit | hoog | 5 |
| B3 | Geen AI-beeld: VRoid-voorbeeldavatar (CC0), kamer is HDRI `artist_workshop` van Poly Haven (CC0), bureau en voorwerpen uit het recept (`commercie/filmpjes/recept/RECEPT.md`). Geen mensenhanden. | Feit (recept) | hoog | 5 |
| B4 | Geen functies uit v1.3 genoemd (geen dubbele knie of elleboog, geen pin, geen elastiek). | Feit | hoog | masterplan |
| B5 | Onderschrift noemt "Click Joints Pro 1.2.25"; de huidige Pro is 1.2.29. Klopt als bron van het beeld, maar kan verouderd ogen. | Feit | midden | kan |
| B6 | Blinde test: GESLAAGD, zie onder. Mistral deed weer niet mee (HTTP 402), alleen Gemini oordeelde. | Feit | hoog | blindtest/LEESMIJ |
| B7 | Geen persoonsgegevens in beeld, alt of keuring. | Feit | hoog | 2 |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Het beeld verkoopt de droom echt: een ding op een bureau naast een kopje, warm licht, kamer onscherp. Veel aantrekkelijker dan een Blender-scherm voor iemand zonder Blender-ervaring. | Behouden. | |
| C2 | Facetten op vest, mouwen en benen (grote vlakke driehoeken, lange vlakke banen) en grijze haarplukken over hals en wang, duidelijk op 2x en zichtbaar op de site-maat 880 px. Dit is hetzelfde moet-punt als in mijn keuring van 12 dec, nog niet opgelost. Het maakt het "goedkoop render"-gevoel dat Cut Flex (glad, strak licht) niet heeft. | Smooth shading of subdivisie alleen voor de render, haarplukken bij de hals nakijken, opnieuw renderen. | midden |
| C3 | Je ziet niet dat het beeldje kan bewegen. Cut Flex toont in zijn eerste beeld vier gewrichten; wij tonen er nul. | Kleine inzet rechtsonder (knie of schouder in close-up) of een tweede pose; of op Gumroad direct de loop-GIF als tweede beeld, zoals gepland. | midden |
| C4 | Site: na het mooie beeld moet je scrollen om te weten wat het kost en waar je koopt. | Zie moet S1. | klein |
| C5 | Op de site herhaalt het beeld de h1 en heeft het een eigen productnaam-kaartje: dubbel. | Versie van de render zonder tekst voor de site (de h1 doet het woord), alleen het kleine Render-label laten staan. | klein |

## Deel C: is het goed genoeg?
Naast elkaar met Read gelegd: [JointLab](https://assets.superhivemarket.com/store/productimage/1286536/image/xlarge-02a6952858be27a5baa3e1ac76ed4439.png) (editor-scherm, technisch), [NB Figure Joints](https://assets.superhivemarket.com/store/productimage/1402677/image/xlarge-3ed65939fcb82b756c3c2413b9e48521.png) (grijze delen in de viewport), [Cut Flex](https://assets.superhivemarket.com/store/productimage/1361086/image/xlarge-6a03fd998dafc569e4434b2e3a7636e4.png) (de beste: strak, glad, vier gewrichten duidelijk). Ons beeld wint op droom en doelgroep, verliest op afwerking (facetten) en op "laat het gewricht zien".

### 1. Gumroad-cover
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 7 | Sfeer beter dan alle drie, maar Cut Flex is glad en strak; bij ons verraden de facetten op vest en benen de ruwe render. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | Ja, ik klik: het is precies wat een VRoid-maker wil. Sterker dan het huidige eerste Gumroad-beeld (Blender-scherm). |
| Zou Thijs er trots op zijn? | 7 | Verhaal top, afwerking nog niet; zelfde oordeel als 12 dec. |
Akkoord: **nee** (twee cijfers onder 8).

### 2. dortus.com-hero
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 7 | Het beeld zelf als boven; de dubbele kop maakt het drukker dan nodig. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 6 | Mooi, maar op een laptop zie ik geen prijs en geen knop zonder te scrollen; live wel. Dit kan de klikken op "Get Click Joints Pro" (plek hero) laten zakken. |
| Zou Thijs er trots op zijn? | 7 | Droom eerst klopt, maar het voelt als een advertentie in de pagina geplakt. |
Akkoord: **nee**.

### Blinde test (origin/main: `organisatie/blindtest/uitslag/click-joints-pro-droom-eerst-gumroad-en-site-2026-12-15-1512.md`)
| Kandidaat | Gemini, gemiddelde plek (van 4) | Uitslag |
|---|---|---|
| Nieuw: droomcover 1280x720 | 1,0 | GESLAAGD |
| Huidig Gumroad: loop-GIF, eerste beeld | 1,0 | GESLAAGD |
| Huidig dortus.com: demo-poster | 1,0 | GESLAAGD |
Let op: elke kandidaat staat los tegen de drie concurrenten, niet tegen elkaar. Alle drie op 1,0, dus de test zegt niet welke van onze beelden beter is; alleen dat ze alle drie de concurrenten verslaan. Mistral deed niet mee (402). "Beter maken" van Gemini voor de nieuwe cover: echte printfoto, en "a close-up inset showing the joint mechanisms" (= C3).

## Moet (blokkeert akkoord)
- **M1 (beide): facetten weg.** Vest, mouwen en benen glad renderen (smooth shading of subdivisie alleen voor de render), haarplukken bij hals en wang nakijken. Open sinds 12 dec.
- **S1 (site): knop in beeld op een laptop.** Op 1366x768 moet "Get Click Joints Pro, $19" zonder scrollen zichtbaar zijn, zoals live nu. Bijvoorbeeld: beeld naast de h1 in twee kolommen op brede schermen, of de knoppen direct onder de h1 en het beeld daaronder, of het beeld kleiner (max-height rond 45vh).
- **S2 (site): geen dubbele kop.** Voor de site een versie van de render zonder kop en productkaartje (alleen het label Render), de h1 doet het woord.

## Kan (mag later)
- K1: kleine inzet met een gewricht in close-up op de cover (C3), ook de raad van de blinde test.
- K2: onderschrift: "Click Joints Pro 1.2.25" vervangen door alleen "Click Joints Pro" of de huidige versie.
- K3: op de cover het label Render een maat groter; op 320 px is het nog net leesbaar.
- K4: echte telefoon: nakijken of de poster van de demovideo verschijnt met preload none.

## Voor de hoofdchat
- Op eerlijkheid is er niets mis: Render-label, geen printclaim, geen AI, geen v1.3. Het beeld staat al als hoofdbeeld op Superhive en als cover 6 op Gumroad.
- Volgens de lat is het akkoord nee tot M1 is opgelost. Naar voren slepen op Gumroad is een keuze van de hoofdchat; mijn oordeel blijft nee op afwerking, niet op eerlijkheid.
- Site niet live zetten tot S1 en S2 zijn opgelost; dan nakeuring alleen op die punten (plus M1).

## Nakeuring (alleen S1, S2 en M1), 15 dec 2026, Daan
Wat ik keurde: dortus-site lokaal (diff van `click-joints/index.html` en `dortus.css`, nieuwe `click-joints/media/droom-hero-1600.webp` (69 KB), `-960.webp` (41 KB), `-1280.jpg` (93 KB)), eigen schermen met headless Chrome op 1366x768, 1024x768 en 1920x1080 (`daan15-nk-*.png` in de scratchpad), plus `hb15-v2-mob.png` van de maker. `commercie/filmpjes/recept/RECEPT.md` regels 69 en 134. Gumroad-cover ongewijzigd.

| # | Punt | Oordeel | Bewijs |
|---|---|---|---|
| S1 | Koopknop op een laptop in beeld | **Opgelost.** Op 1366x768 staat "Get Click Joints Pro, $19" op y ongeveer 450 (ook met ±120 px browserbalken nog in beeld), het beeld met label Render staat rechts helemaal in beeld. Op 1024x768 staat de knop op y ongeveer 437. Op telefoonbreedte blijft de volgorde h1, beeld, lead, knop; knop op y ongeveer 715. | daan15-nk-1366x768.png, daan15-nk-1024x768.png, hb15-v2-mob.png |
| S2 | Geen dubbele kop | **Opgelost.** De site-versie heeft geen kop en geen productkaartje, alleen het label Render linksonder. Alt-tekst klopt met het beeld. Onderschrift zonder versienummer (ook kan-punt K2 opgelost). | droom-hero-1280.jpg met Read bekeken |
| M1 | Facetten op vest en benen | **Geen moet meer, wordt kan.** De facetten zitten in de vorm die Pro aflevert (VRoid-kleding is low-poly; Weld plus Smooth by Angle hielp niet, CJ_SUBDIV=1 slaat de nek over). Een gladde render zou meer beloven dan Pro levert: dat botst met harde regel 5 ("beloof niet meer dan getest is") en met RECEPT.md regel 134. Ik had dit als beeldfout gerekend; het is een eigenschap van het product en dus eerlijk. Kan voor later: gladdere kleding in de add-on zelf (productwerk, niet beeldwerk). | RECEPT.md 69 en 134 |

Kleine opmerking (kan, geen moet): op 1366 breed is de figuur in het rechterbeeld klein (ongeveer 270 px hoog). Een uitsnede die iets dichter op de figuur zit zou de droom op de laptop sterker maken. Niet blokkerend.

### Deel C opnieuw
Mijn eerdere 7'en kwamen bijna helemaal door de facetten. Die zijn eerlijke output van het product, dus ik reken het beeld er niet meer op af. Naast JointLab, NB Figure Joints en Cut Flex is dit het enige eerste beeld dat de koper zijn eigen figuur laat zien, en Gemini zette het twee keer op plek 1.

**1. Gumroad-cover**
| Vraag | Cijfer | Waarom |
|---|---|---|
| Niveau van de beste in de winkel | 8 | Sfeer en doelgroep beter dan alle drie; Cut Flex blijft strakker van afwerking, maar dat is een gladde basisvorm, niet hetzelfde soort beeld. |
| Zou ik kopen of bekijken | 8 | Ja, dit is wat een VRoid-maker wil zien. |
| Thijs trots | 8 | Eerlijk (Render, geen printclaim) en de droom eerst, zoals hij vroeg. |
Akkoord: **ja**. Blinde test GESLAAGD (Gemini 1,0). Plan: deze cover als eerste en de loop-GIF als tweede, dan ziet de koper meteen daarna hoe het werkt (kan-punt K1, de inzet met een gewricht, blijft voor later).

**2. dortus.com-hero**
| Vraag | Cijfer | Waarom |
|---|---|---|
| Niveau van de beste in de winkel | 8 | Rustige twee kolommen, één kop, beeld zonder dubbele tekst. |
| Zou ik kopen of bekijken | 8 | Belofte, prijs, knop en droom in één scherm op een laptop. |
| Thijs trots | 8 | Droom eerst, en de Blender-video staat waar hij uitlegt (Quick Start). |
Akkoord: **ja**. Blinde test GESLAAGD (zelfde beeld, Gemini 1,0). Na live zetten met curl nakijken dat de drie nieuwe bestanden en dortus.css meegaan.

### Moet
Geen.

### Kan
- M1 wordt K5: gladdere kleding in de add-on zelf, daarna opnieuw renderen.
- K1 (inzet met een gewricht), K3 (label Render op de cover iets groter), K4 (poster op een echte telefoon) blijven staan.
- K6: op brede schermen een uitsnede dichter op de figuur.
