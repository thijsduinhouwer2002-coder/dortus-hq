# Onderzoek: wat kan de aanpasknop van MakerWorld niet?


**Uitslag:** het verschil zit niet in "de klant levert iets eigens in". De gratis knop accepteert namelijk al sinds augustus 2024 eigen PNG-, SVG- en STL-bestanden ([forum](https://forum.bambulab.com/t/paramatric-model-maker-v0-8-0-support-uploading-files/91853), GEZIEN). Het verschil zit in begrijpen wat er is ingeleverd. Volgens een maker in die draad weet de knop niet eens hoe groot een ingeladen STL is. Te zware ontwerpen kunnen vastlopen op een tijdslimiet ([forum](https://forum.bambulab.com/t/parametric-model-maker-v1-0-0-fusion-360-support/179329), GEZIEN, geschreven over Fusion-bestanden).

**Hoe gekeken:** per idee gezocht, ook buiten MakerWorld. TITEL = alleen de titel in het zoekresultaat gezien, pagina niet geopend. "Niets gevonden" is geen bewijs dat het niet bestaat.

### Afgevallen: bestaat al gratis of vrijwel
| Idee | Wat er al is (TITEL) |
|---|---|
| Je eigen huis als sleutelhanger (mijn eigen idee van vanochtend) | [Your Place, elk adres, gratis STL](https://yourplace3d.github.io/3d-city/), [My Home in 3D](https://terraprinter.com/gifts/home/), [Map2Model](https://www.map2model.de/map-to-stl) |
| Eigen model of huisdierfoto beweegbaar maken | [printpal Flexi](https://printpal.io/tools/flexi-model-creator), [Flexit](https://mrvarity.com/apps/flexit/) |
| Eigen model als puzzel | [printpal Puzzle Maker](https://printpal.io/tools/puzzle-maker), [Meshwand](https://www.meshwand.com/) |
| Eigen filmpje als bewegend rasterplaatje | [Scanimation Studio](https://scanimation.alessandromiele.me/), [kinegrama](https://github.com/Devace-93/kinegrama) |
| Twee foto's in een kantelplaatje | [Lenticular Image Generator](https://www.printables.com/model/1865209-lenticular-image-generator) |
| Schaduwkunst uit eigen beeld of woorden | [splicestl Shadow](https://splicestl.com/shadow/), [app op Cults](https://cults3d.com/en/3d-model/various/app-to-create-custom-shadow-art-stl-dxf-generator-tool) (prijs niet gezien) |
| Eigen liedje als muziekdoos | [MusicBoxMaker](https://github.com/RandomPrototypes/MusicBoxMaker), [InstaMusicBox](http://thechenhan.github.io/InstaMusicBox/) |

### Drie ideeën die overblijven
**1. Trekpop van je eigen foto of tekening (mijn eerste keus)**
- Klant levert een foto van kind, hond of tekening in en wijst schouders en heupen aan. Het programma knipt armen en benen los, maakt draaipunten en rekent het touwtje achterop uit. Trek eraan en alles zwaait.
- Waarom de knop dit niet kan: die weet niet waar een arm zit, en je kunt er voor zover ik weet geen punten op je eigen foto aanwijzen (GOK).
- Wat er al is: losse kant-en-klare trekpoppen, zoals [Jumping Timmy, gratis](https://cults3d.com/en/3d-model/game/jumping-timmy-jumping-jack-hampelmann), en papieren versies [te koop op Etsy](https://www.etsy.com/market/jumping_jack_toy_file) (TITEL). Geen programma voor een eigen foto gevonden in drie zoekrondes.
- Sterkste argument tegen: weinig vraag gezien. W3 telde maar 711 downloads op Printables. Kleine losse onderdelen zijn ook een risico bij jonge kinderen.

**2. Nestpoppen van je eigen figuur**
- Klant levert een 3D-model in, bijvoorbeeld zijn hond. Er komen vier of vijf maten uit die in elkaar passen, elk met een sluiting.
- Waarom de knop dit niet kan: elk model moet uitgehold, doorgesneden en op passing nagerekend worden. Dat is zwaar en hangt af van de vorm.
- Wat er al is: [Parametric Matryoshka](https://www.printables.com/model/206550-parametric-matryoshka-aka-russian-nesting-dolls) met een vaste popvorm, en gratis knippers zoals [SplitForge](https://github.com/Imdabossou/SplitForge) die een model in stukken delen (TITEL). Een programma dat van een eigen model een passende set maakt: niet gevonden.
- Sterkste argument tegen: poten, oren en staarten zitten in de weg, dus het werkt alleen goed bij ronde, dichte figuren. De meeste mensen hebben ook geen 3D-model van hun hond. Vraag niet gemeten.

**3. Figuur dat op je vingertop balanceert**
- Klant levert een eigen model of silhouet in. Het programma verplaatst gewicht binnenin tot het op één punt blijft staan.
- Waarom de knop dit niet kan: het zwaartepunt moet steeds opnieuw berekend worden terwijl de binnenkant verandert.
- Wat er al is: gratis [zwaartepuntmeters](https://the3dai.com/stl-center-of-mass) die alleen meten, en onderzoekscode die wel aanpast: [make-it-balance](https://github.com/helloxinw/make-it-balance) en [Make It Stand](https://newatlas.com/make-it-stand-optimized-balance-3d-printing/28472/) (TITEL). Een makkelijk programma voor gewone mensen: niet gevonden.
- Sterkste argument tegen: de vulling van de printer verandert het gewicht, dus het kan op het scherm kloppen en in het echt omvallen. Octrooien zijn niet nagekeken.

### Advies
Kies nummer 1, maar bouw nog niets. Bij alle drie is aangetoond dat er ruimte lijkt, bij geen enkele dat mensen ervoor betalen. Meet eerst de vraag.

**Graag openen door de HP-chat:** de pagina van [Your Place](https://yourplace3d.github.io/3d-city/) (klopt het dat elk adres gratis kan?), [Parametric Matryoshka](https://www.printables.com/model/206550-parametric-matryoshka-aka-russian-nesting-dolls) en zoeken op MakerWorld zelf naar "jumping jack" met de knop Customize.
