# Controle van de vier verslagen (1 dec 2026)

Onafhankelijke controle: elk punt opnieuw opgehaald bij de bron met curl (API of pagina) of WebSearch. Cijfers zijn van vandaag; kleine verschillen (+1, +3) komen door nieuwe downloads sinds het verslag.

## Uitslag per bewering

**1. MakerWorld-cijfers: KLOPT.** GEZIEN via `makerworld.com/api/v1/design-service/design/<id>`.
- Hinge Generator (Maochen, [2146969](https://makerworld.com/models/2146969)): 11.535 dl, 4.709 prints, 6.588 likes. Licentie MakerWorld Exclusive.
- Print In Place Parametric Ball Joints (KMM, [1783881](https://makerworld.com/models/1783881)): 14 dl, 6 prints, 23 likes.
- Bearing Generator (Koolm, [1083205](https://makerworld.com/models/1083205)): 41.399 dl.
- Ball joint for action figure with boolean model (Kunihiko Chan, [2017922](https://makerworld.com/models/2017922)): 2.225 dl, 1.063 prints, 1.143 likes.
- Geen populaire generator voor figuurgewrichten: **KLOPT**. Zelf gezocht (GEZIEN, search-API, top 50 per zoekterm, gefilterd op Customize-knop): "action figure joint" 0 generatoren, "poseable joint" 0, "figure joint" 1 (een 3 tot 6-weg-verbinder, 1.891 dl, geen figuurgewricht), "hinge stop" alleen een gewoon scharnier (964 dl) en een deurstopper. "ball socket parametric" geeft alleen kogels voor stofzuigers, armen en een kale bolgenerator (165 dl). De populairste figuurgewrichten zijn allemaal vaste STL's: "Ball Joint" (Mr_Axell) 3.314 dl, "Dummy 13 Joints+" 7.917 dl, "Modular Ball Socket Joints, TPU Insert" 362 dl.

**2. Dummy 13: cijfers KLOPPEN, maar de MakerWorld-bron is een ander model dan gedacht.**
- Printables [593185](https://www.printables.com/model/593185): 226.148 dl (GEZIEN, GraphQL). Let op: dit is de pagina met de **BETA-bestanden**; v1.0 staat op een aparte pagina die niet is meegeteld, dus het echte totaal ligt hoger.
- MakerWorld "Dummy 13 | V1 Kit Card" ([652841](https://makerworld.com/models/652841)): 120.078 dl (GEZIEN). Maar de maker is **Vasichkin**, niet de ontwerper (soozafone / Lucky 13 Toys), en de licentie is **CC BY-NC-SA** (geen commercieel gebruik). Het is een remix (kit card), niet het origineel.
- "Dummy 13 Easy | Stronger Joints" (KingTut Design, [1843283](https://makerworld.com/models/1843283)): 32.335 dl, 25.057 prints (GEZIEN). Licentie Standard Digital File License (niet CC).
- **Licentie van het origineel: CC BY 4.0** (GEZIEN, tekst op de Printables-pagina): delen, remixen en ook prints verkopen mag, met naamsvermelding "DUMMY 13 Printable Jointed Figure © 2023 by Lucky 13 Toys is licensed under CC BY 4.0". De maker vraagt de naam Dummy 13 te houden en het niet als eigen product te brengen. Een gewrichtenset voor Dummy 13 mag dus, mits gebaseerd op de Printables-bestanden van soozafone en niet op de NC-SA kit card of het "Stronger Joints"-model.

**3. Cura Marketplace: KLOPT, met een kanttekening.** GEZIEN via [de API](https://api.ultimaker.com/cura-packages/v1/cura/v8/packages?package_type=plugin): 55 plugins, Mesh Tools 1.569.663 dl. Geen prijsveld; woorden als "price" komen alleen voor bij Material Cost Tools en een printernaam (Monoprice), dus allemaal gratis. Geen plugin met joint, hinge of articul. Kanttekening: Mesh Tools is niet de grootste, Settings Guide heeft 1.676.440 (verslag 3 noemt hem wel, dus geen fout). De lijst is die voor Cura SDK v8; oudere plugins kunnen buiten deze telling vallen (GOK).

**4. Autodesk: KLOPT.** Ball Pivot Joint Creator: $1.99 eenmalig, plus een gratis proefplan, eerste uitgave 7 apr 2016, laatste uitgave 4 aug 2023 (GEZIEN, paginadata op [marketplace.autodesk.com](https://marketplace.autodesk.com/apps/2db601c9-adf8-4d56-b79f-97703b14c5aa)). Commissie: de Publisher Agreement zegt letterlijk "Autodesk has set a commission rate of 0.0%, which rate may be modified from time to time" (GEZIEN, [Publisher.pdf](https://apps.autodesk.com/Content/pdf/Publisher.pdf), art. 20.10). Wel: Autodesk mag dit op elk moment wijzigen, en betaalkosten gaan er eerst af.

**5. BOOTH: KLOPT, uitbetaling deels indirect.**
- Kosten 5,6% + ¥45 per transactie sinds 28 okt 2025, was 5,6% + ¥22 (DERDEN, [gamebusiness.jp](https://www.gamebusiness.jp/article/2025/07/24/24711.html)).
- "Pose to Print" (Meshwright): ¥2.450, sinds 3 nov 2026, 3 wishlists (GEZIEN, [booth.pm item 9089234](https://booth.pm/ja/items/9089234)).
- Buitenlandse PayPal: [announcement 562](https://booth.pm/announcements/562) (GEZIEN) zegt alleen dat Thaise PayPal-rekeningen sinds maart 2022 weer uitbetaald worden. Dat laat zien dat buitenlandse PayPal als uitbetaalroute bestaat, maar een Nederlandse rekening, de PayPal-kosten en welke papieren BOOTH vraagt zijn niet gezien. Verslag 1 zet dit in de tabel als GEZIEN; het is een afleiding (beter: GOK, met bron).

**6. Lemon Squeezy en ArtStation: KLOPT.** Lemon Squeezy maakte op 16 nov 2026 bekend dat het stopt, sloot nieuwe winkels af en stopt met betalingen op 31 mrt 2027 (DERDEN, [checkoutpage.com](https://checkoutpage.com/blog/lemon-squeezy-shutting-down)). ArtStation Marketplace stopt met bestellingen op 18 dec 2026, Gumroad neemt afrekenen over, winkels blijven zichtbaar (DERDEN, [tutkit.com 19 nov](https://www.tutkit.com/en/news/1147-artstation-marketplace-closes-on-december-18-gumroad-takes-over-sales)). Beide zijn bronnen van derden, geen eigen aankondiging gezien.

**7. Blender Artists en BlenderNation: deels.**
- De draad bestaat: "Help Creating a Custom Articulated 3D-Printable Figure", 31 okt 2026, 4 berichten (GEZIEN, [blenderartists.org/t/1656400](https://blenderartists.org/t/1656400)). **"Vraagt precies ons ding" is te sterk.** De vrager wil hulp bij het modelleren van een eigen figuur van 114 mm met zichtbare kogelgewrichten, is nog niet begonnen en is beginner. Hij vraagt geen tool, en Click Joints werkt op een gerigd model dat hij nog niet heeft. Een antwoord met link kan, maar moet eerst echt helpen met de aanpak, anders leest het als reclame.
- Geen draad over Click Joints op Blender Artists: KLOPT (GEZIEN, zoek-json; SlicerJoint Pro en RigFlow staan er wel).
- BlenderNation Submit News: **KLOPT met voorbehoud** (GEZIEN, [submit-news](https://www.blendernation.com/submit-news/)). Het formulier vraagt "Is your post about a commercial product or service?"; commerciële berichten vragen Patreon "Commercial Blender User" of EUR 25 per bericht. Dat een gratis add-on gratis is, staat er niet letterlijk; het volgt uit "nee" op die vraag. Een gratis versie die naar een betaalde Pro verwijst kan door de redactie als commercieel worden gezien (GOK).

**8. itch.io: KLOPT.** "LayerMechanic, Dovetail Maker (Blender add-on)" $12 van EslamLabs en "PrintForge Split & Pin" $15 van HAMON Works staan in de zoekuitslag (GEZIEN, [itch.io zoeken](https://itch.io/search?q=blender+joints+3d+print)). Beide Blender-add-ons voor meerdelige 3D-prints (zwaluwstaart, splitsen met pennen); geen kogels of scharnieren.

**9. manifold: KLOPT.** PyPI `manifold3d` 3.5.5 en npm `manifold-3d` 3.5.5, allebei uit [github.com/elalish/manifold](https://github.com/elalish/manifold) (GEZIEN, pypi.org en registry.npmjs.org). Dat Blender 4.5 de Manifold-solver in de Boolean-modifier gebruikt, staat in onze eigen architectuur (GEZIEN door verslag 3) en is algemeen bekend; de releasenotes van Blender heb ik niet opnieuw gelezen.

## Andere fouten en tegenstrijdigheden

1. **Verslag 1 zegt dat MakerWorld curl blokkeert** (open vragen: "de site blokt curl"); verslag 4 en deze controle halen MakerWorld zonder moeite op via de API. De open vraag in verslag 1 over beweegbare figuren op MakerWorld is dus wel te beantwoorden en deels al beantwoord in verslag 4.
2. **Verslag 4, advies 2** noemt Dummy 13 "226.147 dl Printables, 120.076 MakerWorld" als één figuur. Het MakerWorld-getal hoort bij de NC-SA kit card van een ander, niet bij het origineel. Voor de licentievraag (die verslag 4 open laat): origineel is CC BY 4.0, zie punt 2.
3. **Verslag 4, advies 1** zegt "geen concurrent met meer dan 25 downloads". Dat klopt alleen voor generatoren voor figuurgewrichten (KMM 14, Articulated Dragon 21, Character Creator 1). In dezelfde tabel staan wel parametrische kogels met meer: Vacuum Adapter 606 en "2 ball joint adapter" 32, plus Articulated Caterpillar 39. Geen echte figuurconcurrent, maar de zin moet preciezer.
4. **Verslag 1 zet "uitbetalen naar buitenlandse PayPal" als GEZIEN** en noemt de uitbetaalkosten tegelijk als open vraag. Het is een afleiding uit de Thaise melding, zie punt 5.
5. Verslag 3 en 4 noemen hetzelfde model (2017922) met andere kenmerken: verslag 3 "2.225 dl en 1.063 prints", verslag 4 "2.225 dl, 1.143 likes". Beide kloppen; geen fout, wel twee verschillende cijfers die door elkaar kunnen gaan.
6. Verslag 3 en 4 zetten de MakerWorld-generator op een andere plek (3 en 1). Geen tegenspraak in feiten, wel in volgorde; de hoofdchat moet kiezen.

## Telling
9 beweringen: 6 helemaal juist (1, 3, 4, 6, 8, 9), 3 met een correctie (2: MakerWorld-bron en licentie; 5: uitbetaling naar PayPal afgeleid, niet gezien; 7: de draad vraagt geen tool, BlenderNation-gratis met voorbehoud). Geen enkel cijfer was verzonnen of fout.
