# Vindbaar in de Blender-winkels: Gumroad, Superhive, itch.io (di 8 dec 2026, 18:40 tot 19:05 NL)

Voor de hoofdchat. Gemeten met curl tussen 17:38 en 18:00 UTC (18:38 tot 19:00 NL). Niets geplaatst, niets in een winkel gewijzigd. Elk cijfer: GEZIEN (zelf met curl gelezen), DERDEN (bron met link) of GOK.

## Kort: de 5 wijzigingen die het meeste opleveren
1. **itch.io: zet "Blender add-on" en "Ball Joints" in titel en korte tekst.** Wij staan nergens bij zoekwoorden die met "blender" beginnen (niet in de top 54 bij "blender joints", "blender addon", "blender add-on", "blender 3d print", "blender split"), terwijl PrintForge (tekst "...meshes in Blender, add alignment joints...") op 2 staat bij "blender joints" (GEZIEN). Zet ook bij Pro en Click Cuts de platforms aan (Windows, macOS, Linux). Ze ontbreken, de gratis pagina heeft ze wel (GEZIEN). Kost 10 minuten.
2. **Superhive: Click Cuts uit de review halen.** Click Cuts is daar sinds 27 nov "in review" (bord r. 45). De pagina geeft nu 403 en op de makerpagina staat alleen Pro (GEZIEN). Bij 15 split-termen met 23 tot 96 uitslagen staan nu Cleave (Sales 600+), Split-3DPrint (500+), CatPin (600+) en drie nieuwe "past op je bed"-splitters van $15 tot $22 bovenaan. Wij staan er niet bij. Navragen bij Superhive kan alleen Thijs (GOK: via het supportformulier van zijn account).
3. **Gumroad Split Pro: een omslagbeeld en een samenvatting, plus een titel met de woorden die mensen intikken.** De pagina heeft 0 omslagbeelden (gedeelde links tonen het grijze Gumroad-logo) en geen samenvatting (GEZIEN). Google vult "stl splitter" aan met "online", "with connectors" en "for 3d printing" (DERDEN). Voorstel: `Split Pro: STL Splitter Online with Magnet Holes (Split STL into Parts in Your Browser)`.
4. **Superhive Pro: de eerste zin moet "Blender add-on", "3D print" en "ball joints" noemen, en 3 tags ruilen.** Bij "3d print" en "3d printing" staat Pro niet in de top 95. Bij "joints" staat hij op 9, bij "hinge" op 10, bij "vrchat" op 63 (GEZIEN). De metabeschrijving begint nu met "Rig to printable figure", zonder die woorden. Ruil `vrchat`, `posable` en `rig-to-print` voor `joints`, `articulated-joints` en `action-figure-joints`: dat zijn letterlijk aanvullingen van Superhive zelf (GEZIEN).
5. **Gumroad: Discover is dicht tot $100 saldo, dus de titels werken nu alleen voor Google.** Op Gumroad Discover staat Dortus bij geen enkele term in de top 90. Zoeken op "dortus" geeft 0 uitslagen (GEZIEN). Gumroad eist eerst $100 saldo na kosten en daarna gemiddeld 3 weken controle (DERDEN). Wij hebben $31 bruto (bord r. 43). Zet nu de categorie, tags en beoordelingen goed, zodat het meteen werkt zodra de drempel gehaald is. Zet in de titels de zoekwoorden vooraan: Google toont ongeveer de eerste 60 tekens (GOK).

Verder gezien: **Click Cuts kost overal $19, niet $24** (Gumroad `price_cents 1900`, itch.io $19.00, GEZIEN). Een eerdere notitie "Pro staat in Gumroad Discover" (`producten/blender-gewrichten/winkel/plak-flippednormals.md`, bron 28 nov) klopt vandaag niet meer, of klopte nooit (GEZIEN, zie Gumroad hieronder).

---

## Hoe gemeten (zodat het opnieuw kan)
- **Superhive:** `https://superhivemarket.com/search?search%5Bq%5D=<term>&page=1..4` (24 per pagina, alleen kaarten met `search_id`, dus de echte uitslag; standaard "Most Relevant"). "n" is het aantal unieke uitslagen op 4 pagina's. Aanvullen: `https://superhivemarket.com/search/suggestions?q=<begin>` geeft de zoekwoorden die Superhive voorstelt (JSON).
- **Gumroad Discover:** `https://gumroad.com/products/search?query=<term>&from=N` met `Accept: application/json` (de JSON achter gumroad.com/discover, tot plek 90). Daarin staan ook `tags_data`: de tags die de gevonden producten het meest gebruiken. Gumroad heeft geen aanvulling die met curl werkt (404).
- **itch.io:** `https://itch.io/search?q=<term>` (eerste pagina, 54 uitslagen; `&page=2` geeft niets met curl). Tagpagina's `https://itch.io/tools/tag-<tag>` (top 36 op populariteit). Aanvulling `https://itch.io/autocomplete?query=` geeft alleen uitgelichte tags en hielp niet.
- **Google-aanvulling** (alleen voor Split Pro, omdat die buiten Blender valt): `https://suggestqueries.google.com/complete/search?client=firefox&hl=en&q=<term>` (DERDEN).
- Het meetscript stond in de kladmap van deze ronde (meet3.py, gebaseerd op `organisatie/lat/vindbaar/meet.py`). meet.py zelf is bruikbaar voor Superhive en Gumroad, niet voor itch.io (die zit er niet in). Op verzoek zet ik het in de repo.
- Let op: tegelijk zoeken op Superhive en itch.io gaf lege pagina's (afremmen door de winkel). Per winkel na elkaar zoeken, met 1,2 s pauze, werkte wel.

"niet/95" = niet in de eerste 95 uitslagen. Plek = positie in de lijst. Prijzen zoals op de kaart (Superhive toont kortingen als "oud nieuw", bijvoorbeeld "$9$5.85").

---

## 1. Superhive

### Onze pagina's (GEZIEN)
| | Click Joints Pro | Click Cuts |
|---|---|---|
| URL | https://superhivemarket.com/products/click-joints-pro | https://superhivemarket.com/products/click-cuts geeft **403**; niet op https://superhivemarket.com/creators/dortus |
| Titel | "Click Joints Pro - Articulated, Poseable 3D Print Action Figures from Your Rig (Hinges with End Stops, Ball Joints, Fit Test Strip)" (131 tekens) | ingediend: "Click Cuts: Split Models for 3D Printing to Fit Your Printer Bed (One Click, Pin or Magnet Connectors, Fit Test, Part Numbers)" (`producten/blender-splitser/winkel/lancering.md` r. 24) |
| Metabeschrijving (eerste zin) | "Rig to printable figure: elbows and knees stop where your rig stops. One button turns a rigged figure into printable parts with hinges and ball joints, and shows each range in degrees before you print." | n.v.t. |
| Tags (12) | vrchat, action-figure, ball-joint, 3d-printing, vroid, articulated-figure, hinge, rig-to-print, blender-addon, posable, articulated, poseable | ingediend: 3d printing, 3d model for printing, split, split model, connectors, magnet, pins, printer bed, cosplay, statue, stl, 3mf (lancering.md r. 80) |
| Prijs op de kaart | $3.00-$59.00 (Lite $3, Personal $19, Studio $59) | |
| Alt-tekst van galerijbeelden | geen: alleen alt bij icoontjes ("bee icon" enzovoort). In het formulier niet in te stellen (GOK) | |
| Reviews | 0 | |

### Wat kopers intikken (Superhive-aanvulling, GEZIEN 8 dec ±17:39 UTC)
- "ball j" geeft `ball joint`. "articul" geeft `articulated`, `articulated joints`. "action fig" geeft `action figure`, `action figure joints`. Verder `poseable`, `hinge`, `joint`, `jointlab`, `figure`.
- "3d print" geeft `3d print`, `3d printer`, `3d print toolbox`, `3d print cut`, `3d print shader`, `3d print support`, `3d print textures`, `3d print connector`.
- "print" geeft `printer`, `print in place`, `printable`, `print ready`, `print split`, `print support`, `printables 3d`.
- "split" geeft `split`, `split-3dprint`, `split 3d print`, `split 3d`, `split it`, `split model`, `split flap`, `split mesh`.
- Ook: `connector`, `magnet`, `dowel`, `stl`, `stl export`, `stl file`, `resin print`, `slicer`, `vroid`, `vrchat`, `mmd`, `mmd tools`, `cosplay`, `miniature`.

### Click Joints Pro: plek per term (GEZIEN, URL-vorm hierboven)
| Term | Wij | n | Nr 1 (prijs) |
|---|---|---|---|
| action figure | **1** | 95 | wij |
| action figure joints | **1** | 23 | wij |
| poseable | **1** | 65 | wij |
| rig to print | **1** | 91 | wij (niet in de aanvulling: niemand tikt het, GOK) |
| end stop | **1** | 96 | wij |
| ball joint | **2** | 23 | Cleave ($19.55-$23.80) |
| articulated joints | **2** | 23 | JointLab ($65) |
| articulated figure | **2** | 25 | Wooden Articulated Figure Mannequin ($1.99); NB Figure Joints op 3 |
| figure joints | **2** | 46 | NB Figure Joints ($25) |
| fit test | **2** | 96 | |
| articulated | 9 | 46 | JointLab ($65) |
| joints | 9 | 96 | Cleave |
| hinge | 10 | 96 | Photorealistic Rigged Chrome Cabinet Hinge ($3.99), HinGenious ($12) op 2 |
| figure | 10 | 96 | Figure Blockout Generator ($39.99) |
| posable | 11 | 42 | Customisable Female Basemesh ($19) |
| joint | 15 | 96 | Cleave |
| vroid | 16 | 45 | GroupFix ($9.99) |
| 3d printing addon | 28 | 95 | Instant Clean ($12.99), Dovetail Key ($18) op 2 |
| mmd | 37 | 40 | MMD Anime FaceRig Addon ($10) |
| clearance | 40 | 95 | |
| vrchat | 63 | 93 | FaceKeys ($0.00-$24.50) |
| 3d print | niet | 95 | Surface Lab - 3D Print Textures ($20) |
| 3d printing | niet | 95 | Cleave |
| print in place | niet | 95 | LayerMechanic Print-in-Place Motion Preflight ($25); Pro maakt geen print-in-place, dus terecht |

### Click Cuts: plek per term (GEZIEN; wij staan niet op Superhive)
| Term | n | Nr 1, 2, 3 (prijs) |
|---|---|---|
| split | 95 | Split-3DPrint ($0.00-$59.00), Cleave ($19.55-$23.80), Procedural Split Flap Display ($33) |
| split model | 94 | Cleave, **Bed Fit Splitter - Split Models to Fit Your Printer Bed ($22)**, ander model |
| split 3d print | 92 | Cleave, Split-3DPrint, Split It ! 3D Print Splitting & Connectors ($9, nu $5.85) |
| 3d print cut | 93 | Cleave, SnapSplit 0.2.1 ($20), CatPin ($19.50-$65.00) |
| 3d print connector | 35 | Cleave, Split It, SnapSplit |
| connector | 96 | Cleave, Split It, SnapSplit |
| print split | 94 | Cleave, Split-3DPrint, Split It |
| cut model | 94 | Cleave, CutLink Studio ($2), Grid Modeler ($20) |
| cut for 3d printing | 94 | Cleave, CatPin, SnapSplit (Pro op 86) |
| printer bed | 92 | **Bed Fit Splitter ($22), BedSplit ($22), PartGrid ($15)** |
| dowel | 23 | Cleave, BedSplit ($22), Bed Fit Splitter ($22) |
| magnet | 95 | Cleave, Mesh Magnet ($6.99), Clay Magnet ($9) |
| 3d printing | 95 | Cleave, Lattice Generator ($60), Ultimate STL Export ($10) |
| stl | 96 | Ultimate STL Export ($10) |
| split it | 94 | Split It, Split-3DPrint |
| 3d print toolbox | 47 | 3D Print Toolbox 4 ($9) |

**Bovenste concurrenten, eigen pagina (GEZIEN):**
- Cleave https://superhivemarket.com/products/cleave: titel "Cleave - Smart Model Split & Cut for 3D Printing with Connectors (Pegs, Dowel, Rod channel, Magnets, Ball Joints)". Metazin "A Blender add-on that splits big STL models into printable parts along their natural joints, with pegs, dovetails or magnet pockets that fit. For miniatures, busts, cosplay props, terrain, statues and AI-generated models." Tags: press-fit, 3d-model-for-printing, split-model, connectors, dovetail, cosplay, magnet, connector, split, miniature, ball-joints, 3d-printing. **Sales 600+** (was 300+ op 23 nov, `organisatie/lat/click-cuts.md`), rating 5.
- Split-3DPrint: Sales 500+, Downloads 500+. CatPin: Sales 600+, rating 5 (4 reviews volgens de pagina-data).
- **Nieuw sinds de vorige meting, alle drie "past op je bed", zonder reviews of teller:** Bed Fit Splitter ($22, "Enter your bed size: it previews and plans the cuts, adds alignment dowels and exports print-ready STLs", https://superhivemarket.com/products/bed-fit-splitter), BedSplit ($22, "Too big for the printer bed? BedSplit cuts your model into parts that fit...", https://superhivemarket.com/products/bedsplit), PartGrid ($15, https://superhivemarket.com/products/partgrid). Dit is precies de belofte van Click Cuts ("Pick your printer. Click once. Every part fits."). Hoe langer Click Cuts in review staat, hoe meer zij de plek innemen (GOK).
- NB Figure Joints ($25): metazin "Automatically generate 3D print-ready ball joints, hinges, and sockets directly on your meshes for custom action figures and articulated models". Tags: mesh-editing, action-figure, toy-design, ball-joint, 3d-printing, resin-printing, joints, blender-addon, articulation, character-design, fdm-printing, digital-sculpting.

### Voorstel Superhive: Click Joints Pro
- **Titel:** laten zoals hij is. Hij staat op 1 of 2 bij elke figuurterm en past bij het patroon van Cleave ("Naam - zoekzin (functies)").
- **Eerste 2 zinnen (worden de metabeschrijving):**
  > A Blender add-on that turns your rigged character into a 3D printable action figure: ball joints at the shoulders, hips and neck, and hinges at elbows and knees that stop where your rig stops. You see how far each joint bends, in degrees, before you print, and a fit test strip tells you which clearance fits your printer.

  Dat voegt "Blender add-on", "3D printable", "action figure" en "ball joints" toe aan de metazin. Alles staat al in de huidige tekst en in de lat (`organisatie/lat/click-joints-pro.md`). Het belooft geen geprinte proef.
- **Tags (12):** action-figure, ball-joint, 3d-printing, articulated-figure, hinge, poseable, articulated, blender-addon, vroid, **joints**, **articulated-joints**, **action-figure-joints**. Eruit: `vrchat` (plek 63: wie daar zoekt wil avatar-gereedschap), `posable` (plek 11, dubbel met poseable) en `rig-to-print` (plek 1, maar niemand tikt het: niet in de aanvulling). Of tags meetellen in de zoekvolgorde is GOK. Wel staan wij op 1 bij "rig to print" en "end stop", woorden die vooral in onze tags en tekst staan.
- **Wat ontbreekt:** een gratis variant zichtbaar bovenaan (Split-3DPrint telt zijn $0-variant mee in "Sales 500+", GEZIEN). Onze $3 Lite zorgt dat de kaart "$3.00" als laagste prijs toont: is Lite echt een eigen product, dan is "From $3" een lokkertje dat een koper kan teleurstellen (GOK). Laat Daan kijken of de kaarttekst eerlijk is. Verder 0 reviews (Cleave 5, CatPin 5): de review-mail van vandaag is de goede zet.

### Voorstel Superhive: Click Cuts
- **Eerst:** de review afmaken (zie punt 2 bovenaan).
- **Titel:** de ingediende is goed en laat Cleave op "connectors" na alle zoekwoorden staan. Zet bij goedkeuring "Blender" er niet extra in: Superhive is een Blender-winkel en geen van de top 3 doet het.
- **Eerste 2 zinnen:**
  > Too big for your printer bed? Pick your printer, click Split to fit, and Click Cuts cuts your model into parts that fit, with pin or magnet connectors and a part number on every cut face. Every part turns green when it fits your bed, is watertight and has enough wall around its holes.
- **Tags:** de ingediende 12 zijn goed. Als het formulier ruil toelaat: `statue` eruit, `dowel`-achtig niet (dat doen wij niet), wel `printer-bed` als losse tag gelijk aan de aanvulling "printer bed" (staat er al als `printer bed`).
- **Wat ontbreekt tegen de nieuwe "bed"-splitters:** niets in functies (die doen ook dowels en STL per deel). Wel in vertrouwen: een gratis variant (BedSplit heeft een gratis Lite op itch.io, Split-3DPrint een $0-variant). Click Cuts Lite wacht nog op extensions.blender.org (bord r. 45).

---

## 2. Gumroad

### Staan wij op Discover? Nee (GEZIEN)
- `https://gumroad.com/products/search?query=dortus` geeft **total 0**.
- `query=click joints pro`: 22 uitslagen, wij niet (Auto-Rig Pro op 1, SlicerJoint Pro op 6). Met de categoriefilter `&taxonomy=3d/3d-assets/blender`: 4 uitslagen, wij niet.
- `query=click cuts`: 368 uitslagen, wij niet (CatPin op 1).
- Regel (DERDEN, https://gumroad.com/help/article/79-gumroad-discover): het account heeft "a balance of at least $100 USD from enough genuine sales ... what you have earned after Gumroad's fees" nodig, en daarna een risicocontrole die "on average 3 weeks" duurt. Daarna komt elk product op Discover met minstens 1 verkoop, een gekozen categorie en beoordelingen aan.
- Wij: Gumroad bruto $31 (bord r. 43, GEZIEN door de Meter vandaag). Na kosten minder (GOK ±$25). Tot $100 saldo zijn het dus nog ongeveer 5 verkopen van $19 (GOK).
- Gevolg: op Gumroad is vindbaarheid nu alleen Google en links van buiten. Titels en tags helpen pas na de drempel. Toch nu goed zetten, dan werkt het die dag meteen.

### Onze pagina's (GEZIEN)
| | Click Joints Pro | Click Cuts | Split Pro |
|---|---|---|---|
| URL | https://duinhouwer8.gumroad.com/l/click-joints-pro | https://duinhouwer8.gumroad.com/l/click-cuts | https://duinhouwer8.gumroad.com/l/split-pro |
| Titel (= paginatitel voor Google) | "Click Joints Pro - Articulated, Poseable 3D Print Action Figures from Your Rig (Hinges with End Stops, Ball Joints, Fit Test Strip)" (131) | "Click Cuts: Split Models for 3D Printing to Fit Your Printer Bed (One Click, Pin or Magnet Connectors, Fit Test, Part Numbers)" (126) | "Split Pro: STL splitter in your browser" (39) |
| Samenvatting | "Rig to printable figure: elbows and knees stop where your rig stops." | "Pick your printer, click Split to fit, and Click Cuts cuts your model into parts that fit your bed, with pins, pin holes and part numbers on the cut faces. ..." | **geen** |
| Eerste zin | "Rig in. Joints out. Press one button and your rigged character becomes a printable, poseable figure..." | "Pick your printer. Click once. Every part fits." | "Split Pro unlocks two extras in the free STL splitter on dortus.com/tools/split/: Holes for disc magnets instead of pins." |
| Prijs | $19 (Studio +$40, Supporter) | $19 (Supporter +$10) | $19 |
| Omslag | video plus beelden | 5+ beelden | **geen** (og:image is het Gumroad-standaardbeeld) |
| Ratings | 0 | 0 | 0 |
| Alt-tekst | Gumroad toont geen alt bij omslagbeelden (GEZIEN in de pagina-data: alleen url en type) | | |

### Wat kopers intikken: tags van de gevonden producten (`tags_data`, GEZIEN)
- "blender 3d print" (271): blender 120, blender addon 76, blender 3d 60, 3d model 39, blender addons 35, addons 31, **3d printing 30**.
- "blender joints" (97): blender 35, blender addon 12, addons 11, rigging 5.
- "3d print connectors" (12): 3d printing 5, blender 3, 3d print 2, blender addon 2, miniatures 2, model splitting 2.
- "split stl" (382): stl file 77, 3d printing 58, 3d model 40, 3dprinting 28, stl 22.
- "articulated figure" (87): 3d model 10, 3d printing 10, toys 6, stl file 4.

### Plek per term (alle GEZIEN: wij overal **niet in de top 90**, of het hele aantal als dat kleiner is)
| Product | Term | Totaal | Nr 1 (prijs, ratings) |
|---|---|---|---|
| Pro | ball joint | 85 | Cleave - Blender Add-on to Split & Cut Models for 3D Printing With Connectors ($20, 8) |
| Pro | ball joints | 48 | Cleave |
| Pro | articulated | 249 | CatPin - Blender Add-on for Splitting 3D Models for Printing ($19.50, 89) |
| Pro | articulated figure | 87 | CatPin |
| Pro | blender joints | 97 | CatPin; Auto-Rig Pro ($50) op 2; Cleave op 3 |
| Pro | blender 3d print | 271 | CatPin; Cleave; Split 3D Print ($0, 26) |
| Pro | 3d print blender addon | 107 | Cleave; Split 3D Print |
| Pro | poseable | 118 | Javali Redux ($40, VRChat-avatar) |
| Pro | vroid 3d print | 76 | MEGA ADDON For Blender ($15, 322) |
| Pro | vrchat 3d print | 137 | VRChat-avatar ($35) |
| Pro | bjd | 22 | VRChat-pop ($10) |
| Pro | hinge | 205 | datinggids (niet ons publiek) |
| Pro | action figure | 5135 | niets van ons soort |
| Pro | click joints | 119 | CatPin |
| Cuts | split model | 1062 | CatPin |
| Cuts | split 3d print | 204 | CatPin; Cleave; Split 3D Print |
| Cuts | blender split | 589 | CatPin |
| Cuts | blender cut | 369 | CatPin; Hard Ops / Boxcutter ($37) |
| Cuts | 3d print connectors | 12 | CatPin; TrestleFDM ($12); Cleave |
| Cuts | cut model | 2802 | ETS2-plugin; CatPin op 3 |
| Cuts | cut stl | 1761 | CatPin |
| Cuts | magnet | 1296 | TrestleFDM; Cleave op 2 |
| Cuts | 3d printing tool | 178 | CatPin |
| Cuts | too big to print | 265 | niets van ons soort |
| Cuts | click cuts | 368 | CatPin |
| Split Pro | stl splitter | 2 | niets van ons soort: **niemand op Gumroad verkoopt een "stl splitter"** |
| Split Pro | split stl | 382 | CatPin |
| Split Pro | stl cutter | 22 | niets van ons soort |
| Split Pro | stl tool | 156 | CatPin; Split 3D Print |
| Split Pro | model splitter | 28 | niets van ons soort |
| Split Pro | stl | 13814 | CatPin |
| Split Pro | 3d print | 6846 | CatPin |
| Split Pro | split pro | 505 | niets van ons soort |

CatPin staat op 1 bij bijna elke split- en STL-term door 89 ratings (GOK: Gumroad sorteert op relevantie plus verkoop en ratings).

**Google-aanvulling voor Split Pro (DERDEN, suggestqueries.google.com, 8 dec):** "stl splitter" geeft `stl splitter online`, `stl splitter for 3d printing`, `stl splitter with connectors`, `stl splitter free`, `stl splitter online free`. "split stl" geeft `split stl into parts`, `split stl with connectors`, `split stl into parts online`, `split stl in blender`. "cut stl" geeft `cut stl into parts`, `cut stl online`. "blender split model" geeft `blender split model for 3d printing`, `blender split model into parts`.

### Voorstel Gumroad: Click Joints Pro
- **Titel** (zoekwoorden vooraan, 87 tekens): `Click Joints Pro: Ball Joints and Hinges for 3D Printed Action Figures (Blender Add-on)`. Google toont ongeveer de eerste 60 tekens (GOK). Nu staat daar "Click Joints Pro - Articulated, Poseable 3D Print Action Fig...", zonder "ball joints" en zonder "Blender". "Blender add-on" staat bij Cleave en CatPin in de titel (GEZIEN).
- **Samenvatting** (zichtbaar in Discover-kaarten): `Blender add-on: one button turns your rigged character into a 3D printable action figure with ball joints and hinges that stop where your rig stops.`
- **Eerste 2 zinnen:** dezelfde als bij Superhive hierboven. "Rig in. Joints out." mag de kop blijven, als die al gekeurd is.
- **Categorie en tags:** 3D > 3D Assets > Blender (zoals gepland in `producten/blender-gewrichten/winkel/plak-bundel-gumroad.md`). Tags: `blender addon`, `3d printing`, `blender`, `ball joint`, `action figure`, `articulated`, `poseable`, `vroid`. Het maximum aantal tags op Gumroad heb ik niet kunnen zien (GOK).
- **Ontbreekt:** beoordelingen aan (voorwaarde voor Discover, DERDEN). Controleer dat in de Share-tab, dat kan alleen de hoofdchat met de inlog.

### Voorstel Gumroad: Click Cuts
- **Titel** (81 tekens): `Click Cuts: Split Models for 3D Printing to Fit Your Printer Bed (Blender Add-on)`. Het stuk tussen haakjes "(One Click, Pin or Magnet Connectors, Fit Test, Part Numbers)" valt bij Google toch weg (GOK). "Blender Add-on" doet meer, want "blender split model for 3d printing" is een Google-aanvulling (DERDEN). Wil de hoofdchat de verbinders houden: `Click Cuts: Split Models for 3D Printing with Pin or Magnet Connectors (Blender Add-on)` (86).
- **Eerste 2 zinnen:** dezelfde als bij Superhive.
- **Categorie en tags:** 3D > 3D Assets > Blender. Tags: `blender addon`, `3d printing`, `split model`, `split stl`, `connectors`, `magnet`, `stl file`, `cosplay`.

### Voorstel Gumroad: Split Pro
- **Titel** (87 tekens): `Split Pro: STL Splitter Online with Magnet Holes (Split STL into Parts in Your Browser)`. Elk woord komt uit de Google-aanvulling (DERDEN) of uit wat Split Pro doet (`producten/blender-splitser/webtool/split-pro.md`).
- **Samenvatting:** `Unlock magnet holes and lay-flat parts in the free STL splitter on dortus.com. Runs in your browser, your model is never uploaded. One payment.`
- **Eerste 2 zinnen:**
  > Split any STL into parts that fit your printer, right in your browser, and get holes for disc magnets instead of pins: pick your magnet size and the tool puts matching holes on both sides of every cut. Every part is laid on its biggest flat face, ready for your slicer.

  Alleen wat de huidige tekst al zegt. "Cannot turn" alleen houden als het in de keuring van Lotte en Daan staat (`producten/blender-splitser/webtool/keuring/2026-12-07-split-pro-*.md`).
- **Ontbreekt, en dit is het belangrijkste:** een omslagbeeld (0 nu; het grijze standaardbeeld bij elke gedeelde link) en de samenvatting. Categorie: 3D > 3D Printing of Software (GOK welke Gumroad aanbiedt; kies wat CatPin niet heeft, zodat we er alleen staan). Tags: `stl splitter`, `split stl`, `3d printing`, `stl file`, `magnet`, `online tool`.

---

## 3. itch.io

### Onze pagina's (GEZIEN)
| | Click Joints Pro | Click Cuts | Click Joints (gratis) |
|---|---|---|---|
| URL | https://thijs-dortus.itch.io/click-joints-pro | https://thijs-dortus.itch.io/click-cuts | https://thijs-dortus.itch.io/click-joints |
| Titel | "Click Joints Pro: Poseable 3D Print Figures from Your Rig" (57) | "Click Cuts: Split Models for 3D Printing to Fit Your Printer Bed" (64) | "Click Joints: Ball Joints for Articulated 3D Prints" |
| Korte tekst | "One button reads your rig: hinges with end stops at elbows and knees, ball joints at shoulders, hips and neck" | "Pick your printer, click Split to fit: parts that fit your bed, with pins, pin holes and part numbers" | "Click where it should bend: a printable ball joint that fits, with the bend range in degrees" |
| Tags (10) | 3d-printing, action-figure, articulated, ball-joint, Blender, blender-addon, rigging, stl, VRChat, vroid | 3d-printing, 3mf, Blender, blender-addon, cosplay, mesh, split, stl, Tabletop, tool | 3d-printing, action-figure, articulated, ball-joint, Blender, blender-addon, Characters, miniatures, stl, tool |
| Categorie | Tool | Tool | Tool |
| **Platforms** | **ontbreekt** | **ontbreekt** | Windows, macOS, Linux |
| Prijs | $19 | $19 | gratis |
| Bestand | click_joints_pro-1.2.16.zip | click_cuts-1.1.19.zip | click_joints_direct-0.1.4.zip |
| Alt-tekst | geen bij de beelden (GEZIEN: geen alt-attributen) | | |

"Blender" staat bij geen van de drie in titel of korte tekst. Split Pro staat niet op itch.io (https://thijs-dortus.itch.io/split-pro geeft 404).

### Zoeken op itch.io (eerste pagina, 54 uitslagen, GEZIEN)
**Click Joints Pro (en gratis):**
| Term | Wij | Nr 1 (prijs) |
|---|---|---|
| **blender joints** | **niet** | LayerMechanic - Dovetail Maker (Blender add-on) ($12); PrintForge Split & Pin ($15) op 2 |
| blender ball joint | niet | My Little Pony-model (gratis), Plazma ball (Blender) ($2) |
| blender addon | niet | (Blender Addon) View All Cameras (gratis) |
| blender add-on | niet | PixZels for Blender. Blender add-on (plugin) ($6) |
| blender 3d print | niet | 3D-modellenpakket ($2) |
| blender 3d printing | niet | BrickCast - Blender Plugin for Brick-Style 3D Printing (15,99 EUR); BedSplit Lite op 2 |
| ball joint | gratis 1, Pro 3 | wij |
| ball joints | gratis 1, Pro 2 | wij |
| articulated 3d print | gratis 1 | wij |
| poseable | Pro 1 | wij |
| poseable figure | Pro 1 | wij |
| 3d print figure | Pro 1 | wij |
| articulated | 8 | Going Through the Fully Articulated Motions (gratis spel) |
| articulated figure | 8 | idem |
| 3d printing | 19 | 3D printing simulator (gratis) |
| hinge | 25 | Hingey Truck (gratis spel) |
| action figure | niet | Action figure war (spel) |
| vroid | niet | VRoid-modellen |
| vrchat | niet | VRChat-avatars |
| rig | niet | spellen |
| print in place | niet | print & play-spellen |

**Click Cuts:**
| Term | Wij | Nr 1 (prijs) |
|---|---|---|
| split model | 2 | BedSplit - Split Models for 3D Printing with Dovetail Keys & Dowels ($22) |
| split for 3d printing | 2 | BedSplit ($22) |
| printer bed | 2 | BedSplit Lite (gratis) |
| split model for 3d printing | 3 | BedSplit Lite (gratis), BedSplit ($22) |
| 3d printing addon | 22 | BedSplit Lite |
| 3d print split | 24 | 3D-print-anime-figuur ($7.99) |
| 3d print connectors | 24 | 3D Print Plate Planner ($4) |
| 3d printing tool | 36 | Kenevec Maker Tools (gratis) |
| **blender split** | **niet** | BedSplit Lite; PrintForge Split & Pin op 3 |
| **blender addon 3d print** | **niet** | BedSplit Lite; LayerMechanic Dovetail Maker op 2 |
| stl split | niet | figuur; PrintForge Split & Pin op 2 |
| split stl | niet | figuur; PrintForge op 2; BedSplit Lite op 3 |
| cut model | niet | lasersnijmodel; BedSplit op 2 |
| connectors | niet | spellen "Connectors" |
| stl / stl splitter / stl tool / model splitter | niet | STL-modellen, viewers |

**Tagpagina's (tools, top 36 op populariteit, GEZIEN):**
| Pagina | Aantal tools | Wij |
|---|---|---|
| https://itch.io/tools/tag-blender | 764 | niet in de top 36 |
| https://itch.io/tools/tag-blender-addon | 158 | 22, 27 |
| https://itch.io/tools/tag-3d-printing | 60 | 10, 13, 24 |
| https://itch.io/tools/tag-stl | 35 | 7, 10, 18 |
| https://itch.io/tools/tag-ball-joint, tag-action-figure, tag-articulated | 2 elk | 1, 2 (alleen wij) |
| https://itch.io/tools/tag-split | 7 | Click Cuts 2 |
| https://itch.io/tools/tag-vroid | 20 | 11 |
| https://itch.io/tools/tag-vrchat | 68 | 17 |
| https://itch.io/tools/tag-rigging | 67 | 27 |
| https://itch.io/tools/tag-miniatures | 18 | 11 |
| https://itch.io/tools/tag-tabletop | 594 | niet |
| https://itch.io/tools/tag-poseable | 0 | (bestaat niet) |

**Wat de bovensten doen (GEZIEN):**
- BedSplit https://mendbox.itch.io/bedsplit ($22, 23 nov): titel met "Split Models for 3D Printing" en de verbinders. Tags 3d-printing, blender, blender-addon, cosplay, miniatures, props, stl, tool. Plus een **gratis BedSplit Lite** (https://mendbox.itch.io/bedsplit-lite, 26 nov) die bovenaan begint met "Upgrade to the full BedSplit" en op 1 staat bij "printer bed", "blender split" en "blender 3d printing".
- PrintForge Split & Pin ($15, 29 nov): korte tekst "Split oversized meshes in Blender, add alignment joints, check the bed fit and export the pieces as STL or 3MF." Staat op 2 bij "blender joints" en "stl split", zonder tags. itch.io zoekt dus in titel en korte tekst; tags tellen minder of niet (GOK, afgeleid van deze uitslag).
- LayerMechanic: "(Blender add-on)" in de titel: op 1 bij "blender joints".

### Voorstel itch.io: Click Joints Pro
- **Titel** (87): `Click Joints Pro: Ball Joints and Hinges for Poseable 3D Print Figures (Blender Add-on)`. "Poseable 3D Print Figures" blijft (nu plek 1). Erbij komen "Ball Joints" (Pro nu 2 en 3, de gratis versie wint), "Hinges" en "Blender Add-on".
- **Korte tekst** (103): `Blender add-on: one button turns your rig into ball joints and hinges with end stops, ready to 3D print`.
- **Eerste 2 zinnen beschrijving:** `Rigged? One button. Just an STL? Click the knee. Click Joints Pro is a Blender add-on that turns your character into a printable, poseable figure: knees and elbows become hinges with an end stop, shoulders, hips and neck become ball joints.` Dat is de huidige tekst plus "is a Blender add-on that".
- **Tags:** zo laten. VRChat staat op 17 van 68 en vroid op 11 van 20, dus die doen iets. "poseable" bestaat niet als tag.
- **Platforms:** Windows, macOS, Linux aanvinken bij het zip-bestand, zoals de gratis pagina. Wie op itch.io filtert op platform ziet ons nu niet (GOK hoeveel mensen dat doen).

### Voorstel itch.io: Click Joints (gratis)
- **Titel** (74): `Click Joints: Free Blender Add-on for Ball Joints in Articulated 3D Prints`. Zo staat de gratis versie ook bij "blender addon" en "blender ball joint", en stuurt hij door naar Pro, zoals BedSplit Lite het doet voor BedSplit.

### Voorstel itch.io: Click Cuts
- **Titel** (81): `Click Cuts: Split Models for 3D Printing to Fit Your Printer Bed (Blender Add-on)`.
- **Korte tekst:** `Blender add-on: pick your printer, click Split to fit. Parts that fit your bed, with pins or magnet holes and part numbers` (122). Kan de korte tekst niet zo lang, dan zonder "and part numbers".
- **Tags:** ruil `Tabletop` (594 tools, wij niet zichtbaar) voor `miniatures` (18 tools, net als BedSplit), en `mesh` (16 van 40) voor `props` (18 tools, net als BedSplit). Klein effect (GOK).
- **Platforms:** aanvinken (zie Pro).
- **Ontbreekt:** een gratis Lite-pagina zoals BedSplit Lite. Die staat op 1 bij drie van onze termen. Click Cuts Lite bestaat al (ingediend bij extensions.blender.org, bord r. 45). Een itch-pagina ervoor is een nieuw product op een nieuwe plek: een besluit van de hoofdchat, geen titelwijziging.

### Idee itch.io: Split Pro / de gratis knipper als browsertool (nieuw, niet gemeten op omzet)
- Op itch.io staat bij "stl splitter", "split stl", "stl tool" en "model splitter" geen enkele STL-splitter voor de browser in de top 54 (GEZIEN). https://itch.io/tools/tag-stl heeft maar 35 tools. Een gratis "STL Splitter Online" als HTML5-tool met een knop naar Split Pro komt daar waarschijnlijk snel bovenaan (GOK).
- Of de webtool als zip op itch.io kan draaien, heb ik niet nagekeken (GOK). Eerst de Productbouwer laten kijken.

---

## Eerlijkheid (CLAUDE.md regel 5)
- Geen voorstel zegt dat wij printten, dat iets klikt of past zonder proef, en er staat nergens AI in een titel. "print-in-place" staat er bewust niet in: Pro maakt losse delen (`organisatie/lat/vindbaar-zoektermen.md`, #905).
- "Ball joints and hinges" en "end stop": staat in de huidige gekeurde teksten en in `organisatie/lat/click-joints-pro.md`. "Pin or magnet connectors" en "part numbers": in de gekeurde Click Cuts-tekst. Magneetgaten en "laid on its biggest flat face": in de huidige Split Pro-tekst.
- Elke nieuwe tekst hierboven moet nog door de keuring (Daan of Lotte) voor hij geplakt wordt.
