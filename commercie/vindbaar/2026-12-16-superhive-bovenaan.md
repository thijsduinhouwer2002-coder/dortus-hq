# Click Joints Pro bovenaan op Superhive (wo 16 dec 2026)

Gemeten wo 16 dec 19:03 tot 19:13 NL (date -u plus 1 uur), met curl, zonder browser en zonder inloggen. Niets op een winkel veranderd. Titels en tags voor Gumroad en Superhive doet een andere agent (`commercie/plaatsrij/2026-12-16-titels-gumroad.md`); stap 1 en 5 hieronder zijn invoer voor die agent.

## Zoeken met curl lukt wel
`https://superhivemarket.com/search?search%5Bq%5D=3d+print&page=1` geeft gewoon 24 kaarten (75 kB, ook zonder User-Agent). De echte uitslagen zijn de links met `?search_id=`. Pagina's tellen 22 tot 24 unieke producten; je moet doorlezen tot een pagina leeg is (een oude stopregel "minder dan 24, dan stoppen" gaf daardoor "niet in de top 46", terwijl we op 152 staan). Te snel achter elkaar geeft lege pagina's: 1 tot 2 seconden pauze werkt. Standaard staat de lijst op "Most Relevant"; sorteren gaat met `&sort_sales=desc`, `&sort_reviews=desc`, `&sort_date=desc`.

`/search/suggestions?q=<begin>` geeft een JSON-lijst met wat kopers intikken (GEZIEN): "3d p" geeft 3d print, 3d printer, 3d print toolbox, 3d print cut, 3d print shader, 3d print support, 3d print connector. "action" geeft ook "action figure" en "action figure joints". "figu" geeft "figure joint". "pose" geeft "poseable". "vrc" geeft "vrchat". Er is geen voorstel met "bjd" of "doll".

## Hoe Superhive rangschikt
1. **De titel weegt het zwaarst.** DERDEN: "Our search puts the most weight on product titles and only utilizes fuzzy searching when too few products are found" (https://support.blendermarket.com/article/223-how-to-search-for-products). Bij de overstap op Elastic: "we can give certain attributes, such as titles or tags, more weight" (https://superhivemarket.com/posts/better-blender-product-search-filtering).
2. **Zoeken plus kopen telt mee.** DERDEN, zelfde blogpost: "we can track what is searched for and then purchased in order to know when a customer finds what they need and thus give more weight to similar search results." GEZIEN: elke zoekuitslag linkt met `?search_id=<nummer>`, zodat een klik en een aankoop aan het zoekwoord vastzitten. Een verkoop die via de zoekbalk binnenkomt helpt dus op precies dat woord (hoeveel: GOK).
3. **Verkopen en beoordelingen.** Geen bron zegt dat ze direct meetellen. GEZIEN: de top 10 bij "3d print" heeft 80+ tot 700+ verkopen (tabel hieronder). Pro toont geen regel "Sales" (we hebben er 3; het kleinste label dat ik zag is "10+", bij `print` en `oryx-cad`) en geen enkele rating. Op de pagina zie je dan niets van bewijs.
4. **Recente update telt nauwelijks.** GEZIEN: PuzzleUrPrint (bijna 6 jaar oud, geen versiegeschiedenis) staat op 7, 3D Print Toolbox 4 (2 jaar, geen versiegeschiedenis) op 10. Pro kreeg op 15 dec versie 1.2.30 en staat op 152. Ook DERDEN: zonder zoekwoord toont Superhive "newest first" (https://support.blendermarket.com/article/203-how-to-increase-sales); dat is de enige plek waar nieuw zijn helpt.
5. **Tags en beschrijving.** Tellen mee, maar minder dan de titel (bron 1). Wij hebben al `3d-printing` en staan toch op 152; 4 van de top 10 hebben de losse tag `3d-print`.
6. **Categorie.** Pro staat in Rigging, alle printgereedschappen in Modeling (Cleave, Split It, Split-3DPrint, Toolbox, PuzzleUrPrint). Er is geen categorie 3D-printen. Of de categorie de zoekuitslag raakt: GOK.

**Waarom we op "3d print" op 152 staan:** "3D Print" staat pas op woord 15 van onze titel van 22 woorden; bij de top 10 staat het in de eerste 5 woorden van een korte titel, met 80 tot 700 verkopen erachter. Waar we wel winnen (poseable, action figure, figure joint) staan de woorden vooraan of zijn er weinig concurrenten.

## Plek nu (GEZIEN, wo 16 dec 19:03 tot 19:10 NL, Most Relevant)
| Zoekwoord | Pro | Uitslagen gelezen | Nr 1 als dat niet wij zijn |
|---|---|---|---|
| 3d print | **152** | 185 | Surface Lab - 3D Print Textures |
| 3d printing | niet | 189 | Cleave |
| print | niet | 188 | 3D Printed Shader |
| blender 3d print | 93 | 189 | Simple Rigged Hand for Blender, 3d Print Friendly |
| 3d print connector | niet | 38 | Cleave |
| printable figure | 46 | 59 | Nativity Scene with 3D printable objects |
| action figure | **1** | 95 | |
| 3d print action figure | **1** | 40 | |
| action figure joints | **1** | 23 | |
| poseable | **1** | 66 | |
| vroid | 2 | 46 | GroupFix |
| ball joint | 2 | 23 | Cleave |
| figure joint | 2 | 48 | Articulator, Easy Figure Joint Generator |
| 3d print figure | 2 | 125 | Pirate Chibi Figure, 3D print ready |
| joints | 6 | 95 | Cleave |
| articulated | 9 | 189 | JointLab |
| figure | 10 | 192 | Figure Blockout Generator |
| hinge | 11 | 191 | Photorealistic Rigged Chrome Cabinet Hinge |
| vrchat | 13 | 171 | FaceKeys |
| mixamo | 17 | 179 | Mixamo to Rigify in One Click |
| vrm | 17 | 104 | PerfectSync VRM |
| bjd | niet | 191 | (alleen fuzzy: objdata, jd-stacks) |
| ball jointed doll | niet | 4 | Super Easy Ragdoll |

## Afkijken: de top bij "3d print" (GEZIEN, productpagina's en /versions)
| Plek | Product | Titel | Categorie | Verkopen | Ratings | Gepubliceerd | Laatste versie |
|---|---|---|---|---|---|---|---|
| 1 | surface-lab | Surface Lab - 3D Print Textures | Surfacing (Plastic) | 200+ | 5 | 8 mnd | |
| 2 | 3d-printed-shader | 3D Printed Shader | Surfacing | 500+ | 0 | bijna 6 jr | |
| 3 | cleave | Cleave - Smart Model Split & Cut for 3D Printing With Connectors (Pegs, Dowel, Rod Channel, Magnets, Ball Joints) | Modeling | 700+ | 6 (5 sterren) | 3 mnd | 1.8.0, 27 nov |
| 7 | puzzleurprint | PuzzleUrPrint - 3D Printing Assembly Toolkit | Modeling | 100+ | 2 (5) | bijna 6 jr | geen geschiedenis |
| 9 | split-3dprint | Split-3DPrint | Modeling | 500+ | 6 (5) | 5 mnd | 4.1.1, 9 dec |
| 10 | 3d-print--checker | 3D Print Toolbox 4 | Modeling | 80+ | 0 | 2 jr | geen geschiedenis |
| 12 | split-it | Split It ! 3D Print Splitting & Connectors | Modeling | 40+ | 0 | 2 mnd | geen geschiedenis |
| 152 | **click-joints-pro** | Click Joints Pro - Your VRoid, VRChat or Mixamo Character as an Articulated, Poseable 3D Print Action Figure (Ball Joints, Hinges) | Rigging | geen label (3) | 0 | 27 dagen | 1.2.30, 15 dec |

Tags (GEZIEN):
- Cleave: 3d-model-for-printing, 3d-printing, ball-joints, connector, connectors, cosplay, dovetail, magnet, miniature, press-fit, split, split-model
- Split It: 3d-printing, blender-add-on, connectors, joint-generator, mesh-cutting, mesh-repair, model-splitting, object-separation, peg-and-socket, print-preparation, printable-models, stl-preparation
- Split-3DPrint: 3d-model-for-printing, 3d-print, 3dprint, connector, cosplay, cut, fdm, figurine, magnets, print, resin, split
- 3D Print Toolbox 4: 3d-printing, 3dprint, blender-toolbox, quick-toolbox
- PuzzleUrPrint: 3d-printer, 3d-printing, bcon26, bfcm25, bfcm26, connector, puzzle, puzzles, spring26, summer26, wall-mounts (de laatste zes zijn tags van Superhive-acties: Blender Conference, Black Friday, lente, zomer)
- Click Joints Pro: 3d-printing, action-figure, articulated-figure, ball-joint, ball-joints, blender-addon, hinge, mixamo, poseable, vrchat-avatar, vrm, vroid

Wat opvalt: alle 12 tagplekken zijn vol (12 lijkt het maximum, GOK). Wij hebben `ball-joint` en `ball-joints` dubbel. Het woord dat wij missen is de losse tag `3d-print` (Split-3DPrint, Surface Lab, 3D Printed Shader en 3D Print Shaders hebben hem).

## Waarom bijna alles via Gumroad binnenkomt
We hebben 15 verkopen op Gumroad en 3 op Superhive, en op dortus.com 172 links naar Gumroad tegen 3 naar Superhive (GEZIEN, opdracht). Op https://dortus.com/click-joints/ tel ik nu 9 Gumroad-links en 1 Superhive-link (GEZIEN 19:12). Ook de knop "Get Pro" in de gratis add-on gaat naar Gumroad (`producten/blender-gewrichten/e2e/direct/direct.py`, `utm_source=free-addon`). We sturen dus vrijwel niemand naar Superhive; de 3 Superhive-verkopen kwamen vooral via Superhive zelf.

**Wat een winkel per verkoop inhoudt (DERDEN):**
| Winkel | Regel | Pro Personal $19 | Studio $49 | Bron |
|---|---|---|---|---|
| Gumroad, eigen link | 10% + $0,50 | wij $16,60 | wij $43,60 | https://gumroad.com/pricing |
| Gumroad, via Discover | 30% | wij $13,30 | wij $34,30 | idem |
| Superhive, gratis plan | (prijs min 5,5% min $0,49) maal 70% | wij $12,23 | wij $32,07 | https://support.superhivemarket.com/article/32-how-commission-earnings-are-calculated |
| Superhive Pro-plan ($49 per maand) | 80%, 5,0% | wij $14,27 | wij $37,32 | https://superhivemarket.com/pricing (geld: niet doen zonder ja van Thijs) |

Een Superhive-verkoop van Personal kost ons dus $4,37 tegenover Gumroad direct. Dat is de prijs voor wat Gumroad niet geeft: een verkoop op Superhive maakt ons vindbaar in een winkel met 1.152.580 klanten en 7.840 add-ons (DERDEN, https://superhivemarket.com/market-stats), via het label "Sales 10+", via zoeken plus kopen (rangschikking punt 2) en via ratings. Gumroad Discover toont ons nog niet (drempel $100).

**Voorstel: wie sturen we naar Superhive.** Mensen die al in Blender zitten. Zij hebben vaak al een Superhive-account met opgeslagen betaling of winkeltegoed, en kennen de winkel als "de Blender-winkel" (GOK, maar zo presenteert Superhive zich zelf). Concreet:
1. wie de gratis add-on gebruikt en op "Get Pro" klikt (zit al in Blender, 1.014 downloads);
2. bezoekers uit Blender-fora (Blender Artists, BlenderNation, r/blender) en uit Blender-tutorials op YouTube;
3. Blender-YouTubers en schrijvers die al Superhive-affiliate zijn: Superhive betaalt hen bij een aankoop binnen 14 dagen na hun link (DERDEN, https://superhivemarket.com/become-an-affiliate), zonder dat ze zich bij ons aanmelden.

Naar Gumroad blijven gaan: VRoid- en VTuber-mensen zonder Blender-achtergrond, TikTok en Instagram, mails aan printmakers, en alles in het Japans (BOOTH). Zij kennen Superhive niet en Gumroad levert ons per verkoop meer op.

## Zes stappen, op volgorde van effect

**1. Titel: de zoekwoorden naar voren (invoer voor de titel-agent).** Wat: "3D Print" en "Action Figure" in de eerste vijf woorden van de Superhive-titel en de titel korter maken, bijvoorbeeld in de vorm "Click Joints Pro - 3D Print Action Figure from your VRoid, VRChat or Mixamo Character (Ball Joints)". Waar: Superhive, productinstellingen, titel. Soort: klanttekst, dus keuren (en eerst afstemmen met wie `2026-12-16-titels-gumroad.md` maakt; ik raak dat bestand niet aan). Meting: "3d print" nu **152**, "blender 3d print" 93, "3d printing" niet in 189, "printable figure" 46; houden: "action figure" 1, "poseable" 1, "vroid" 2.

**2. De knop "Get Pro" in de gratis add-on naar Superhive.** Wat: in de gratis versie van onze eigen winkels (itch, BOOTH, Gumroad gratis; niet op extensions.blender.org, regel 6.1 en 6.3) de link wijzigen naar `https://superhivemarket.com/products/click-joints-pro?utm_source=free-addon&utm_medium=addon&utm_campaign=get-pro`, of twee knoppen naast elkaar (Superhive en Gumroad) zoals de Pro-add-on al heeft (`WINKELS` in `click_joints/betaald/__init__.py`). Waar: `producten/blender-gewrichten/e2e/direct/direct.py` en de test erbij, daarna een nieuwe gratis zip. Soort: instelling in code, de knoptekst blijft "Get Pro"; wel testen in Blender. Meting: Superhive-verkopen nu **3**, doel 10 (dan verschijnt het label "Sales 10+"); kliks met `utm_source=free-addon` per winkel.

**3. Blender-bezoekers op dortus.com en in Blender-posts naar Superhive.** Wat: op https://dortus.com/click-joints/ de Superhive-knop gelijkwaardig naast Gumroad zetten met de zin "Already on Superhive? Buy it there", en in posts op Blender Artists, BlenderNation, r/blender en mails aan Blender-YouTubers de Superhive-link geven (met eigen `utm_source`), plus de tip dat Superhive-affiliates via Superhive verdienen. Waar: dortus.com (maker zet live na keuring) en de plaatsrij van de hoofdchat. Soort: klanttekst, keuren. Meting: Superhive-links op /click-joints/ nu **1** tegen 9 Gumroad; Superhive-verkopen nu 3.

**4. Ratings op Superhive.** Wat: de 3 Superhive-kopers vragen om een rating op Superhive, en in de Pro-add-on na het eerste gelukte figuur een regel "Enjoying it? Rate it where you bought it" met de link van de winkel. Waar: bericht via de hoofdchat (Superhive-berichten of mail, gekeurd, hooguit 20 per dag), en `click_joints/betaald/__init__.py`. Soort: klanttekst, keuren. Meting: ratings nu **0**; Cleave en Split-3DPrint hebben er 6, PuzzleUrPrint 2.

**5. Tags: de losse `3d-print` erbij, dubbele weg (invoer voor de titel-agent).** Wat: `ball-joint` (dubbel met `ball-joints`) ruilen voor `3d-print`; overwegen `hinge` (plek 11, kopers zoeken daar kastscharnieren) te ruilen voor `figure-joint` (een voorstel van Superhive zelf) of `bjd` (nu nergens, "ball jointed doll" geeft 4 uitslagen zonder ons). Waar: Superhive, productinstellingen, tags. Soort: instelling, maar de tags zijn van de titel-agent, dus via hem. Meting: "3d print" 152, "figure joint" 2, "bjd" niet, "hinge" 11.

**6. Categorie Rigging naar Modeling, als proef van 7 dagen.** Wat: alle printgereedschappen staan in Modeling, wij in Rigging. Een week in Modeling zetten en dan meten; is de plek op "vroid", "mixamo" of "vrchat" gezakt, terugzetten. Waar: Superhive, productinstellingen, categorie. Soort: instelling, geen keuring. Effect op de zoekuitslag is GOK, daarom als laatste. Meting: "3d print" 152, "3d printing" niet, "vroid" 2, "mixamo" 17, "vrchat" 13.

## Niet doen
- Kopers via een zoeklink laten zoeken en klikken om de teller te sturen: dat is nep-gedrag en onder de naam van Thijs niet eerlijk.
- Het Superhive Pro-plan ($49 per maand): pas vanaf 24 Superhive-verkopen van Personal per maand verdient het zichzelf terug (elke verkoop $2,04 meer), en geld uitgeven vraagt een ja van Thijs.

## Hoe opnieuw meten
Zoekwoorden lezen met curl: `https://superhivemarket.com/search?search%5Bq%5D=<woord>&page=1` tot 8, met 2 seconden pauze, en de slugs pakken uit `href="/products/<slug>?search_id=`. Doorgaan tot een pagina leeg is, niet stoppen bij minder dan 24. Productgegevens staan in de tabel met `product-info-label` (Sales, Rating, Published) en in de ld+json (`aggregateRating`); de versies op `/products/<slug>/versions`.
