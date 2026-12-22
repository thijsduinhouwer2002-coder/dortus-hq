# Beeldkeuring winkelreeks 1, beelden 1, 4, 5 en 7 · N4 (maakte renders en opmaak niet) · 22 dec 2026, 14:14 NL
**Akkoord: nee (eerste ronde; nakeuring onderaan).** Afwerking, rust en letter zijn op niveau. Twee dingen houden de reeks tegen: de gewrichten zijn op een telefoon bijna onzichtbaar, en beeld 1 en 7 zijn vrijwel hetzelfde beeld.
Gekeurd: `opmaak.py --beeld 1,4,5,7`, Engels, 1920x1080, gemaakt om 14:12, naast vier beelden van de Gumroad-pagina van Cleave, op 1280 en 400 breed. Cijfers zijn eigen metingen, tenzij anders vermeld.
**Belangrijk vóór plaatsing:** de blinde test van 14:04 zegt GESLAAGD, wij staan twee keer op plek 2 van 4. Maar **twee keer won ons huidige hoofdbeeld op Gumroad** (`blindtest/uitslag/winkelset-hoofdbeeld-2212-2026-12-22-1404.md`, één rechter, Gemini). Beide keren vroeg hij om een menselijk of anime-figuur naast de robot. Vervang het hoofdbeeld dus pas als het nieuwe ook het huidige verslaat.

## Drie vragen van de hoofdchat
- **Robot groot genoeg op een telefoon?** Net. Hij vult 94% van de hoogte maar 30% van de breedte. Op 400 pixels is hij ongeveer 120 breed. In 630x500 werkt hij beter, in 1200x1200 is hij te klein.
- **Linkerkant te leeg?** Ja. Tussen logo en kop is de helderheid bij ons 23 van 255, bij de Cleave-cover 72. De beeldjes op de plank zie je op 400 pixels niet.
- **Gewrichten zichtbaar?** Schouders en heupen net: de gouden kogels zijn op 400 pixels ongeveer 9 breed. Ellebogen en knieën niet. Goud is 0,12 tot 0,33% van het beeld.

| Beeld | Tegen Cleave | Wat een koper in 2 seconden begrijpt | Cijfer |
|---|---|---|---|
| **1** hoofdbeeld | **gelijk**: duidelijker product en betere letter, minder kleur en minder te zien | "een robot in losse delen met bolletjes"; dat hij daarna kan poseren staat alleen in de kop | 7 |
| **4** buigen | **beter** dan de mech van Cleave: afgewerkt, met kop | "een robot zwaait"; dat de knie buigt pas bij goed kijken | 7 |
| **5** gewrichten | **slechter**: Cleave toont negen verbindingen met naam, wij twee zonder naam | rechts een kogel, links lijkt een been doormidden gebroken | 5 |
| **7** delen | **slechter**: Cleave toont heel en in delen naast elkaar | hetzelfde als beeld 1 | 5 |

## Beeld 1, moet
1. **Linkerkant vullen met de belofte.** Zet dezelfde robot heel en in een andere houding (JUICH) links achter, midden op x 700 van 1920, 55% hoog, iets donkerder. Dan zie je delen én pose. Mooier nog, volgens de blinde test: VRoid D op die plek.
2. **Delen groter.** `uit` van 0,8 naar 0,5 en `afst` van 1,10 naar ongeveer 1,02: minder lucht tussen de delen, elk deel circa 8% groter. Hoofd en schijf moeten in beeld blijven.
3. **Plankbeeldjes zichtbaar.** `GRIJS` van `#3A414B` naar ongeveer `#7A828C`. Doel: helderheid links minstens 35, zonder dat de kop minder leesbaar wordt.
## Beeld 4, moet
1. **De rechterelleboog lijkt kapot.** Je kijkt in de open wig, met een scherpe zwarte punt naar buiten. Draai de camera (`draai` van -20 naar ongeveer +15, richting GOK, eerst klein proberen) of buig die arm hooguit 60 graden, zodat de wig achter de arm valt.
2. **De buiging moet het onderwerp zijn.** De knie wijst nu naar de camera, dus de hoek is niet te zien. Kies een stand waarin het opgetilde been van opzij te zien is, met de knie op minstens 80 graden.
3. **Kop en beeld verbinden.** Zet twee gouden labels, "Elbow" en "Knee", met een lijn naar het gewricht. Letter minstens 26.
## Beeld 5, moet
1. **Knie: laat hem gebogen zien, niet los.** Beeldje 26 van `5-knie-clip` toont meteen een scharnier: onderbeen haaks naar achteren. Render die stand op volle grootte als stil beeld.
2. **Namen erbij.** Pil "Hinge" linksboven in het linkervak, "Ball joint" in het rechter, letter minstens 30. Zonder naam weet een beginner niet wat hij ziet.
3. **Uitsnede en vlak.** De schouder zit tegen de linkerrand, de kogel is maar een kwart van het vak. Zet de kogel in het midden en maak hem anderhalf keer zo groot. Maak de panelen breder (kopvlak van 45% naar 36%) en de achtergrond even koel als in beeld 1; hij is nu bruingrijs.
## Beeld 7, moet
1. **Ander beeld dan 1.** Leg de tien delen los en van boven gezien op de donkere tafel, in twee rijen van vijf, elk deel apart en even ver uit elkaar. Zo kun je ze tellen.
2. **Of heel en in delen naast elkaar**, zoals Cleave, met de pillen "Before" en "After". Dat is sneller te maken en vult de linkerkant.
3. **Gewrichtskant naar de camera**, zodat elk deel zijn goud laat zien. Nu wijzen de scharnieren omlaag of weg.
## Goed, zo houden
Kamer, letter, gouden woord, logo linksboven en renderlabel. Kan: het renderlabel van 5 staat links onder de kop, bij de andere rechts.
**Volgorde:** eerst 5 (zwakste, en ons enige verschil met Cleave), dan 7, dan 1, dan 4. Daarna één nakeuring op alleen deze punten.

# Nakeuring op de moet-punten · N4 · 22 dec 2026, 14:43 NL
Bekeken: `kijk1/` (5 en 7, vier formaten), `opmaak-proef/n4-1d/`, `proef-n4/4b.png` en `1c.png`, `renders/6.mp4`. Naast Cleave op 1280 en 400 breed.

| Beeld | Akkoord | Cijfer | Tegen Cleave | Waarom |
|---|---|---|---|---|
| **5** | **ja** | 8 (was 5) | gelijk | gebogen knie leest meteen als scharnier, namen staan erbij, kogel groot. Op 400 breed duidelijk |
| **7** | **nee, één punt** | 8 zodra het klopt (was 5) | gelijk | voor en na in één tel, tien delen te tellen. Maar "Before" is niet de echte beginstand, zie onder |
| **1d** | nog niet | 7 | gelijk | drie figuren, veel kleur, linkerkant niet meer leeg. Sterkste kandidaat voor het hoofdbeeld |
| **4b** proef | ja als proef | 8 | beter | been van opzij, knie haaks, elleboog heel. Labels "Elbow" en "Knee" moeten er nog op |
| **1c** proef | reserve | 7 | gelijk | delen én pose, maar de kop valt over de sokkel van de linkerrobot |
| **6** opname | nee, wordt opnieuw gemaakt | 6 | slechter | echt en leesbaar, maar het resultaat valt niet op |

## Moet
- **7:** de grijze robot bij "Before" heeft al naden bij ellebogen en knieën. Het zijn dus de gesneden delen, dichtgeschoven en grijs gemaakt. Dat is niet eerlijk. Render daar het ongesneden model: `bouw_eigen.py` bewaart het verborgen als `ORIGINEEL` in de blend. Eén egale kleur grijs. Zelfde camera, daarna is het akkoord zonder nieuwe ronde als de naden weg zijn.
- **1d, vlekken:** de hond en de pop hebben donkere banden met gekartelde rand rond de gewrichten. Vermoeden: `atelier.py` geeft de passingsring van Pro de kleur van een snijvlak. Geef die ring de kleur van het deel.
- **1d, pop rechts:** de onderarm hangt voor de heup en lijkt los te vliegen. Arm naast het lichaam, zodat beide heupkogels te zien zijn.
- **1d, midden:** figuur G erin zoals gepland. Daarna de blinde test, met ons huidige hoofdbeeld erbij. Pas vervangen als het wint.
- **6:** eigen kleur per deel (gepland) en `BOGEN=0`, want de groene driehoek op de arm lijkt een fout. Zet linksonder een staplabel zoals Cleave: "1 Figure from rig", "2 Exploded view". Maak de robot groter met `UI=1.25`.
## Kan
- **5, volgorde:** ja, omdraaien is beter, maar **draai de vakken om, niet de kop**. Kogel links, scharnier rechts. Dan klopt de leesvolgorde in elke taal en staat het duidelijkste beeld naast de tekst. Uitgeprobeerd door de twee vakken te verwisselen: de naad met de romp stoort niet. Doe hetzelfde in de GIF.
- **1d:** het logo staat rechtsonder, bij alle andere linksboven. Alleen goed als bewuste uitzondering voor het hoofdbeeld.
- **5:** de pil "Hinge" raakt de bovenkant van het been. Iets lager beginnen met het been lost dat op.
## Let op
- **Rekentijd in de opname: 600 seconden** op deze pc (`opname.json`). "Sped up" is dus nodig, en de winkeltekst mag nergens "in seconds" of "instantly" zeggen.
- **Ik schreef het script van beeld 6.** Mijn oordeel daarover is advies. Laat de nieuwe opname door iemand anders keuren.

# Keuring 3: Free, tegels en profiel · N4 · 22 dec 2026, 15:39 NL
Bekeken op 1280, 400, 204 en 120 breed, naast Cleave, CatPin en zes gratis add-ons op Gumroad met 1.090 tot 3.421 beoordelingen (o.a. Buildify, Tiny Eye, CAD Sketcher). Tekst: `gumroad-free-klaar.html`.

| Beeld | Akkoord | Cijfer | Waarom |
|---|---|---|---|
| **8** Free naast Pro | **ja** | 8 | in één tel duidelijk: één losse arm tegenover alles los. Onderschrift klopt. Sterker dan wat ik bij de anderen zag, die tonen geen verschil |
| **F1** | **ja** | 8 | "Add a ball joint. Free." zegt alles. Belooft niets van Pro: één kogel, geen rig, geen scharnier, en echt gesneden met de gratis 0.1.14 |
| **F2** | **nee** | 6 | "Pick a spot", maar er is geen plek aangewezen. De robot is links groter dan rechts, dat leest als zoomen |
| **tegel-pro** | **nee** | 6 | op 120 breed een klein poppetje, de gewrichten zijn weg |
| **tegel-free** | **nee** | 6 | zelfde punt. Naast tegel-pro zie je alleen aan het woord wat het verschil is |
| **profiel** | **nee** | 7 | netjes, maar "Your characters" met één robot, en links leeg |

**Gratis of Pro meteen duidelijk?** Ja op 8 en F1. Op de tegels alleen door het woord. **Eén stijl met 1e?** Ja: zelfde kamer, letter, goud en logo.
## Moet
- **F2 (1):** een gouden ring op de rechterschouder in vak 1, met de pil "Pick" in plaats van "1", en "Place" in plaats van "2". Dat kan in de opmaak, zonder render.
- **F2 (2):** beide robots even groot. In `reeks.json` bij beide panelen `"midden": true`, zoals bij beeld 7. Uitgeprobeerd in mijn kladmap: beide even groot, niets valt weg. Daarna het onderschrift aanpassen: "Pick: before. Place: with one ball joint in the shoulder."
- **Tegels (1):** van dichtbij, vanaf de heup omhoog. Cleave, CatPin en Tiny Eye vullen hun tegel ook met één groot ding. Figuur ongeveer twee keer zo groot, schouderkogel op 120 breed minstens 8 pixels. Vraagt per tegel één nieuwe render; de huidige uitvergroten wordt wazig.
- **Tegels (2):** maak het verschil zichtbaar: Free één open schouder, Pro beide armen en het hoofd los. Haal "STL files, no color" van de tegel, "3D render" blijft.
- **Profiel:** gebruik de drie panelen van 1e in 1920x800, met het merk Dortus. De renders zijn er al. Wacht op het herstel van het haar van G. Dan klopt het meervoud ook.
## Kan
- **8 en F2:** het kopvlak is 45% van de breedte, bij 5 en 7 is het 36%. Gelijk maken.
- **F1:** de kogel zit half achter de schouderkap en de labelring. Arm iets verder naar voren draaien.
- **Alle covers:** nergens staat dat het voor Blender is. Tiny Eye, Pixel Art en CatPin zetten het erop. Een klein "Blender add-on" onder het logo volstaat; gebruik niet zomaar het logo van Blender.
## Vanavond
F1 en 8 kunnen live zodra Pro staat. F2 en profiel na de opmaak-aanpassing. Tot de nieuwe tegels er zijn: 1e in 1200x1200 als tegel voor Pro (na het haar) en F1 in 1200x1200 voor Free.

# Keuring 4: hoofdbeeld 1e definitief · N4 · 22 dec 2026, 15:51 NL
**1e: ja, cijfer 8, in negen van de elf formaten.** Bekeken: `kijk6/` op 1280, 400 en 120 breed, naast Cleave en naast `kijk4/1e-en-1920x1080.jpg` (blinde test 15:20: twee keer plek 1, één rechter, Gemini).
**Minstens zo goed als de winnaar? Ja.**
- **Beter:** de zwarte spleet midden in de pony is weg. Er blijft een kort donker lijntje bij de staart, alleen te zien als je vier keer inzoomt. "Blender add-on" staat er nu bij, op 400 breed leesbaar.
- **Iets minder:** ze kijkt opzij in plaats van naar je, en van haar schouderkogels zie je er één goed in plaats van twee. Dat valt op 400 breed niet op.
- **Tegen Cleave:** gelijk. Wij tonen drie soorten figuren en één duidelijke belofte, Cleave heeft fellere kleuren. Op 120 breed zijn de figuren bij ons klein maar goed uit elkaar te houden.
- **Eerlijk:** de vorm is niet veranderd, alleen de kijkhoek. Dat mag, omdat de Pro-tekst al zegt dat haarpunten grover worden en kleine details kunnen verdwijnen. Laat die zin staan.
**Nee voor 1080x1920 (Engels en Japans), cijfer 6. Moet:** de robot is kleiner dan de andere twee en zijn schijf staat ruim 100 pixels hoger. Render `paneel-robot-900x2400` dichterbij, met de schijf op dezelfde hoogte als bij hond en G. Dit formaat is niet nodig voor Gumroad en houdt de Pro-pagina dus niet op.
**Advies:** draai de blinde test nog één keer met deze versie, want het middelste figuur is anders dan in de geteste. Verliest hij daar van het huidige hoofdbeeld, neem dan de oude hoek met een hersteld kapsel.

# Keuring 5: beeld 3 en GIF 2 · N4 · 22 dec 2026, 15:59 NL
Bekeken: `kijk6/3-en-1920x1080.jpg` en `2-1280x720.gif`, alle 80 beeldjes, op 1280 en 400 breed naast Cleave. De versie van 960x540 niet apart nagelopen.
| Beeld | Akkoord | Cijfer | Tegen Cleave |
|---|---|---|---|
| **GIF 2** | **ja** | 8 | gelijk: rustiger kamer, en onze figuren komen in een andere houding terug. Cleave heeft meer en gekkere figuren |
| **3** | **nee** | 7 | gelijk in afwerking, slechter in bewijs |

## GIF 2, gemeten
- **Schone rondgang: ja.** Van beeldje 79 naar 0 verandert er niet meer dan tussen gewone buren. 4,0 seconden, 20 per seconde, herhaalt zonder einde.
- **Sprongen:** alleen de zes bedoelde wissels naar een grijs figuur (na 23, 26, 29, 63, 66 en 69), netjes na elkaar van links naar rechts.
- **Hoofd van G blijft vast: ja**, in elk beeldje.
- **Kan, vloeiender:** het sluiten begint op volle snelheid. G's onderarm klapt van beeldje 10 naar 11 in één keer naar voren, de hondenpoot van 7 naar 8. Twee beeldjes zachte aanloop maakt het soepel. Bij een volgende render meenemen, nu niet voor wachten.
- **Kan, rand:** de hand van de robot raakt in beeldje 15 en rond 42 de rand van zijn vak. Vijf procent kleiner lost dat op.
- **Let op:** de grijze figuren zijn gesneden delen in een houding, met naden. Noem ze in de tekst nergens "before".
## Beeld 3, moet
1. **De kop bewijzen.** "A new pose every day." hoort bij meerdere houdingen, je ziet er één, met rechte benen. Maak drie vakken zoals 1e, met steeds G: zwaaien, hand in de zij (beeldje 16 van de lus staat haar goed) en een gebogen knie. Dat vult ook de lege linkerkant.
2. **Rechterelleboog.** Je kijkt tegen het platte witte snijvlak van de onderarm, alsof de mouw is opengesneden. Draai die arm zo dat het vlak naar achteren wijst; met de hand in de zij gebeurt dat al.
**Verder goed:** haar en knie zijn geloofwaardig, de naad bij de knie is klein. Op de riem zit een donker vlekje, alleen op 1280 te zien.
**Vanavond:** de Pro-pagina kan zonder beeld 3. 1e en GIF 2 laten de VRoid al zien. Haal dan ook het onderschrift van 3 uit de tekst.

# Keuring 6: rest van de set en eindoordeel Pro · N4 · 22 dec 2026, 16:14 NL
Bekeken: `winkel/`, bestanden van 16:05 tot 16:12. GIF 4 (63 beeldjes) en GIF 5 (80) in 1280x720, tegels op 1200, 400 en 120 breed.
| Beeld | Akkoord | Cijfer | Waarom |
|---|---|---|---|
| **GIF 4** | **nee** | 6 | de robot springt op en neer, zie onder |
| **4 stil** | **ja** | 8 | knie van opzij, elleboog heel, labels goed leesbaar |
| **GIF 5** | **ja** | 8 | kogel links, scharnier rechts, de knie buigt en stopt. Schone rondgang. Kan: van beeldje 19 naar 20 begint het buigen abrupt |
| **6 stil** | **ja** | 8 | echt paneel, muis op de knop, "Still from a Blender recording" is eerlijk. Ik schreef het opnamescript, dus dit is advies. Kan: de pil herhaalt de kop, weglaten |
| **7** | **ja** | 8 | "Before" is nu echt heel, geen naden meer |
| **F2** | **ja** | 8 | ring wijst de plek aan, robots even groot |
| **tegel-pro** | **ja** | 8 | op 120 breed zie je hoofd en kogels los |
| **tegel-free** | **ja** | 8 | één open schouder, verschil met Pro nu ook zonder tekst te zien |
| **profiel** | **ja** | 8 | meervoud klopt. Kan: de hand van de robot raakt bijna de rechterrand |

**GIF 4, moet:** tijdens het buigen komt het standbeen los van de schijf. De voet gaat ongeveer 20 pixels omhoog (beeldje 12 tot 18) en zakt weer, op de terugweg nog eens. Oorzaak in `atelier.py` regel 198: het hele figuur wordt op het laagste punt gezet, en dat is even de teen van het gebogen been. Zet het figuur in deze clip vast op de voet van het standbeen en render opnieuw.

## Is de Gumroad Pro-set klaar?
**Ja, plaatsen, zonder beeld 3 en met beeld 4 stil in plaats van als GIF.**
- **Galerij:** 1e, 2, 4 stil, 6 stil, 7. **Tekst:** 2, 6, 5, 8. Gebruik `gumroad-klaar-met-vroid.html`; de onderschriften bij 2, 5, 6 en 8 kloppen met de beelden.
- Beeld 3 en de herstelde GIF 4 komen er later bij, na een keuring.
- **Blinde test ronde 4:** 1e geslaagd, één keer plek 1 en één keer plek 2 achter ons huidige hoofdbeeld (één rechter, Gemini). Nipt, geen duidelijke winst. Meet dus bezoek en verkoop vanaf het moment van plaatsen, en bewaar het oude hoofdbeeld om terug te kunnen.
- **Kan in de tekst:** "The gallery shows our own dog and robot" mist de pop uit GIF 2.

# Keuring 7: beeld 3 opnieuw en de Superhive-maten · N4 · 22 dec 2026, 16:22 NL
**Beeld 3: ja, cijfer 9. Hij kan vanavond mee**, in de galerij als laatste, na 7. De drie houdingen bewijzen de kop meteen, ook op 400 breed. Sterker dan de stilbeelden van Cleave voor wie een avatar heeft. Het idee kwam van mij, de render niet.
- **Elleboog:** goed. Het platte snijvlak kijkt je niet meer aan; het leest als mouw.
- **Pony:** goed. Alleen korte donkere streepjes boven de ogen, pas te zien als je inzoomt.
- **Knie:** goed, het beste stuk. Haaks genoeg om te zien, gouden scharnier zichtbaar.
- **Vloer:** goed. Schoenen staan op de schijf, in alle drie de vakken op dezelfde hoogte.
- **Onderschrift:** gebruik "VRoid sample avatar. Pro placed 8 joints here and skipped the neck." De hoofden staan in alle vakken gelijk, dus dat klopt met het beeld.
- **Kan:** vak 1 en 2 verschillen alleen in één arm. Bij een volgende render de benen in vak 2 iets uit elkaar.
- **Let op:** in vak 3 staat ze op één been. Beloof nergens dat een geprint figuur zo blijft staan.
## Superhive, 2400x1200
| 1e | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|
| ja, 8 | ja, 9 | ja, 8 | ja, 8 | ja, 8 (advies, mijn script) | ja, 8 | ja, 8 |

Alle zeven zijn echt 2400x1200, 265 tot 421 kB, niets afgesneden, kop en logo op hun plek. Bij 8 staat de hand van de Pro-robot dicht op de rechterrand, dat is geen reden om te wachten.
**Volgorde Superhive:** 1e, 3, 4, 7, 5, 6, 8. Zonder lus moet beeld 3 het bewijs van poseren leveren, dus daar op plek 2.

# Keuring 8: nieuw beeld 6 en beeld 3 voor dortus.com · N4 · 22 dec 2026, 16:30 NL
Ik schreef het opnamescript van beeld 6. Mijn oordeel over 6 is dus advies; iemand anders moet er nog ja op zeggen.
- **6 stil (`winkel-6b/`, 1920x1080 en 2400x1200): ja, 8, en beter dan het vorige.** Je ziet nu de knop én wat eruit komt. Op 400 breed is de knop zelf niet te lezen, maar de pillen "1 Figure from rig" en "2 Exploded view" vangen dat op. "Stills from a Blender recording" klopt.
- **GIF 6 (113 beeldjes, 5,65 s): ja, 8.** Twee harde overgangen, allebei terecht: het rekenen is weggeknipt (beeldje 38 naar 39) en de lus begint opnieuw (112 naar 0). Verder geen sprongen. De groene driehoek is weg. "Processing time cut" moet blijven: de knop rekende 614 seconden.
- **Waar:** het stilbeeld in de galerij, de GIF in de tekst bij de vier stappen. Onderschrift bij de GIF: "Recorded in Blender with our sample robot. Processing time cut." Het huidige "Still from a Blender recording" klopt dan niet meer.
- **Tekst:** schrijf "ten parts", niet "ten colors". Een paar delen hebben dezelfde kleur.
- **3 in 800x1000 voor dortus.com: nee, 7, eerst aanpassen.** Het figuur is goed. Maar de mintlijn van de schijf loopt dwars door "STL files, no color". Zet het label rechtsboven, op de hoogte van het logo. Daar is het vlak leeg. Alleen opmaak, geen render. Houdt Gumroad en Superhive niet op.
