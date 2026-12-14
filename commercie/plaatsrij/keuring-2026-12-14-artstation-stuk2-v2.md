# Keuring ArtStation stuk 2, tegel v2 (VRoid-personage), 14 dec 2026, aparte keurder (Claude)
Wat ik keurde: `commercie/plaatsrij/artstation-2026-12-14/stuk2-tegel-v2-1200.jpg` (1200x1200), naast de oude `stuk2-tegel-1200.jpg`, `stuk1-tegel-1200.jpg` en twee concurrenten (Cut Flex en NB Figure Joints, Superhive, curl 14 dec, bekeken met Read). Ook bekeken: uitsneden van elleboog, hoofd en onderrand, en de tegel verkleind tot 240x240 (rastermaat).
Akkoord: nee

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | De jury wilde een gestileerd anime-personage in plaats van de ledenpop. Dat is er: VRoid-meisje met strik, vest, haarspeld. Richting klopt. | feit (gezien) | hoog | blinde test `artstation-stuk2-v2` |
| A2 | Alles op het beeld kan de gratis versie: soort Pin bestaat in gratis (`eigenschappen.py` r38 "Pin"), Make watertight (`gesloten.py` r290), Exploded view (`eigenschappen.py` r55), passingmateriaal "Good fit" (`kleur.py` r13). Eén gewricht, geen hele figuur uit de rig. extensions.blender.org toont versie 0.1.11 (curl 14 dec). | feit | hoog | de .blend of een screenshot van het paneel met de melding "Joint placed. Good fit." (niet gezien, alleen het woord van de bouwer) |
| A3 | Het gewricht zelf is goed leesbaar op ware grootte: groene kraag, schijf, pen, tweede kraag; het kleine gat van Exploded view is te zien. Op 240x240 is het een groen bandje van een paar pixels; het label "Elbow: Good fit" is nog net leesbaar. | feit (gezien) | hoog | |
| A4 | Het haar is wit/lichtgrijs. Dezelfde avatar (zelfde strik, vest, haarspeld) heeft op stuk 1 donkerblauw haar, en op de droombeelden ook. Twee tegels naast elkaar in hetzelfde profiel tonen dus één personage in twee haarkleuren. Waarschijnlijk is de grijze haartextuur overgenomen zonder de kleurfactor van het VRoid-materiaal. | verschil feit, oorzaak vermoeden | hoog (verschil), midden (oorzaak) | de MToon-kleur van het haarmateriaal in AvatarSample_D naast de gebruikte kleur leggen |
| A5 | De kleuroverdracht geeft zichtbare fouten: blokjes en zwarte vlekken in de pony, losse haarslierten, korrelige ogen (pixels), vlakke facetten als dambordpatroon op het vest, rafelrand aan de rechterkant van de romp. Het oogt als een kapotte texture, niet als een nette render. | feit (gezien, uitsnede hoofd en onder) | hoog | |
| A6 | Bovenarm komt uit een mouw met een zichtbaar plat beige snijvlak binnenin; de mouw lijkt een losse buis. | feit (gezien) | midden | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen claim dat wij printten of dat het klikt. "Good fit" is de naam van de passingstatus in de add-on, geen bewering over een print. Label "Render" staat erop. | feit | hoog | regel 5 |
| B2 | Geen AI-beeld, geen echte persoon: VRoid-voorbeeldavatar (CC0 volgens bouwer, niet zelf nagegaan), render uit Blender. | feit / licentie vermoeden | hoog / midden | regel 5 |
| B3 | Nep-rok: de uitsnede stopt op de heup. Onderaan staat een geribde band; dat is de geribde zoom van het vest (smalle ribbels, zelfde grijs als het vest), geen rokplooien en geen donkerblauwe rokkleur op romp of dij. Geen nep-rok gezien. | vermoeden | midden | nep-rok-check 12 dec |
| B4 | Kleuroverdracht als "Render": eerlijk in principe (het zijn de eigen kleuren van de avatar, de add-on maakt geen kleuren). Maar wie de gratis versie pakt, krijgt na Make watertight een kleurloze kopie; het beeld suggereert dat de kleuren meekomen. En door A4 klopt de haarkleur niet met het personage. Met een witte haarkleur die niet bestaat is het niet meer "de avatar zoals hij is". | vermoeden | midden | regel 5 "beloof niet meer dan getest is" |
| B5 | Blinde test v2 loopt apart (set `organisatie/blindtest/sets/artstation-stuk2-v2.json`), uitslag nog niet gezien. Zonder GESLAAGD is akkoord altijd nee. | feit | hoog | skill keuren |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Eerste blik op het gezicht: de pony met zwarte gaten en pixelogen voelt goedkoop. Een character artist kijkt juist daar eerst. | kleuren goed overnemen (haarkleur met factor, hogere dichtheid of per hoekpunt/bake in plaats van per vlak), of het hoofd niet scherp in beeld | midden |
| C2 | Het personage staat links met de rechterarm afgesneden; rechtsboven is een groot leeg donker vlak. Het gewricht, het eigenlijke onderwerp, is klein. | dichter op elleboog en gezicht (bijv. schouder tot hand, gezicht in de hoek), gewricht groter | klein |
| C3 | Het verschil tussen "dicht" en "gat" (Exploded view) zie je alleen als je het weet. Cut Flex toont het mechaniek groot en duidelijk. | iets meer Exploded, of een tweede kleine inzet met het gat | klein |
| C4 | Naast stuk 1 (zelfde meisje, donker haar, op de snijmat) ziet dit eruit als een slechtere versie van hetzelfde personage. | zelfde haarkleur als stuk 1, of bewust een ander VRoid-voorbeeld | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 5 | [Cut Flex](https://assets.superhivemarket.com/store/productimage/1361086/image/xlarge-6a03fd998dafc569e4434b2e3a7636e4.png): strak, egaal materiaal, mechaniek groot in beeld. [NB Figure Joints](https://assets.superhivemarket.com/store/productimage/1402677/image/xlarge-3ed65939fcb82b756c3c2413b9e48521.png): kale viewport, maar een schoon gestileerd personage met veel gewrichten. Onze tegel heeft het betere personage-idee dan de ledenpop, maar de texturefouten (A5) en de verkeerde haarkleur (A4) halen hem onder beide. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 5 | De belofte "Free, click where it bends" op een anime-personage trekt, maar het gezicht oogt kapot en het gewricht is klein. Ik zou eerder op Cut Flex klikken. |
| Zou Thijs er trots op zijn? | 5 | Stuk 1 laat hetzelfde meisje mooi zien; deze tegel ernaast doet daar afbreuk aan. |

## Moet (blokkeert akkoord)
1. Haarkleur gelijk aan de echte avatar (donkerblauw zoals stuk 1), niet wit. Een kleur die het personage niet heeft is in een "Render" van haar avatar misleidend en botst in het raster met stuk 1.
2. Texturefouten weg: geen zwarte gaten en blokjes in de pony, geen pixelogen, geen dambordfacetten op het vest. Of nette kleuren (bake of per hoekpunt op een dichtere kopie), of één egale kleur per deel zoals vroid-front, maar niet dit tussenin.
3. Uitslag van de blinde test `artstation-stuk2-v2` moet GESLAAGD zijn (plek 2 of beter gemiddeld). Zonder dat blijft het akkoord nee, ook na 1 en 2. Daarna nog Daan op het hoofdbeeld (zie kaart).

## Kan (mag later)
- Strakker kader op schouder tot hand plus gezicht, gewricht groter (C2), iets meer Exploded (C3).
- In de beschrijving van stuk 2 één zin: "Colours taken from the avatar's own textures for this render; the joint parts come out uncoloured." Dan belooft het beeld niet dat de kleuren meekomen.
- Een screenshot van de melding "Joint placed. Good fit." bewaren naast de tegel als bewijs voor A2.

---

## Nakeuring (de enige), 14 dec 2026, zelfde keurder
Wat ik keurde: `stuk2-tegel-v2-1200.jpg` uit commit 6b9bace7 ("tegel v2b"), bekeken met Read op ware grootte, uitsnede hoofd vergroot. Alleen de drie moet-punten.
Akkoord: nee

| Moet | Opgelost? | Wat ik zag |
|---|---|---|
| 1 Haarkleur | ja | Haar is nu blauwgrijs, past bij stuk 1. Geen kleur meer die het personage niet heeft. |
| 2 Texturefouten | deels | Pixelblokjes in haar en ogen zijn weg. Wat blijft: de pony heeft nog gaten en rafelige slierten, de ogen en de mond zijn uitgesmeerd (mond met een witte vlek, oogt "gesmolten"), donkere vlek op het haar boven het oor, dambordfacetten op het vest. De bouwer zegt dat gaten en facetten geometrie van de dichte kopie zijn, geen texture; dat geloof ik (vermoeden, midden), maar voor de koper maakt het geen verschil: het gezicht ziet er nog kapot uit. |
| 3 Blinde test | nee | `organisatie/blindtest/uitslag/artstation-stuk2-v2-2026-12-14-0234.md` (vorige versie): NIET GESLAAGD, Gemini gemiddeld 2,5. Beide rondes noemen "broken textures", "messy mesh", "crude green joint". Ronde 2 op v2b nog geen uitslag. Zonder GESLAAGD blijft het nee. |

Cijfers deel C: 6, 6, 6 (was 5, 5, 5). Beter door de haarkleur en de weg gewerkte pixels, nog niet op het niveau van [Cut Flex](https://assets.superhivemarket.com/store/productimage/1361086/image/xlarge-6a03fd998dafc569e4434b2e3a7636e4.png): daar is het materiaal egaal en het mechaniek groot in beeld.

Wat het waarschijnlijk wel over de lat krijgt (kan, de keurder bouwt niet): het gezicht niet van zo dichtbij en niet scherp laten zien (de fouten zitten vooral in pony, ogen en mond), bijvoorbeeld een kader van schouder tot hand met het gezicht onscherp of half buiten beeld. Niet doen: hoofd en romp van de originele avatar mengen met een arm uit de dichte kopie; dan toont de tegel iets wat de add-on niet maakt (regel 5). Daarnaast het gewricht groter in beeld; de jury noemt het "crude".

---

## Nakeuring v3, 14 dec 2026, aparte keurder (Claude)
Wat ik keurde: `stuk2-tegel-v2-1200.jpg` uit commit a15486c5 ("tegel v3, schouder tot hand"), bekeken met Read op ware grootte, op 240x240, uitsnede linkerrand en uitsnede gewricht (3x). Naast [Cut Flex](https://assets.superhivemarket.com/store/productimage/1361086/image/xlarge-6a03fd998dafc569e4434b2e3a7636e4.png) (curl 14 dec, Read). Ook gelezen: blinde-testuitslag `organisatie/blindtest/uitslag/artstation-stuk2-v2-2026-12-14-0241.md` (v2b, GESLAAGD 2,0). Uitslag ronde 3 op v3 nog niet gezien.
Akkoord: nee

| # | Toets | Uitslag | Wat ik zag |
|---|---|---|---|
| 1 | Gezicht buiten beeld | ja (feit, hoog) | Geen hoofd, haar of gezicht in beeld. De pixel- en gatenfouten van v2/v2b zijn daarmee weg. |
| 2 | Geen nep-rok, geen persoon, geen origineel model gemengd | ja (feit hoog; mengen vermoeden niet, midden) | Alleen een witte mouw, een blote arm en hand. Linksonder in de hoek een klein lichtgrijs vlekje (rand van romp of heup), geen rok. Mouw en arm hebben dezelfde vlakke facetten, past bij één dichte kopie; ik zie geen origineel model ertussen. |
| 3 | Alleen gratis functies | ja (feit, hoog) | Eén Pin in de elleboog, Exploded view, passingstatus "Good fit"; zie A2 hierboven. Melding "Joint placed. Good fit." zelf niet gezien, alleen het woord van de bouwer. |
| 4 | Leesbaar op 240 px | deels (feit, hoog) | Kop en "Click where it bends" goed leesbaar. Gewricht is een groen blokje van zo'n 12 px, label "Elbow: Good fit" net leesbaar. De arm is een dunne horizontale streep; bovenste en onderste derde van de tegel zijn leeg zwart. |
| 5 | Herkenbaar als personage | nee (feit, hoog) | Zonder gezicht, haar, strik of vest is het een witte mouw met een kale, hoekige arm. Niets zegt nog "VRoid" of "anime". Het lijkt eerder een etalagepop of een ledenpop, precies wat de jury weg wilde hebben. De blinde test op v2b gaf plek 2 juist omdat Gemini het anime-personage zag ("catches my eye by using a VRoid-style anime character"); dat voordeel is nu weg. |
| 6 | Gewricht als onderwerp | zwak (feit gezien, oordeel vermoeden midden) | Groter dan v2b, maar het oogt als een groen halter tussen twee stompen: twee egale kragen en een staafje, platte facetten, geen tweede deel of snede die uitlegt hoe het klikt. Cut Flex toont per gewricht het mechaniek groot, egaal en met schaduw. De jury noemde het al "crude green joint"; dat is niet opgelost. |
| 7 | Mouw | nee (feit, hoog) | De mouw eindigt als een buis met een vlak afgesneden rand, de bovenarm steekt er los uit. Op dit kader is dat het grootste vlak in beeld en het oogt onaf. |

### Deel C: is het goed genoeg?
| Vraag | Cijfer | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 5 | Schoner dan v2b (geen kapot gezicht), maar leeg: een lage-poly arm op zwart, twee derde van de tegel ongebruikt. Cut Flex vult elk vak met één groot, glad mechaniek. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 5 | Als character artist zie ik geen karakter meer, alleen een arm met een groen staafje. Ik klik eerder op Cut Flex. |
| Zou Thijs er trots op zijn? | 5 | Het lost het gezichtsprobleem op door het personage weg te halen, en daarmee ook de reden waarom stuk 2 het beter deed dan de ledenpop. |

Cijfers: 5, 5, 5 (v2b was 6, 6, 6). Akkoord nee. Ook bij een GESLAAGD in ronde 3 blijft het nee door de cijfers onder 8; zonder GESLAAGD is akkoord altijd nee (een akkoord zonder GESLAAGD zou hooguit voorwaardelijk zijn).

### Moet (blokkeert akkoord)
1. Het personage moet herkenbaar blijven. Minstens één kenmerk van de avatar in beeld (schouder met vest en strik, een punt van het haar, of het gezicht onscherp en half buiten de rand), zodat het een VRoid-karakter is en geen ledenpop. Niet: origineel hoofd mengen met de kopie (regel 5, zie vorige nakeuring).
2. Kader vullen: arm schuin of gebogen door de tegel (elleboog iets gebogen laat ook zien dat het gewricht werkt), gewricht minstens twee keer zo groot als nu. Geen leeg zwart boven en onder de arm.
3. De mouw mag niet eindigen als een losse buis met vlakke rand in het midden van het beeld: uitsnede zo dat de mouw aansluit op de romp, of de rand buiten beeld.
4. Blinde test ronde 3 moet GESLAAGD zijn. Let op: v2b is al GESLAAGD (Gemini 2,0, alleen één rechter want Mistral deed niet mee). Als v3 lager scoort dan v2b, is v3 een stap terug.

### Kan (mag later)
- Overweeg terug naar v2b met het hoofd half buiten beeld of onscherp (diepte van veld) in plaats van helemaal weg; dat houdt het karakter en verbergt de gezichtsfouten.
- Gewricht met wat meer Exploded, of een kleine inzet met de pen los, zodat "click" zichtbaar wordt.
- Screenshot van "Joint placed. Good fit." bewaren als bewijs bij A2.
