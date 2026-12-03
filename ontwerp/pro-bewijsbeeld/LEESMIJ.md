# Bewijsbeeld Click Joints Pro: heel figuur in elkaar en uit elkaar (#788)

Waarom: kopers en Gemini willen een in elkaar gezet, beweegbaar figuur zien, niet alleen losse gewrichten (bewijs-gat). Gebruik na GESLAAGD en Daans ja: Gumroad, Superhive, Blendkit, BOOTH, CGTrader.

## Ronde 1 (`beelden/bewijs-r1-1920x1080.jpg`, `beelden/bewijs-r1-1200x1200.jpg`, 3 dec 2026 ±07:40)
- **Figuur:** de houten tekenpop van Dortus (eigen werk, `commercie/filmpjes/studio/figuur_tekenpop.py`), dezelfde als de tekenpop-cover die in de blinde test slaagde.
- **Gewrichten:** de echte knop Figure from rig van Click Joints Pro (zip van main met `PRO_VERSIE=1.2.12 bash e2e/maak_zip.sh betaald`, sha256 8848e9a0...). De add-on meldde 9 gewrichten en 10 delen (GEZIEN, `beelden/b-heel.json`): ellebogen 0 tot 140°, knieën 0 tot 120°, kogels in nek, schouders en heupen.
- **Links, in elkaar:** renpose met de schuif en de kogels van de add-on, nooit verder dan het bereik: rechterelleboog 140° (op de eindstop), linkerknie 95° van 120°, rechterknie 18° (GEZIEN in de json). Bij de linkerknie de gradenboog van de add-on zelf (`scharnier_boog.vorm`: boog van 0 tot de grens, streepjes per 5°, pose-lijn), als dunne buis in 3D, 1,25 keer de halve beendikte naar de camera geschoven zodat het been hem niet bedekt. De boog draaide in de render eerst de verkeerde kant op; het script kiest nu de kant waarbij de pose-lijn langs het echte dijbeen valt (afwijking 2,2°, GEZIEN in de json).
- **Rechts, uit elkaar:** hetzelfde figuur in rust, 2 keer de afstand van de Exploded view van de add-on.
- **Opmaak:** `bron/opmaak.py`, titel "One figure. 10 printable parts.", één regel wat het doet, pillen "Elbow: stops at 140°" en "Knee: bends 0° to 120°" (zelfde woorden als het paneel), onderschriften POSED en TAKEN APART. Alle getallen uit de json. Klein onderaan: "Rendered in Blender with the add-on's own joints." Renders, geen foto van een print; nergens dat het geprint is of klikt.

Opnieuw maken (Blender 5.3.0):

    cd producten/blender-gewrichten && PRO_VERSIE=1.2.12 bash e2e/maak_zip.sh betaald && cd ../..
    BW_HOEK=70 blender -b --factory-startup --python ontwerp/pro-bewijsbeeld/bron/bewijs_render.py -- /tmp/click_joints_betaald.zip <uit> b heel 24 80
    blender -b --factory-startup --python ontwerp/pro-bewijsbeeld/bron/bewijs_render.py -- /tmp/click_joints_betaald.zip <uit> b uit 24 80
    python3 ontwerp/pro-bewijsbeeld/bron/opmaak.py <uit>/b-heel.png <uit>/b-heel.json <uit>/b-uit.png <uit>/b-uit.json <fontmap met Bricolage.ttf en Inter.ttf> ontwerp/click-joints/bron/icoon.svg ontwerp/pro-bewijsbeeld/beelden bewijs-r1

De workflow `.github/workflows/pro-bewijsbeeld.yml` rendert dezelfde twee shots op 64 samples in release pro-bewijsbeeld-1.

Blinde test: set `organisatie/blindtest/sets/click-joints-pro-bewijs-heel-uit.json` (Cleave, CatPin, Split 3D Print, zelfde als de eerdere Pro-galerijbeelden).

**Uitslag ronde 1 (3 dec 07:04):** beide NIET GESLAAGD, Gemini plek 4 en 4 (`organisatie/blindtest/uitslag/click-joints-pro-bewijs-heel-uit-2026-12-03-0704.md`). Alle vier de zinnen: een houten tekenpop is te algemeen, toon een echt personage ("an actual organic action figure").

## Ronde 2 (`beelden/bewijs-r2-1920x1080.jpg`, `beelden/bewijs-r2-1200x1200.jpg`, 3 dec ±07:20)
Zelfde opzet en script, nu met het aangeklede MakeHuman-figuur (CC0 1.0, `commercie/filmpjes/studio/modellen/makehuman-base-LICENTIE.md`; zelfde figuur als `delen-mens`, dat GESLAAGD was). `BW_FIGUUR=mens` in `bron/bewijs_render.py`: de kleuren die de add-on op de gewrichten zet worden goud. De add-on meldde weer 9 gewrichten en 10 delen, ellebogen 0 tot 140°, knieën 0 tot 120°, kogels ±20° (GEZIEN, `beelden/b-heel-r2.json`). Pose: rechterelleboog 140° (stop), linkerknie 95°; pose-lijn van de boog 12,7° naast het midden van het dijbeen (GEZIEN). Camera 55° (`BW_HOEK=55`). Uit elkaar: figuur hooguit 430 px breed zodat de handen in beeld blijven.

    BW_FIGUUR=mens BW_HOEK=55 blender -b --factory-startup --python ontwerp/pro-bewijsbeeld/bron/bewijs_render.py -- /tmp/click_joints_betaald.zip <uit> b heel 48 100
    BW_FIGUUR=mens blender -b --factory-startup --python ontwerp/pro-bewijsbeeld/bron/bewijs_render.py -- /tmp/click_joints_betaald.zip <uit> b uit 48 100
    python3 ontwerp/pro-bewijsbeeld/bron/opmaak.py <uit>/b-heel.png <uit>/b-heel.json <uit>/b-uit.png <uit>/b-uit.json <fontmap> ontwerp/click-joints/bron/icoon.svg ontwerp/pro-bewijsbeeld/beelden bewijs-r2

**Uitslag ronde 2 (3 dec 07:15):** GESLAAGD, Gemini 2,0 en 1,5. **Daan #794: nee** (gradenboog op Gumroad-maat onleesbaar en scheef naast het dijbeen, "120° stop" naast "knee at 95°", elleboog op de stop achter de romp, bovenarmen uit elkaar als stompjes).

## Ronde 3 (`beelden/bewijs-r3-1920x1080.jpg`, `beelden/bewijs-r3-1200x1200.jpg`, 3 dec ±10:20)
Daans vier moet-punten:
1. **Gradenboog vlak en op de knie:** geen buis in 3D meer. De render (`BW_R3=1`) geeft heupkogel, kniescharnier (`cj_scharnier_punt` van de add-on, meebewogen met het dijbeen) en enkel als beeldfracties; de opmaak tekent de boog als 2D-laag áchter het figuur: middelpunt op het kniescharnier, 0° waar het onderbeen gestrekt zou staan (3,8° naast het verlengde van het dijbeen, omdat het been in rust al iets gebogen is), streepjes per 10°, grens op de stop van de add-on (120°), straal 140 px (16:9) en 110 px (vierkant). In 3D ligt de pose-lijn precies 95,0° van de 0°-lijn; in het beeld 96,8° (camera 80°, net niet recht van opzij), GEZIEN in de json en de uitvoer van `opmaak.py`.
2. **Eén getal groot:** "95°" groot in het gouden vlak, klein "0°" en "stop 120°" aan de uiteinden.
3. **Elleboog te zien:** camera aan de linkerkant (80°), dus nu de linkerelleboog op de 140° stop (aan de kant van de camera) en de rechterelleboog 55°; schouders 20° omlaag zodat de gebogen arm plat in beeld ligt. Dit is een andere compositie, dus opnieuw blind getest.
4. **Bovenarmen uit elkaar:** recht van voren (`BW_UIT_HOEK=0`) en de schouderkogels 20° omlaag (de grens van de add-on). De bovenarm blijft kort: dat zit in de uitvoer van Figure from rig, niet in het beeld. De schouderkogel ligt 12,5 mm onder het schoudergewricht van de rig (bot LeftArm 30 mm lang, kogel op 40% ervan), het bovenarmdeel is daardoor 20 mm tegen 35 mm voor onderarm plus hand (GEZIEN met een meetscript, figuur 220 mm). Gemeld aan de Productbouwer.

Ook rechtgezet: de kogels stonden in r1 en r2 op 25 tot 30°, boven de ±20° die de add-on meldt (de grens werd niet afgedwongen omdat het bereik op deel B leeg is). Nu alle kogels hooguit 20° (GEZIEN in `b-heel-r3.json`). Pro-zip van main, sha256 8ced62f8...

    BW_R3=1 BW_FIGUUR=mens BW_HOEK=80 blender -b --factory-startup --python ontwerp/pro-bewijsbeeld/bron/bewijs_render.py -- /tmp/click_joints_betaald.zip <uit> b heel 48 100
    BW_R3=1 BW_FIGUUR=mens BW_UIT_HOEK=0 blender -b --factory-startup --python ontwerp/pro-bewijsbeeld/bron/bewijs_render.py -- /tmp/click_joints_betaald.zip <uit> b uit 48 100
    python3 ontwerp/pro-bewijsbeeld/bron/opmaak.py <uit>/b-heel.png <uit>/b-heel.json <uit>/b-uit.png <uit>/b-uit.json <fontmap> ontwerp/click-joints/bron/icoon.svg ontwerp/pro-bewijsbeeld/beelden bewijs-r3

**Uitslag ronde 3 (3 dec 09:57):** NIET GESLAAGD, Gemini 3,0 bij beide formaten (`uitslag/click-joints-pro-bewijs-heel-uit-2026-12-03-0957.md`). Zinnen: "show the actual socket generation and keying tools instead of just a rigged pose", "a close-up detail shot of how the snap-fit mechanisms hold together", en twee keer "te niche" (dat is het product zelf, niet het beeld).

## Ronde 4 (`beelden/bewijs-r4-1920x1080.jpg`, `beelden/bewijs-r4-1200x1200.jpg`, 3 dec ±10:20)
Ronde 3 plus een rond venster met de linkerknie zoals de add-on hem snijdt: shot `knie` van `bron/bewijs_render.py`, figuur in rust, 0,6 keer de Exploded view van de add-on, camera 20°, midden van het venster op het kniegewricht (GEZIEN in `beelden/b-knie-r4.json`). Label "KNEE HINGE, as the add-on cuts it". Dit dicht ook Daans kan-punt (doorsnede of detail van één gewricht, zoals Cleave).

    BW_R3=1 BW_FIGUUR=mens BW_KNIE_HOEK=20 BW_KNIE_R=13 blender -b --factory-startup --python ontwerp/pro-bewijsbeeld/bron/bewijs_render.py -- /tmp/click_joints_betaald.zip <uit> b knie 48 100
    python3 ontwerp/pro-bewijsbeeld/bron/opmaak.py ... ontwerp/pro-bewijsbeeld/beelden bewijs-r4 <uit>/b-knie.png

**Uitslag ronde 4 (3 dec 10:10):** NIET GESLAAGD, Gemini 3,0 (16:9) en 2,5 (vierkant, één keer plek 1). Zinnen: weer "te niche", één keer "character proportions look unappealing", één keer "show a real printed photo" (doen we niet: regel 5).

## Ronde 5 (`beelden/bewijs-r5-1920x1080.jpg`, `beelden/bewijs-r5-1200x1200.jpg`, 3 dec ±10:25)
Ronde 4, maar het figuur in elkaar weer schuiner van voren (camera 65°, r2 die slaagde stond op 55°) en de gradenboog als echte cirkel in het buigvlak van de knie (straal 34 mm, middelpunt het kniescharnier, 0° naar de gestrekte enkel, pose 95,0° in 3D), met de camera in het beeld gezet en vlak achter het figuur getekend (`boog_lijnen` in `beelden/b-heel-r5.json`). Zo valt de pose-lijn in elke camerahoek precies langs het onderbeen; de boog wordt een licht platte ellips. Uit elkaar en knie gelijk aan r4.

    BW_BOOG_R=34 BW_R3=1 BW_FIGUUR=mens BW_HOEK=65 blender -b --factory-startup --python ontwerp/pro-bewijsbeeld/bron/bewijs_render.py -- /tmp/click_joints_betaald.zip <uit> b heel 48 100

## Ronde 6 (`beelden/bewijs-r6-1920x1080.jpg`, `beelden/bewijs-r6-1200x1200.jpg`, 3 dec ±13:50)
Alleen Daans moet 3 uit #801: onderschrift POSED is nu "knee at 95°" (de elleboog leest niet als hoek; de 140° staat al in de pil). Beeld verder gelijk aan r5: opnieuw gerenderd met dezelfde instellingen, Pro-zip van main (1.2.12), delen, gewrichten en pose gelijk aan `b-heel-r5.json` (GEZIEN). Galerijbeeld achteraan, nooit hoofdbeeld (besluit hoofdchat 3 dec 10:39); geen nieuwe blinde test.

    BW_R6=1 python3 ontwerp/pro-bewijsbeeld/bron/opmaak.py ... ontwerp/pro-bewijsbeeld/beelden bewijs-r6 <uit>/b-knie.png

## Ronde 6 in 2:1 (`beelden/bewijs-r6-2400x1200.jpg`, 3 dec ±16:05, #806)
Superhive wil 2:1. Zelfde inhoud en tekst als `bewijs-r6-1920x1080.jpg`, alles 1200/1080 groter; de 267 px extra breedte zit tussen de tekstkolom en de figuren (de hand raakt de titel nu niet meer). Opnieuw gerenderd met de r6-instellingen (Blender 5.3.0 lokaal, Pro-zip 1.2.12 van main); delen 10, gewrichten 9, pose en boog gelijk aan `b-heel-r5.json` (GEZIEN). Geen blinde test (galerijbeeld achteraan, besluit 3 dec 10:39).

    BW_R6=1 BW_21=1 python3 ontwerp/pro-bewijsbeeld/bron/opmaak.py <uit>/b-heel.png <uit>/b-heel.json <uit>/b-uit.png <uit>/b-uit.json <fontmap> ontwerp/click-joints/bron/icoon.svg ontwerp/pro-bewijsbeeld/beelden bewijs-r6 <uit>/b-knie.png
