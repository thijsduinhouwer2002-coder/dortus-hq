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
