# PRO-2112-H: potentiële kopers op openbare 3D-printfora

Rol 1 Verkoper, 21 dec 2026, 12:55 tot 13:25 NL. Alleen intern: niets geplaatst, geen DM, geen mail, niet gecommit. Alles met curl gelezen (Discourse `latest.json`, `search.json`, `/t/<id>.json`). Geen namen, profielen of contactgegevens van anderen.

## Uitkomst

Eén passende draad (hieronder). Met deze zoektermen kwamen er geen twee andere die voldoen aan alle drie de eisen: actueel, onopgelost, en over figuren opdelen met gewrichten. Afgewezen draden staan onderaan, zodat niemand ze opnieuw nakijkt.

## 1. Bambu Lab-forum, MakerLab: snap-in ball joints voor figuren uit Aimia

- **Draad:** https://forum.bambulab.com/t/264124 (titel "Creating an accurate 3D model using the new Aimia tool", categorie MakerLab)
- **Datum:** gestart 9 dec 2026, laatste bericht 14 dec 2026, 7 berichten, niet gesloten.
- **De vraag kort:** de draad begint over Aimia (de AI-modelmaker van Bambu) en het modelleren van een auto. In bericht 4 (10 dec) zegt een deelnemer dat er een functie mist: figuren opdelen in lichaamsdelen met "moveable snap in ball joints". Volgens die deelnemer zijn pennen om ledematen terug te lijmen zinloos, en "allowing snap in joints to allow articulation of the limb would be a game changer for me". Iemand anders oppert in bericht 5 strakke pennen zonder lijm. In bericht 6 (11 dec) antwoordt de eerste deelnemer dat een pen er dan weer uitschuift ("ideally we need ball ended snap in joints so the limbs stay in place"). Daarna kwam er geen antwoord op deze vraag. Bericht 7 gaat alleen over de foto's.
- **Koopsignaal:** iemand die zelf figuren maakt (uit AI-modellen, precies de doelgroep Meshy en Tripo uit de koers), noemt kogelgewrichten in ledematen "a game changer" en heeft nog geen oplossing. Het is een functievraag aan Bambu, dus nog geen vraag om een add-on. Sterkte: middel tot hoog.
- **Eerdere contacten:** geen bericht van ons account in deze draad (nagekeken op de postlijst). Draad 264124 komt nergens in de repo voor. Wel eerder op dit forum: een antwoord zonder link onder https://forum.bambulab.com/t/260698, bericht 9, geplaatst op 8 dec 02:20 (`commercie/geplaatst.md` regel 388).
- **Forumregels:** de [guidelines](https://forum.bambulab.com/guidelines) verbieden spam en zeggen "Avoid even the appearance of these behaviors". Een verbod op eigen werk noemen ze niet, en over AI-tekst staat er niets in (GEZIEN, curl 21 dec). In dezelfde draad (bericht 7) en in een Prusa-draad noemt een andere add-onmaker openlijk zijn eigen betaalde add-on, en dat staat er nog (GEZIEN). Let op: het forum maakt elke naam met .com, .org enzovoort automatisch tot link (`enable_markdown_linkify`, GEZIEN in site/settings.json). Het vertrouwensniveau van ons account is van buiten niet te zien. Op 3 dec mocht het nog geen links plaatsen (zie `commercie/antwoorden/2026-12-08-knipper.md`). Daarom staat er hieronder een versie zonder link.
- **Bruikbare eerste stap voor de lezer:** de gratis versie uit Blender zelf (Get Extensions, zoeken op Click Joints). Daarmee een gewricht plaatsen en de passing printen. Geen verkoop in het eerste antwoord.
- **Toegestaan vervolg:** pas als de deelnemer zelf reageert of vraagt naar ellebogen en knieën een tweede antwoord. Daarin uitleggen dat scharnieren met eindstop en de knoppen per lichaamsdeel in Pro zitten. Geen DM, geen tweede bericht zonder reactie.

**Conceptantwoord (Engels, zonder link, voor de hoofdchat na keuring):**

```
On the ball joint point: I make Click Joints, a Blender add-on that cuts a limb into a ball and socket, so I'm biased, but this might help while MakerLab doesn't have it.

The free version is in Blender itself (Edit > Preferences > Get Extensions, search "Click Joints"). The steps for an image-to-3D figure:
1. Import the STL or OBJ and scale it to the height you want to print (about 30 cm works well; press N and read Dimensions Z). If the Click Joints panel shows Convert to mm, click it.
2. Click Check mesh. These models are often not watertight; Make watertight fixes that on a copy.
3. Shift + right click on the shoulder (or hip, neck) to put the 3D cursor there, then Place joint. It cuts the limb into two parts with a ball and socket at the clearance you set, and tells you if the wall there is too thin.
4. Export: every part becomes its own STL or 3MF, in mm, ready for Bambu Studio.

How tight it holds depends on your printer and filament. There's a free fit test strip STL on the Click Joints site with joints from 0.10 to 0.30 mm: print it and use the clearance that turns without wobble. Happy to look at a screenshot if a limb comes out too thin.
```

Wat erin staat en waar het vandaan komt: schalen tot ongeveer 30 cm en Convert to mm, Check mesh, Make watertight, Place joint met de 3D-cursor, de waarschuwing bij een te dunne wand, en export per deel in mm als STL of 3MF. Dat staat allemaal in de docs (https://dortus.com/click-joints/docs/, curl 21 dec) en is ook in de gratis versie beschikbaar. De teststrook is geen functie van de add-on maar een gratis STL-download op de Click Joints-pagina (`/click-joints/fit-test-strip.stl`, docs: "The free fit test strip on the Click Joints page (and the Fit test buttons in Pro)"). De knop Fit test zelf is Pro, en die wordt in het antwoord niet genoemd.

Verwerkt na keuring van Lotte (`PRO-2112-H-keuring.md`): moet 1 (eerste zin los van "so the limbs stay in place"), moet 2 (maatstap), mag 1 (waar de teststrook staat) en mag 3 (eerder bericht t/260698). Wat er bewust niet in staat: "snap" of "clicks", "holds a pose", "we printed", en alles over Pro.

## Bekeken en afgewezen

| Draad | Reden |
|---|---|
| forum.bambulab.com/t/262716 (Tripo in MakerLab, losse delen) | 14 nov; vraag is losse delen samenvoegen, niet gewrichten; al beantwoord (boolean, kraag), vrager bedankte |
| forum.bambulab.com/t/264600 (betaalde opdracht figuurtjes in TPU) | zoekt iemand met H3C om te printen, platte figuurtjes zonder gewrichten |
| forum.bambulab.com/t/264654 (standaard voor beweegbare wervelkolom) | showcase, geen vraag |
| forum.bambulab.com/t/262958 (grote ninja-minifiguur) | showcase van een studio, geen vraag |
| community.prusa3d.com/t/75669 (van foto naar printbaar beeldje) | geen gewrichten; al drie antwoorden, waaronder een add-onmaker |
| forum.lulzbot.com/t/28098 (model opsplitsen voor het bed) | geen figuur, opgelost (Split to Objects) |
| forum.creality.com/t/55093, forum.snapmaker.com/t/44681 | eigen berichten van 3 en 4 dec, daar waren we al |

Doorzocht zonder bruikbare treffer: LulzBot `latest.json` (3 pagina's, het forum gaat bijna alleen over printerhulp), Bambu `latest.json` (8 pagina's), `search.json` op Bambu, Prusa, Creality en Makerforums met de termen ball joint, articulated, poseable, posable, bjd, vroid, blender, figure, action figure, rigged, limbs, snap joint, articulation, split figure en movable joints (vanaf okt 2026). De zoekfunctie van Bambu gaf bij het eerste rondje een tijdslimiet; de herhaling met pauzes werkte.

## Volgende keer

Alleen nieuwe berichten vanaf 21 dec 13:25 NL. Bambu MakerLab (categorie 163) is de beste vijver voor makers van AI-figuren; daar eerst kijken.

## Besluit na Codex (21 dec)

Draad 264124 is een functiewens aan Bambu, geen koopvraag: niet plaatsen. Het concept hierboven blijft alleen als voorbeeld staan.

## Ronde 21 dec 13:39 NL (alleen nieuw sinds 13:25 NL)

Gekeken met curl: Bambu MakerLab (`/c/163.json`, laatste activiteit 21 dec 01:17 NL, dus niets nieuws), Bambu `latest.json`, Prusa, Creality, Snapmaker, Makerforums en LulzBot (`latest.json`, gesorteerd op activiteit). Na 13:25 NL alleen printerhulp en firmware (PTFE-buis, PP op H2D, laagwissel bij schalen, behuizingsverwarming, P3C-firmware) en een Snapmaker-vraag over privécollecties. Geen vraag over het opdelen van een eigen figuur, gewrichten of STL-export. Nieuwe draden: 0, conceptteksten: 0.

## DEFINITIEF voor t/264124/6

Antwoord op bericht 6 van https://forum.bambulab.com/t/264124. Tekst: het gekeurde antwoord H (`PRO-2112-H-keuring.md` plus de verwerkte moet-punten), waarin alleen stap 2 is vervangen door stap J uit `aimia.md` (`PRO-2112-J-keuring.md`: akkoord). Van J zijn alleen de twee mag-punten van Lotte overgenomen die de inhoud niet veranderen: de leestekens rond het citaat en "(just hidden)". Geen link, geen verkooppraat, geen Pro. Plaatsen doet de hoofdchat.

Draadcontrole (curl `/t/264124.json`, 21 dec 13:54 NL): nog steeds 7 berichten, het laatste van 14 dec 16:55 NL, niet gesloten of gearchiveerd, en geen bericht van ons. Een antwoord dat bij de moderatie wacht, is van buiten niet te zien, dus dat is niet uit te sluiten. Met het account kun je dat bij het plaatsen zien.

Aangepast na keuring PRO-2112-K (`PRO-2112-K-keuring.md`, moet): de gratis teststrook is helemaal uit het antwoord gehaald, omdat die nog de oude komrand van 85% heeft, die bij de enige echte klantprint faalde. De laatste alinea gaat nu alleen over clearance, zonder download. Getoetst tegen de docs ("Printed joint is stuck or fused: more clearance. Joint is loose and the figure will not hold a pose: less clearance") en tegen de claimlijst (C2: "How tight it holds depends on your printer and filament"; C3: geen "snap", "clicks" of "holds a pose"). Het eerdere concept bovenaan (onder punt 1) is geen plaatstekst en blijft als geschiedenis ongewijzigd; de strook daarin niet overnemen.

```
On the ball joint point: I make Click Joints, a Blender add-on that cuts a limb into a ball and socket, so I'm biased, but this might help while MakerLab doesn't have it.

The free version is in Blender itself (Edit > Preferences > Get Extensions, search "Click Joints"). The steps for an image-to-3D figure:
1. Import the STL or OBJ and scale it to the height you want to print (about 30 cm works well; press N and read Dimensions Z). If the Click Joints panel shows Convert to mm, click it.
2. Click Check mesh. These models are often not watertight; Make watertight closes that on a copy, so your original stays as it is (just hidden). If it can't, it says so, for example "...bad edges. Try a larger voxel size." Then change Voxel (mm) the way the message says and click it again.
3. Shift + right click on the shoulder (or hip, neck) to put the 3D cursor there, then Place joint. It cuts the limb into two parts with a ball and socket at the clearance you set, and tells you if the wall there is too thin.
4. Export: every part becomes its own STL or 3MF, in mm, ready for Bambu Studio.

How tight it holds depends on your printer and filament, so print one joint at your clearance first and adjust before you print the whole figure. Happy to look at a screenshot if a limb comes out too thin.
```

## Ronde 21 dec 13:54 NL (alleen nieuw sinds 13:39 NL)

Bambu MakerLab: laatste activiteit 01:17 NL, niets nieuws. Bambu `latest.json`: alleen een P3C-nozzle-vraag en P3C-firmware. Snapmaker: printen op een andere nozzle. Prusa (laatste 13:29), Creality (13:00), Makerforums (20 dec) en LulzBot (16 dec): niets na 13:39. Nieuwe draden: 0, conceptteksten: 0.

## Ronde 21 dec 15:10 NL (MakerForums volledig, MakerLab, en nieuw sinds 13:54 NL)

Per bron, met curl:
- **MakerForums** (forum.makerforums.info), volledig: `latest.json`, 10 pagina's, 300 draden terug tot 16 apr 2026, alle categorieën (vooral 3D Printing, Lasers en CNC), titels gefilterd op gewricht, figuur, Blender, VRoid, pose, split, STL en export. Dekking volledig, geen blokkade. Geen vraag over het opdelen van een eigen figuur. Het dichtstbij komt "0.2mm vs 0.12mm layer height for character models" (aug tot sep), maar dat gaat over laaghoogte, niet over gewrichten. Wel staan er makers van gratis browsertools die hun eigen werk posten (bijvoorbeeld 96008 en 95979), dus eigen werk tonen is daar gewoon. Eerdere contacten van ons: geen gevonden. Kansrijke vragen: 0.
- **Bambu MakerLab** (`/c/163.json`): sinds 14 dec alleen activiteit in Parametric Model Maker (SolidCraft, Fusion 360) en "Image to 3D Model is really hit or miss" (t/220515). In die laatste draad heb ik de berichten van november en december helemaal gelezen: gesprek over prompts, kosten en credits, en een dakpanprobleem. Er staat geen vraag over ledematen of gewrichten in, en geen bericht van ons. In bericht 26 noemt een maker van een AI-studio zijn eigen tool met de zin "I haven't tested your roof image", dus eigen werk met een open disclaimer wordt daar getolereerd. Draad 264124 is ongewijzigd (7 berichten). Kansrijke vragen: 0.
- **Bambu** `latest.json` (2 pagina's, terug tot 20 dec 23:29 NL): na 13:54 NL P3C-firmware, H2D-support, H2D of H2C, bedhechting, start-gcode, AMS, prijs van een printopdracht en een draad over 1-sterbeoordelingen. Kansrijk: 0.
- **Prusa** (community.prusa3d.com, 2 pagina's): na 13:54 NL alleen mesh-bed-leveling op de CORE One L+. Kansrijk: 0.
- **Snapmaker** (2 pagina's): laatste activiteit 13:40 NL, niets na 13:54. Kansrijk: 0.
- **Creality** (2 pagina's): laatste activiteit 13:00 NL, niets na 13:54. Kansrijk: 0.
- **LulzBot**: laatste activiteit 16 dec, niets nieuws. Kansrijk: 0.

Nieuwe draden: 0, conceptteksten: 0 (de claimlijst is dus niet nodig geweest). Niets gedownload, niets geplaatst, geen DM.

## Ronde 21 dec 15:42 NL (nieuw sinds 15:10 NL, plus gericht op brekende of stroeve kogelgewrichten)

Nieuwe activiteit sinds 15:10 NL (curl, `latest.json` op activiteit):
- **Bambu:** beoordelingen op MakerWorld, remixes als exclusive, gaten in de onderste laag, P3C-nozzle, P2 SE en A1 freeze. Kansrijk: 0.
- **Prusa:** statische elektriciteit. Kansrijk: 0.
- **Creality** (laatste activiteit 13:00), **Snapmaker** (13:40), **MakerForums** (20 dec) en **LulzBot** (16 dec): niets nieuws.

Gericht zoeken (`search.json`, vanaf 1 nov) op Bambu, Prusa, Creality en Snapmaker met de termen "ball joint tight", "ball joint broke", "ball joint loose", "joint tolerance", "articulated stuck" en "print in place stuck":
- Bambu t/262958 (18 nov, 1 bericht): een studio laat een grote ninja-minifiguur met snap-fit-gewrichten en een tolerantietest zien. Het is een showcase en geen vraag: afgewezen.
- Creality t/55093 en Snapmaker t/44681: onze eigen berichten van 3 en 4 dec. Daar niet herhalen.
- Verder alleen vastgelopen filament en eigen projecten van andere makers (SnapScreen, Vela Slicer, Snap-Fit Kit).

Kansrijke vragen: 0, conceptteksten: 0. Op deze fora zit de vraag "gewricht te los, te strak of gebroken" niet in de nieuwe berichten. Gelezen voor eventuele zinnen: `rollen-2112/claimlijst.md` (C2, C3, B3).
