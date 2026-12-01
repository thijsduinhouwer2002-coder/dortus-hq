# 4. Printsites en echte vraag (Click Joints)

Gemeten op 1 december 2026, rond 23:00 Nederlandse tijd. GEZIEN = zelf gelezen via API of pagina (link erbij). DERDEN = een ander zegt het (link). GOK = eigen schatting met reden.
API's: MakerWorld `makerworld.com/api/v1/search-service/select/design2?keyword=...` (veld `customizedByMakerLab` = het model heeft een Customize-knop), Printables GraphQL `api.printables.com/graphql/` (`searchPrints2`, met `paid:free|paid` en `ordering:popular`).

## Overzicht per platform

| Platform | Wat verkoopt of werkt | Cijfers | Wat Dortus er kan doen | Bron |
|---|---|---|---|---|
| MakerWorld (generatoren) | Generatoren voor scharnieren, beugels en verbinders doen het goed; voor figuurgewrichten is er bijna niets | Hinge Generator (Maochen) 11.535 downloads, 4.709 prints, 6.588 likes, 113 boosts; Bracket Generator (Koolm) 8.769 dl, 221 boosts; Flat Hinges GENERATOR (ZiMADE) 5.561 dl. GEZIEN | Eigen OpenSCAD "joint generator" voor figuren (kogel, scharnier met eindstop, speling, teststrip) | [hinge](https://makerworld.com/models/2146969), [bracket](https://makerworld.com/models/1145333), [flat](https://makerworld.com/models/2267668) |
| MakerWorld (beweegbare figuren) | Gratis flexi- en articulated dieren en Dummy 13 | Articulated Axolotl 59.447 dl / 39.911 prints; longboi snake 21.997 dl; Dummy 13 V1 Kit Card 120.076 dl / 81.143 prints; "Dummy 13 Easy, Stronger Joints" 32.335 dl. Zoekterm "articulated" 3.865 treffers, "flexi" 4.197, "ball joint" 2.174. GEZIEN | Figuren gemaakt met Click Joints als etalage; een gewrichtenset voor Dummy 13 (licentie eerst nakijken) | [axolotl](https://makerworld.com/models/989796), [dummy13](https://makerworld.com/models/652841), [stronger](https://makerworld.com/models/1843283) |
| MakerWorld (losse gewrichten) | Gewrichten om in een eigen model te zetten | "Ball joint for action figure with boolean model" (Kunihiko Chan) 2.225 dl, 1.143 likes; "Ball Joint" (Mr_Axell) 3.314 dl; "Articulated Toy Template, Free Flexi Joint" 3.138 dl. GEZIEN | Dit is precies ons gebruik: gewricht in eigen figuur. Gratis set met verwijzing naar Click Joints | [boolean](https://makerworld.com/models/2017922), [ball](https://makerworld.com/models/509511), [template](https://makerworld.com/models/2347643) |
| MakerWorld (geld) | Geen verkoop per model; wel punten (cadeaubonnen of geld bij exclusieve modellen), boosts en een commerciële licentie per maand | Formule eind 2024: grofweg 1 boost = 1 USD, 40 downloads = 1 USD, 20 prints = 1 USD. DERDEN. Sinds juni 2025 een verborgen formule die ook originaliteit, complexiteit en presentatie weegt. DERDEN. Commerciële licentie via lidmaatschap sinds februari 2025. DERDEN. Betaalde modellen bestaan niet; verzoek mei 2026 nog open. DERDEN | Geld komt hier niet uit verkoop maar uit punten en boosts; MakerWorld vooral als trechter naar Pro | [forum 2024](https://forum.bambulab.com/t/how-much-money-do-you-earn-on-makerworld/119890), [punten 2025](https://forum.bambulab.com/t/why-we-re-upgrading-our-points-system/172869), [licentie](https://forum.bambulab.com/t/empowering-our-creators-with-new-commercial-license-membership/145511), [verzoek](https://forum.bambulab.com/t/add-paid-one-time-purchase-models-directly-on-makerworld/253854) |
| Printables | Gratis articulated dieren en Dummy 13 domineren; betaald is klein | "articulated" 6.311 gratis / 1.287 betaald; "flexi" 7.973 / 1.074; "poseable" 2.222 / 52; "action figure" 574 / 14; "print in place" 4.918 / 210; "ball joint" 453 / 2; "articulated figure" 258 / 7; "ball jointed doll" 5 / 0; "ball joint generator" 0 / 0; "joint generator" 3 / 0; "hinge generator" 5 / 0. GEZIEN | Gratis teststrip en gewrichtenset; later een betaald figuur van $5 | API, zie boven |
| Printables top articulated | Dummy 13 en draken | DUMMY 13 (soozafone) 226.147 dl; Cute Mini Octopus 200.807; Articulated Night Spirit 157.095; LUCKY 13 137.653; Water Dragon 134.838. GEZIEN | Laat zien dat figuren met gewrichten de grootste trek hebben | [dummy13](https://www.printables.com/model/593185), [octopus](https://www.printables.com/model/178035) |
| Printables betaald | Dezelfde grote makers zetten er betaalde modellen naast | Dragon action figure (soozafone) prijs 4,9, 2.856 likes; Articulated Dragon (McGybeer) 5,00, 1.918 likes; PAM Poseable Artist's Model 6,3; FlexiDinos 3,5 tot 7,0. Downloads van betaalde modellen geeft de API niet. GEZIEN. Munt staat niet in de API; GOK: USD | Prijspunt voor een eigen figuur: rond 5 | [dragon](https://www.printables.com/model/1335739), [PAM](https://www.printables.com/model/1189615) |
| Thingiverse | Customizer bestaat nog, maar staat bekend als traag en buggy | Volgens Tom's Hardware gaf de customizer "increasingly buggy results". DERDEN. MyMiniFactory kocht Thingiverse (februari 2026): 8 miljoen+ gebruikers, 6 miljoen+ objecten, 70 miljoen+ paginaweergaven per maand, plan om makers te laten verdienen. DERDEN | Het .scad-bestand er gratis bij zetten kost weinig; niet op bouwen | [Tom's](https://www.tomshardware.com/3d-printing/myminifactory-acquires-thingiverse-to-save-3d-printing-file-sharing-from-ai-thingverse-has-eight-million-users-and-2-5-million-things), [3DPI](https://3dprintingindustry.com/news/interview-thingiverse-reboot-targets-creator-pay-tools-and-tighter-ai-controls-after-myminifactory-acquisition-248928/) |
| Patreon | Abonnementen met maandelijkse flexi-modellen; hier zit het grote geld | Flexi Factory: plek 2 in 3D printing, 7.332 betalende leden, geschat $22K tot $64K per maand. Cinderwing3D: plek 5, 6.300 betalende leden, $19K tot $55K. Nummer 1 is One Page Rules (11.496). Bijna alle top 6 dalen over 3 maanden (Cinderwing3D -704). DERDEN (Graphtreon) | Lange weg; pas zinnig met een vaste stroom eigen figuren | [Flexi Factory](https://graphtreon.com/creator/flexifactory), [Cinderwing3D](https://graphtreon.com/creator/cinderwing3d), [top](https://graphtreon.com/top-patreon-creators/3d-printing) |
| MyMiniFactory | Winkel en Tribes; veel flexi-draken (Remb Studios, Flexi Leaf Dragon) | MMF zegt meer dan $100 miljoen aan makers uitgekeerd, bijna een miljoen betalende klanten. DERDEN. Prijzen per model: niet gezien (403) | Figuren of Joint Kit verkopen; nu niet vooraan | [Tom's](https://www.tomshardware.com/3d-printing/myminifactory-acquires-thingiverse-to-save-3d-printing-file-sharing-from-ai-thingverse-has-eight-million-users-and-2-5-million-things) |
| Cults3D, Thangs, Etsy | Flexi- en articulated STL's, ook als bundel; Thangs heeft lidmaatschappen per maker | Aantallen en prijzen niet gezien (curl 403, zoekresultaten zonder prijs) | Niet vooraan | [Etsy voorbeeld](https://www.etsy.com/listing/4431908628), [Thangs](https://thangs.com/marketplace/memberships/category/Sculpture%20%26%20characters) |

## Bestaande generatoren (concurrenten)

Op MakerWorld (GEZIEN via API, alleen modellen met Customize-knop):

| Model | Maker | Datum | Downloads / prints / likes | Wat het doet |
|---|---|---|---|---|
| [Hinge Generator](https://makerworld.com/models/2146969) | Maochen | dec 2025 | 11.535 / 4.709 / 6.588 | deur- en doosscharnieren, geen figuren |
| [Flat Hinges GENERATOR](https://makerworld.com/models/2267668) | ZiMADE | jan 2026 | 5.561 / 3.671 / 2.852 | platte scharnieren |
| [Hinges GENERATOR, Print in Place](https://makerworld.com/models/1663172) | ZiMADE | aug 2025 | 3.419 / 1.901 / 951 | print-in-place scharnier |
| [Parametric Flexi Rex](https://makerworld.com/models/1920496) | Cenwulf | okt 2025 | 2.357 / 1.778 / 429 | één flexi-dino met instellingen |
| [Custom Hinge generator!](https://makerworld.com/models/2646057) | musielovsky | apr 2026 | 986 / 340 / 1.576 | scharnieren |
| [Customizable Ball Joint Vacuum Adapter](https://makerworld.com/models/2122991) | zomb | dec 2025 | 606 / 287 / 276 | kogel voor stofzuigerslang |
| [Parametric Universal Joint Generator](https://makerworld.com/models/1727284) | CorwineCustoms.3D | aug 2025 | 137 / 56 / 93 | kruiskoppeling |
| [Personalized Articulated Caterpillar Generator](https://makerworld.com/models/2890356) | mazalo | jun 2026 | 39 / 14 / 10 | rups met naam |
| [2 ball joint adapter parametric](https://makerworld.com/models/2641542) | DimON | apr 2026 | 32 / 14 / 11 | kogeladapter |
| [Create Your Own Articulated Dragon!](https://makerworld.com/models/3616468) | FlexyMaker | nov 2026 | 21 / 9 / 9 | draak samenstellen |
| [Print In Place Parametric Ball Joints](https://makerworld.com/models/1783881) | KMM | sep 2025 | 14 / 6 / 23 | kogelgewricht, print-in-place |
| [Customizable Character Creator Studio](https://makerworld.com/models/3582655) | J3Dee | nov 2026 | 1 / 0 / 3 | figuur samenstellen |

Conclusie (GEZIEN): er is geen generator voor gewrichten van figuren die aanslaat. De paar die bestaan (KMM, J3Dee, FlexyMaker) zitten onder de 25 downloads. Scharniergeneratoren halen wel 3.000 tot 11.500 downloads. Een goede figuurgewrichtgenerator heeft het veld dus voor zich, maar of de vraag even groot is als bij scharnieren is niet bewezen (de zwakke concurrenten zijn ook zwak gemaakt; GOK).
Op Printables zijn er geen generatoren met deze namen: "ball joint generator" 0, "joint generator" 3, "hinge generator" 5 (GEZIEN). Thingiverse: niet gemeten (API vraagt een sleutel).
Niet-parametrische maar wel concurrent voor ons gebruik: [Ball joint for action figure with boolean model](https://makerworld.com/models/2017922) (2.225 dl, 1.143 likes) en [Ball Joint for fidget or other with blend file](https://makerworld.com/models/1155413) (97 dl): mensen willen een gewricht dat ze in hun eigen model snijden. GEZIEN.

## Zoekvraag (e)

- Google Trends voor "ball joint generator", "articulated figure 3d print", "print in place joint": niet vastgesteld (Trends laat zich niet met curl lezen).
- Vervangend signaal, GEZIEN: op Printables geeft "ball joint generator" 0 treffers en "articulated" 7.598; op MakerWorld heeft "Dummy 13" 2.789 treffers en de top Dummy 13-modellen samen ver over 200.000 downloads. De vraag zit bij figuren en dieren, niet bij het woord "generator".
- GOK: wie "ball joint" zoekt, zoekt een onderdeel; wie "articulated" zoekt, zoekt een kant-en-klaar figuur. Een generator moet dus onder figuurwoorden gevonden worden (articulated, poseable, action figure joint, Dummy 13).

## Klachten over gewrichten (f)

| Datum | Klacht | Bron |
|---|---|---|
| 24 jun 2024 | Kogelgewrichten van "13-poppetjes" worden met de tijd losser; antwoord: lagen schuren elkaar weg, geen goede oplossing (626 keer bekeken). DERDEN | [Bambu forum](https://forum.bambulab.com/t/the-dolls-spherical-joints-will-loosen-over-time/83378) |
| 5 jan 2025 | Apart model "Dummy 13, Fixing Loose Joints", 546 downloads. GEZIEN | [Printables](https://www.printables.com/model/925066) |
| 2025 | "Dummy 13 Easy, Stronger Joints": 32.335 downloads, 25.057 prints op MakerWorld; sterkere gewrichten zijn een eigen markt. GEZIEN | [MakerWorld](https://makerworld.com/models/1843283) |
| datum niet gezien | "Action Figures, Methods to stop Rag Doll Effect" (figuren die hun pose niet houden). DERDEN, alleen titel gezien | [Formlabs forum](https://forum.formlabs.com/t/action-figures-methods-to-stop-rag-doll-effect/28524) |
| jun 2026 | TBJ RigBuddy kiest voor TPU-kogelgewrichten als oplossing (183 dl, 659 likes). GEZIEN | [MakerWorld](https://makerworld.com/models/2890695) |
| 2022 tot 2025 | Teststrips voor passing zijn er nauwelijks: Printables "joint tolerance test" 9 treffers, beste echte strip 445 downloads. GEZIEN | [Printables](https://www.printables.com/model/202568) |

## Top 5 voor Dortus, op volgorde, met reden

1. **MakerWorld-generator "Figure Joint Generator" (OpenSCAD, Customize-knop, exclusief).** Kogel, scharnier met eindstop, speling, teststrip in één. Reden: geen concurrent met meer dan 25 downloads, terwijl scharniergeneratoren 3.000 tot 11.500 halen (GEZIEN). Levert punten en boosts op (orde van tientallen tot honderden dollars per maand bij een hit; GOK op basis van 1 boost ≈ 1 USD, DERDEN 2024) en vooral bereik naar Click Joints Pro. Snel te maken uit onze rekenkern.
2. **Gewrichtenset voor Dummy 13 in meerdere spelingen (los en als generatorpreset).** Reden: Dummy 13 is het grootste beweegbare figuur op beide sites (226.147 dl Printables, 120.076 MakerWorld) en losse gewrichten zijn een bekende klacht; "Stronger Joints" haalde 32.335 downloads (GEZIEN). Eerst de licentie van Dummy 13 nakijken (remix toegestaan of niet).
3. **Gratis "Fit test strip" als los model op MakerWorld en Printables, met link naar Click Joints.** Reden: bijna geen aanbod (9 treffers op Printables), wel een echte klacht over speling; kost een dag en is de eerlijkste etalage van wat de add-on doet.
4. **Gratis gewrichtenset om in een eigen figuur te snijden (kogel en scharnier, met .blend).** Reden: "Ball joint for action figure with boolean model" haalt 2.225 dl en 1.143 likes (GEZIEN): dit is letterlijk het Click Joints-gebruik, en elke download is iemand die Blender of iets dergelijks gebruikt.
5. **Later: betaalde figuren rond $5 op Printables, daarna eventueel Patreon.** Reden: 1.287 betaalde articulated modellen op Printables, prijzen 3,5 tot 7 (GEZIEN); Flexi Factory en Cinderwing3D halen geschat $19K tot $64K per maand (DERDEN), maar dat vraagt een vaste stroom figuren van topniveau en de toppers dalen in leden. Thingiverse alleen als gratis bijplaatsing van het .scad-bestand.

## Wat ik niet kon vaststellen

- Google Trends voor alle drie de zoektermen (niet met curl leesbaar).
- Downloads van betaalde Printables-modellen (API geeft null) en de munt van het prijsveld.
- Cults3D, MyMiniFactory, Thangs en Etsy: verkoopaantallen en prijzen (403 of geen prijs in zoekresultaten). 3D Zip Guy, McGybeer en soozafone staan niet op Graphtreon.
- Thingiverse Customizer: of hij nu (december 2026) werkt, en hoe populair joint-generators daar zijn (API vraagt sleutel).
- De huidige puntenformule van MakerWorld (sinds juni 2025 geheim); bedragen hierboven zijn van eind 2024.
- Reddit-klachten met datum (Reddit gaf 403).
- Of een figuurgewrichtgenerator echt zoveel downloads haalt als een scharniergenerator (zwakke concurrenten bewijzen nog geen vraag).
