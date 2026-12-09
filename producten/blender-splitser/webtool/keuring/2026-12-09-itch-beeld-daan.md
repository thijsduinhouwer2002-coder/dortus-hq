# Keuring itch-beelden gratis STL Splitter (omslag en 4 schermen), wo 9 dec 2026, Daan
Wat ik keurde: `producten/blender-splitser/webtool/itch/itch-cover-630x500.png`, `itch-1-tool.png`, `itch-2-parts.png`, `itch-3-procard.png`, `itch-4-pro-preview.png` (alle met Read op vol formaat; de omslag ook verkleind tot 315x250 met PIL en naast BedSplit Lite, PrintForge Split & Pin en onze eigen Click Cuts op itch gelegd, alle drie met curl gehaald, GEZIEN 9 dec). Beweringen getoetst aan https://dortus.com/tools/split/ (curl, GEZIEN 9 dec) en aan de README in `example-sword-split.zip`.
Blinde test: GESLAAGD (`organisatie/blindtest/uitslag/split-webtool-itch-cover-2026-12-09-0104.md`, Gemini gem. plek 1,0; Mistral deed niet mee, HTTP 402). Beide rondes: "voeg een inzet met pen en gat toe".
Akkoord: nee

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | FREE: klopt, de live pagina zegt "Free" in kop en tekst; geen account of watermerk. | Feit | hoog | curl live pagina |
| A2 | "Numbered parts": klopt, delen in bouwvolgorde (piece_01 en verder), nummers in het 3D-beeld. Het zwaard op de omslag toont 1 tot 5. | Feit | hoog | live pagina "How it splits", README in de zip |
| A3 | "Pin holes and pins": klopt voor de tool ("pin holes on both sides of each cut that has room for one, the pins to print"), en voor dit zwaard ook: README zegt 2 pennen tussen 1 en 2 en 1 pen bij elke andere snede. Maar op de omslag zie je geen enkele pen of gat: de snijvlakken staan van opzij, de gaten zijn onzichtbaar. De bewering staat er, het bewijs niet. | Feit | hoog | crop van het zwaard op 2x vergroot bekeken |
| A4 | "STL, 3MF or OBJ": klopt (live pagina, ook als uitvoer: losse STL en één 3MF). | Feit | hoog | curl |
| A5 | "No install · file stays on your computer": klopt ("Your file never leaves your computer: all the cutting happens in this page"; draait in de browser, "no Blender needed"). | Feit | hoog | curl |
| A6 | Het zwaard rechts is dezelfde weergave als in `itch-2-parts.png` (zelfde kleuren, nummerrondjes, kruk 2 met pareerstang). Niet nagetekend. | Feit | hoog | naast elkaar bekeken |
| A7 | `itch-2-parts.png`: model 237 x 64 x 1030 mm op een bed van 256 mm, "5 numbered parts, all fit the bed": past (1030 / 5 ruim onder 252). Klopt met de zip. | Feit | hoog | README zip |
| A8 | `itch-4-pro-preview.png`: snijvlak 1-2 met gegraveerd "1-2" en twee pennen; README zegt 2 pennen tussen piece_01 en piece_02. Onderschrift "Preview of Split Pro: numbers engraved on both cut faces, parts laid flat. Get Split Pro to download these parts." hoort bij dit beeld en zegt duidelijk dat het Pro is. Geen samenvatting die er niet bij hoort. | Feit | hoog | README, beeld |
| A9 | `itch-3-procard.png`: tekening van vlak 1-2 met twee gaten op dezelfde plek als de pennen in de Pro-preview; $19 once klopt met de tekstkeuring (pro.js, Gumroad). | Feit | hoog | naast elkaar bekeken |
| A10 | `itch-1-tool.png`: linksboven in het lege 3D-vak staat een kapot-plaatje-icoon (grijs vierkantje met een sip gezichtje, op ongeveer x 493, y 295). Dat is een plaatje dat niet laadde. Een koper ziet een fout in het eerste scherm. | Feit | hoog | crop vergroot bekeken |
| A11 | `itch-4-pro-preview.png`: de pagina is half gescrold, de introzin staat half onder de kopbalk ("Drop in an STL..." afgesneden) en de schijf 1-2 loopt onderaan uit het vak. Slordig, niet misleidend. | Feit | hoog | beeld |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen AI-beeld: tekst uit HTML, zwaard is een uitsnede van de echte 3D-weergave, zwaard zelf gemaakt door Dortus (CC BY 4.0). Schermen zijn echte schermen van de live tool. | Feit (volgens opdracht, beeld past erbij) | hoog | 5 |
| B2 | Niets beweert dat wij printten: geen foto, geen "print tested", geen "it clicks". | Feit | hoog | 5 |
| B3 | Geen persoonsgegevens in beeld. | Feit | hoog | 2 |
| B4 | Botsing met Click Cuts op hetzelfde account: nee. Click Cuts is donker met een paard en "Blender add-on", deze is licht met FREE en een zwaard. Ze vallen naast elkaar uit elkaar, en de stijl verschilt genoeg dat niemand denkt dat het hetzelfde is. | Feit | hoog | naast elkaar op 315x250 |
| B5 | Pro-preview en Pro-kaart staan als schermafbeelding op een gratis pagina. Dat mag op itch, en het onderschrift zegt Pro. | Feit | hoog | |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Op 315x250 lees je FREE, "STL Splitter", de vraag en de drie punten goed; de onderste regel "No install · file stays on your computer" is klein maar leesbaar. Links werkt. | Geen actie. | klein |
| C2 | De rechterhelft is vooral lege grijze vlakte; het zwaard is een dun streepje van zo'n 80 px breed (40 px op de zoekkaart). Naast Click Cuts (paard groot in beeld, gekleurde delen, "12 parts, 48 pins") en PrintForge (twee delen met pennen ertussen, groot) oogt het mager. | Een inzet met een snijvlak met pen en gat (echte weergave van de gratis tool, zonder gegraveerde nummers want dat is Pro) in de lege ruimte rechts, of het zwaard schuin en groter. | midden |
| C3 | Het verhaal "pins" zie je niet; precies wat PrintForge wel laat zien. Beide Gemini-rondes vroegen erom. | Zie C2. | midden |
| C4 | Schermvolgorde: tool leeg, delen, Pro-kaart, Pro-preview. Het leeg scherm als eerste (itch-1) zegt weinig; delen eerst is sterker. | Volgorde 2, 4/3, 1 of 1 weglaten. | klein |
| C5 | `itch-2-parts.png` eindigt met een half afgesneden Pro-regel ("$19 ..."). | Iets hoger afsnijden. | klein |

## Deel C: is het goed genoeg?
Blinde test GESLAAGD (Gemini 1,0). Naast elkaar bekeken op 315x250 met [BedSplit Lite](https://img.itch.zone/aW1nLzMyODU5ODMzLmpwZw==/original/V0N%2FYM.jpg), [PrintForge Split & Pin](https://img.itch.zone/aW1nLzMyOTcyNTIzLnBuZw==/original/vSnYQB.png) en [Click Cuts](https://img.itch.zone/aW1nLzMzMjc3MjkwLnBuZw==/original/l%2Bxd7v.png).
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 7 | Duidelijker dan BedSplit Lite (wazig) en eerlijker in tekst dan PrintForge, maar PrintForge en onze eigen Click Cuts zien er als techniek mooier uit: groot product, pennen zichtbaar. Hier is de helft lege vlakte en een dun zwaard zonder zichtbare pen. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | Ja, FREE plus "in your browser" plus "no install" is precies wat een zoeker naar een gratis knipper wil; de blinde test zegt hetzelfde. |
| Zou Thijs er trots op zijn? | 7 | Schoon en eerlijk, maar naast Click Cuts op hetzelfde account oogt het als de zwakke broer; en een schermafbeelding met een kapot-plaatje-icoon (A10) laat je niet zien. |

## Moet (blokkeert akkoord)
1. Omslag: laat pen en gat zien. Zet in de lege ruimte rechts een inzet met een snijvlak van het voorbeeldzwaard (bijv. 1-2) met de twee pengaten of de pennen erin, uit de echte weergave van de gratis tool, zonder gegraveerd nummer (dat is Pro en hoort niet op de gratis omslag). Daarna blinde test opnieuw en een nakeuring door mij alleen op dit punt.
2. `itch-1-tool.png`: opnieuw maken zonder het kapot-plaatje-icoon linksboven in het 3D-vak (of dat scherm weglaten). Ter info voor de bouwer: het icoon staat waarschijnlijk ook op de live pagina, kijk wat daar niet laadt.

## Kan (mag later)
1. `itch-4-pro-preview.png`: scherm maken met de pagina netjes bovenaan of het 3D-vak alleen, zodat de introzin niet half onder de kopbalk staat en de schijf 1-2 helemaal in beeld is.
2. `itch-2-parts.png`: afsnijden boven de halve Pro-regel.
3. Volgorde schermen: delen eerst, leeg scherm laatst of weg.
4. Zwaard op de omslag schuin en groter, zodat het meer van de rechterhelft vult.

## Nakeuring (alleen moet 1 en 2), wo 9 dec 2026, Daan
Wat ik keurde: omslag r2 `itch-cover-630x500.png` (Read op vol formaat en verkleind tot 315x250), nieuwe `itch-1-tool.png`, `itch-2-parts.png`, `itch-4-pro-preview.png`, bron van de inzet `inset.html` en `insetrender.mjs`. Blinde test r2: GESLAAGD (`organisatie/blindtest/uitslag/split-webtool-itch-cover-2026-12-09-0119.md`, Gemini gem. plek 1,0; Mistral deed niet mee).
Akkoord: nee (één kleine tekstfout in de inzet, zie N3; daarna ja zonder nieuwe blinde test of nakeuring)

| # | Bevinding | Feit of vermoeden | Zekerheid |
|---|---|---|---|
| N1 | Moet 1 opgelost: rechtsonder een inzet met de bovenkant van piece_01, één gele pen in een gat en één leeg gat, zonder nummer. Op 315x250 zie je pen en gat nog duidelijk; de lege vlakte rechts is gevuld. | Feit | hoog |
| N2 | Eerlijkheid van de inzet: het is een three.js-weergave van `piece_01.stl` en een pen uit `pins_5mm_x2.stl` uit de echte gratis zip, niet de weergave van de tool zelf. De pen is met de hand in het gat gezet (`pin.position` in inset.html), zoals een koper hem erin steekt. Geen AI, geen print, geen Pro-nummer, en de vorm komt uit de echte uitvoer. Dat vind ik eerlijk: het toont wat je krijgt. Het onderschrift beweert niet dat het een scherm van de tool is. | Feit | hoog |
| N3 | Onderschrift "Pin holes on every cut" belooft meer dan de tool doet. De tool zegt zelf: pengaten "on both sides of each cut that has room for one", en "A face too thin for a 3 mm pin gets none ... you glue that cut flat" (live pagina, curl 9 dec). Voor dit zwaard klopt het, maar het onderschrift leest als een belofte voor elk model. Regel 5: beloof niet meer dan getest is. | Feit | hoog |
| N4 | De punt van de pareerstang (deel 2) raakt de linkerrand van de inzet. Klein, geen moet. | Feit | hoog |
| N5 | Moet 2 opgelost: `itch-1-tool.png` heeft geen kapot-plaatje-icoon meer; het 3D-vak is netjes leeg met de uitleg. | Feit | hoog |
| N6 | Kan-punten ook gedaan: `itch-2-parts.png` eindigt nu boven de Pro-regel ("Done."), `itch-4-pro-preview.png` toont alleen het toolvak met het onderschrift "Preview of Split Pro ...", geen halve introzin meer. De schijf loopt onderaan nog iets uit het vak; mag. | Feit | hoog |

| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 | Naast PrintForge en Click Cuts nu ook pen en gat in beeld, en de ruimte is gevuld. PrintForge blijft gladder van stijl (Gemini ronde 2 zegt hetzelfde), maar ons beeld vertelt meer: gratis, browser, delen, pennen. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | Ja, alles wat een zoeker wil weten staat erin. |
| Zou Thijs er trots op zijn? | 8 | Ja, mits het onderschrift eerlijk is (N3). |

### Moet (blokkeert akkoord)
1. N3: verander het onderschrift van de inzet in iets wat altijd klopt, bijvoorbeeld "Pin holes and pins included" of "Real pin and hole, free output". Daarna is het akkoord ja; de maker controleert het nieuwe beeld zelf met Read (tekst past, niet afgesneden). Geen nieuwe blinde test nodig, het beeld verandert niet.

### Kan
1. N4: inzet een paar pixels naar rechts of de stang niet laten raken.
