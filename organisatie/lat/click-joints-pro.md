# Lat: Click Joints Pro (bijgewerkt 24 nov 2026 ±21:40 NL en 27 nov ±00:30 NL en 28 nov ±18:30 NL, door de Afkijker)

De 3 sterkste concurrenten in onze winkel (Superhive, waar kopers van Blender-add-ons voor 3D-print zoeken), en waar wij staan. Elk feit met GEZIEN (link) of GOK. Alles gelezen met curl op 24 nov 2026 tenzij anders vermeld. Elke agent leest dit vóór hij iets bouwt, verzint, schrijft of maakt (CLAUDE.md regel 10).

Waarom deze drie: Cleave is de best verkopende add-on voor figuren in 3D-print (plek 3 "Top Selling this Week" op heel Superhive, 22 nov) en wint elke blinde test; Split 3D Print verkoopt het meest (400+); JointLab is de enige die precies ons ding verkoopt (beweegbare gewrichten) en staat op plek 1 bij "articulated". Ook gezien, kleiner: Cut Flex ($34,99, Sales 10+, https://superhivemarket.com/products/cut-flex), CatPin (pinnen, Sales 400+, `platformen/ideeen/afkijken-2-2026-11-21/doorlopend/2026-11-24-catpin-alex-sokol.md`).

**De drie namen die Google AI en Gemini kopers aanraden (nagegaan 27 nov ±00:20 NL, vraag hoofdchat 26 nov 00:20): ze bestaan alle drie, de AI verzint ze niet.**
- **NB Figure Joints** (NunnBreakable): $25, Superhive, gepubliceerd "2 days ago", Blender 4.2 tot 5.3, GPL, YouTube-film op de pagina, eerste zin "transforming static 3D digital sculpts into fully articulated, 3D print-ready physical action figures". Belooft kogels, scharnieren, kommen en draaipunten, speling en "tight-fit" instelbaar, FDM en resin. Geen teller en geen ratings zichtbaar (GEZIEN, https://superhivemarket.com/products/nb-figure-joints). Patreon niet zelf nagekeken (GOK dat hij daar eerder stond, volgens de hoofdchat). Leest geen rig en noemt geen graden of eindstop: ons voordeel staat.
- **SlicerJoint Pro** (Ayhan Çelik, winkel blendarttools): $20 op Gumroad, versie 1.1.0, 0 beoordelingen; tekst meldt dat hij per 1 jan opgaat in de "BlendArt"-familie (GEZIEN, gumroad.com zoeken "slicerjoint", https://blendarttools.gumroad.com/l/slicerjointpro). Heeft "Toy Articulation" en een print-in-place ringgewricht (DERDEN, https://blenderartists.org/t/slicerjoint-pro-v1-1-0/1651012).
- **JointLab**: staat al in de tabel hieronder ($65 op Superhive, plus web-Pro vanaf $9,99 per maand).

## Wie
| | Cleave | Split 3D Print | JointLab | Wij |
|---|---|---|---|---|
| Naam en link | [Cleave](https://superhivemarket.com/products/cleave) (V4SS3UR, solo) | [Split 3D Print](https://superhivemarket.com/products/split-3dprint) (AUER, solo) | [JointLab](https://superhivemarket.com/products/jointlab-) (2 makers, Brazilië) | [Click Joints Pro](https://superhivemarket.com/products/click-joints-pro), [Gumroad](https://dortus.gumroad.com) |
| Prijs (en varianten) | $23, steun $28 (GEZIEN) | $22 (doorgestreept $28), gratis $0, $34, 5 plekken $59 (GEZIEN) | $65 (GEZIEN); daarnaast web-Pro $9,99/maand, $89,99/jaar, $159,99 levenslang ([plannen](https://jointlab3d.com/planos/?lang=EN)) | Superhive $12 Personal, $45 Studio, $3 Lite (GEZIEN); Gumroad $19 / $24 / $59 (besluit 19 nov); Superhive naar $19/$59 op 2 dec (besluit 24 nov) |
| Verkopen, reviews, downloads | Sales 300+ in 2 maanden, 3 ratings (GEZIEN) | Sales 400+, Downloads 400+, 3 ratings, 4 maanden (GEZIEN) | Sales 20+, 3 ratings (gem. 4; 2 van 3 "received for free"), 4 maanden (GEZIEN); web 1.483 accounts ([api/stats](https://jointlab3d.com/api/stats)) | Superhive: geen teller, 0 ratings, 5 dagen (GEZIEN); totaal 1 verkoop $19 (GEZIEN, bord 24 nov); gratis versie 375 downloads (GEZIEN, `producten/blender-gewrichten/taken.md`) |

## Product: wat het kan en hoe het voelt
| Functie of eigenschap | Cleave | Split 3D | JointLab | Wij | Gat? |
|---|---|---|---|---|---|
| Model automatisch in delen knippen | ja, waar het buigt (nek, schouders, knieën) | ja, "Automatic Detection" per deel | ja, met de hand | ja, uit de rig | nee |
| Delen passen op het printbed (controle per deel, resin/FDM) | ja | ja | GOK deels | nee (zit in Click Cuts, apart product) | **ja**, bundel met Click Cuts |
| Verbinders (pinnen, deuvels, magneten, staafkanaal) | ja, 5 soorten | ja, plus socket | ja ("fittings") | nee, alleen gewrichten | klein: wij zijn de gewrichtenmaker, niet de knipper |
| Kogelgewricht | ja | GOK nee | ja | ja, met kleur voor passing en graden | nee |
| Scharnier met eindstop (knie buigt niet achteruit) | nee | nee | GOK nee (presets) | **ja, uit de rig** | ons voordeel |
| Rig lezen, één knop voor heel figuur | nee | nee | nee | **ja**, 8 rigsoorten (MMD en CloudRig nog niet, en gewone namen Knee/Elbow niet: 151 van 209 botten uit de 19 skeletlijsten van Retarget goed, GEZIEN 29 nov, `broncode/retarget.md`; de standaardrig van MPFB, 356.067 downloads, geeft maar 1 van 9: alleen de nek, GEZIEN 30 nov, `broncode/mpfb.md`, #625) | ons voordeel |
| Bewegingsbereik in graden zien vóór print | nee | nee | nee | ja | ons voordeel |
| Proefstrip voor speling | nee | nee | nee | ja (Fit test strip) | ons voordeel |
| Gratis proberen | nee | ja, $0-variant op Superhive | ja, gratis in de browser | ja, maar alleen op extensions.blender.org, niet zichtbaar bovenaan de Pro-pagina | **ja**, zie gat 2 |
| Flexi-patronen, lithofanen | nee | nee | ja (1.2.0) | nee | nee, ander publiek |
| Gebruiksgemak: eerste 2 minuten | knip met aantal delen, naden aanpasbaar | knop, plus "Where to find it" bij elke functie | 4 stappen in de tekst; één ster: "Hard to use" | één knop als je een rig hebt; zonder rig 6 presets | let op: zonder rig zijn wij niet makkelijker |
| Updates: hoe vaak, laatste | 11 versies in 8 weken, 1.7.0 op 17 nov ([versies](https://superhivemarket.com/products/cleave/versions)) | V4 11 nov, 4.0.2 13 nov | 1.2.0 op 30 okt, één versie in de lijst | 4 versies in 5 dagen, 1.2.3 op 24 nov | nee |
| Uitleg, handleiding, support | 3 video's op de pagina | "Where to find it" bij elke functie, maker antwoordt op elke review | gidsen op eigen site in 7 talen | update-log, issues, mail; 1 video | klein |

## Paneel (de add-on zelf in Blender, Bram 25 nov 2026, issue #70)
Ons paneel: schermbeelden uit de e2e op main (run 45583103324, commit 2945513, `referentie/blender-gewrichten/main/5.3.0/` en `4.2.23/` op de tak `schermen`): `1-paneel-x.png` (gratis), `16-figuur-rig-paneel.png` en `19-mens-paneel.png` (Pro). Concurrenten: galerijbeelden en tekst van hun Superhive-pagina, gelezen met curl op 25 nov: [Cleave](https://superhivemarket.com/products/cleave) (beeld 6 en 8, kop "One sidebar tab, six steps"), [Split 3D Print](https://superhivemarket.com/products/split-3dprint) (beeld 1 tot 3 en 9 tot 14), [CatPin](https://superhivemarket.com/products/catpin) (beeld 6 tot 9), [MACHIN3tools](https://superhivemarket.com/products/machin3tools) (tekst; de docs op machin3.io weigeren curl, 403). Alles GEZIEN tenzij GOK erbij staat.

| | Cleave | Split 3D Print | CatPin | MACHIN3tools | Wij (Pro 1.2.8) |
|---|---|---|---|---|---|
| Eerste knop die je ziet | "Scan Model" bovenaan, dan een schuif Parts | schakelaar Fast / Expert met één regel uitleg, dan Cut tools en "Automatic Detection" | modus en knippen bovenaan | geen zijbalk: taartmenu's per sneltoets | stap 1 Place met "Check mesh"; **Figure from rig staat in een tweede paneel onder ±880 px andere knoppen** (16-figuur-rig-paneel: niet in beeld; alleen te zien als je het hoofdpaneel inklapt, 19-mens-paneel) |
| Volgorde | zes genummerde stappen, elke stap een eigen in te klappen kop ("3 - Explode & Preview", "4 - Export") | koppen per soort (Cut tools, Automatic tools, Connectors, Inspect, Repair), dicht wat je niet nodig hebt | één lijst | per menu | drie genummerde stappen, daarna los onder Export: "Print this first", "Place hinge, bends up to", "Hinge" (bereik). **Proefstrip en scharnier staan na Export** |
| Standaardwaarden | verbinders in mm | Clearance 0,5 mm, in echte mm | GOK | n.v.t. | Clearance 0,20 mm, kogel "Auto", Ball; scharnier drie standen 90/115/135° |
| Uitleg | video's en "Your first split" | "Where to find it" bij elke functie op de pagina | handleidingen in 11 talen, YouTube | docs per gereedschap | knoptips, één INFO-regel bij Export, "Shift + right click sets the 3D cursor" |
| Foutmeldingen | "the panel warns when one does not fit"; mesh niet dicht: Make Manifold | Mesh Check in beeld, Fix Mesh | Repair Mesh, één klik | n.v.t. | rood vak bij verkeerde maat met knop "Convert to mm"; niet dicht: knop "Make watertight"; Tight/Good fit met reden; "No end stop found" |
| Beoordelingen | 3 | 3 | GOK | 131 ratings | 0; geen regel om te beoordelen |

**De drie grootste verschillen en wat 1.2.9 doet (geen nieuwe functies):**
1. **Eerste klik tot resultaat.** Bij Cleave en Split 3D Print is de automatische knop het eerste wat je ziet; bij ons zat onze sterkste knop (Figure from rig) uit beeld. 1.2.9: heeft je mesh een rig, dan staat bovenaan het paneel "Rig found: <naam>" met de grote knop Figure from rig en "More bones (ankles too)". Zonder rig verandert er niets.
2. **Volgorde.** Cleave en Split 3D Print zetten elke knop in de stap waar hij hoort; bij ons stonden proefstrip en scharnier ná Export. 1.2.9: de proefstrip ("Not sure? Print a fit test first") staat in stap 2 direct onder Clearance, het scharnier ("Or a hinge that bends up to: 90° 115° 135°", Flip bend) in stap 2 onder Place joint, en het bereik van het scharnier in stap 3 bij de passing.
3. **Beoordelingen (gat 3).** Na een Good fit één rustige regel onder het paneel: "Happy with it? Leave a rating:" met knoppen Superhive en Gumroad (gratis: Blender Extensions). Geen popup, niets in ruil.

Voor en na (5.3.0, uit de e2e): `producten/blender-gewrichten/keuring/2026-11-25-1.2.8-paneel-voor.png`, `2026-11-25-1.2.9-paneel-rig-boven.png` (Rig found bovenaan) en `2026-11-25-1.2.9-paneel-na-figuur.png` (nieuwe volgorde, beoordelingsregel).

Niet gedaan, wel gezien: in te klappen koppen per stap (Cleave) en een Fast/Expert-schakelaar (Split 3D Print). Pas doen als een koper of de blinde test zegt dat het paneel te lang is.

## Etalage
| | Cleave | Split 3D | JointLab | Wij |
|---|---|---|---|---|
| Hoofdbeeld (blinde test, plek) | plek 1 bij bijna elke ronde ([uitslag](../blindtest/uitslag/click-joints-pro-superhive-r3-2026-11-24-2123.md)) | concurrent in de test | niet getest | huidige cover plek 2; held-1, 2, 3 met tekst plek 1 tot 2, GESLAAGD; held-4 plek 4 |
| Wat de rechters missen bij ons | | | | een echte print (foto), een gedetailleerd personage in plaats van de houten tekenpop, meer soorten gewrichten in beeld (GEZIEN in de uitslagen) |
| Video op de pagina | 3 | 0 | 1 (197 weergaven) | 1 |
| Titel en eerste zin | "Cleave - Smart Model Split & Cut for 3D Printing with Connectors (Pegs, Dowel, Rod channel, Magnets, Ball Joints)"; "Too big to print? Split it." | "Split-3DPrint"; blok "NEW UPDATE · V4" bovenaan | "JointLab: Articulated Joints & Multi-Part Tools for 3D Printing"; "Create articulated and multi-part 3D prints directly inside Blender", twee knoppen: koop en "USE ONLINE, FREE" | "Click Joints Pro" (kaal); "Rig to printable figure: elbows and knees stop where your rig stops." |

## Marketing: waar en hoe vinden kopers hen
| Kanaal | Cleave | Split 3D | JointLab | Wij |
|---|---|---|---|---|
| YouTube | 4 Shorts per dag, ander figuur per Short, mediaan 1.000, 162 abonnees (GEZIEN 22 nov, `2026-11-22-cleave-shorts-motor.md`) | geen | geen (197 weergaven) | Shorts via hoofdchat, best ±1.300 (GEZIEN 22 nov) |
| Reddit, forums, Discord | GOK weinig | geen | 0 posts in 9 subreddits (GEZIEN) | Reddit-pakket ligt bij Thijs |
| Pers en makers | GOK geen | geen | persblad, `llms.txt` | BlenderNation is onze grootste verwijzer (GEZIEN, bord); persblad in de maak (Bram) |
| Zoeken in de winkel | plek 1 op "ball joint" en "joints" (GEZIEN 21 nov); plek 7 op "3d print" (GEZIEN 24 nov) | plek 10 op "3d print" (GEZIEN 24 nov) | plek 1 op "articulated" (GEZIEN 21 nov) | niet in de top 24 op "articulated" of "3d print", plek 3 op "ball joint" (GEZIEN 21 en 24 nov) |
| Sale, bundels, nieuwsbrief | doet mee aan sales GOK | doorgestreepte prijs nu | eerste maand $3,99 (web) | CYBER25 vanaf 27 nov; mail aan gratis Gumroad-lijst in de maak |

## Gevonden worden (Bram, 26 nov 2026 ±10:15 NL, issue #161)
Alles GEZIEN met curl op 26 nov tussen 10:05 en 10:15 NL, tenzij anders vermeld. Scripts en ruwe uitslag: `producten/blender-gewrichten/vindbaar/` (zoek_superhive.py, zoek_gumroad.py, uitslag-2026-11-26.json). Bron van de tags en hoofdcategorie hieronder: `bron_tags.py` en `bron-tags-2026-11-26.json` (Superhive productpagina, Gumroad zoek-JSON met filter `taxonomy=3d/3d-assets/blender`, waarin alleen het product zelf overblijft; opnieuw gedraaid 26 nov ±12:05 NL, zelfde uitslag). De tweede categorie (Import & Export) staat niet op de productpagina; die zag ik via Browse per subcategorie.

**Hoe gezocht.** Superhive: `https://superhivemarket.com/search?search%5Bq%5D=<term>&page=1..4` (24 per pagina, alleen links met `search_id`, dus de echte uitslag; `search?query=` geeft HTTP 500). Gumroad Discover: `https://gumroad.com/products/search?query=<term>&from=N` (de JSON achter gumroad.com/discover, 9 per keer, tot plek 90).

### Plek per zoekterm
| Zoekterm | Superhive: wij | Cleave | CatPin | Split 3D Print | wie staat 1 (Superhive) | Gumroad Discover: wij | Cleave | CatPin | Split 3D Print |
|---|---|---|---|---|---|---|---|---|---|
| poseable figure | 4 van 8 | niet | niet | niet | Cut Flex | niet | niet | niet | niet (34 uitslagen) |
| ball joint | 3 van 33 | 1 | niet | niet | Cleave | niet | 1 | niet | niet (81) |
| articulated | 32 van 96+ | niet | 63 | niet | JointLab | niet | niet | 1 | niet (246, gekeken tot 90) |
| 3d print joints | 11 van 61 | 1 | 4 | 21 | Cleave | niet | 2 | 1 | niet (34) |
| action figure blender | **niet** (74 uitslagen) | niet | 15 | niet | NB Figure Joints | niet | 6 | niet | niet (400, tot 90) |
| print in place | 67 van 94+ | 22 | 7 | 9 | LayerMechanic | niet | niet | niet | 25 (2.740, tot 90) |
| extra: posable figure | 1 van 8 | niet | niet | niet | wij | | | | |
| extra: action figure | 15 van 92+ | niet | 34 | niet | NB Figure Joints 5, Articulator 4 | | | | |
| extra: articulated figure | 7 van 24 | niet | 8 | niet | NB Figure Joints 2 | | | | |
| extra: hinge joint | 2 van 34 | niet | niet | niet | | | | | |

**Gumroad Discover: wij staan er helemaal niet in.** Ook niet op "click joints pro" (22 uitslagen) of "dortus" (0), en de gratis Click Joints ook niet. Oorzaak (DERDEN, https://gumroad.com/help/article/79-gumroad-discover): een account komt pas op Discover na "a balance of at least $100 USD from enough genuine sales" en een controle door hun risicoteam, "on average 3 weeks after you pass the $100 threshold"; daarna per product: minstens één verkoop, een categorie, ratings aan. Wij hebben $19 (GEZIEN, kaart). **Tags en categorie op Gumroad doen dus niets voor de sale**; ze tellen pas na $100 plus ±3 weken.

### Tags en categorie naast elkaar
| | Superhive tags (12, GEZIEN op de productpagina) | Superhive categorie (GEZIEN via Browse per subcategorie) | Gumroad tags (GEZIEN via zoek-JSON, max 9 zichtbaar) | Gumroad categorie (GEZIEN via filter `taxonomy=`) |
|---|---|---|---|---|
| Cleave | miniature, 3d-model-for-printing, ball-joints, split, 3d-printing, magnet, connectors, split-model, dovetail, cosplay, connector, press-fit | Add-ons > Modeling én Import & Export | 3d print, 3d printing, blender, blender addon, figurine, miniatures, model splitting, resin printing, split model | 3D > 3D Assets > Blender |
| CatPin | split, parts, 3d-model-for-printing, cut, stl, 3d-printing, keyed-joint, figurine, connector, slicer, resin, fdm | Add-ons > Modeling | 3d model cutting, 3d printing, blender, model splitting, printing | 3D > 3D Assets > Blender |
| Split 3D Print | 3dprint, print, split, resin, fdm, connector, 3d-print, figurine, cut, cosplay, 3d-model-for-printing, magnets | Add-ons > Modeling én Import & Export | niet gelezen (zoeken op de naam gaf 0 of te veel) | 3D > 3D Modeling |
| NB Figure Joints (nieuw, staat 1 op "action figure blender") | blender-addon, articulation, resin-printing, character-design, mesh-editing, digital-sculpting, action-figure, 3d-printing, ball-joint, fdm-printing, toy-design, joints | Add-ons > Modeling | niet op Gumroad | |
| **Wij** | 3d-printing, hinge, joints, action-figure, 3mf, stl, ball-joint, poseable, articulated-figure, rig-to-print, posable, miniatures | alleen Add-ons > Modeling (nieuwste-lijst pagina 6) | 3d printing, ball joints, blender, blender addon, en verdeeld over gratis en Pro: action figure, articulated, hinge joint, poseable | onbekend (niet op Discover, dus niet te zien) |

Wat opvalt: (1) niemand van de top staat in **Rigging**, terwijl alleen wij de rig lezen; (2) Cleave en Split staan ook in **Import & Export**, wij exporteren ook STL en 3MF; (3) bij "articulated" en "action figure" helpt de tag ons weinig (plek 32 en 15), NB Figure Joints en JointLab hebben het woord in de titel en staan bovenaan, dus het woord moet in de titel; (4) "miniatures" past niet bij ons (onze eigen tekst zegt: armen te dun onder 150 mm); (5) de tags uit `platformen/blender/superhive/zoekwoorden.md` (21 nov) zijn nooit geplakt, er staan nog de oude 12.

### Andere markten van de top 3
| Markt | Cleave | CatPin | Split 3D Print | Wij |
|---|---|---|---|---|
| Superhive | ja | ja | ja | ja |
| Gumroad | ja, [v4ss3ur.gumroad.com/l/cleave](https://v4ss3ur.gumroad.com/l/cleave), 5 ratings | ja, [alexsokol.gumroad.com/l/catpin](https://alexsokol.gumroad.com/l/catpin), 87 ratings | ja, [auerblender.gumroad.com/l/kxxyq](https://auerblender.gumroad.com/l/kxxyq), 23 ratings | ja, maar niet op Discover |
| Blender Extensions | niet gevonden | niet gevonden | niet gevonden | ja, gratis versie |
| BlenderKit (add-ons) | niet (API, 0) | niet (0) | niet; wel 11 andere 3D-print-add-ons (BedSplit, RegoSplit, Printwright), 0 gewrichten voor figuren | niet |
| Fab | niet ("Cleave - Realtime Mesh Slicer" is een ander product) | niet | niet | niet |
| ArtStation, CGTrader | niet te lezen met curl (403 en 202-botcontrole) | | | |
Conclusie: de top 3 verkoopt alleen op Superhive en Gumroad. De enige open markt met kopers voor 3D-print-add-ons en zonder gewrichten-add-on is BlenderKit (al gemeld door de Afkijker, 26 nov 09:35, account bij Thijs).

## Gaten, op volgorde van geld
1. **Echte print in beeld.** Beide rechters vragen het bij elk beeld; geen concurrent heeft het wel, dus wie het eerst heeft, wint. Wij: testprint (besluit bij Thijs, kost geld) of een foto van een koper met toestemming. Wie: hoofdchat legt de keus bij Thijs. Wanneer: vóór het einde van de sale.
2. **Gratis proberen bovenaan de Pro-pagina** (JointLab, Split 3D Print). Wij: een regel "Try it free first" met link naar de gratis versie direct onder de eerste zin, op Superhive en Gumroad. Wie: Bram, keuring Daan, hoofdchat plakt mee met de prijsstap van 2 dec.
3. **Beoordelingen.** Alle drie hebben er 3; wij 0. JointLab en Split 3D Print kregen hun eerste via gratis exemplaren. Wie: hoofdchat (ja van Thijs voor benaderen). Wanneer: deze week.
4. **Titel met zoekwoorden** (alle drie). Staat al bij de hoofdchat (melding 21 nov); nog niet gedaan op Superhive (titel nog kaal, GEZIEN).
5. **Gedetailleerd personage in plaats van de tekenpop** in het hoofdbeeld (rechters, Cleave toont orks en ridders). Wie: Bram met de heldenbeelden, blinde test.
6. **Knippen voor het printbed ontbreekt in Pro.** Niet in Pro bouwen; bundel met Click Cuts na 2 dec (keuring Daan 24 nov: geen bundel zolang Pro $12 kost).

**Stand van deze gaten op de echte pagina (curl za 28 nov ±18:20 NL, GEZIEN, https://superhivemarket.com/products/click-joints-pro):** 1 echte print: nog open (alle beelden zijn renders). 2 gratis proberen: half dicht, de regel "Try it free first" staat als tweede alinea, maar hij stuurt je weg naar Extensions; in de koopkolom staat Lite voor $3 (sale $1,95), niet gratis. 3 beoordelingen: nog open, 0 en geen regel "Rating" in de tabel; ook geen regel "Sales" (de teller verschijnt pas bij 10+). 4 titel met zoekwoorden: dicht ("Click Joints Pro - Articulated, Poseable 3D Print Action Figures from Your Rig ..."). 5 gedetailleerd personage: nog open (hoofdbeeld is de gladde mens-figuur met kleine tekst). 6 knippen: open, bewust.

## Waarom kijkers niet kopen (28 nov)
Opdracht #416 (Thijs: "Fix het!"). Feit (hoofdchat, GEZIEN 18:10): 114 bezoekers op Superhive in november, 1 koper op Superhive en Gumroad samen ($19), 0 verkopen in de sale. Naast elkaar gelegd met curl op za 28 nov ±18:20 NL (alles GEZIEN, links per punt):

| | Cleave | Split 3D Print | JointLab | FLIP Fluids (bestseller) | Wij |
|---|---|---|---|---|---|
| Sales, ratings | 400+ (was 300+ op 24 nov), 4 ratings 100% vijf sterren | Sales 400+, Downloads 400+, 3 ratings | Sales 20+, 3 ratings | Sales 19100+, 106 ratings | geen teller, 0 ratings |
| Prijs in de sale | $14,95 (van $23), steun $18,20 | $18,20 (van $28), **gratis $0**, $22,10, 5 plekken $42,25 | $42,25 (van $65) | $51,35 (van $79) | $7,80 (van $12), Lite $1,95 (van $3), Studio $29,25 |
| Galerij en film | 24 beelden, 2 YouTube in de tekst, een voor-na-schuif (iframe v4ss3ur.com) | 4 beelden, 7 gif/film in de tekst | 12 beelden, 2 iframes | 30 beelden, 1 film | 8 beelden, 1 YouTube |
| Categorie | Modeling | Modeling | Modeling | | Rigging |
| Eerste regels | "Too big to print? Split it." Eén zin wat het doet. "Watch the 20-minute walkthrough". "One-time purchase, free updates forever." Tijdlijn "13 free updates since launch". | "NEW UPDATE · V4", één alinea, dan per functie een blok met "Where to find it" | twee knoppen: "GET JOINTLAB FOR BLENDER" en "USE ONLINE, FREE" | | saleregel, "Rig in. Joints out.", een alinea van ±85 woorden, Try it free, dan "New in Pro 1.2.8" (enkels, Shift + rechtsklik, knieschijf) |

Op volgorde van verwacht effect:

1. **Niemand ging je voor: 0 ratings, geen teller.** Zij: Split 3D Print zet een gratis variant van $0 in de koopkolom ("Free Limited Cuts Line ... and STL export") en heeft daardoor ook een teller "Downloads 400+" en kopers die mogen beoordelen ([Split 3D Print](https://superhivemarket.com/products/split-3dprint)); JointLab kreeg 2 van zijn 3 ratings van gratis exemplaren (lat, kop Wie). Wij missen: de gratis versie staat op Extensions (412 downloads, 0 reviews, GEZIEN 27 nov), dus die mensen tellen nergens mee op onze winkelpagina en kunnen daar niet beoordelen. Fix: maak van Lite ($3) op Superhive een variant "Free" van $0 met dezelfde direct-zip, zodat elke gratis download op de Pro-pagina meetelt en ratings kan geven. Wie: Bram (variantnaam en regel), hoofdchat plakt. Geld: nee (Lite bracht GOK $0 op; nagaan in de Superhive-verkopen). Issue #417.
2. **Het eerste scherm verkoopt niet, en sluit de meeste printers buiten.** Zij: Cleave opent met een vraag van vier woorden, één zin, een walkthrough en "One-time purchase, free updates forever" ([Cleave](https://superhivemarket.com/products/cleave)); alle drie spreken over "your model" of "STL", niet over een rig. Wij missen: wie een STL heeft zonder rig (de meeste mensen die figuren printen, GOK) leest "Rig in." en haakt af; de route zonder rig staat als laatste zin van de lange alinea; meteen daarna komen release-notes voor wie al kocht. Fix: bovenaan twee korte regels voor beide routes ("Rigged? One button. Just an STL? Click the knee.") plus één zin en "Try it free", en "New in 1.2.8" naar onderen. Wie: Bram tekst, Daan keurt, hoofdchat plakt. Geld: nee. Issue #418.
3. **Beeld: geen echte figuur, weinig om naar te kijken.** Zij: Cleave 24 beelden met orks, mechs en een geschilderde engel plus een voor-na-schuif; JointLab een foto van echte prints op tafel. Wij: 8 beelden met een gladde mens of robot, kleine tekst op het hoofdbeeld. Fix: een galerijrij met een gedetailleerd personage (vrij te gebruiken model, geen AI) in drie houdingen, en een korte lus van een knie die stopt. Wie: Beeldmaker, blinde test eerst. Geld: nee; een echte printfoto wel (ligt bij Thijs, gat 1).
4. **Categorie Rigging in plaats van Modeling.** Zij: alle drie staan in Modeling. Wij in Rigging, waar printers niet zoeken (GOK; plek op "articulated" en "3d print" zie kop Gevonden worden). Fix: categorie naar Modeling op Superhive, rig blijft in de titel. Wie: Bram besluit, hoofdchat plakt. Geld: nee.
5. **Prijs zegt "klein ding", koop zegt "alleen met code".** Zij: Cleave $14,95 en Split $18,20 in de sale; wij $7,80, de helft (GOK dat dit goedkoop en dus onaf oogt). Op Gumroad werkt de korting alleen met code CYBER25 in te typen (kop van de beschrijving, GEZIEN 28 nov). Fix: na de sale de geplande stap naar $19 (besluit 24 nov) houden en de regel "One-time purchase, every update free for 12 months" bovenaan zetten. Wie: Bram tekst, hoofdchat. Geld: nee.

Niet meegenomen: reviews vragen aan bestaande gebruikers (mail onder de naam van Thijs, ligt bij hem en de vaste ja voor mails gaat alleen over een gratis code).

## Lessen uit broncode
- **ND** (gratis op Extensions 114.986 downloads, 140 reviews 5,0; Gumroad met ondergrens A$20 en 549 beoordelingen 4,9; Superhive $15 Sales 700+; GPL, GEZIEN 27 nov; `organisatie/lat/broncode/nd.md`): ±1% van de gratis downloads betaalt (GOK), net als bij SnapSplit; het verschil is bereik. Onze gratis Click Joints staat op 412 downloads en 0 reviews (GEZIEN), dus de Extensions-pagina van de gratis versie is ook etalage van Pro (gat 2 en 3). ND noemt betalen "steunen", zet de gratis weg eerlijk in de tweede zin en heeft geen koopknop in de add-on.
- **FLIP Fluids** (Sales 19000+, 106 ratings, $79, GPL, GEZIEN): een fout die tegenhoudt staat midden in beeld in een eigen venster met uitleg, niet in de statusbalk; naast lastige knoppen een klein link-icoon naar het juiste stuk handleiding; een knop kleurt rood zolang er iets mist; elke functie een lus van een paar seconden op de winkelpagina (13 stuks); "probeer de gratis versie" in de tweede alinea. Bij ons: "not watertight" en "No rig found" gaan nu alleen naar de statusbalk (`gewricht.py` r. 209, `betaald/rig.py` r. 657). Details: `organisatie/lat/broncode/flip-fluids.md`.
- **Blendkit** (gratis add-on, 13 miljoen downloads, GPL, GEZIEN; `organisatie/lat/broncode/blenderkit.md`): het betaalde staat met een slotje in de gratis add-on en de koopvraag komt pas als je het probeert te gebruiken; elke koopknop heeft een utm met de plek en wisselt tussen drie zinnen, zodat ze weten wat kopers oplevert; de beoordelingsvraag komt pas 30 min na gebruik, alleen bij wie veel gebruikt, met 3 dagen rust en een vinkje om hem uit te zetten. Bij ons: de winkellinks in de add-on zijn kaal (`betaald/__init__.py` r. 152 tot 153), dus de Meter ziet "herkomst direct". Blendkit verkoopt ook add-ons (75% voor de maker, GEZIEN) en heeft geen enkele gewrichten-add-on voor figuren (GEZIEN): kans voor een derde winkel, gemeld bij de hoofdchat.
- **Blosm** (gratis plus Pro op Gumroad, GPL, GEZIEN; `organisatie/lat/broncode/blosm.md`): de gratis versie staat alleen op hun eigen Gumroad, met €10 voorgesteld en één eerlijke zin om een gift ("consider a larger donation if you use the addon at work"), en heeft daar 1.633 beoordelingen (4,9); Pro €17,80 met zes varianten naar teamgrootte. Bij ons: 406 gratis downloads op Extensions, 0 op Gumroad, 0 beoordelingen, dus geen mailadres en geen beoordeling op de winkel van Pro. Idee na de sale: op dortus.com en in de README de gratis Gumroad-knop eerst, Extensions tweede.
- **3D Print Toolbox**: uitslag per controle die je kunt aanklikken (zie `organisatie/lat/broncode/3d-print-toolbox.md`, issue #42).
- **RetopoFlow 4** (Superhive Sales 11800+, 62 beoordelingen, gemiddeld 4, $59,99, GPL, in 5 bundels, GEZIEN 27 nov; `organisatie/lat/broncode/retopoflow.md`): een koper vond hem via een bundel van Superhive zelf. Makers kunnen sinds kort zelf bundels maken op Superhive (hulp bijgewerkt 24 nov 2026, met start- en eindtijd, bovenaan de winkelpagina en in de bundellijst), en bundels van Superhive vragen de schakelaar "First Party Bundles" in Marketing Preferences. Hun kritiek komt van "coming soon" in de etalage, opnieuw betalen voor de grote nieuwe versie en instellingen die bleven hangen; de maker antwoordt op elke kritische review met de oplossing en biedt terugbetaling aan. Idee als #270 bij Bram.

## Ons voordeel (waarom kopen ze ons en niet hen?)
Alleen Click Joints leest je rig: één knop geeft elke elleboog en knie een scharnier dat stopt waar je rig stopt, met het bereik in graden, en de Fit test strip zegt welke speling op jouw printer past; de anderen knippen en zetten pinnen of kogels, maar niets stopt een knie die achteruit buigt.

## Stem van een gebruiker (YouTube, GEZIEN 1 dec 22:58 in YouTube Studio)
@jovanovix7704, ±23 nov, onder de Short "One click: rig to 10 printable parts in Blender": "It's an ok addon, but feels very barebones currently". Hij vraagt om: (1) **dubbele scharnieren** in knie en elleboog (zoals bij actiefiguren, verder dan 90 graden buigen), (2) **betere schouders en heupen** (nu "really basic"), (3) **scharnieren onder elke hoek**, niet alleen de vaste as. Antwoord gegeven 1 dec 22:17 ("on the list"). Dit lag 8 dagen ongezien: reacties onder video's worden voortaan elke kapiteinsronde gelezen.
