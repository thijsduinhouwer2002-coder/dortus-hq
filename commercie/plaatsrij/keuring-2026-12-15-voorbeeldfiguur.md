# Keuring voorbeeldfiguur AvatarSample_G, ma 14 dec 2026, aparte keurder-agent
Wat ik keurde: `commercie/plaatsrij/2026-12-15-voorbeeldfiguur.md` (commit 3cc7b6149), de 4 beelden in `ontwerp/voorbeeldfiguur/beelden/`, release `voorbeeldfiguur-G` (lijst, README, uitslag.json, render_kit_figuur.json en exploded.jpg met curl gelezen), `organisatie/blindtest/sets/voorbeeldfiguur-hoofd.json`. Vergeleken met de gekeurde D-kaart `2026-12-10-printplatforms.md` en de hoofdbeelden van Iron Man MK3 (225299) en Omega-Man (638093), met Read bekeken.
Akkoord: **nee** (de tekst klopt; het hoofdbeeld heeft geen blinde test en haalt de lat van deel C niet)

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Cijfers kloppen met `uitslag.json` en de README: 9 delen, 8 gewrichten; ellebogen en knieën scharnier 0 tot 135°, heupen scharnier 0 tot 56°, schouders kogel ±20°; nek overgeslagen, hoofd vast aan de torso; speling 0,20 mm; fit test 20 STL's, 0,10 tot 0,30 mm. | feit | hoog | curl uitslag.json en README, 14 dec |
| A2 | Release bevat alle bestanden uit deel 3 (9 STL, fit_test.zip, de hele zip, README, exploded.jpg). De 3MF staat zoals gezegd niet in de release. | feit | hoog | expanded_assets met curl |
| A3 | Kaart deel 3 zegt "dijen samen: nee"; in uitslag.json staat `"dijen_samen": null`. Komt op hetzelfde neer, wel even exact schrijven. | feit | hoog | uitslag.json |
| A4 | `AvatarSample_G_render_kit_figuur.json` in de openbare G-release zegt `"figuur": "AvatarSample_D (...)"`: een verkeerd label (overgenomen uit het D-script). De poshoeken zelf (115, 74, 47, 31) kloppen met de kaart. | feit | hoog | curl render_kit_figuur.json |
| A5 | Links werken: dortus.com/avatar/, /click-joints/prints/ en /click-joints/feedback/ geven 200. De belofte "send a photo (even just of the Fit test strip) and get a free Click Joints Pro code" staat echt op /prints/ ("One photo of it gets you a free Pro code right away"). | feit | hoog | curl 14 dec |
| A6 | De tekst noemt "Print the Fit test strip first" twee keer kort na elkaar (alinea 2 en stap 1). Niet fout, wel dubbel. | feit | hoog | beschrijving deel 6 |
| A7 | In het geposeerde beeld zie je de heup (31°) en de knie (47°) bijna niet: de jurk dekt de heup en het been staat recht naar voren. Het beeld bewijst dus vooral de ellebogen. | vermoeden (op het oog) | midden | render van opzij of een pose met een duidelijk gebogen knie |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Nergens "klikt", nergens dat wij printten; "We did not print this figure ourselves. The pictures are renders in Blender, not photos of a print." staat erin. "not print tested" komt niet voor. | feit | hoog | regel 5 |
| B2 | Licentie juist: CC0 via opengameart met link; "early VRoid Studio alpha ... not the same as the sample with that name in VRoid Studio today". Nergens "the sample avatar from VRoid Studio". opengameart-pagina met curl nagekeken (CC0 en "unrelated to the samples with the same names" staan er). | feit | hoog | regel 5 |
| B3 | Geen AI-beeld: alle vier beelden zijn renders van de echte delen; geen AI in titel of tekst; AI-vakje eerlijk ja. | feit | hoog | regel 5 |
| B4 | Elk beeld draagt "Rendered in Blender, not a photo of a print. Free VRoid sample avatar (CC0)." Maar de regel is heel klein en grijs op paars: op Printables-tegelgrootte niet te lezen. Zelfde keuze als de gekeurde D-beelden, dus geen blokkade, wel beter maken. | feit | hoog | regel 5 (render duidelijk als render) |
| B5 | Printadvies "Settings we suggest" is geen meting; de kaart zegt dat eerlijk (deel 7), en "we did not print" staat in de tekst. Geen printtijd of grammen verzonnen. | feit | hoog | regel 5 |
| B6 | Eigen utm_source per platform (printables, thangs, cults3d, makerworld), medium free-figure, campaign voorbeeldfiguur, op beide links. | feit | hoog | meten |
| B7 | MakerWorld goed tegengehouden tot 3 echte printfoto's; regel met bron genoemd. Accounts: alle vier bestaan (Printables, Thangs, Cults3D, MakerWorld). | feit | hoog | regel 5, deel 5 kaart |
| B8 | Geen mailadressen, telefoon of adres in de kaart. Wel de Thangs-gebruikersnaam en een lokaal pad met de Windows-gebruikersnaam; beide geen persoonsgegevens in de zin van regel 2 (de gebruikersnaam is openbaar op Thangs). | feit | hoog | regel 2 |
| B9 | **Geen uitslag van de blinde test.** De set `voorbeeldfiguur-hoofd.json` staat er (3 goede concurrenten), maar in `organisatie/blindtest/uitslag/` (lokaal en op origin/main) is niets voor deze set, en hij staat niet in de wachtrij. Zonder GESLAAGD is het akkoord altijd nee. | feit | hoog | skill keuren, deel C; blindtest/LEESMIJ.md |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | De pose is stijf: rechte benen, beide onderarmen recht vooruit met hangende handjes ("zombie-armen"). Iron Man en Omega-Man tonen een stoere of handen-op-de-heupen-pose. Een printer ziet niet dat dit iets kan. | Eén arm omhoog of in de zij, één knie duidelijk gebogen (binnen 135°), hoofd van de camera iets gedraaid; camera iets lager en meer van opzij zodat de knie leest. | midden |
| C2 | Gewrichten bijna onzichtbaar in het hoofdbeeld: alleen de gouden schouderkogels. Bij Omega-Man zijn de gekleurde gewrichten juist het beeld. | Een klein uitsnede-beeld (inzet) van één scharnier en één kogel, groot en in goud. | midden |
| C3 | Hoekige, lage-poly look: facetten in jurk en mouwen, rafelige haarplukken in de paardenstaart. Leest als "game-asset", niet als printbaar speelgoed. | Smooth shading in de render (alleen beeld, de STL blijft eerlijk); of een effen grijs/wit "printkleur"-render als tweede beeld, dat ook laat zien hoe een print eruitziet. | klein tot midden |
| C4 | Het beeld is in kleur van de textuur; een print is één kleur. Wie dat niet weet, verwacht een kleurige figuur. | In de tekst één zin: "Prints in one colour; the colours in the pictures come from the avatar's texture." en/of een effen-render (zie C3). | klein |
| C5 | Losse delen links in het hoofdbeeld: de onderarmen met de platte, oranje snijvlakken en wijzende vingertjes lijken op "snoeppapiertjes", en de dijen zitten nog onder de jurk zodat je de heup niet ziet. | Delen verder uit elkaar, dijen onder de rok vandaan, iets schuiner zodat je de tong en gleuf ziet. | midden |
| C6 | `exploded.jpg` uit de release (beeld 4): delen nauwelijks uit elkaar (benen en knieën plakken), en kleuren herhalen (torso en één scheen allebei groen), zodat je de 9 delen niet telt. | Voor de winkel beeld 3 gebruiken en exploded.jpg weglaten, of opnieuw met meer afstand en 9 verschillende kleuren. | klein |
| C7 | Onderregel ("Rendered in Blender ...") is te klein en te zwak (zie B4). | Groter en lichter, bijvoorbeeld een kleine pil linksonder. | klein |
| C8 | Titel noemt "Sample Avatar G": voor een printer betekent "G" niets. | Kan blijven voor de vindbaarheid op "vroid"; eventueel "VRoid Anime Girl Poseable Action Figure ..." met G pas in de tekst. | klein |

## Deel C: is het goed genoeg?
Blinde test: **geen uitslag** (set staat klaar, nooit gedraaid of nog niet binnen). Daarom akkoord nee, los van de cijfers.
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 5 | Naast Iron Man MK3 (https://www.printables.com/model/225299, echte foto, drie figuren in actie, gewrichten zichtbaar) en Omega-Man (https://www.printables.com/model/638093, foto, gouden gewrichten zijn het beeld) oogt ons hoofdbeeld als een stijve game-render: rechte benen, zombie-armen, hoekig net, gewrichten verstopt. Netjes opgemaakt, kop leesbaar, maar het "dit kan ik poseren" ontbreekt. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 5 | Een anime-fan klikt misschien op "free" en het meisje; een printer die beweegbare figuren zoekt ziet geen enkel gebogen gewricht en geen print. |
| Zou Thijs er trots op zijn? | 6 | De tekst is eerlijk en goed; het beeld is "techniek, geen droom": geen pose die iets vertelt. |

## Moet (blokkeert akkoord)
1. **Blinde test draaien** op `organisatie/blindtest/sets/voorbeeldfiguur-hoofd.json` en GESLAAGD halen (plek 2 of beter), daarna Daan laten kijken. Zonder uitslag geen plaatsing.
2. **Hoofdbeeld met een echte pose** (C1, C2, A7): minstens één duidelijk gebogen knie en één arm die iets anders doet dan de andere, camera zo dat je de gebogen gewrichten ziet, plus een inzet of uitsnede met een gouden scharnier en kogel. Alles binnen het gemeten bereik, zoals nu. Dan opnieuw de blinde test.
3. **Render-regel leesbaar** op tegelgrootte (B4, C7): groter en lichter, zodat "Rendered in Blender, not a photo of a print" ook in het overzicht te lezen is.

## Kan (mag later)
- In de beschrijving één zin dat een print één kleur is (C4); eventueel een effen-render als extra beeld (C3).
- Smooth shading in de render om de facetten weg te halen (C3).
- `exploded.jpg` uit de beeldenlijst laten of opnieuw met meer afstand en 9 kleuren (C6).
- Losse delen in het hoofdbeeld verder uit elkaar, dijen onder de jurk vandaan (C5).
- `render_kit_figuur.json` in de release: label "AvatarSample_D" verbeteren naar G (A4).
- Kaart deel 3: "dijen samen: nee" exact als `null` (A3).
- Dubbele "Print the Fit test strip first" in de beschrijving inkorten (A6).

Tekst, cijfers, licentie, utm en de MakerWorld-regel zijn goed: na de moet-punten hoef ik alleen de beelden en de uitslag van de blinde test na te keuren.

## Nakeuring alleen de moet-punten, ma 14 dec 2026, dezelfde aparte keurder
Wat ik keurde: origin/main 5f5176ba5, het nieuwe `AvatarSample_G-hoofd-1600x1200.jpg` (met Read bekeken), `organisatie/blindtest/uitslag/voorbeeldfiguur-hoofd-2026-12-14-1619.md`, de beschrijving in de kaart.
Akkoord: **nee, voorlopig** (één moet-punt open: de uitslag van de blinde test voor dít beeld)

| Moet | Stand | Feit of vermoeden | Zekerheid |
|---|---|---|---|
| 1. Blinde test GESLAAGD | **Open.** De uitslag van 16:19 (GESLAAGD, Gemini 1,5) gaat over het beeld uit de eerste ronde (`?r=1`, de stijve pose), niet over het nieuwe beeld. Mistral deed niet mee (HTTP 402). Voor het nieuwe beeld (`?r=3`) staat er nog geen uitslag op origin/main. Daan moet daarna ook nog kijken. | feit | hoog |
| 2. Hoofdbeeld met echte pose | **Opgelost.** Eén been naar achter opgetild met een duidelijk gebogen knie, één onderarm voor de borst en de andere arm gestrekt, figuur gedraaid. De uitvergroting "Ball joint and hinge, up close" toont een gouden kogel op de torso en de tong en gleuf van een elleboog. Een printer ziet nu wat er beweegt. | feit | hoog |
| 3. Render-regel leesbaar | **Opgelost.** "Render in Blender, not a photo of a print. Free VRoid sample avatar, CC0." staat groot, wit en vet op een donkere balk onderaan. Op tegelgrootte te lezen. | feit | hoog |
| (Kan) zin over één kleur | **Opgelost** in de beschrijving: "The colours come from the avatar's texture; your print will be the colour of your filament, or paint it." | feit | hoog |

Nieuwe kleine dingen (kan, blokkeert niet):
- De uitvergroting snijdt het hoofd en een stuk borst raar af. Een uitsnede met alleen de schouder en de elleboog oogt rustiger.
- De figuur staat in de render op één been. Dat mag binnen het gemeten bereik, maar of een print zo blijft staan weten we niet. Nergens beweren dat hij zo staat; nu doet de tekst dat ook niet.
- Het net blijft hoekig (facetten in de jurk en mouwen, rafelig haar). Met smooth shading in de render verdwijnt dat meteen. Dat is de kleinste stap naar een 8 op de eerste vraag.

### Deel C opnieuw (nieuwe hoofdbeeld naast Iron Man MK3 en Omega-Man)
| Vraag | Cijfer | Waarom |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 7 | Veel beter dan ronde 1: een pose die beweging toont en gewrichten in beeld. Het blijft een render met een hoekig net naast echte foto's van geprinte figuren. Zonder printfoto haal je hier hooguit een 8, en dan alleen met smooth shading. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | Als anime- of VRoid-fan open ik dit: gratis, lief figuurtje, je ziet meteen dat het beweegt en hoe de gewrichten eruitzien. |
| Zou Thijs er trots op zijn? | 8 | Eerlijk, helder opgemaakt, de droom (figuur op je bureau die je poseert) is nu te zien. |

Elk cijfer onder 8 betekent volgens het formulier nee. Twee dingen tot akkoord ja:
1. De uitslag van de blinde test voor `?r=3` is GESLAAGD (plek 2 of beter), en Daan heeft gekeken.
2. De eerste vraag komt op een 8. De kleinste route: smooth shading in de render, daarna dezelfde opmaak. Lukt dat niet, dan beslist de hoofdchat of een 7 genoeg is voor een gratis model zonder printfoto. Een echte printfoto, net als voor MakerWorld, tilt hem vanzelf over de lat.

Tekst, cijfers, licentie, utm en de MakerWorld-regel blijven goed. Daar hoeft niemand meer naar te kijken.

## Laatste nakeuring alleen de open punten, ma 14 dec 2026, dezelfde aparte keurder
Wat ik keurde: het hoofdbeeld van ronde 4 op origin/main (met Read bekeken), de kaart (deel 5 en Keuring), `organisatie/blindtest/wachtrij.txt` en `uitslag/`.
Akkoord: **nee tot de blinde test binnen is; deel C is nu wel goed genoeg.** Wordt vanzelf ja zodra de uitslag voor dit beeld GESLAAGD is en Daan heeft gekeken. Hoeft niet nog eens langs mij.

| Punt | Stand | Feit of vermoeden | Zekerheid |
|---|---|---|---|
| Blinde test voor het nieuwe beeld | **Open.** Op origin/main staat alleen de uitslag van ronde 1 (?r=1). `voorbeeldfiguur-hoofd` staat in `wachtrij.txt`; er is nog geen uitslag voor r3 of r4. | feit | hoog |
| Uitvergroting | **Opgelost.** Nu alleen de elleboog (tong, gleuf, goud) en de schouderkogel; het hoofd wordt niet meer raar afgesneden. Rustig en leesbaar. | feit | hoog |
| Hoekig net | **Is de echte vorm.** Smooth shading verandert bijna niets (de bouwer heeft het gemeten). Het hoekige komt van de platte vlakken in de VRoid-kleding, en die zitten zo in de STL. Een gladder beeld zou meer beloven dan er geprint wordt (regel 5). Ik reken het daarom niet meer als beeldfout. | feit (meting van de bouwer, niet zelf nagemeten); beeld zelf bekeken | midden tot hoog |
| MakerWorld | Staat niet meer als platform op de kaart. Wel een zin waarom (3 echte printfoto's verplicht) en dat het pas op een aparte kaart komt. Goed. | feit | hoog |

### Deel C, ronde 4
| Vraag | Cijfer | Waarom |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 | Heldere opmaak, een pose die beweging laat zien (gebogen knie, armen verschillend), gewrichten groot in beeld, eerlijke render-regel. Naast Iron Man MK3 en Omega-Man ontbreekt alleen de echte printfoto, en die kan geen render inhalen. De hoekjes zijn de echte vorm; mooier maken zou oneerlijk zijn. Binnen wat eerlijk kan, haalt het de lat. Een 9 of hoger kan pas met een echte printfoto. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | Als anime- of VRoid-fan open ik dit meteen: gratis, en je ziet dat het beweegt. |
| Zou Thijs er trots op zijn? | 8 | De droom (een figuur die je poseert) staat voorop, en het beeld is eerlijk. |

## Moet (blokkeert akkoord)
1. Blinde test voor het nieuwe beeld GESLAAGD (plek 2 of beter), daarna een blik van Daan. Zakt het: terug naar de bouwer met "Over ons" en "Beter maken" uit de uitslag.

## Kan
- Zodra een maker een printfoto stuurt (met toestemming): die als eerste beeld. Dat is de enige stap van 8 naar hoger.

## Daan, 14 dec 17:29
Wat ik keurde: `ontwerp/voorbeeldfiguur/beelden/AvatarSample_G-hoofd-1600x1200.jpg` (met Read bekeken, groot en verkleind naar 400x300), de drie andere beelden in die map naast elkaar, de kaart (deel 8) en de uitslag van de blinde test (r5, GESLAAGD, Gemini 1,0). Naast het tegeltje gelegd: de vijf best scorende poseerbare figuren op Printables uit `searchPrints2` "poseable action figure" (met curl): Iron Man MK3 (225299), Substratum Protobody Girl (962949), Omega-Man (638093), Dragon Kit Card Dummy 13 (1382566), FNAF The Mimic (1521009). Thangs gaf met curl alleen een Cloudflare-scherm, dus daar geen vergelijking (GEZIEN).
Akkoord: **ja**

| Vraag | Cijfer | Waarom |
|---|---|---|
| Leesbaar als klein tegeltje | 8 | Op 400x300 lees je de kop, de pil "9 parts, 8 joints, 30 cm" en het bijschrift van de uitvergroting. De figuur is groot, licht op donker, en springt eruit tussen vijf foto's met donkere of drukke achtergronden. De onderregel is op tegelgrootte klein maar nog te lezen. |
| Droom in één oogopslag | 8 | Je ziet meteen: een anime-figuur die je kunt poseren (gebogen knie, armen verschillend), plus de delen en een echt gewricht. Dat is precies wat de anime-printer zoekt. Wat ontbreekt is "van je eigen personage": dat staat niet op het beeld, alleen in de tekst ("Made with Click Joints Pro"). Voor het hoofdbeeld van een gratis model is dat goed zo; een reclameregel erop zou afleiden. De concurrenten winnen op echte printfoto's en meerdere poses (Substratum), niet op helderheid. |
| Eerlijkheid | 9 | "Render in Blender, not a photo of a print. Free VRoid sample avatar, CC0." staat groot en licht onderaan op alle vier beelden. Geen tekst die zegt dat het geprint, getest of stevig is. 9 parts, 8 joints en 30 cm kloppen met de kaart. Geen merk of beeld van anderen: VRoid staat er alleen als eerlijke bron van de CC0-avatar. Eén puntje: de kleuren komen van de textuur, een print is één kleur; dat staat in de beschrijving, niet op het beeld. |

De vier beelden horen bij elkaar: zelfde paarse achtergrond, letter, onderregel en figuur.

Kan (blokkeert niet):
- Een vijfde beeld achteraan: "Turn your own VRoid avatar into a poseable figure" met de link naar Click Joints in de tekst. Daar zit de trechter, niet in het hoofdbeeld.
- Zodra een maker een printfoto stuurt (met toestemming): die vooraan. Alle vijf concurrenten tonen echte prints; dat is de enige stap naar hoger.
