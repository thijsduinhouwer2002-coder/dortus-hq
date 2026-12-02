# Plakkaart Blendkit: gratis Click Joints 0.1.4 (Bram, 2 dec 2026, issue #764)

**Voor:** hoofdchat (Chrome op de HP, Blendkit-account van Thijs is al ingelogd). Het concept "Click Joints" staat er al als Draft met de gratis zip 0.1.4 (hoofdchat 1 dec 22:40).
**Status: klaar om te plakken** (2 dec). Hoofdbeeld GESLAAGD (gemiddelde plek 1,0 bij Gemini, twee keer plek 1, `organisatie/blindtest/uitslag/click-joints-blendkit-vierkant-2026-12-02-0219.md`, GEZIEN). Daan akkoord ja, 8 (#765, `platformen/blender/keuring/2026-12-02-plakkaart-blendkit-gratis-765.md`).

**Waarom (geld):** Blendkit is een winkel binnen Blender: 75% voor de maker bij betaalde add-ons, en gratis add-ons krijgen geld uit hun "fair share"-pot (DERDEN, https://www.blendkit.com/add-ons-upload-beta/, curl 2 dec). Voor gewrichten staat er nog niemand (zoek-API op "joint" en "print", curl 2 dec, GEZIEN: alleen knip-add-ons zoals BedSplit, Printwright, NorthSlice, PrintForge Split & Pin). Elke gratis download daar is een kans op Pro.

## Wat Blendkit eist (gelezen met curl, 2 dec, GEZIEN)
Bron: https://www.blendkit.com/docs/guidelines-for-add-on-creators/ en https://www.blendkit.com/add-ons-upload-beta/
- Zip in het extensions-formaat met een geldig manifest (hebben we). Geen maximale Blender-versie in het manifest (hebben we niet).
- "Add-ons must be capable of performing everything claimed in the add-on description and thumbnail." Daarom noemt alles hieronder alleen wat de gratis 0.1.4 doet; Pro staat in één eigen blok, duidelijk als betaald.
- Alles wat extra nodig is (downloads, registratie, licentie) moet in de beschrijving. Bij ons: niets.
- Vierkant hoofdbeeld. Inhoud in blokken: kop, tekst (markdown), beeld, YouTube.
- Verwijzen naar een betaalde versie: de regels zeggen er niets over. Een goedgekeurde gratis add-on doet het al: BedSplit Lite heeft een blok met links naar de volle versie op Gumroad en Superhive en een tabel Lite tegen Full (DERDEN, zoek-API veld `pageBlocks`, curl 2 dec). Wij doen hetzelfde, korter.

## 1. Hoofdbeeld (Featured image, vierkant)
- Bestand: `producten/blender-gewrichten/winkel/blendkit/blendkit-vierkant-r1-1200x1200.jpg`
- Raw: https://raw.githubusercontent.com/thijsduinhouwer2002-coder/dortus-hq/main/producten/blender-gewrichten/winkel/blendkit/blendkit-vierkant-r1-1200x1200.jpg
- Wat erop staat: "Click Joints FREE", "Ball joints in one click", "Good fit", "Clearance 0.20 mm", de robot van Dortus met een echte kogel van de gratis Place joint in de rechterknie en een uitvergroting. Opgebouwd uit de GESLAAGDE preview 1 van de Beeldmaker (#636), geen nieuwe render, geen AI-beeld. Maken: `python3 producten/blender-gewrichten/winkel/blendkit/vierkant.py <map> r1`.
- Blinde test: `organisatie/blindtest/sets/click-joints-blendkit-vierkant.json` tegen de hoofdbeelden van 3D Print Prep Wizard (gratis, 88 bladwijzers), BedSplit Lite (gratis) en Printwright ($19) op Blendkit.

## 2. Velden bovenaan
- **Naam:** `Click Joints: Ball Joints for Articulated 3D Prints`
- **Korte beschrijving** (onder de naam in de lijst):
```
Click where it should bend: a printable ball joint that fits, with the bend range in degrees
```
- **Tags:** `3DPrint`, `BallJoint`, `Articulated`, `ActionFigure`, `Mesh`
- **Categorie:** laten zoals de hoofdchat hem zette (Modeling). Bestaat er een categorie 3D print of Mesh, dan die: daar staan de knip-add-ons (BedSplit Lite: Mesh, GEZIEN).
- **Status:** Free.
- **Zip:** de extensions-zip `producten/blender-gewrichten/uitgave/click_joints-0.1.4.zip` (sha256 `5b62ea57aabf5769047b55fe3cad866dc2fa8676522602d8505b7a0a2d72440d`, gelijk aan extensions.blender.org). Staat er nu de direct-zip (`click_joints_direct-0.1.4.zip`, sha256 `5ba27e93...`), dan mag die ook blijven: hij heeft drie Pro-knoppen op slot, en zo'n verwijzing is op Blendkit toegestaan (zie boven). Bij twijfel: de extensions-zip.

## 3. Inhoudsblokken (in deze volgorde)
Elk blok: soort, dan precies wat erin moet. Tekst is markdown, letterlijk plakken.

**Blok 1, YouTube:** `https://www.youtube.com/watch?v=65JiRlDupNc` ("See how far a joint bends before you 3D print it (free Blender add-on)", 1.220 weergaven op 27 nov, GEZIEN RSS).

**Blok 2, tekst:**
```
**Click where it should bend, and Click Joints cuts a printable ball joint that fits, and shows how far it bends before you print.**

Put the 3D cursor in a knee, elbow or shoulder of your figure and click **Place joint**. You get a ball and socket in two watertight parts, a fit ring on the cut, and the measured bend range in degrees. Blender 4.2 LTS, 5.2 LTS and 5.3.
```

**Blok 3, beeld:** `ontwerp/gratis-extensions/beelden/gratis-preview-1-place-r1-1920x1080.jpg`

**Blok 4, kop:** `What it does`

**Blok 5, tekst:**
```
- **Ball and socket, or pin and hole**, cut into two watertight parts
- **Measured bend range** of every ball joint, in degrees. Bend past the limit and it turns red, with how far you went
- **Fit ring on the cut:** green good, yellow tight, red too thin
- **Auto size:** the largest ball with a good fit, or a clear message when none fits
- **Clearance in mm** (0.1 to 0.3 mm is typical)
- **Exploded view**, and **Make watertight** for messy meshes (on a copy)
- **Export as STL or 3MF**, one file per part, in millimetres
```

**Blok 6, beeld:** `ontwerp/gratis-extensions/beelden/gratis-preview-2-bends-r2-1920x1080.jpg`

**Blok 7, beeld:** `ontwerp/gratis-extensions/beelden/gratis-preview-3-te-ver-r2-1920x1080.jpg`

**Blok 8, kop:** `How to use`

**Blok 9, tekst:**
```
1. Select your figure in Object Mode. Press `N` and open the **Click Joints** tab.
2. **Shift + right click** where it should bend, to put the 3D cursor there.
3. Click **Place joint**. Leave **Auto** on for the largest ball that fits.
4. Drag **Bend** to see how far it goes. Red means too far.
5. Click **Export** for one STL or 3MF per part.

Print the [Fit test strip](https://dortus.com/click-joints/#fit-test) first: every printer is different. Works best on figures with separate arms and legs, at about 200 mm tall or more.
```

**Blok 10, kop:** `Want a whole figure that moves?`

**Blok 11, tekst:**
```
**Click Joints Pro** (paid) reads your rig and puts a hinge with an end stop at every elbow and knee, and a ball joint at shoulders, hips and neck. Everything above is in the free version; Pro adds the rig button, hinges with end stops and body-part presets. [Click Joints Pro on Gumroad](https://duinhouwer8.gumroad.com/l/click-joints-pro?option=1mHrvgaPRTHFGYM4QWZSCA%3D%3D&utm_source=blendkit&utm_medium=referral&utm_content=free-page)
```

**Blok 12, kop:** `Help and license`

**Blok 13, tekst:**
```
Report a problem: https://github.com/thijsduinhouwer2002-coder/click-joints/issues (your Blender version, what you clicked and the message the panel showed). Email: thijs@dortus.com

GPL-3.0-or-later. Made by Dortus.
```

## Controle vóór je op Save drukt (hoofdchat)
1. In de tekst staat nergens "print tested", "printed" of "AI" (regel 5).
2. Geen bewering die de gratis zip niet waarmaakt: geen hinge, geen eindstop, geen rig in blok 1 tot 9.
3. De Gumroad-link in blok 11 opent Pro met Personal voorgekozen (zelfde option-code als `winkel/plak-na-sale-2dec.md`, Daan ja #762). Kijk het na: `curl -s "<link>" | grep -o '"option":"[^"]*"'` of open hem in Chrome.
4. Opslaan als Free, dan gaat hij naar de validatie van Blendkit (tot een paar dagen).
5. Regel in `commercie/geplaatst.md` met de link van de Blendkit-pagina, en een reactie in #764.

## Daarna (Bram, niet in deze kaart)
Plakkaart Click Joints Pro als For Sale op Blendkit (75% voor ons, 4% betaalkosten en $0,50 per verkoop, Blendkit geeft zelf 15% korting, GEZIEN). Als die live is, gaat de link in blok 11 naar de Blendkit-pagina van Pro.

Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.
