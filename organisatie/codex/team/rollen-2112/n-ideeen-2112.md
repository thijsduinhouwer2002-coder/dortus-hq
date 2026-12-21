# N1 N2 N4 · ideeën TIEN-2112 · 21 dec 2026, 20:59 tot 21:04 NL

Rollen N1 Probleemzoeker, N2 Marktvraag en N4 Concurrentie, door één Claude-agent. Codex beslist.
Bronnen gelezen met curl (Bambu-forum via Discourse-json, Steam, BlenderNation, Fiverr) en WebSearch. Superhive gaf een Cloudflare-blokkade op curl; prijzen van Superhive komen daarom uit zoekfragmenten en staan als DERDEN. Reddit gaf geen json (geblokkeerd); geen Reddit-bron hieronder.

Korte uitkomst: drie problemen met gedateerde vraag gevonden. Bij alle drie bestaat al een vervanger die het grootste deel doet. Geen van de drie is aantoonbaar nieuw. Alleen idee 2 heeft een overblijvend verschil dat bij ons publiek past.

## Idee 1 · Textuur of AI-model naar meerkleurenprint (AMS)

**N1 probleem.** Makers hebben een model met textuur (Meshy, Hunyuan, scan) en willen het in kleur printen. De slicer leest geen afbeeldingstextuur, dus ze schilderen vlakken met de hand of zoeken een omzetter.
- Bambu-forum, 24 apr 2025: "Import colored obj file", 3401 keer bekeken, 6 berichten (GEZIEN, json) https://forum.bambulab.com/t/import-colored-obj-file/164083
- Bambu-forum, 4 feb 2026: "Cant Import colored OBJ in Bambu Studio", 1685 keer bekeken, 20 berichten (GEZIEN) https://forum.bambulab.com/t/cant-import-colored-obj-in-bambu-studio/231257
- Bambu-forum, 28 mei 2026: verzoek om automatische paletreductie voor honderden kleuren, 694 keer bekeken, 33 berichten (GEZIEN) https://forum.bambulab.com/t/bambu-studio-requesst-for-automatic-palette-reduction-for-hundreds-of-colors/253904
- Noodoplossing van een maker zelf, 26 mei 2026: "FullSpectrum Studio", eigen tool die duizenden kleuren terugbrengt naar hooguit 32, 2648 keer bekeken, 20 berichten (GEZIEN) https://forum.bambulab.com/t/fullspectrum-studio-automatic-palette-reduction-for-hundreds-of-colors/253789
- Ouder: Bambu-forum 18 okt 2023, handmatig schilderen kost veel tijd bij gedetailleerde meshes, 771 keer bekeken (GEZIEN) https://forum.bambulab.com/t/multi-color-printing/31896

**N2 betaling.**
- Vraagprijs: meerdere Fiverr-diensten "color split STL and convert to multicolor 3MF for Bambu" bestaan (DERDEN, bv. https://fiverr.com/valor3d/color-split-stl-and-convert-to-multicolor-3mf-for-bambu-studio-printing). Aantal betaalde opdrachten per dienst niet gezien.
- Betaalde add-ons op Superhive: Texture to Filament Colors, AMS Splitter, 3MF Magic Solver (DERDEN, zoekfragmenten; prijs en verkoopaantal niet gezien door Cloudflare).
- Bewezen betaling: niet gezien.

**N4 vervangers.**
- Sterkste: Meshy zelf heeft een Multi-Color Printing-modus die textuur naar een kant-en-klare AMS-3MF omzet, en Meshy werkt samen met MakerWorld (DERDEN, maart 2026: https://3dprintingindustry.com/?p=250281 en https://help.meshy.ai/en/articles/15029992-how-to-get-multi-color-prints-with-meshy).
- Gratis: PrintPal AMS-omzetter in de browser, GLB of OBJ naar 3MF met 2 tot 8 kleuren (DERDEN, https://printpal.io/tools/ams-converter). Bambu Studio leest OBJ met MTL en koppelt kleuren aan de AMS (DERDEN, forum sinds mei 2024: https://forum.bambulab.com/t/how-do-you-do-the-new-obj-with-mtl-feature/75622).
- Overblijvend verschil: hooguit betere kleurgrenzen bij fijne textuur. Dat doet FullSpectrum ook al gratis.

**Oordeel: stop.** Vraag is echt en herhaald, maar de markt is vol en de grootste speler (Meshy plus MakerWorld) lost het zelf op.

## Idee 2 · Avatar (VRoid, VRM, gerigd AI-model) naar printbaar beeldje

**N1 probleem.** VTubers en VRoid-gebruikers willen hun avatar als beeldje. VRM gaat niet in een slicer: haar en kleding zijn dunne losse lagen, ogen zitten alleen in de textuur, en de officiële route is een winkel in Japan.
- Steam, VRoid Studio-aankondiging 26 jan 2022 (3D-print-export naar pixivFACTORY). Reacties 27 en 28 jan 2022: dienst alleen voor Japan, "too expensive anyway, 21k for 15cm", "would be great to just get an stl and print it myself", en een gebruiker die via Blender en de VRM-plug-in naar STL gaat, "not ideal", kleding klopte niet meer (GEZIEN, curl) https://steamcommunity.com/app/1486350/eventcomments/5156060518430982385
- Noodoplossing van een maker zelf, 10 sep 2026: "299 Tools", gratis Blender-pakket, "developed from repetitive tasks I encountered while turning AI-generated figure meshes into printable parts" (schaal uit hoofdmaat, eenvoudige pose, delen splitsen, speling tussen delen) (GEZIEN, curl) https://www.blendernation.com/2026/09/10/299-tools-free-blender-tools-for-figure-3d-printing/
- Meshy schrijft een eigen handleiding "3D print VRM avatar figurine" met opdelen in losse delen (DERDEN, datum niet gezien) https://www.meshy.ai/tutorials/3d-print-vrm-avatar-figurine

**N2 betaling.**
- Bewezen betaling bestaat voor de dienstvorm: pixivFACTORY verkoopt beeldjes van VRoid-modellen, 10, 12 en 15 cm (DERDEN, https://www.moguravr.com/?p=140633; https://soranews24.com/2021/03/15/want-to-design-your-own-anime-figure-and-have-it-shipped-to-you-cool-program-lets-you-do-just-that/). Prijs 15 cm rond 21.000 yen volgens een gebruiker (DERDEN, Steam-link hierboven). Aantal verkochte beeldjes niet gezien.
- Vraagprijs tool: Pose to Print op Superhive $18, doorgestreept $24 (DERDEN, zoekfragment, https://superhivemarket.com/products/pose-to-print). Verkoopaantal niet gezien.
- Interesse: Steam-reacties vragen om een eigen STL in plaats van de Japanse winkel (GEZIEN, 2022).

**N4 vervangers.**
- Sterkste: Pose to Print ($18, DERDEN). Pose, maat en voetstuk kiezen, Make Printable op een kopie, anime-ogen worden gegraveerd, haarkaarten en open meshes mogen. Versie 1.1 belooft opdelen met pinnen (DERDEN, zelfde link).
- Gratis: 299 Tools (schaal, simpele pose, automatisch opdelen, speling), VRoid-export naar pixivFACTORY, Blender 3D Print Toolbox met Solidify.
- Overblijvend verschil: een beweegbaar beeldje met klikgewrichten in plaats van een vaste pose. Dat is precies Click Joints, dus geen nieuw product maar een route binnen ons eigen product: "van VRoid naar print" als één knop vóór de gewrichten (dikte haar, ogen graveren, schaal). Of klanten dit missen in Click Joints is niet gemeten (GOK).

**Oordeel: niet nieuw, wel het sterkste.** Vraag en betaling zijn het best onderbouwd. Pose to Print zit al op onze eigen winkel en lijkt sterk op wat wij zouden bouwen. Zwakste aanname om eerst te toetsen: kopers van een beweegbaar beeldje willen ook de stap "printbaar maken" uit één hand, en zien dat niet al opgelost door Pose to Print plus Click Joints samen.

## Idee 3 · Gezichtsuitdrukkingen (ARKit 52, VRM-expressies) voor AI-modellen

**N1 probleem.** Modellen uit Meshy of Tripo hebben een skelet maar geen gezichtsvormen. Voor VTuben zijn knipperen en mondvormen nodig; makers zetten die met de hand in Blender of Unity.
- Meshy en Tripo schrijven zelf dat blendshapes er later met de hand bij moeten (DERDEN, vendorblog, datum niet gezien): https://www.meshy.ai/use-cases/3d-avatar/vtuber en https://www.tripo3d.ai/blog/how-to-make-a-3d-vtuber-model
- r/vtubertech: VRM-blendshapes werken niet terwijl FBX-blendshapes wel werken (DERDEN via spiegel, datum niet betrouwbaar) https://red.127.pp.ua/r/vtubertech/comments/1ki438y/vrm_blendshapes_dont_work_even_though_the_normal
- Geen eigen noodoplossing van een maker met datum gevonden. Dit is de zwakste N1-onderbouwing van de drie.

**N2 betaling.**
- Vraagprijs: veel Fiverr-diensten "52 ARKit blendshapes for VRoid, VRM, VRChat" (DERDEN, bv. https://fiverr.com/ethanmoore2/make-52-arkit-blendshapes-and-facial-rigging-for-vtuber-vrm-or-vrchat). Betaalde opdrachten per dienst niet gezien.
- Betaalde tools: Faceit, FaceKeys (ook anime-hoofden) en ARKit Magic ($9.99) op Superhive (DERDEN, zoekfragmenten). Prijs Faceit niet gezien.

**N4 vervangers.**
- Sterkste: Faceit (Blender, maakt de 52 ARKit-vormen met rigtechniek) en FaceKeys (ARKit-vormen voor realistische en anime-hoofden).
- Overblijvend verschil: werkt Faceit goed op rommelige AI-meshes zonder nette topologie? Niet getest (GOK).

**Oordeel: stop.** Sterke betaalde vervangers, zwak bewijs van eigen noodoplossingen, en het ligt buiten het printpubliek van Click Joints.

## Wat Codex kan kiezen

| Idee | Herhaalde vraag (onafhankelijke bronnen) | Betaling | Sterkste vervanger | Verschil dat overblijft | Advies |
|---|---|---|---|---|---|
| 1 Textuur naar AMS | ja, 5 forumdraden 2023 tot 2026 plus eigen tool (GEZIEN) | aanbod gezien, betaling niet | Meshy Multi-Color, PrintPal gratis | klein | stop |
| 2 Avatar naar beeldje | ja, Steam 2022, eigen gratis tool sep 2026 (GEZIEN) | pixivFACTORY verkoopt (DERDEN) | Pose to Print $18 (DERDEN) | beweegbaar met klikgewrichten = Click Joints | geen nieuw product; hooguit een stap binnen Click Joints, eerst de aanname toetsen |
| 3 Gezichtsvormen AI-model | zwak, vooral vendorblogs | aanbod gezien, betaling niet | Faceit, FaceKeys | onbekend | stop |

Goedkope lokale proef bij idee 2 (geen geld, geen extern model): een VRoid-voorbeeld door de huidige Click Joints-route halen en tellen welke handstappen vóór de gewrichten nog nodig zijn (haar dikker maken, ogen, schaal), en dat naast de stappen van Pose to Print uit diens eigen documentatie leggen. Aantal handstappen is de maat.

Geen van deze ideeën is als nieuw te verdedigen; elk bestaat al als betaalde tool, gratis tool of dienst.
