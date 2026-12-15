# Keuring Gumroad Click Joints Pro thumbnail, profielbanner en avatar, 15 dec 2026, Daan
Wat ik keurde: `commercie/plaatsrij/2026-12-15-gumroad-thumbnail-profiel/` (thumbnail-1200x1200.jpg, thumbnail-600x600.jpg, toets-thumbnail-200.png, banner-1920x800.jpg, toets-banner-576.png, avatar-1024.png, toets-avatar-64-cirkel.png, maak.py), naast de goedgekeurde cover `commercie/plaatsrij/2026-12-15-gumroad-hoofdbeeld/gumroad-cover-1280x720.jpg` en het naastbeeld op 200 px (huidig oud, nieuw, Cleave, CatPin, SlicerJoint Pro). Alles met de Read-tool bekeken; zelf extra toetsen gemaakt (thumbnail 120 px, uitsnede hoofd en tekst op 1200, banner op 360 px breed, uitsnede tekst en kopje banner).

**Akkoord thumbnail: ja, onder voorbehoud van GESLAAGD in de blinde test** (set `organisatie/blindtest/sets/click-joints-pro-gumroad-thumbnail-droom.json`). Zonder GESLAAGD: nee.
**Akkoord profielbanner: ja.**
**Akkoord avatar: ja.**

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Thumbnail is het droombeeld uit de cover: zelfde render, figuur op het bureau met snijmat, kopje en toetsenbord. Figuur beslaat ongeveer 85% van de hoogte (hoofd y≈90, schoenen y≈1130 op 1200). | feit | hoog | bekeken op 1200 en 200 |
| A2 | Tekst is precies de gekozen 4+3 woorden "Your avatar. / In your hand.", wit en geel, zelfde letter en rand als de cover. | feit | hoog | bekeken |
| A3 | Tekst raakt hoofd en haar niet. "hand." eindigt rond x≈560, het haar begint rond x≈595 op die hoogte: ongeveer 35 px lucht op 1200, op 200 px nog zo'n 6 px. Krap maar vrij. | feit | hoog | uitsnede hoofd op 1200 |
| A4 | "Render" staat linksonder in een donker vak en is leesbaar op 200 px en ook nog op 120 px. | feit | hoog | toets-thumbnail-200.png en eigen toets 120 px |
| A5 | Scherpte: de uitsnede is 870 px vergroot naar 1200 (factor 1,38). Op 200 en 600 px scherp genoeg. Op 1200 zie je dat het gezicht zacht is, met een paar lichte strepen en losse pixels rechts naast het gezicht en in de haarrand, en blokkerige vlakken in het vest (platte schaduw van het model). Dat zat al in de render van de goedgekeurde cover; op thumbnailmaat valt het niet op. | feit | hoog | uitsnede hoofd op 1200 |
| A6 | Banner 1920x800: hele figuur rechts, links "Blender add-ons for / 3D printing / your characters", label Render linksonder. Tekst raakt het kopje niet ("characters" eindigt net links van de rand van het kopje, ongeveer 20 px vrij op 1920). | feit | hoog | uitsnede kopje |
| A7 | Banner op een telefoon (360 px breed): koptekst blijft leesbaar (regels ongeveer 13 tot 18 px hoog), figuur herkenbaar. "Render" is daar zo'n 6 px letter: als vak zichtbaar, het woord nog net te lezen als je kijkt. Grens. | feit | midden | eigen toets op 360 px; echte telefoon zou het bevestigen |
| A8 | Avatar: deur-D in paars en goud op donker. Als cirkel op 64 px herkenbaar als D met open deur, niets valt buiten de cirkel. 1024x1024, ruim boven de 400x400 die Gumroad aanraadt. | feit | hoog | toets-avatar-64-cirkel.png |
| A9 | De thumbnail noemt de productnaam en wat het doet niet meer (de oude wel: "Turn your rig into a poseable 3D print"). Gumroad zet de naam onder de kaart, dus dat is gedekt; wat het doet blijkt pas uit titel en cover. | feit (beeld), vermoeden (effect) | midden | blinde test zegt of mensen het product snappen |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen AI-beeld: Blender-render van de VRoid-voorbeeldavatar (CC0) uit Pro 1.2.25, volgens maak.py en de opdracht. Niets in het beeld wijst op iets anders. | feit (beeld), bron volgens opdracht | hoog | regel 5 |
| B2 | Label "Render" op alle drie de beelden met figuur (thumbnail en banner); de avatar is een logo. | feit | hoog | regel 5 |
| B3 | Geen bewering dat wij printten of dat het klikt. "In your hand." is de droom (wat de koper krijgt als hij print), niet een claim over ons; met het label Render eerlijk. Zelfde zin als de goedgekeurde cover. | feit | hoog | regel 5 |
| B4 | "Blender add-ons" (meervoud) klopt: in de winkel staan Click Joints gratis en Pro, plus Split Pro en Click Cuts die live blijven. | feit | midden | regel 5 |
| B5 | Geen persoonsgegevens; de bestanden hebben geen EXIF of andere metadata (nagekeken met PIL). | feit | hoog | regel 2 |
| B6 | Geen AI in de tekst, geen gedachtestreepjes. | feit | hoog | regel 5, 8 |

## Deel C: zou een koper het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | In het rijtje op 200 px is het nieuwe beeld het enige dat eruitziet als een echt ding op een echt bureau. Dat is anders dan Cleave (felle kleuren op zwart) en CatPin (cartoonlogo), en daardoor juist opvallend. Maar het is ook het rustigste en donkerste van de vijf; de oude oranje sprong harder. | Iets meer licht of contrast op de figuur zelf (niet op de achtergrond) laat haar beter loskomen van het bureau. | klein |
| C2 | De gewrichten zijn op 200 px nauwelijks te zien (alleen de zwarte ringen bij de knieën). Wie Click Joints niet kent, ziet een figuurtje, geen gewrichten. | Later, als er een beeld met een gebogen knie of arm is: dat in de thumbnail. | midden |
| C3 | Banner leest in één oogopslag: wat (Blender add-ons), waarvoor (3D printen), voor wie (jouw personages). Goed. | geen | |
| C4 | Avatar is warm en duidelijk, past bij de gele tekst van thumbnail en banner. | geen | |

## Deel C: is het goed genoeg?
Vergeleken met de beste in het rijtje: Cleave (https://v4ss3ur.gumroad.com/l/cleave, 5 ratings) en CatPin (https://alexsokol.gumroad.com/l/catpin, 87 ratings), beide op 200 px naast elkaar bekeken in naast.png.

Thumbnail
| Vraag | Cijfer | Waarom |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 | Echter en warmer dan Cleave, figuur groot, korte tekst, schoon op 200 px. Minder knal dan Cleave op zwart, en het gezicht is op volle maat zacht. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | "Your avatar. In your hand." met een figuur die ik zo op mijn bureau zie staan: ik klik. Dat het om gewrichten gaat zie je niet. |
| Zou Thijs er trots op zijn? | 8 | Zelfde droom als de cover, één lijn in de winkel. |

Profielbanner
| Vraag | Cijfer | Waarom |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 | Rustig, duidelijk, zelfde stijl als de cover. Concurrenten hebben op Gumroad geen banner; dit tilt het profiel boven de kale lijst. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | De zin zegt meteen voor wie de winkel is. |
| Zou Thijs er trots op zijn? | 8 | Ja; alleen het label is klein op een telefoon. |

Avatar
| Vraag | Cijfer | Waarom |
|---|---|---|
| Ziet het er top uit? | 8 | Strak merkteken, herkenbaar op 64 px. |
| Zou ik het zelf bekijken? | 8 | |
| Zou Thijs er trots op zijn? | 8 | Het is zijn eigen merk. |

## Moet (blokkeert akkoord)
1. Thumbnail pas plaatsen na uitslag GESLAAGD in de blinde test (`organisatie/blindtest/sets/click-joints-pro-gumroad-thumbnail-droom.json`). Zonder die uitslag is het akkoord voor de thumbnail nee.

## Kan (mag later)
1. Banner: label "Render" groter (bijv. 48 in plaats van 34 px op 1920), zodat het ook op een telefoon van 360 px goed te lezen is.
2. Thumbnail: iets meer lucht tussen "hand." en het haar (tekst 20 tot 30 px naar links of kleiner), nu ongeveer 35 px op 1200.
3. Thumbnail: figuur iets lichter of met meer contrast laten loskomen van het bureau, zodat ze in het Discover-raster harder springt.
4. Zodra er een render is met een gebogen knie of elleboog: die als thumbnail proberen, zodat je ook op 200 px ziet dat het om gewrichten gaat.
5. Gezicht van de render op volle maat: de lichte strepen en losse pixels rechts van het gezicht weg bij een volgende render (op thumbnailmaat onzichtbaar).
