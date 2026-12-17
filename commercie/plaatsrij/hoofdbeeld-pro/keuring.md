# Keuring nieuw hoofdbeeld Click Joints Pro, do 17 dec 2026, Daan (aparte keurder, Claude)
Wat ik keurde: in deze map `hoofdbeeld-pro-1280x720.jpg`, `proef-390.png`, `hoofdbeeld-pro-ja-620x620.jpg`, `thumb-pro-1200x1200.jpg`, `proef-thumb-120.png`, `contactblad-cleave.jpg`, `contactblad-01-avatar.jpg`, `render_hoofd.py`, `maak_hoofd.py`; Cleave og:image `C:/Users/thijs/dortus-lokaal/hoofdbeeld-pro/cleave/og.jpg`; live Pro og:image van https://duinhouwer8.gumroad.com/l/click-joints-pro (curl 17 dec, 1005x565); `dortus-lokaal/hoofdbeeld-pro/r-both-100/pose.json` en `t4.log`. Alles met Read bekeken, ook ingezoomd en op 390 en 120 px.
Akkoord: nee

| Beeld | Akkoord | Waarom kort |
|---|---|---|
| hoofdbeeld-pro-1280x720 (Gumroad, Superhive) | nee | Beste van de vier en beter dan het oude Codex-beeld, maar niet zo mooi als Cleave; voettekst loopt tegen de laars; geen blinde test |
| proef-390 | nee | Kop leest goed, opsomming net (ongeveer 9 px), voettekst onleesbaar (mag); volgt de 1280 |
| hoofdbeeld-pro-ja-620x620 (BOOTH) | nee | Voorste voet afgesneden door de onderrand; ondertitel リグから関節を… loopt over de opgeheven hand en het hoofd; voettekst over het been |
| thumb-pro-1200x1200 + proef-thumb-120 | nee | "AS AN ACTION FIGURE" raakt hand en oren; voorste voet uit beeld, voettekst over het been. Op 120 px wel leesbaar en kleurrijk |

## Naast Cleave (harde eis Thijs)
Eerlijk: **Cleave is mooier en verkoopt (GOK) sneller.** Cleave toont een gedetailleerde sculpt (gezicht, haar, stof, blote voeten) met vleugels in een open, lucht ademende compositie, plus echte printonderdelen op de mat; het logo is een merk. Onze figuren zijn de echte VRoid-STL's en die zijn laag-polygonaal: facetten op mouwen, rok en armen, handen die uit een kegelvormige mouw komen ("ijshoorntje", gele hand van F, roze hand van G). Naast Cleave oogt dat als een spelmodel, niet als een sculpt. Onze kop "YOUR AVATAR AS AN ACTION FIGURE" is voor onze koper (VRoid, VTuber) wel een sterkere belofte dan Cleave's functielijst; op tekst winnen wij, op beeld niet. Totaal: niet minstens even goed, dus NEE.
Naast het oude Codex-beeld (contactblad-01): nieuw wint duidelijk (pose, sfeer, mat, vitrine). Naast het huidige live beeld ("Your avatar. In your hand."): nieuw is dynamischer en toont de gewrichten; live heeft een afgewerkte, getextureerde figuur en "No Blender experience needed". Dat is een gelijkspel dat de blinde test moet beslechten.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Figuren komen uit de STL's van D (10 delen), F en G (9 delen): `dortus-lokaal/hoofdbeeld-pro/stl/` bevat precies die, render_hoofd.py laadt ze zonder vormbewerking (alleen shade_smooth en set_sharp_from_angle, dat is weergave, geen vorm). | feit | hoog | |
| A2 | Poses in render_hoofd.py: schouder -7 tot 18, elleboog 85 tot 105, knie 0 tot 95, heup 0 tot 50: binnen de opgegeven grenzen (schouder +-20, elleboog en knie 0-135, heup 0-56). Let op: de keuring van 17 dec 11:40 noemde voor F heup 0-38 uit de README; F staat hier op 29, dus ook dan binnen. D heup 50 heb ik niet tegen de D-README gecontroleerd. Draaiing van de schouderbol (tw 25 tot 86) valt niet onder een genoemde grens. | feit / vermoeden (tw) | hoog / midden | Kit-README van D en de grens voor draaien van de kogel |
| A3 | pose.json meldt bij elk bewogen gewricht 500 tot 980 overlappende driehoeksparen (rust: 0). Ook het hoofd van D bij nek 8 graden geeft 947: dat wijst op kogel-in-kom-contact, niet op echt doorsteken. | vermoeden | laag | Doorsnede van één elleboog op 86 graden |
| A4 | Delen staan bewust iets uit elkaar (GAP): bij de knieën van F zie je een spleet tussen dij en scheen. Gewrichten zijn daardoor zichtbaar (oranje en blauw blokje onder de rok, groene ring bij G), maar een koper kan ook lezen "die knie zit los". | feit (beeld), vermoeden (lezing) | hoog / midden | Blinde test met de vraag "wat zie je" |
| A5 | Gezichten niet hol of spookachtig: F heeft ogen en pony in reliëf; D en G zijn onscherp maar gewoon. Wel bleek, zonder kleur in het gezicht. | feit | hoog | |
| A6 | 1280: alle voeten en handen in beeld. Vierkant EN en JA: voorste voet (roze laars F) loopt uit de onderrand. | feit | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen claim dat wij printten of dat het klikt; "Render"-pil en voetregel "Blender render ... Colors for illustration" op alle vier. "STL PARTS, READY TO SLICE" belooft alleen de bestanden. | feit | hoog | regel 5 |
| B2 | Geen AI-beeld of AI-persoon: alles uit render_hoofd.py met CC0-avatars. | feit | hoog | regel 5 |
| B3 | Geen blinde test: sets `hoofdbeeld-pro-2026-12-17-breed.json` en `-thumb.json` bestaan, maar er is geen uitslag in `organisatie/blindtest/uitslag/`. Volgens de skill is akkoord dan altijd nee. | feit | hoog | skill keuren, deel C |
| B4 | contactblad-01-avatar.jpg noemt het oude Codex-beeld "Cleave (live og:image)". Fout label, alleen intern. | feit | hoog | eerlijk |
| B5 | Geen persoonsgegevens; scripts onder 400 regels (render_hoofd.py 301). | feit | hoog | regel 2 |

## Deel C: zou een koper het fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Facetten op mouwen en rok vallen op 1280 en in de vierkanten op; naast Cleave goedkoop. | Camera iets verder, meer onscherpte op D en G, of zacht licht dat facetten verbergt; F wat kleiner zodat de facetten minder groot in beeld zijn | midden |
| C2 | Kegelvormige mouw-met-hand (geel bij F, roze bij G) leest als een ijshoorntje. | Arm iets draaien zodat de hand niet recht in de mouw kijkt, of andere kleur voor hand en mouw | klein |
| C3 | Alle drie op één been, zwevend boven de mat zonder duidelijke contactschaduw: leest als "dansen in de lucht", niet als figuur die staat. | Eén figuur stevig op twee voeten, of contactschaduw | klein |
| C4 | Niets zegt "jij hoeft niets te kunnen" (live had "No Blender experience needed"). | Die regel terug in plaats van "Blender add-on · VRoid · rigged models" | klein |

| Vraag | Cijfer | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 7 | Naast Cleave og:image (superhivemarket.com/products/cleave): Cleave heeft detail en rust, wij facetten en drukte; wel veel beter dan het oude Codex-beeld |
| Zou ik het zelf kopen of bekijken op basis van dit? | 7 | De kop maakt nieuwsgierig; de figuren zelf overtuigen niet als "mooie actiefiguur" |
| Zou Thijs er trots op zijn? | 7 | De sfeer (vitrine, mat, drie figuren) klopt; het afwerkingsniveau van de figuren nog niet |

## Moet (blokkeert akkoord)
1. Vierkant EN en JA: voorste voet helemaal in beeld (camera of figuur hoger), voettekst niet over een figuur.
2. Vierkant EN en JA: kop en ondertitel mogen hand, oren en hoofd niet raken (meer ruimte boven de figuren of tekst kleiner).
3. 1280: voetregel stoppen vóór de roze laars (of korter maken).
4. Afwerking naar het niveau van Cleave: facetten en "ijshoorntje"-handen minder in het oog (C1, C2). Zonder dat blijft het oordeel naast Cleave nee.
5. Blinde test breed en thumb tegen live en Cleave, uitslag GESLAAGD en beter dan live.

## Kan (mag later)
- "No Blender experience needed" terug (C4); één figuur op twee voeten (C3); label in contactblad-01 rechtzetten (B4); D-README nakijken voor heup 50 (A2).
