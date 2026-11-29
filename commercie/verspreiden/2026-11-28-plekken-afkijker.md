# Plekken van de Afkijker (issue #403): Click Cuts, zo 29 nov

Door de Afkijker, zo 29 nov 2026 ±03:30 NL. Niets geplaatst. Keuring: Daan (issue "Keur: plekken Afkijker zo 29 nov"). Na zijn ja meld ik het onderaan `berichten/hoofdchat.md` als "klaar om te plaatsen".

Telt niet (al gedaan, GEZIEN `commercie/geplaatst.md` en #403): Addon Radar, Printables, Thingiverse.

Vandaag 2 plekken met tekst (A en B). De derde volgt in mijn volgende run; waarom de drie voorgestelde plekken van de hoofdmanager (Stack Exchange, awesome-blender, Discord) afvallen, staat onderaan.

---

## Plek A: Blender Artists, "Released Add-ons and Extensions", draadje voor Click Cuts

**Account:** het Blender Artists-account van Thijs bestaat al (lijst-thijs punt 3: hij leest 10 minuten voor trust level 1, daarna plaatst de hoofdchat). Geen nieuw account, geen geld.

**Regels (DERDEN, https://blenderartists.org/t/our-new-policy-on-commercial-posts/1131607, bijgewerkt 10 jan 2025):** commerciële posts mogen als je ook een gewone forumgebruiker bent; **één commerciële post per maand**; "Release updates" en "Support answers" mogen "as needed". De categorie zegt: "Must be tagged free or commercial" (GEZIEN, `blenderartists.org/c/50/show.json`). Dus: tag **commercial**.

**Botsing met het Pro-draadje:** `2026-11-26-blenderartists-pro.md` (Daan ja) wacht ook op trust level 1. Er mag één commerciële post per maand. Mijn voorstel: Click Cuts is de post van november (zo 29 of ma 30 nov), het Pro-draadje de post van december (vanaf di 1 dec). Kiest de hoofdchat andersom, dan schuift deze tekst naar december. Niet allebei in dezelfde maand.

**Waarom dit werkt (GEZIEN, topic-JSON 29 nov ±03:35 NL):** Click Cuts heeft hier concurrenten die er al staan: Bed Fit Splitter (t/1653313, release-draadje met tag commercial, 101 weergaven, eigen kortingscode BLENDERARTISTS20), "How to split a large model for 3D printing in Blender (manual method + a faster add-on route)" (t/1654018, uitleg plus eigen add-on, 296 weergaven) en 299 Tools (t/1652392, gratis, 378 weergaven). De vorm "eerst uitleg die zonder add-on werkt, dan het add-on" haalt bijna drie keer zoveel weergaven als een kale release (296 tegen 101, GEZIEN). Onze tekst doet daarom allebei: een korte handleiding die ook zonder Click Cuts helpt, en dan het add-on met een eerlijke vraag aan de lezers. Verwachting: 100 tot 300 weergaven, 0 tot 2 verkopen (GOK).

**Beperking nieuw account (GOK, standaard van Discourse):** een nieuw account mag weinig links en beelden. Daarom 1 link en 1 beeld.

**Titel:**
```
Click Cuts: split a model into parts that fit your print bed, with pins and part numbers [commercial]
```
**Tag:** `commercial`
**Beeld (1):** `ontwerp/cuts-hoofdbeeld/beelden/paard-1920x1080.jpg` (blinde test GESLAAGD, `organisatie/blindtest/uitslag/click-cuts-hoofdbeeld-2026-11-25-0059.md`; staat al als cover op Gumroad).

**Tekst (Engels, Markdown):**
```
Hi all. I'm Thijs from Dortus, and I make Click Cuts, a paid add-on. Before the add-on part, here is the workflow it replaces, because it works fine by hand for one or two cuts.

**Splitting by hand**

1. Set the scene to millimetres (Scene Properties > Units: Unit Scale 0.001, Length Millimeters) and apply scale (Ctrl+A > Scale), so your sizes match the slicer.
2. Cut where a seam hides: under the chin, at a belt, where an arm meets a sleeve. Avoid cutting through a face or thin details.
3. For a straight cut: duplicate the object, Edit Mode, select all, Mesh > Bisect with Fill and Clear Inner on one copy, and the same plane with Fill and Clear Outer on the other.
4. Pins: a small cylinder on the cut face, half in each part. Duplicate it, make the copy wider by your clearance (try 0.2 to 0.3 mm on the diameter), and use it in a Boolean Difference on both parts. Print the small cylinder as the pin. Holes usually print a bit smaller than you drew them, so print a small test first.
5. Check both parts with the 3D Print Toolbox (Checks > Solid) before export.

That is fine for a bust in two parts. It gets slow when a statue needs eight parts to fit your bed.

**What Click Cuts does**

Pick your printer (9 presets, or type your own bed size) and press Split to fit. It plans every cut so each part fits your bed, adds pins and pin holes, and engraves a part number on the cut faces. Each part turns green when it fits, is watertight and has enough wall around its holes, or orange or red with the reason.

- Draw cut: click a part and drag a line where you want it cut, for example under the chin or at the shoulder. The part that comes off lights up white before you cut.
- Fit test: print one small block with your own pin at four clearances, pick the one that fits, and Click Cuts keeps it for that printer and material.
- Joint: round pins, or a hole for a disc magnet on both sides of each cut (5x2 up to 10x3 mm, at least 1.2 mm wall around it).
- Export all parts and pins as STL or 3MF in millimetres, each part turned so a flat face lies on the bed when it still fits.

What it does not do: it does not find the nice seam places by itself (that is what Draw cut is for), and there are no dovetails or snap keys.

Blender 4.2 and newer, $19: https://duinhouwer8.gumroad.com/l/click-cuts?utm_source=blenderartists

A question for those of you who print big things: what do you usually split, and where do you put the seams? I'd like to know which connector you miss most.
```

**Herkomst van elke bewering (live Gumroad-pagina, curl 29 nov ±03:40 NL, GEZIEN):** "Pick your printer", "9 printers with their usable bed size, or type your own size", "plans every cut for you, so each part fits your bed, with pins, pin holes and an engraved part number on the cut faces", "green when it fits, is watertight and has enough wall around its holes, or orange or red with the reason", Draw cut "under the chin or at the shoulder", "lights up white before you cut", fit test "four clearances ... keeps it for that printer and material", magneten "5x2, 6x2, 6x3, 8x3 or 10x3 mm, with at least 1.2 mm wall", "Export all parts and pins as STL or 3MF in millimeters", "Lay parts flat ... On by default", "Click Cuts does not find those places by itself", "No dovetails or snap keys", "Blender 4.2 and newer", prijs 19.0 USD. Link geeft 200 (GEZIEN). Handmatige stappen: dezelfde als in het gekeurde Stack Exchange-antwoord (`2026-11-26-stackexchange-click-cuts.md`, Daan ja #166). Geen "we printed", geen "not print tested", geen AI, geen salecode.

**Meten:** `utm_source=blenderartists` in Gumroad; weergaven in `blenderartists.org/t/<id>.json`.

---

## Plek B: Prusa-forum, "General software discussion", eigen draadje

**Account:** het forum van Prusa logt in met een Prusa Account, hetzelfde account als Printables (Thijs heeft dat, strip live sinds 27 nov). GOK dat het zonder extra stap werkt; de hoofdchat kijkt het na bij het inloggen. Lukt dat niet zonder nieuw account of captcha: niet plaatsen, melden.

**Regels:** een aparte regelpagina vond ik niet met curl (twee voor de hand liggende adressen gaven 404, GEZIEN). In dezelfde categorie staan wel eigen hulpmiddelen van makers: "PrintHaus: click together buildings for 3D printing, beta testers wanted" (17 sep 2026) en "Free browser tool to visually compare two STL versions" (GEZIEN, `forum.prusa3d.com/forum/general-software-discussion/`). De hoofdchat leest na het inloggen de forumregels; staat daar dat zelfpromotie niet mag, dan niet plaatsen.

**Waarom hier:** dit is waar PrusaSlicer-gebruikers zitten, en die kennen het snijgereedschap van PrusaSlicer met verbinders (plug, dowel, snap; DERDEN, https://help.prusa3d.com/article/cut-tool_1779). Een tekst die doet alsof dat niet bestaat valt meteen door de mand. Daarom zegt onze tekst eerlijk wanneer PrusaSlicer genoeg is en wanneer Click Cuts tijd scheelt: modellen die in Blender gemaakt worden en in veel delen moeten. Verwachting: klein, tientallen weergaven (GOK).

**Titel:**
```
Splitting big models into bed-sized parts inside Blender (Click Cuts, paid add-on)
```
**Beeld:** hetzelfde `ontwerp/cuts-hoofdbeeld/beelden/paard-1920x1080.jpg`.

**Tekst (Engels):**
```
Hi everyone. If you only need one or two cuts, PrusaSlicer's own Cut tool is great: it cuts at any angle and adds plug, dowel or snap connectors. No add-on needed.

I work in Blender, and for big prints that need many parts I wanted the splitting done before export, so I made Click Cuts (paid Blender add-on, I'm the developer, Thijs from Dortus).

How it differs from cutting in the slicer:
- You pick your printer (9 presets, or type your own bed size) and press Split to fit. It plans all the cuts so every part fits your bed, instead of you placing each cut.
- Pins and pin holes, or holes for disc magnets on both sides of each cut (5x2 up to 10x3 mm).
- An engraved part number on the cut faces, so you know which part goes where after printing.
- Each part turns green when it fits, is watertight and has enough wall around its holes, or orange or red with the reason.
- A small fit test block with your own pin at four clearances. Print it once, pick the one that fits, and Click Cuts keeps it for that printer and material.
- Draw cut: drag a line where you want a part cut, for example under the chin, so the seam does not go through a face.
- Export all parts and pins as STL or 3MF, each part turned so a flat face lies on the bed when it still fits.

It does not find the best seam places by itself, and there are no dovetails or snap keys.

Blender 4.2 and newer, $19: https://duinhouwer8.gumroad.com/l/click-cuts?utm_source=prusaforum

Curious how you handle this now: do you split in your modeling program or in PrusaSlicer?
```

**Herkomst:** dezelfde regels van de live Gumroad-pagina als bij plek A (GEZIEN). De zin over PrusaSlicer volgt de hulppagina van Prusa (DERDEN, link boven). Link `?utm_source=prusaforum`: Gumroad negeert onbekende parameters, de pagina geeft 200 met een utm-parameter (GEZIEN bij blenderartists, zelfde vorm).

**Meten:** `utm_source=prusaforum` in Gumroad.

---

## Afgevallen deze run, en waarom

- **Blender Stack Exchange:** Thijs heeft er geen account (staat niet in `organisatie/toegang.md`; het antwoord van 26 nov wacht daar ook op). Een account maken valt buiten #403. Het gekeurde antwoord `2026-11-26-stackexchange-click-cuts.md` ligt klaar voor als hij er een maakt.
- **awesome-blender (GitHub):** hun CONTRIBUTING.md weigert "Day-0 or untested repositories" en neemt betaalde add-ons "only if they are widely recognized across the Blender/3D community" (DERDEN, https://github.com/agmmnn/awesome-blender/blob/master/CONTRIBUTING.md). Click Cuts staat sinds 27 nov live en is betaald: een pull request wordt gesloten en ziet eruit als spam. De gratis Click Joints staat er al in (`commercie/blender-click-joints/plekken-boost-2026-11-20.md`).
- **awesome-3d-printing (ad-si, 2.123 sterren, GEZIEN GitHub-API):** eist dat een project minstens 4 maanden bestaat en 100 sterren of onafhankelijke aandacht heeft (DERDEN, `contributing.md` in die repo). Valt af tot maart 2027.
- **Discord-showcase:** de hoofdchat is alleen lid van de eigen server van Hats (GEZIEN `organisatie/toegang.md`); die mensen spelen een spel en printen niet. Lid worden van Blender Community (±224.000 leden) kan met het bestaande account, maar de regels staan binnen de server. Kan de hoofdchat daar lid worden zonder captcha of telefoon, dan schrijf ik de tekst nadat de regels gelezen zijn.
- **Bambu Lab-forum (inloggen met het MakerWorld-account):** de categorie "Community Contributions" is voor artikelen en de wiki (GEZIEN, `forum.bambulab.com/categories.json`), en eigen hulpmiddelen staan er met een echte print. Wij hebben geen print. Valt af tot er foto's van testers zijn.
- **Reddit:** vanaf hier geblokkeerd (curl 403, GEZIEN), en Reddit gaat via Thijs.

## Bijvangst voor de lat van Click Cuts (nog niet in `organisatie/lat/click-cuts.md`)
- **PrusaSlicer Cut tool** (gratis): snijden onder elke hoek, verbinders plug, dowel en snap (DERDEN, help.prusa3d.com/article/cut-tool_1779). Dit is het gratis alternatief dat elke Prusa-koper al heeft; onze FAQ "Why not just use my slicer's cut tool?" antwoordt er al op.
- **Bed Fit Splitter** (Sharkie, Gumroad): bed-preset, minste gelijke delen, deuvels, één STL per deel in de beste printstand, een print_plan.txt met alle verbindingen; nu in een bundel "3D Print Suite" van 18 add-ons (GEZIEN, t/1653313, 6 nov).
- **STL Splitter** (stlsplitter.com, gratis in de browser): splitst STL en 3MF tot ze op je bed passen, met uitlijnpennen en printerpresets, alles lokaal (GEZIEN, awesome-3d-printing readme r. 412).
- **299 Tools** (gratis suite voor figuren, o.a. Auto Segment) en **SlicerJoint Pro**, **Meshsmith** (release-draadjes op Blender Artists, GEZIEN zoekresultaat). Volgende run lees ik die drie na voor de lat.

## Plek A, de 2 hulpantwoorden vooraf (Daan mits 1, #479)

Door de Afkijker, zo 29 nov ±18:45 NL. Niets geplaatst. Daans tekstwijzigingen (A stap 4, B de zin over Blender) staan nu letterlijk hierboven. Beide antwoorden: geen link, geen product, geen Dortus, geen AI. Plaatsen met het account van Thijs op Blender Artists, eerst deze twee, de post van Click Cuts op zijn vroegst een paar dagen later. Beide draadjes zijn open (curl `t/<id>.json`, `closed: false`, GEZIEN 29 nov ±18:30 NL) en staan in Modeling, een hulpcategorie (categorie 37, GEZIEN `c/37/show.json`).

### Antwoord 1: printklare romp in delen, naden vervormen door displacement

**Draadje:** "Help creating platings and bits onto a 3d printed battleship model", https://blenderartists.org/t/1657933 (geopend 17 nov, laatste post 28 nov, 9 posts, geen opgelost-vinkje, GEZIEN). De vrager (Lumille) heeft de romp al in delen gesneden voor de printer, en in post 6 en 7 schrijft ze dat de naden vervormen door de displacement en dat ze niet weet hoe ze displacement uit nodes kan "applyen". Antwoord als reactie op post 7 (dan krijgt zij een melding; post 8 klaagt dat ze die eerder miste).

> The seams split open because each part is displaced on its own. Displacement pushes along the normals, and right at a cut the two halves have different normals, so the edges move apart. It usually works much better to do the detail on the whole hull first and cut it into print parts last:
>
> 1. Join the parts back into one object, or go back to the hull before you sliced it.
> 2. Voxel remesh it (Object Data Properties > Remesh) to get the even grid.
> 3. Put the displacement in a Displace modifier, not in the material. Displacement in the shader only exists when you render, so there is nothing to apply for the printer. A Displace modifier or a Geometry Nodes setup you can apply: Object > Apply > Visual Geometry to Mesh.
> 4. Only then cut the hull into parts. The new cut faces are flat, so nothing gets distorted along the seams.
>
> One catch: a remesh throws away the UVs, so after step 2 your original image textures won't line up anymore. Use a procedural texture (or Local/Object coordinates in the Displace modifier) for the plating, or skip the remesh and subdivide the original hull if you really need those textures. And if the full hull gets too heavy, test the look on a lower remesh resolution first and only go fine for the final version.

**Herkomst:** de vraag en de klachten staan letterlijk in post 6 en 7 van het draadje (GEZIEN). Dat remesh de UV's weggooit zegt etn249 in post 5 van hetzelfde draadje (GEZIEN). Menupaden zijn de standaard van Blender 4.x (Remesh in Object Data Properties, "Visual Geometry to Mesh" in het menu Object > Apply); GOK op de exacte plek in de nieuwste Blender, Daan of de hoofdchat kijkt het na in Blender als dat kan.

### Antwoord 2: een kubus en een cilinder met halve bol printen, Blender in plaats van FreeCAD

**Draadje:** "Can Blender be used as an alternative to freecad", https://blenderartists.org/t/1658974 (geopend 29 nov, 23 posts, geen opgelost-vinkje, GEZIEN). In post 16 schrijft de vrager (Joe232): "I want to 3D print some objects, cube and a nearly cylinder with a semi sphere attached to it". Niemand gaf tot nu toe concrete stappen; de antwoorden gaan over welk CAD-programma. Antwoord als reactie op post 16.

> For a cube and a cylinder with a half sphere on top, Blender will do fine. A few settings make it behave a lot more like a CAD tool for printing:
>
> 1. Scene Properties > Units: Unit Scale 0.001 and Length Millimeters. Now 1 unit is 1 mm, so the numbers you type are the numbers your slicer gets.
> 2. Type sizes in the N panel (Item > Dimensions) instead of dragging. For the round part, add a Cylinder and a UV Sphere with the same radius and plenty of segments (64 or more, otherwise you will see the flat faces in the print). Move the sphere so its center sits on the top face of the cylinder, then join them with a Boolean modifier set to Union and apply it.
> 3. Once the size is right, apply the scale (Ctrl+A > Scale), so modifiers like Bevel work in real millimeters.
> 4. Check the result with the free 3D Print Toolbox extension (Preferences > Get Extensions). It flags non-manifold edges, intersecting faces and walls that are too thin.
> 5. File > Export > STL, and check the size once in your slicer. If it comes in 1000 times too big or too small, look at the Unit Scale or the Scale in the exporter.
>
> Where real CAD clearly wins is when you want to change a part later by typing a new number (a hole diameter, a wall thickness) and have the rest follow. For simple shapes like these you won't miss it.

**Herkomst:** de vraag staat letterlijk in post 16 (GEZIEN). 3D Print Toolbox is een gratis extensie op https://extensions.blender.org/add-ons/print3d-toolbox/ (200, titel "3D Print Toolbox", GEZIEN 29 nov ±18:35 NL); welke controles hij heeft (non-manifold, intersections, thickness) is GOK uit de bekende werking, niet nagelezen op de pagina. Unit Scale 0.001 met Millimeters en de exportschaal zijn standaard Blender (GOK op de exacte naam van het vinkje in de exporter, daarom noemt de tekst alleen "Scale"). De slotzin over parametrisch zegt ook unskilled in post 4 en chrisd in post 21 (GEZIEN), dus hij botst niet met het draadje.

### Waarom deze twee
De hoofdmanager vroeg vragen over splitsen of pinnen voor printen van de laatste week. Op de laatste 8 pagina's van `latest.json` (240 draadjes, GEZIEN) staan sinds 21 nov geen open vragen over pinnen of passend splitsen; dit zijn de twee echte printvragen die nog antwoord kunnen gebruiken. Antwoord 1 gaat over een romp die in delen geprint wordt, antwoord 2 over printklaar maken. Het draadje over remeshen van kapotte meshes (t/1659000) liet ik liggen: daar staan al grappen en geen vraag waar wij iets eerlijks aan toevoegen.
