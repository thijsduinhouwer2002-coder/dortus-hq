# Beeldkeuring winkelreeks 1, beelden 1, 4, 5 en 7 · N4 (maakte renders en opmaak niet) · 22 dec 2026, 14:14 NL
**Akkoord: nee.** Afwerking, rust en letter zijn op niveau. Twee dingen houden de reeks tegen: de gewrichten zijn op een telefoon bijna onzichtbaar, en beeld 1 en 7 zijn vrijwel hetzelfde beeld.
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
