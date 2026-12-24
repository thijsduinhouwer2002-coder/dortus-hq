# Meer winkels: drie inzendingen klaar (nacht van 23 op 24 dec 2026)
STATUS: GEKEURD door een aparte keurder op 24 dec, zijn vier moet-punten zijn verwerkt (geen nakeuring). Niets ingediend, geen account gemaakt. Wacht op ja van Thijs. Uitvoeren: hoofdchat in Chrome op de HP.
GEZIEN = zelf gelezen, LOGBOEK = eigen repo, DERDEN = van een ander of alleen een zoekresultaat, GOK = schatting.

**Uitslag: twee winkels, drie inzendingen. Een derde nieuwe winkel die goed genoeg is vonden we niet.** Nergens buiten Superhive vonden we hard bewijs dat een onbekende maker een Blender-add-on verkocht. Verwacht dus weinig: 0 tot 2 verkopen per inzending in de eerste maand (GOK).

| # | Inzending | Ons deel van $19 | Waarom | Wat ontbreekt |
|---|---|---|---|---|
| 1 | Click Joints Pro op CGTrader | ongeveer $10,45, min uitbetaalkosten (55%, gelezen 2 dec) | concept staat al klaar, winkel met eigen bezoekers, ook voor printmodellen | regel over AI eerst lezen; licentiekeuze van Thijs |
| 2 | Click Cuts op BlendKit | ongeveer $13 (75%, min 4% en $0,50, GOK dat die van ons deel afgaan) | mensen zoeken er vanuit Blender zelf; Click Joints Pro is er al goedgekeurd | ja van Thijs; kijken of de uitbetaling is ingevuld |
| 3 | Click Cuts op CGTrader | ongeveer $10,45, min uitbetaalkosten | kost weinig extra na nummer 1 | zelfde regel over AI |

**Volgorde:** 2 kan het eerst, zodra Thijs ja zegt en zijn uitbetaling op BlendKit is ingevuld. 1 vanaf zondag 27 dec 07:00, want tot en met 26 dec is Pro op Gumroad $13,30 en hier $19. 3 pas als 1 zonder problemen online staat.
**Stopregel:** na 60 dagen 0 verkopen: laten staan, geen tijd meer in steken.

## Wat Thijs zelf moet doen
1. Ja of nee zeggen op deze drie inzendingen. Click Cuts stond sinds 9 dec stil, dus 2 en 3 zijn een uitzondering.
2. Inloggen op https://cgtrader.payouts.hyperwallet.com en kijken of de uitbetaling actief is. De controle is op 12 dec door jou afgerond (LOGBOEK), het vervolg is niet gezien.
3. **Licentie van Pro op CGTrader kiezen.** Op Gumroad mag je met Personal ($19) geen prints verkopen, daarvoor is Studio ($49). CGTrader heeft een eigen standaardlicentie en laat andere voorwaarden alleen toe in het vak "Custom license terms". Zonder dat vak koopt iemand daar mogelijk voor $19 ook het recht om prints te verkopen (GOK, geen jurist).
   - A: $19, met in dat vak `Personal licence: for one person and your own figures. You may not sell the STLs, prints or figures you make with it.` Voordeel: gelijk aan de andere winkels. Nadeel: het is niet zeker dat dit vak zo mag, en de code zelf is GPL.
   - B: $19 zonder extra regel. Voordeel: simpel. Nadeel: Studio wordt daar mogelijk overbodig.
   - **Advies: A.** Weigert het formulier die regel, dan niet publiceren en terug naar Thijs.
4. BlendKit: in je profiel kijken of je uitbetaling is ingevuld. Dat staat niet in onze logboeken.

## Regel die eerst gelezen moet worden (voor 1 en 3)
https://www.cgtrader.com/pages/cgtrader-content-policy . Deze pagina was vannacht niet te openen. Staat daar dat code of tekst die met hulp van AI is gemaakt niet mag, **dan vervallen 1 en 3**. Vraagt het formulier ernaar: eerlijk ja, "AI generated content" aan (besluit 3 dec).

---
## Inzending 1: Click Joints Pro op CGTrader
Vervangt `producten/blender-gewrichten/winkel/plak-cgtrader.md` en `plak-cgtrader-pro.md`. Open het bestaande concept van 4 dec.
- **Bestand:** de oude `click_joints_pro-1.2.12.zip` eruit, `click_joints_pro-1.2.30.zip` erin. Ligt op de HP in `dortus-uitgaven/click-joints-pro-1.2.30/`. Zelf bouwen (vannacht gedaan, uitslag GELIJK, 67 bestanden):
```
bash producten/blender-gewrichten/winkel/pro-zip-vast.sh bouw bacb2b21eb6867116096315697ab6ace0c25ced9 1.2.30 click_joints_pro-1.2.30.zip f6dd712e6b033e55a27c74165f5e32551d3efa7c6c5e5546e6c360a1375e2d37
```
- **Let op:** de zip bevat links naar Gumroad, Superhive en GitHub. CGTrader verbiedt contact en betalen buiten de site; een moderator kan dit zo lezen (GOK, kleine kans). Thijs moet dit weten voor zijn ja.
- **Rubriek:** Scripts / Plugins > Modelling. **Prijs:** $19. **Licentie:** Royalty Free, No AI, plus de keuze van Thijs hierboven.
- **Uit:** Subscriptions, Custom Enterprise Deals, nudity. **Aan:** AI generated content.
- **Titel** (geen leestekens, die weigert CGTrader):
```
Click Joints Pro Poseable 3D Print Figures from Your Rig
```
- **Trefwoorden** ("blender" en "stl" worden geweigerd, LOGBOEK 4 dec): `addon`, `plugin`, `3dprinting`, `printable`, `articulated`, `poseable`, `actionfigure`, `figure`, `figurine`, `balljoint`, `hinge`, `joints`, `rig`, `rigging`, `rigify`, `mixamo`, `vroid`, `character`, `anime`, `python`

**Beschrijving**
```
**Your character, in parts that move.**

Click Joints Pro is a Blender add-on that turns a rigged character into parts for a poseable figure you can 3D print. It reads the rig, places ball joints and hinges in one click and exports one STL per part.

**What you get**

- **Figure from rig:** elbows and knees can get hinges with an end stop, shoulders, hips and neck can get a joint too.
- **See the bend first:** drag Bend and look how far each joint goes, in degrees. Past the limit, the spot turns red.
- **Good fit, in mm:** green is good, yellow is tight, red is too thin.
- **Fit tests:** small pieces to print first, so you can pick the clearance for your printer.
- **No rig?** Six body-part buttons let you place joints by hand.

**Will it work on your character?**

Pro needs a rig, two arms and two legs, and works best from about 25 cm tall. It tries nine joints. In our tests it placed all 9 on one VRoid sample avatar. On another it skipped the neck, so that head does not turn. On our test figure with a Mixamo rig it placed 7 of 9, without the hips. On one buyer's Mixamo model, Pro 1.2.24 placed 4 of 9: both elbows and both knees. Results vary by model, so check every joint before you print, even if you see no warning.

**Good to know**

- Use Blender 4.5 or newer if you can. Pro also runs in 4.2, but it can skip many joints there.
- It works offline and needs no account or licence key.
- The pictures are 3D renders. STL files have no color.

**Install**

Keep the zip zipped. In Blender: Edit > Preferences > Get Extensions > Install from Disk, and pick the zip. Press N in the 3D viewport and open the Click Joints tab.

Questions? Send a message through CGTrader with your Blender version and what the panel says.

Version 1.2.30. Made by Dortus.
```
Zet hier **geen** link of mailadres in: CGTrader verbiedt contact en betalen buiten de site (LOGBOEK, gelezen 2 dec).
- **Beelden**, van de HP, map `dortus-uitgaven/winkelset-2212/winkel/`, Engelse versie 1920x1080, in deze volgorde: `1e` (hoofdbeeld, zwevende delen), `6`, `7` (robot, ten STL parts), `3` (drie houdingen), `5` (kogel en scharnier). Dit is de set die het plaatsplan voor BlendKit Pro noemt. Ik kon de bestanden zelf niet openen. Kijk of ze er zijn, of "3D render" in beeld staat en of de titel in de kleine voorvertoning niet wegvalt. Gebruik `4` niet als GIF (afgekeurd) en `8` niet (vergelijkt met de gratis versie, die hier niet staat).

---
## Inzending 2: Click Cuts op BlendKit
Upload: https://www.blendkit.com/add-ons-upload-beta/ met het account waar Click Joints Pro al op staat.
- **Regels** (GEZIEN 23 dec): extensieformaat, leesbare code, Engelse schermen, vierkant hoofdbeeld vanaf 1024 px, uitleg en hulpadres in de tekst. "One-function add-ons" mogen alleen als ze onmisbaar zijn. Click Cuts plant, snijdt, maakt pennen, test de passing en controleert, dus dat past (GOK). AI-generatoren worden geweigerd. Over code die met hulp van AI is geschreven staat er niets. Vraagt iemand ernaar: eerlijk ja.
- **Bestand:** `click_cuts-1.1.21.zip`. Zelf bouwen (vannacht gedaan, uitslag GELIJK, 36 bestanden, eigen id `click_cuts`, dus geen botsing met Click Joints):
```
bash producten/blender-splitser/winkel/cuts-zip-vast.sh bouw 92c603c204c3a3fc22b2ce634c75f5b5a6daf169 gumroad click_cuts-1.1.21.zip 525e8afb217455a1024c0dffabdbb5a21c3f61d398433990c2ceb0747b225b50
```
- **Let op:** de zip vraagt na drie exports om een beoordeling op Gumroad, en de README bij een export linkt daar ook naartoe. Een BlendKit-koper kan daar niet beoordelen. Geen blokkade: Click Joints Pro heeft ook zulke links en is goedgekeurd. Verbeteren bij de volgende versie.
- **Status:** For Sale, **$19**. BlendKit geeft zelf 15% korting, de koper ziet dus $16,15. Meedoen aan extra acties: uit.
- **Naam:**
```
Click Cuts: Split 3D Models for Your Printer Bed
```
- **Korte beschrijving:**
```
Split a model that is too big for your 3D printer into parts that fit the bed, with pins, pin holes and part numbers
```
- **Trefwoorden:** `3DPrint`, `Split`, `Connectors`, `Cosplay`, `Statue`. **Rubriek:** dezelfde als Click Joints Pro.
- **Hoofdbeeld, vierkant:** `ontwerp/cuts-hoofdbeeld/beelden/paard-vierkant-1200x1200.jpg`, zelf bekeken; geslaagd in de blinde test (LOGBOEK). `cuts-tegel` pas gebruiken na een geslaagde blinde test.
- **Andere beelden:** `cuts-2`, `cuts-4` en `cuts-5` staan op de HP in `dortus-uitgaven/winkelset-2212/cuts-uit/`.

**Blok 1, tekst**
```
**Too big for your printer? Print it in parts.**

Click Cuts splits a big model into parts that fit your printer bed. Made for helmets, props, busts, statues, terrain and scans.

## Pick your printer. Click once.

1. **Pick** your printer. Nine are in the list, or type your own bed size.
2. **Click** Split to fit. Click Cuts plans the cuts and adds pins, pin holes and part numbers where they fit.
3. **Check** the colors. Green fits the bed, is watertight and has enough wall around its holes. Orange or red tells you why not.
4. **Export** one STL per part, plus the pins. Keep the format on STL (the default).
```
**Blok 2, beeld:** `cuts-2` 1920x1080 (het paneel). Reserve: geen, laat dan weg.

**Blok 3, tekst**
```
## Split a figure STL with pegs

Printed pins (pegs) get matching holes on both sides of a cut, where there is room. Prefer magnets or a rod? Switch the joint type. Magnets and rods are not included.

Print one small test block first, with your own pin at four clearances. Pick the one that fits, and Click Cuts keeps it for that printer and material.
```
**Blok 4, beeld:** `cuts-4` 1920x1080 (testblok). Reserve: `ontwerp/cuts-galerij/beelden/passend-1920x1080.jpg`.

**Blok 5, tekst**
```
## You decide where it cuts

Split to fit cuts along the X, Y and Z axes. Do not want a cut through a face? After splitting, click a part, press Draw cut and drag a line, for example under the chin or at the shoulder. Click Cuts does not find those places by itself.
```
**Blok 6, beeld:** `cuts-5` 1920x1080 (zelf een lijn trekken). Reserve: `ontwerp/cuts-galerij/beelden/tekenen-1920x1080.jpg`.

**Blok 7, tekst**
```
## Good to know

- Blender 4.2 or newer. Tested in 4.2 and 5.3.
- Where a cut has no room for a pin, magnet or rod, Click Cuts tells you to glue that joint.
- Thin walls, like a helmet: a small boss on the inside can hold the pin where there is room. We tested walls of 2 and 3 mm.
- Very large or detailed models may need cleaning first. A scan with 1 million faces took about 40 seconds in Blender 5.3 and about 3 minutes in Blender 4.2 to 4.4.
- It works on a copy. Your original model stays in the file, hidden.
- Pictures are 3D renders and Blender screenshots.

## Guide and help

Press N in the 3D viewport and open the Click Cuts tab. Step-by-step guide: https://dortus.com/click-cuts/?utm_source=blendkit-cuts&utm_medium=listing&utm_campaign=winkels-2412

Questions: thijs@dortus.com (your Blender version and what the panel says).

Version 1.1.21. GPL-3.0-or-later. Made by Dortus.
```
**Na plaatsen:** nieuwe bron `blendkit-cuts` toevoegen aan `meters/bronnen.py`. Verkopen zelf staan alleen in BlendKit.

---
## Inzending 3: Click Cuts op CGTrader
Zelfde zip als inzending 2. Verder zoals `producten/blender-splitser/winkel/plak-cgtrader.md`, maar die kaart belooft nog 3MF en noemt 1.1.17. Gebruik daarom deze tekst.
- **Let op:** de zip bevat links naar Gumroad. CGTrader verbiedt contact en betalen buiten de site; een moderator kan dit zo lezen (GOK, kleine kans). Thijs moet dit weten voor zijn ja.
- **Titel:** `Click Cuts Split Models to Fit Your 3D Printer Bed`
- **Rubriek, prijs, licentie, vinkjes:** gelijk aan inzending 1, zonder de Studio-regel. Bij Click Cuts mag de koper zijn prints verkopen voor zover de licentie van het model dat toelaat.
- **Trefwoorden:** `addon`, `plugin`, `split`, `splitter`, `cut`, `3dprinting`, `printable`, `printbed`, `connectors`, `pins`, `pegs`, `magnets`, `cosplay`, `helmet`, `props`, `bust`, `statue`, `terrain`, `parts`, `python`
- **Beelden** uit `ontwerp/cuts-galerij/beelden/`, tenzij anders vermeld, zelf bekeken: `ontwerp/cuts-hoofdbeeld/beelden/paard-1920x1080.jpg` (eerste), `tekenen`, `nummer-paard`, `passend`, `magneet`, steeds `-1920x1080.jpg`. **Niet** `bed` en `paneel`: daar staat 3MF op.

**Beschrijving**
```
**Too big for your printer? Print it in parts.**

Click Cuts is a Blender add-on that splits a big 3D model into parts that fit your printer bed, with pins, pin holes and part numbers where they fit. Made for helmets, props, busts, statues, terrain and scans.

**How it works**

- **Pick** your printer. Nine are in the list, or type your own bed size.
- **Click** Split to fit. Click Cuts plans the cuts for you.
- **Check** the colors. Green fits, is watertight and has enough wall around its holes. Orange or red tells you why not.
- **Export** one STL per part, plus the pins. Keep the format on STL (the default).

**Also included**

- A small test block with your own pin at four clearances, so you can pick the one that fits your printer.
- Draw cut: after splitting, drag a line where you want an extra cut, for example under the chin.
- Holes for disc magnets or a rod instead of pins. Magnets and rods are not included.

**Good to know**

- Blender 4.2 or newer. Tested in 4.2 and 5.3.
- Split to fit cuts along the X, Y and Z axes. It does not find a neck or shoulder by itself.
- Where a cut has no room for a pin, magnet or rod, Click Cuts tells you to glue that joint.
- Very large or detailed models may need cleaning first.
- The pictures are 3D renders and Blender screenshots.

**Install**

Keep the zip zipped. In Blender: Edit > Preferences > Get Extensions > Install from Disk, and pick the zip. Press N in the 3D viewport and open the Click Cuts tab.

Questions? Send a message through CGTrader with your Blender version and what the panel says.

Version 1.1.21. Made by Dortus.
```

---
## Overige plekken, kort
| Plek | Oordeel | Reden |
|---|---|---|
| Click Bind | BlendKit, na Click Cuts | tekst eerst eerlijk gemaakt met de meting op 98 figuren (24 dec): 45 bruikbaar, tegen 30 voor het gratis Surface Heat en 8 voor Automatic Weights. Eerst de gids op dortus.com bijwerken |
| Fab (Epic) | nee | wel 62 Blender-add-ons, 1 daarvan met een beoordeling (GEZIEN); contract, controle en belasting nodig; een maker kreeg er in 2025 straf voor |
| Jinxxy | wacht | Joints Pro is er verwijderd. Melding over AI moet er in de tekst én in het vak (regel 6.7.2, GEZIEN). Eerst het ticket van 7 dec lezen. Click Cuts staat er waarschijnlijk ook niet meer (LOGBOEK 8 en 10 dec) |
| Cults3D, betaald | niet nagekeken | printpubliek en we hebben een account, maar het scherm zegt "No AI-generated text" (LOGBOEK 22 dec) |
| ACON3D (Korea), RenderHub, Animworks | niet nagekeken of zwak | regels niet te openen; Animworks is alleen iets voor Click Bind |
| Cubebrush, VGen | nee | weren AI (DERDEN) |
| Vket Store | nee | gestopt (DERDEN) |
| Etsy | nee | vermoedelijk kosten vooraf (GOK) en nieuwe AI-regels sinds 16 dec (DERDEN) |
| Payhip, Ko-fi, Patreon, Whop | nee | een kassa zonder eigen zoekers (GOK) |
| Creative Fabrica, Creative Market, TurboSquid, 3DExport | nee | geen Blender-add-ons gevonden via de zoekmachine; sites zelf niet geopend |
| Addon Radar | al gedaan | Click Bind is op 23 dec om 12:13 ingestuurd |
| Product Hunt, AlternativeTo | weinig van verwachten | geen verkoopbewijs; bij AlternativeTo staan we al in de wachtrij |

**Waar kopers wel zijn:** Superhive. Daar toont Cleave 1000+, CatPin 600+ en Split 3D Print 500+ verkopen (Cleave: LOGBOEK 22 dec; de andere twee via Addon Radar, 23 dec; bij de laatste kan een gratis keuze meetellen). Click Cuts toont er nog geen teller. Meer uit die pagina halen is waarschijnlijk meer waard dan een zesde winkel (GOK).
