# Feiten onder het masterplan Click Joints, 10 dec 2026

Gecontroleerd voor de outreach-mails (deel 2 en 4.1 van het masterplan). Webpagina's met `curl`, zoeken via een zoekmachine. Label per cijfer: GEZIEN (zelf op de pagina gelezen, 10 dec), DERDEN (andere bron, met link), GOK.

## 1. VRoid 3D-printservice: klopt, maar het was pixivFACTORY, geen functie in VRoid Hub

- **Wat het was:** "VRoid Studio x pixivFACTORY", een printdienst van pixiv. Je zette in VRoid Studio een pose en exporteerde een printbestand; pixivFACTORY printte een figuur van 10, 12 of 15 cm (geen beweegbare figuur, een vast beeldje in een pose). Start 16 feb 2021. DERDEN: https://cgworld.jp/news/service/2102-pixivfactoryvroid.html (prijs toen ¥9.900 tot ¥21.780).
- **Gestopt:** de oude pagina `https://factory.pixiv.net/vroid` stuurt nu door naar `https://factory.pixiv.net/archive/vroid`. In de code van die archiefpagina staat bij de dienst "VRoid Studio で作成したキャラクターを pixivFACTORY で簡単に3Dプリントできる" de zin **"※ このサービスは終了しました"** ("deze dienst is beëindigd"). GEZIEN (curl van de pagina en de bijbehorende JS, 10 dec).
- **Wanneer:** geen datum of aankondiging gevonden. De archiefpagina bestond al op 17 jun 2025 (eerste opname in het Internet Archive, GEZIEN via de CDX-lijst). Dus: gestopt, uiterlijk juni 2025. Exacte datum: onbekend.
- **pixivFACTORY zelf** draait nog (homepage 200, GEZIEN; nieuwe diensten in 2026, DERDEN: https://www.zaikei.co.jp/releases/2156071/).
- **Wat mag in een mail:** "VRoid's official 3D print service (with pixivFACTORY) has ended" klopt. Niet zeggen "shut down recently" of een datum. Niet beweren dat duizenden mensen nu zoeken (GOK, geen bron). Ook in de BOOTH-tekst klopt "VRoid公式3Dプリントサービス終了後も".

## 2. Concurrenten

| Naam | Wat we zagen | Label | Bron |
|---|---|---|---|
| Cleave (v4ss3ur) | **600+ verkopen** op Superhive, nu **$19,55** in de aanbieding (normaal **$23**), 5 ratings, gepubliceerd "3 months ago". Splitst modellen met pennen, deuvels, magneten en ook "Ball Joints" (titel). | GEZIEN | https://superhivemarket.com/products/cleave |
| Cleave op Gumroad | Niet gecontroleerd. Het masterplan zegt "580+ Superhive + Gumroad"; op Superhive alleen al 600+. | GOK | |
| JointLab (jointlab3d) | **$65**, **30+ verkopen**, 3 ratings, gepubliceerd "5 months ago". | GEZIEN | https://superhivemarket.com/products/jointlab- |
| JointLab gratis webtool | Niet gezien. | GOK | |
| JointLab gratis webtool | Knop "USE ONLINE, FREE" op de winkelpagina. | GEZIEN | https://superhivemarket.com/products/jointlab- |
| NunnBreakable: NB Figure Joints | Wel een add-on: **NB Figure Joints, $25** op Superhive, gepubliceerd "17 days ago" (dus rond 23 nov 2026), geen verkoopteller en geen ratings zichtbaar. Belooft van een vast model een "fully articulated" actiefiguur te maken (kogels, scharnieren). Eigen YouTube-film "Turn ANY 3D Model Into an ACTION FIGURE! Blender Auto Joints Tutorial", 16 okt 2026, 1.094 weergaven (GEZIEN, curl). Leest geen rig en noemt geen eindstop (DERDEN, `organisatie/lat/click-joints-pro.md`). | GEZIEN | https://superhivemarket.com/products/nb-figure-joints, https://www.youtube.com/watch?v=IBObASfadOo |
| NunnBreakable als maker | Patreon "3D Print files and lessons" (GEZIEN, https://www.patreon.com/cw/NunnBreakable; aantal leden niet zichtbaar met curl). Printables: 383 uploads, 193 volgers, lid sinds 28 apr 2024 (DERDEN, zoekresultaat van https://www.printables.com/@NunnBreakable; curl gaf 403). "~2 maanden oud" klopt voor de add-on, niet voor de maker. | GEZIEN / DERDEN | zie links |
| FlexySliceSTL (TomczukCustoms) | Programma dat vaste STL's flexibel maakt (patronen Hex, Fish, Soft Square). Crowdfunding op MakerWorld, "initial funding target has already been reached", bericht van 28 sep 2026. Aantal backers (90+) en prijzen ($43 tot $199) niet gezien: MakerWorld geeft 403 aan curl. | DERDEN | https://forum.bambulab.com/t/stl-models-into-articulated-prints-flexyslicestl/259062, campagne https://makerworld.com/en/crowdfunding/358-flexyslicestl-make-your-models-move |

## Wat dit betekent voor de teksten
- De VRoid-zin mag in sjabloon 1, in de vorm "VRoid's official 3D print service has ended". Zeg erbij dat het een vast beeldje was, of zeg niets over hoe het was.
- Cleave verkoopt meer dan het masterplan zegt (600+ alleen Superhive) en noemt zelf al "Ball Joints". "Cleave is alleen een splitter" is dus te kort door de bocht: wat wij wel hebben (rig lezen, scharnier met eindstop, buigcheck) moeten we laten zien, niet beweren dat Cleave geen gewrichten doet.
- Concurrenten nooit bij naam in een mail.
