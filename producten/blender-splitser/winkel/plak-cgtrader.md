# Plakkaart CGTrader: Click Cuts 1.1.17 in Scripts / Plugins (Productbouwer, ma 7 dec 2026, issue #1010)

**Alleen Thijs:** publiceren kan pas als hij de Hyperwallet-controle afmaakt (https://cgtrader.payouts.hyperwallet.com, mail "Issue verifying taxpayer information" van 4 dec 13:46, `commercie/geplaatst.md` r. 267). Het concept mag de hoofdchat nu al klaarzetten, naast het concept van Pro.

**Voor:** hoofdchat, op het bestaande CGTrader-account (zelfde als Pro, `commercie/geplaatst.md` r. 265). Na keuring door Daan.
**Waarom (geld):** Click Cuts heeft 0 verkopen op Gumroad en itch.io (bord, GEZIEN 7 dec). CGTrader trekt mensen die 3D-printmodellen zoeken (rubriek "Free 3D Print Models" in het menu, GEZIEN 2 dec in `producten/blender-gewrichten/winkel/plak-cgtrader.md`); een splitser past daar beter dan een gewrichten-add-on. Het concept kost een paar minuten omdat het account er al is. Verwachting eerste maand: 0 tot 2 verkopen (GOK).

## Wat CGTrader vraagt
Bron: `producten/blender-gewrichten/winkel/plak-cgtrader.md` (gelezen met curl 2 dec, Daan ja #778) en de ervaring van de hoofdchat bij het concept van Pro (4 dec, GEZIEN). Opnieuw gekeken 7 dec: de rubriekpagina's geven nog steeds 202 zonder inhoud (bot-controle, GEZIEN), dus hoe andere add-ons er staan blijft DERDEN uit zoekresultaten van 2 dec (Blender-add-ons onder `scripts-plugins/modelling`).
- Minstens één bestand en één beeld, het eerste beeld is de thumbnail; titel "4-6 words", 50 tot 100 woorden beschrijving, 20 tags, twee keer Enter tussen alinea's.
- **Titel zonder leestekens** (CGTrader weigerde de dubbele punt bij Pro, GEZIEN 4 dec).
- **Tags: losse woorden, "blender" en "stl" worden geweigerd** (GEZIEN 4 dec).
- **Geen links naar buiten, geen e-mail** ("strict policy against communicating or making payments outside of our platform", "Stay Safe", GEZIEN 2 dec). Daarom staat hier geen Gumroad-link, geen link naar dortus.com en dus ook geen `utm_source=cgtrader`: er is geen link om te meten. Meten gaat via "My Sales" in CGTrader.
- **AI-vraag:** "AI generated content" **aan**, zoals bij Pro (besluit 3 dec 15:48: vraagt een site of AI is gebruikt, eerlijk ja).
- Ons deel 55% van $19 = **$10,45** per verkoop, minus uitbetaalkosten (GEZIEN 2 dec, earnings-and-payout-schedule, niveau 1).

## Velden
- **Bestand:** `click_cuts-1.1.17.zip`, dezelfde zip als op Gumroad, itch.io en BOOTH. Niet in de repo (besluit Thijs 15 nov 19:52); bouwen in een kloon van dortus-hq, een paar seconden:
  ```
  bash producten/blender-splitser/winkel/cuts-zip-vast.sh bouw 4840c2f584c1e7597b012c81e538ce71bce5ca28 gumroad click_cuts-1.1.17.zip 5d049d26bdeeb8e524fb27febab53f8866ade951cb76c81d502eb0880b7e10bb
  ```
  Laatste regel moet `GELIJK aan de geteste zip` zijn (GEZIEN ma 7 dec 11:24, zelf gebouwd, `version = "1.1.17"`). Getest: e2e 47533356821 groen in 4.2.23 en 5.3.0 (`plak-cuts-1.1.17.md`). Formaat: "Python Script" zoals bij Pro; vraagt CGTrader om software, kies **Blender**.
- **Beelden** (download door `https://raw.githubusercontent.com/thijsduinhouwer2002-coder/dortus-hq/main/` voor het pad te zetten), in deze volgorde, alle zes al live op Gumroad, itch.io of BOOTH:
  1. `ontwerp/cuts-hoofdbeeld/beelden/paard-1920x1080.jpg` (thumbnail; GESLAAGD, `organisatie/blindtest/uitslag/click-cuts-hoofdbeeld-2026-11-25-0059.md`, Daan #34 en #44)
  2. `ontwerp/cuts-galerij/beelden/tekenen-1920x1080.jpg` (Draw cut, `click-cuts-galerij-tekenen-2026-11-27-1355.md`)
  3. `ontwerp/cuts-galerij/beelden/naad-1920x1080.jpg` (pennen en gegraveerd nummer van dichtbij, `click-cuts-galerij-naad-2026-12-04-1604.md`)
  4. `ontwerp/cuts-galerij/beelden/passend-1920x1080.jpg` (`click-cuts-galerij-passend-2026-11-25-1258.md`, Daan #78)
  5. `ontwerp/cuts-galerij/beelden/bed-1920x1080.jpg` (3MF op de bedden, `click-cuts-galerij-bed-2026-12-04-0354.md`, Daan ja 8 #836)
  6. `ontwerp/cuts-galerij/beelden/magneet-1920x1080.jpg` (`click-cuts-galerij-magneet-2026-11-26-0526.md`, Daan #141)
  Snijdt de voorvertoning de thumbnail zo bij dat "Click Cuts" wegvalt: zet `ontwerp/cuts-hoofdbeeld/beelden/paard-vierkant-1200x1200.jpg` als eerste (GESLAAGD, `click-cuts-vierkant-gumroad-r2-2026-11-26-0656.md`, Daan ja 8,5 #151).
  **Vraag voor Daan:** `naad` (GESLAAGD) staat nog niet live; als je liever alleen live beelden wilt, neem `nummer-paard-1920x1080.jpg` (live op BOOTH).
- **Product title:**
```
Click Cuts Split Models to Fit Your 3D Printer Bed
```
  (10 woorden, alle uit de live Gumroad-titel; zonder leestekens.)
- **Category:** Scripts / Plugins > Modelling (zelfde plek als Pro).
- **Price:** $19 (gelijk aan Gumroad Standard, `price_cents 1900`, GEZIEN curl 7 dec 11:22). Een Supporter-optie heeft CGTrader niet.
- **License:** Royalty free, No AI. Custom license terms: leeg, zoals bij Pro (de GPL-regel is een beslissing voor Thijs, zie de Pro-kaart).
- **Maximize your earnings:** Subscriptions uit, Custom Enterprise Deals uit (zelfde reden als Pro: een abonnee betaalt minder dan $19).
- **AI generated content:** aan. **Nudity/violence:** uit. **Units:** leeg laten als het kan.
- **Tags (20, losse woorden):** `addon`, `plugin`, `split`, `splitter`, `cut`, `3dprinting`, `printable`, `printbed`, `connectors`, `pins`, `magnets`, `cosplay`, `props`, `bust`, `statue`, `terrain`, `3mf`, `parts`, `tool`, `python`

### Description (letterlijk plakken; markdown, lege regel tussen alinea's)
```
**Pick your printer. Click once. Every part fits.**

Press Split to fit and Click Cuts plans every cut for you, so each part fits your bed, with pins, pin holes and an engraved part number on the cut faces. Each part turns green when it fits, is watertight and has enough wall around its holes, or orange or red with the reason. Print the small fit test block first and you know which clearance fits your printer, so pins are not loose or stuck.

Made for busts, cosplay props, terrain and statues that are too big for one print. Also for scans and for models made in AI tools like Meshy or Tripo.

**What you get**

- **Split to fit:** one button cuts the selected model into parts that fit your printer bed, with pins, pin holes and part numbers.
- **Your printer:** 9 printers with their usable bed size, or type your own size.
- **Fit test:** print one small block with your own pin at four clearances, pick the one that fits, and Click Cuts keeps it for that printer and material. Until then it starts at a clearance that suits your material, from 0.10 mm for resin to 0.30 mm for TPU.
- **Check:** every part is green (fits, watertight, enough wall around the holes), orange or red, with the reason.
- **Draw cut:** after Split to fit, click a part, press Draw cut and drag a line where you want it cut, for example under the chin or at the shoulder. The part that comes off lights up white before you cut.
- **Lay parts flat:** on export, every part is turned so a flat face, usually a cut face, lies on the bed, if it still fits your printer.
- **Pins or magnets:** round pins with your own clearance, printed separately. Or a hole for a disc magnet on both sides of each cut where it fits (5x2, 6x2, 6x3, 8x3 or 10x3 mm), with at least 1.2 mm wall around it. Magnets are not included.
- **Export** one 3MF file with every part and pin plate already laid out on the bed of your printer, or one STL or 3MF per part. Always in millimeters.
- Make watertight when the model has holes, on a copy.

**Good to know**

- Blender 4.2 and newer. Tested in Blender 4.2 and 5.3 on every change.
- Split to fit cuts along the X, Y and Z axes. It does not find a neck or a shoulder by itself; use Draw cut for that.
- Thin or hollow models: some joints have no room for a pin or magnet; Click Cuts tells you which ones to glue.
- Tested on a 1 million face scan in Blender 5.3: about 40 seconds (2-core test machine).

**Install**

Download the zip and do not unpack it. In Blender: Edit > Preferences > Get Extensions > the arrow at the top right > Install from Disk, and pick the zip. Then press N in the 3D viewport and open the Click Cuts tab. The ? at the top of the panel opens the step-by-step guide.

**Help**

Questions or a problem? Send a message through CGTrader, with your Blender version and system.

Version 1.1.17. Made by Dortus.
```
(±400 woorden; CGTrader raadt 50 tot 100 aan, maar de eerste twee alinea's zijn samen 90 woorden en dragen de verkoop; de rest is wat een koper wil weten voor hij koopt. Zelfde keuze als bij Pro, Daan ja #778.)

## Bron per zin (live Gumroad, curl ma 7 dec 11:22, GEZIEN)
| Deel | Bron |
|---|---|
| Kop, alinea 1 en 2 | letterlijk de eerste drie alinea's van https://duinhouwer8.gumroad.com/l/click-cuts |
| What you get: Split to fit, Your printer, Fit test, Check, Draw cut (eerste twee zinnen), Make watertight | letterlijk de lijst op Gumroad; "Or add a free cut and set it with G, R and S" weggelaten (kort) |
| Lay parts flat | Gumroad, zonder "On by default." |
| Pins or magnets | Gumroad, zonder "Or switch Joint to Magnets:" (ingekort tot "Or a hole for ...") |
| Export | Gumroad, ingekort: "more beds side by side ... slicer" en "a wrong unit is caught at once, with Convert to mm" weggelaten |
| Good to know, regel 1 | Gumroad, lijstregel "Blender 4.2 and newer. Tested in Blender 4.2 and 5.3 on every change." |
| Good to know, regel 2 | Gumroad FAQ "Can I choose where it cuts": "Split to fit cuts along the X, Y and Z axes." en "Click Cuts does not find those places by itself."; **samengevat, nieuw voor Daan** |
| Good to know, regel 3 en 4 | Gumroad FAQ "Thin or hollow models?" en "How fast is it?" (eerste zin) |
| Install | installzin van de Pro-kaart (Daan ja #778) met "Click Cuts tab" uit Gumroad ("press N in the 3D viewport and open the Click Cuts tab"); "The ? at the top of the panel opens the step-by-step guide": **nieuw, voor Daan**, klopt met de code (`split_joints/paneel.py` r. 28, `hulp.py`: opent dortus.com/click-cuts/) |
| Help | zoals bij Pro (Daan ja #778), plus "and system" uit de Gumroad FAQ over de installfout |
| Weggelaten | de link naar dortus.com/click-cuts/ en "through the store (or see Support in the guide)" (links naar buiten), de FAQ-vragen (CGTrader heeft geen FAQ-vak) |

## Let op (geen actie nu)
- De zip vraagt na de 3e goede export om een review en opent dan de Gumroad-pagina (`split_joints/beoordeel.py` r. 41). Een CGTrader-koper kan daar niet beoordelen, en een moderator kan het als link naar buiten lezen (GOK klein). Pro heeft hetzelfde (Pro-kaart, "Let op"). Komt er een CGTrader-verkoop, dan maak ik een `cgtrader`-zip zoals de Superhive-zip (`e2e/maak_zip.sh superhive`), met de echte productlink.

## Controle vóór "Publish" (hoofdchat)
1. Zip zegt GELIJK. Prijs $19, Royalty free No AI, Subscriptions en Enterprise uit, AI generated content aan.
2. In titel en tekst geen link, geen e-mail; nergens "print tested", "printed" of "AI" in de titel.
3. Thumbnail in de voorvertoning nagekeken.

## Na plaatsen
Regel onderaan `commercie/geplaatst.md` met de link (GEZIEN met curl als de pagina curl doorlaat, anders in Chrome). Na 30 dagen: verkopen tegen de GOK (0 tot 2). Vragen van kopers alleen binnen CGTrader beantwoorden (skill `triage`).

Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.
