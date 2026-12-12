# Plakkaart itch.io: gratis Click Joints 0.1.4 en Click Joints Pro 1.2.12 (Bram, 2 dec 2026, issue #771)

**Voor:** hoofdchat, in de sessie met Thijs van 2 dec 21:00 (Thijs maakt het itch.io-account; daarna alleen nog plakken). Twee losse projectpagina's: eerst Pro, dan gratis (dan kan de gratis pagina meteen naar de Pro-pagina op itch.io linken).
**Status (hoofdchat 3 dec 19:36):** gratis pagina LIVE op https://thijs-dortus.itch.io/click-joints; Pro als concept klaar, wacht op uitbetaling in het itch-account (alleen Thijs). **Eerdere status:** beide omslagen GESLAAGD in de blinde test, gemiddelde plek 1,0, twee keer plek 1 (Gemini; `organisatie/blindtest/uitslag/click-joints-pro-itchio-omslag-2026-12-02-0816.md` en `click-joints-itchio-omslag-2026-12-02-0816.md`, GEZIEN). **Wijziging 3 dec (#810):** de gratis pagina krijgt de direct-zip met Pro-knoppen op slot in plaats van de extensions-zip, plus één zin in het Pro-blok; nakeuring Daan gevraagd, tot zijn ja de rest zoals gekeurd. **Klaar om te plakken** na het itch.io-account van Thijs: Daan akkoord ja (8) in #772 (`platformen/blender/keuring/2026-12-02-plakkaart-itchio-772.md`). Versie gratis: de zip is 0.1.4 (manifest in de zip en sha256 GEZIEN 2 dec), gelijk aan wat live staat op extensions.blender.org (GEZIEN, curl 2 dec); de broncode op main staat nog op 0.1.2 omdat tak `claude/blender-014` nog niet is samengevoegd, dat raakt deze kaart niet. AI-verklaring blijft een besluit van Thijs (advies AI Assisted: Code, Text).

**Waarom (geld):** op itch.io verkopen al betaalde Blender-add-ons voor 3D-print: BedSplit ($22, nu $15,40), LayerMechanic Pin & Socket Maker ($12), LayerMechanic Dovetail Maker ($12), BrickCast (€15,99), Hollow Object Creator ($5). Geen enkele add-on voor beweegbare gewrichten aan figuren (GEZIEN, curl 2 dec: `itch.io/tools/tag-3d-printing` en `itch.io/search?q=blender+3d+print`). BedSplit doet precies wat wij willen: een gratis Lite-pagina met een knop naar de betaalde versie. Weekdoel: 3 nieuwe Pro-verkopen vóór zo 6 dec. Per Pro-verkoop houden wij ongeveer $16,25 over (GOK: $19 min 10% voor itch.io, min $0,30 en 2,9% betaalkosten, de standaard uit de itch-docs).

## Wat itch.io eist (gelezen met curl, 2 dec, GEZIEN)
Bronnen: https://itch.io/docs/creators/getting-started, https://itch.io/docs/creators/quality-guidelines, https://itch.io/docs/creators/payments
- **Omslag:** verhouding 315:250, minimaal 315x250, aanbevolen 630x500. In lijsten tonen ze 315x250. Titel, korte beschrijving en omslag zijn wat mensen in de lijst zien.
- **Schermafbeeldingen:** elke maat; ze staan in een kolom naast de tekst. 3 tot 5 aanbevolen.
- **Tags:** hooguit 10.
- **Bestanden:** liefst direct op itch.io uploaden, niet alleen een link naar een andere winkel ("Avoid only uploading keys or links to other stores").
- **Geen reskins of veel pagina's voor kleine verschillen.** Twee pagina's (gratis en betaald, verschillende inhoud) mag: BedSplit en BedSplit Lite doen het ook.
- **AI-verklaring:** "Accurately tag your use of generative AI ... by utilizing the AI Disclosure section on your project's edit page." Zie "Beslissing voor Thijs" onderaan.
- **Geld:** itch.io neemt standaard 10% (instelbaar, "Open Revenue Sharing"), plus de betaalkosten van PayPal of Stripe (meestal $0,30 plus 2,9%). Twee manieren om betaald te krijgen: "Direct to you" (eigen PayPal of Stripe koppelen) of "Collected by itch.io, paid later" (één belastingformulier op itch.io, uitbetaling na minstens 7 dagen controle). Dat kiest Thijs bij het account.

## Pagina 1: Click Joints Pro (betaald)

### Velden
- **Title:** `Click Joints Pro: Poseable 3D Print Figures from Your Rig`
- **Project URL:** `click-joints-pro`
- **Short description or tagline:**
```
One button reads your rig: hinges with end stops at elbows and knees, ball joints at shoulders, hips and neck
```
- **Classification:** Tools. **Kind of project:** Downloadable. **Release status:** Released.
- **Pricing:** Paid, `$19.00`, "Allow buyers to pay more" aan (standaard). Geen sale bij de start (zelfde prijs als Gumroad Personal, GEZIEN `price_cents 1900` curl 2 dec, en Superhive).
- **Uploads:** `click_joints_pro-1.2.12.zip`, vinkjes Windows, macOS, Linux. Bouwen in een kloon van dortus-hq:
  ```
  bash producten/blender-gewrichten/winkel/pro-zip-vast.sh bouw 06d47adf 1.2.12 click_joints_pro-1.2.12.zip aafdab907e868d31e50c6949cba66711eb9588bef504969a5f38b3dbe765b795
  ```
  Laatste regel moet `GELIJK aan de geteste zip` zijn. Of de zip uit de Gumroad-bibliotheek van Thijs. Niet uitpakken, niet hernoemen. De zip staat niet in de repo (besluit Thijs 15 nov 19:52).
- **Gameplay video or trailer:** `https://www.youtube.com/watch?v=GBSOitt9sl4` (heldenfilm, bovenaan Gumroad en Superhive sinds 30 nov, GEZIEN `commercie/geplaatst.md`).
- **Cover image:** `producten/blender-gewrichten/winkel/itchio/itchio-pro-omslag-r1-630x500.png`
  Download: https://raw.githubusercontent.com/thijsduinhouwer2002-coder/dortus-hq/main/producten/blender-gewrichten/winkel/itchio/itchio-pro-omslag-r1-630x500.png
  Zelfde opbouw als het Blendkit-vierkant van Pro dat GESLAAGD is (figuur uit Human Base Meshes CC0 zoals Figure from rig het knipte, knie-inzet op de stop van 135 graden met de gradenboog van de add-on). Geen nieuwe render, geen AI-beeld. Maken: `python3 producten/blender-gewrichten/winkel/itchio/omslag_pro.py <map> r1`. Blinde test: set `click-joints-pro-itchio-omslag` tegen BedSplit, LayerMechanic Pin & Socket Maker en BrickCast.
- **Screenshots** (in deze volgorde; download door `https://raw.githubusercontent.com/thijsduinhouwer2002-coder/dortus-hq/main/` voor het pad te zetten):
  1. `ontwerp/pro-hoofdbeeld-held/beelden/held-knie-r4-gumroad-1920x1080.jpg`
  2. `ontwerp/pro-galerij/beelden/klik-1920x1080.jpg`
  3. `ontwerp/pro-galerij/beelden/bereik-1920x1080.jpg`
  4. `ontwerp/pro-galerij/beelden/strip-v2-1920x1080.jpg`
- **Tags (10):** `3d-printing`, `Blender`, `blender-addon`, `stl`, `tool`, `miniatures`, `articulated`, `action-figure`, `ball-joint`, `rigging`
- **Community:** Comments aan (vragen van kopers komen dan op de pagina; Bram beantwoordt ze via de hoofdchat).

### Description (letterlijk plakken; de editor neemt koppen en lijsten over)
```
Rigged? One button. Just an STL? Click the knee.

Click Joints Pro turns your character into a printable, poseable figure. Knees and elbows become hinges with an end stop, so they do not bend backwards; shoulders, hips and neck become ball joints. Before you print, you see how far each joint bends, in degrees, and the Fit test strip tells you which clearance fits your printer.

WHAT YOU GET

- Figure from rig. One button reads your armature. Elbows and knees become hinges with an end stop, shoulders, hips and neck become ball joints.
- The end stop comes from your rig. If a bone has a Limit Rotation constraint, the hinge stops at that angle (30° to 150°). No limit on one side? It takes the other side (mirrored). No limit at all: a preset per body part.
- Every range in one view. A small degree arc at each joint with its number, and a list in the panel: name, type, range and where the range came from.
- Honest when it can not. A joint that does not fit is skipped, and the list tells you why and what to try.
- Recognises common bone names: Rigify, Mixamo, Auto-Rig Pro, Unreal, Character Creator, VRoid, 3ds Max Biped and Daz.
- No rig? Six presets: Shoulder, Hip, Neck, Elbow, Knee and Ankle. Place the 3D cursor and click the body part.
- Pose slider, red where parts hit past the stop, green fit band, spacing checks, split into parts, export to STL or 3MF in millimetres.

FIT TEST STRIP

Print this first: five joints from 0.10 to 0.30 mm clearance, each with its number, so you know which gap fits your printer. Clearance is 0.2 mm by default.

GOOD TO KNOW

- Works best on figures with separate arms and legs. Slim anime figures work best at about 250 mm (10 in) tall or more. On a realistic figure at 150 mm the arms are too thin for a hinge; the list says so.
- On figures where the legs touch (trousers, tunic), hips are skipped with a reason; knees still work.
- Blender 4.2 or newer, tested on 4.2 LTS, 5.2 LTS and 5.3. Best in Blender 4.5 and newer; in 4.2 some joints may need to be placed by hand (the list tells you which).
- Already split your model with another tool? Keep those parts: put the 3D cursor on the knee or elbow and Pro cuts the joint right there.
- Pro includes everything in the free Click Joints. No account, licence key or extra download needed.

INSTALL

Download the zip and do not unpack it. In Blender: Edit > Preferences > Get Extensions > the arrow at the top right > Install from Disk, and pick the zip. Then press N in the 3D viewport and open the Click Joints tab.

Not sure yet? Try the free Click Joints first: [link naar de gratis itch.io-pagina]

HELP AND LICENSE

Report a problem: https://github.com/thijsduinhouwer2002-coder/click-joints/issues (your Blender version, what you clicked and the message the panel showed). Email: thijs@dortus.com

Version 1.2.12. GPL-3.0-or-later. Made by Dortus.
```
Zet de vier koppen (WHAT YOU GET, FIT TEST STRIP, GOOD TO KNOW, INSTALL, HELP AND LICENSE) in de editor op "Heading" en haal de hoofdletters dan weg. "[link naar de gratis itch.io-pagina]": vervangen door de echte link zodra pagina 2 bestaat; is pagina 2 er nog niet, die regel weglaten.

## Pagina 2: Click Joints (gratis)

### Velden
- **Title:** `Click Joints: Ball Joints for Articulated 3D Prints`
- **Project URL:** `click-joints`
- **Short description or tagline:**
```
Click where it should bend: a printable ball joint that fits, with the bend range in degrees
```
- **Classification:** Tools. **Kind of project:** Downloadable. **Release status:** Released.
- **Pricing:** `$0 or donate` (zoals BedSplit Lite: "Name your own price", GEZIEN), standaardbedrag leeg laten. Download blijft gratis.
- **Uploads:** de **direct-zip** `producten/blender-gewrichten/uitgave/click_joints_direct-0.1.4.zip` (55.026 bytes, sha256 `5ba27e939814624f3353171f6ce36f0c0f03198abfb59ef9020cca626573903f`, GEZIEN 3 dec; dezelfde zip als op dortus.com, Gumroad gratis en Printables), vinkjes Windows, macOS, Linux. Niet de extensions-zip (#810, 3 dec): die laat in Blender nergens zien dat Pro bestaat, en dat moet op extensions.blender.org zo (regels 6.1 en 6.3), maar op itch.io geldt die regel niet. De direct-zip is dezelfde gekeurde 0.1.4 (Daan #713) plus drie knoppen op slot (Figure from rig, Hinge with end stop, Body-part presets) en onderaan "Upgrade to Pro" naar dortus.com/click-joints/#pro, zoals BedSplit Lite naar zijn betaalde versie wijst.
  Download: https://raw.githubusercontent.com/thijsduinhouwer2002-coder/dortus-hq/main/producten/blender-gewrichten/uitgave/click_joints_direct-0.1.4.zip
- **Gameplay video or trailer:** `https://www.youtube.com/watch?v=65JiRlDupNc` ("See how far a joint bends before you 3D print it (free Blender add-on)", GEZIEN RSS 27 nov).
- **Cover image:** `producten/blender-gewrichten/winkel/itchio/itchio-gratis-omslag-r1-630x500.png`
  Download: https://raw.githubusercontent.com/thijsduinhouwer2002-coder/dortus-hq/main/producten/blender-gewrichten/winkel/itchio/itchio-gratis-omslag-r1-630x500.png
  Zelfde opbouw als het gratis Blendkit-vierkant dat GESLAAGD is (robot van Dortus met een echte kogel van Place joint in de knie, uit preview 1 van de Beeldmaker, #636). Maken: `python3 producten/blender-gewrichten/winkel/itchio/omslag_gratis.py <map> r1`. Blinde test: set `click-joints-itchio-omslag` tegen BedSplit Lite, Threaded Bushing Generator en Braille Maker (allemaal gratis Blender-tools voor 3D-print op itch.io).
- **Screenshots** (download door `https://raw.githubusercontent.com/thijsduinhouwer2002-coder/dortus-hq/main/` voor het pad te zetten):
  1. `ontwerp/gratis-extensions/beelden/gratis-preview-1-place-r1-1920x1080.jpg`
  2. `ontwerp/gratis-extensions/beelden/gratis-preview-2-bends-r2-1920x1080.jpg`
  3. `ontwerp/gratis-extensions/beelden/gratis-preview-3-te-ver-r2-1920x1080.jpg`
- **Tags (10):** `3d-printing`, `Blender`, `blender-addon`, `stl`, `tool`, `character`, `miniatures`, `articulated`, `action-figure`, `ball-joint`

### Description (letterlijk plakken)
```
Click where it should bend, and Click Joints cuts a printable ball joint that fits, and shows how far it bends before you print.

Put the 3D cursor in a knee, elbow or shoulder of your figure and click Place joint. You get a ball and socket in two watertight parts, a fit ring on the cut, and the measured bend range in degrees. Blender 4.2 LTS, 5.2 LTS and 5.3.

WHAT IT DOES

- Ball and socket, or pin and hole, cut into two watertight parts
- Measured bend range of every ball joint, in degrees. Bend past the limit and it turns red, with how far you went
- Fit ring on the cut: green good, yellow tight, red too thin
- Auto size: the largest ball with a good fit, or a clear message when none fits
- Clearance in mm (0.1 to 0.3 mm is typical)
- Exploded view, and Make watertight for messy meshes (on a copy)
- Export as STL or 3MF, one file per part, in millimetres

HOW TO USE

1. Install: Edit > Preferences > Get Extensions > the arrow at the top right > Install from Disk, and pick the zip (do not unpack it). Or get it inside Blender from extensions.blender.org.
2. Select your figure in Object Mode. Press N and open the Click Joints tab.
3. Shift + right click where it should bend, to put the 3D cursor there.
4. Click Place joint. Leave Auto on for the largest ball that fits.
5. Drag Bend to see how far it goes. Red means too far.
6. Click Export for one STL or 3MF per part.

Print the Fit test strip first, every printer is different: https://dortus.com/click-joints/#fit-test
Works best on figures with separate arms and legs. Slim anime figures work best at about 250 mm (10 in) tall or more.

WANT A WHOLE FIGURE THAT MOVES?

Click Joints Pro (paid) reads your rig and puts a hinge with an end stop at every elbow and knee, and a ball joint at shoulders, hips and neck. Everything above is in the free version; Pro adds the rig button, hinges with end stops and body-part presets. You see those three buttons in the panel with a lock.
Click Joints Pro on itch.io: [link naar de Pro-pagina op itch.io]

HELP AND LICENSE

Report a problem: https://github.com/thijsduinhouwer2002-coder/click-joints/issues (your Blender version, what you clicked and the message the panel showed). Email: thijs@dortus.com

GPL-3.0-or-later. Made by Dortus.
```
Koppen op "Heading" zetten, zoals bij Pro. "[link naar de Pro-pagina op itch.io]": de echte link van pagina 1. Bestaat pagina 1 (nog) niet, dan deze link: `https://duinhouwer8.gumroad.com/l/click-joints-pro?option=1mHrvgaPRTHFGYM4QWZSCA%3D%3D&utm_source=itchio&utm_medium=referral&utm_content=free-page` (zelfde optiecode als op Blendkit, gekeurd in #765).

## Elke bewering naast de add-on
- Pro: dezelfde zinnen als de Blendkit-kaart van Pro (Daan ja, kwaliteitscijfer 8, #769), die komen uit de live Gumroad-tekst van 1.2.12 en de toetsen in `e2e/test_betaald.py`. Nieuw is alleen het blok INSTALL (zo installeert elke extensions-zip in Blender 4.2 en nieuwer).
- Gratis: dezelfde zinnen als de Blendkit-kaart van gratis 0.1.4 (Daan ja, 8, #765). Nieuw is stap 1 (installeren).
- Geen "print tested", geen "printed", geen AI in de tekst (regel 5).

## Beslissing voor Thijs (bij het aanmaken, 21:00)
1. **AI-verklaring.** itch.io vraagt dat je eerlijk aangeeft of er generatieve AI in het project zit ("Accurately tag your use of generative AI", GEZIEN quality-guidelines), en onze code en teksten zijn met AI geschreven. Onze regel is "nergens AI vermelden", maar "No generative AI was used" kiezen zou niet waar zijn (regel 5: eerlijk). Advies Bram: in het formulier "AI Assisted" met "Code" en "Text" aanvinken, zoals LayerMechanic doet ("AI Disclosure: AI Assisted, Code", GEZIEN). Gevolg: de pagina komt ook op de "AI Assisted"-lijst van itch.io; in de beschrijving zelf staat niets over AI. Kiest Thijs voor niets invullen, dan is dat zijn besluit; de hoofdchat kiest in geen geval "No generative AI was used".
2. **Betaalmanier:** "Direct to you" (PayPal) of "Collected by itch.io, paid later" (belastingformulier op itch.io). Dat is account en uitbetaling, dus Thijs.
3. **Revenue share:** advies standaard 10% laten staan.

## Controle vóór je op Save drukt (hoofdchat)
1. Pro: Paid, $19. Gratis: $0 or donate.
2. Pro-zip: het bouwscript zei GELIJK, of uit de Gumroad-bibliotheek (1.2.12). Gratis-zip: sha256 begint met `5b62ea57`.
3. Nergens "print tested", "printed" of "AI" in titel, tagline of beschrijving.
4. Visibility eerst "Draft", één keer bekijken, dan "Public".
5. Regel in `commercie/geplaatst.md` met beide links, en een reactie in #771.

## Daarna (Bram)
- Links tussen de twee pagina's nalopen en de Gumroad-link op de gratis pagina vervangen door de itch-link van Pro.
- In de volgende Pro-versie: bij "Happy with it? Leave a rating:" ook itch.io noemen voor wie daar kocht.

Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.
