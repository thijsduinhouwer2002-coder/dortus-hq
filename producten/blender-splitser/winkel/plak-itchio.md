# Plakkaart itch.io: Click Cuts 1.1.15 (betaald) (Bram, vr 4 dec 2026, issue #827)

**Voor:** hoofdchat, in het itch.io-account van Thijs (staat al: https://thijs-dortus.itch.io , uitbetaling ingesteld voor Pro, GEZIEN in #827). Eén nieuwe projectpagina, zelfde werkwijze als Pro (`producten/blender-gewrichten/winkel/plak-itchio.md`, Daan ja 8 #772).
**Status:** **LIVE vr 4 dec 10:48** (https://thijs-dortus.itch.io/click-cuts, sale 37% t/m zo 6 dec). Was: klaar om te plakken (Daan ja 8, #839, vr 4 dec ±07:00 NL; omslag GESLAAGD in de blinde test, Gemini twee keer plek 1, `organisatie/blindtest/uitslag/click-cuts-itchio-omslag-2026-12-04-0616.md`, GEZIEN). Gemeld onderaan `berichten/hoofdchat.md`. Stap 7 (regel op de Pro-pagina) wacht apart op Daan (#844); de pagina zelf kan zonder die stap live.

**Waarom (geld):** op itch.io verkopen al twee betaalde splitsers voor 3D-print: BedSplit ($22, "Split Models for 3D Printing with Dovetail Keys & Dowels") en PrintForge Split & Pin ($15, "Split a model that's too large for your printer bed") (GEZIEN, curl 4 dec op `mendbox.itch.io` en `itch.io/search?q=blender+split+3d+print`). Click Joints Pro staat er sinds 3 dec in dezelfde tag `3d-printing` (GEZIEN, curl 4 dec). Click Cuts heeft nog 0 verkopen (GEZIEN Meter, `commercie/geplaatst.md` 3 dec 19:57). Per verkoop van $19 houden wij ongeveer $16,25 over, met de sale van $11,97 ongeveer $10 (GOK: min 10% itch.io, min $0,30 en 2,9% betaalkosten, zoals op de Pro-kaart).

## Velden
- **Title:** `Click Cuts: Split Models for 3D Printing to Fit Your Printer Bed`
- **Project URL:** `click-cuts`
- **Short description or tagline:**
```
Pick your printer, click Split to fit: parts that fit your bed, with pins, pin holes and part numbers
```
- **Classification:** Tools. **Kind of project:** Downloadable. **Release status:** Released.
- **Pricing:** Paid, `$19.00` (gelijk aan Gumroad Standard, GEZIEN `price_cents 1900` curl 4 dec 06:10). "Allow buyers to pay more" aan (standaard).
- **Sale (alleen als de pagina vóór zo 6 dec 22:00 NL Public staat):** na het opslaan op de projectpagina "Create sale": `37%` korting (dan $11,97, gelijk aan de introprijs van $12 met CUTS12 op Gumroad, `commercie/geplaatst.md` 3 dec 19:57), einde zo 6 dec 23:59 NL. Let op de tijdzone die itch.io in het formulier toont: in UTC is dat zo 6 dec 22:59. Na zondag geen sale.
- **AI disclosure:** "AI Assisted", met `Code` en `Text` aangevinkt, precies zoals bij Pro (besluit bij Pro, #771). Nooit "No generative AI was used". In de beschrijving zelf staat niets over AI.
- **Uploads:** `click_cuts-1.1.15.zip`, vinkjes Windows, macOS, Linux. De zip staat niet in de repo (besluit Thijs 15 nov 19:52); bouwen in een kloon van dortus-hq (geen GitHub-login nodig, het duurt een paar seconden):
  ```
  bash producten/blender-splitser/winkel/cuts-zip-vast.sh bouw 9b94fbc0e307a070e6e1467a7cbea32e492c2384 gumroad click_cuts-1.1.15.zip 5eafa35ad0943343e9f84d602b86b18f8362d8cf62c61e9ca94b218ed85ce985
  ```
  Laatste regel moet `GELIJK aan de geteste zip` zijn (32 bestanden, `version = "1.1.15"`). Dat is inhoudelijk dezelfde zip als de kandidaat uit e2e-run 46657621228 (groen in Blender 4.2.23 en 5.3.0, Daan ja 8 #750), sha256 van die kandidaat `2d34794c...0c36f44`; de sha van een nieuwe bouw verschilt door tijdstempels, de inhoud niet (GEZIEN vr 4 dec 06:20: kandidaat gedownload, opnieuw gebouwd uit 9b94fbc, inhoud-hash gelijk). Niet uitpakken, niet hernoemen.
  Waarom de Gumroad-zip: in 1.1.15 linkt de vraag om een review na de 3e export naar Gumroad; een eigen itch-zip bestaat nog niet. Bij Pro op itch.io is het net zo (Daan ja #772). Zie "Daarna".
- **Gameplay video or trailer:** leeg laten. Onze Click Cuts-filmpjes zijn Shorts (staand); op itch.io staat de video breed boven de tekst. Liever geen video dan een smalle strook.
- **Cover image:** `producten/blender-splitser/winkel/itchio/itchio-cuts-omslag-r1-630x500.png`
  Download: https://raw.githubusercontent.com/thijsduinhouwer2002-coder/dortus-hq/main/producten/blender-splitser/winkel/itchio/itchio-cuts-omslag-r1-630x500.png
  Een bredere uitsnede van dezelfde Blender-render als het GESLAAGDE hoofdbeeld (`ontwerp/cuts-hoofdbeeld/beelden/paard-render.jpg`, paard voor en na de echte knop Split to fit, Horse Statue 01 van Poly Haven, CC0), met dezelfde opbouw en teksten als het GESLAAGDE Gumroad-vierkant (Gemini 1,0 en ChatGPT 1,0, `organisatie/blindtest/uitslag/click-cuts-vierkant-gumroad-2026-11-26-0643.md`). Geen nieuwe render, geen AI-beeld. Maken: `python3 producten/blender-splitser/winkel/itchio/omslag_cuts.py producten/blender-splitser/winkel/itchio r1`. Blinde test: set `click-cuts-itchio-omslag` tegen BedSplit, PrintForge Split & Pin en LayerMechanic Dovetail Maker (hun omslagen op itch.io). Leesbaar op 315x250 (zelf bekeken).
- **Screenshots** (in deze volgorde; alle 5 staan al op de Gumroad-pagina en zijn GESLAAGD; download door `https://raw.githubusercontent.com/thijsduinhouwer2002-coder/dortus-hq/main/` voor het pad te zetten):
  1. `ontwerp/cuts-hoofdbeeld/beelden/paard-1920x1080.jpg` (hoofdbeeld, `organisatie/blindtest/uitslag/click-cuts-hoofdbeeld-2026-11-25-0059.md`)
  2. `ontwerp/cuts-galerij/beelden/tekenen-1920x1080.jpg` (Draw your own cut, `click-cuts-galerij-tekenen-2026-11-27-1355.md`)
  3. `ontwerp/cuts-galerij/beelden/nummer-paard-1920x1080.jpg` (`click-cuts-galerij-nummer-paard-2026-11-26-0200.md`)
  4. `ontwerp/cuts-galerij/beelden/passend-1920x1080.jpg` (`click-cuts-galerij-passend-2026-11-25-1258.md`)
  5. `ontwerp/cuts-galerij/beelden/dpen-r2-1920x1080.jpg` (`click-cuts-galerij-dpen-r2-2026-12-01-1312.md`, Daan ja #751)
- **Tags (10):** `3d-printing`, `Blender`, `blender-addon`, `stl`, `3mf`, `tool`, `cosplay`, `tabletop`, `mesh`, `split`
- **Community:** Comments aan (vragen van kopers komen dan op de pagina; Bram beantwoordt ze via de hoofdchat).

## Description (letterlijk plakken; de editor neemt koppen en lijsten over)
```
Pick your printer. Click once. Every part fits.

Press Split to fit and Click Cuts plans every cut for you, so each part fits your bed, with pins, pin holes and an engraved part number on the cut faces. Each part turns green when it fits, is watertight and has enough wall around its holes, or orange or red with the reason. Print the small fit test block first and you know which clearance fits your printer, so pins are not loose or stuck.

Made for busts, cosplay props, terrain and statues that are too big for one print.

Step-by-step guide: https://dortus.com/click-cuts/ shows how to install it, your first split, the fit test, magnets and every button in the panel.

WHAT YOU GET

- Split to fit: one button cuts the selected model into parts that fit your printer bed, with pins, pin holes and part numbers.
- Your printer: 9 printers with their usable bed size, or type your own size.
- Fit test: print one small block with your own pin at four clearances, pick the one that fits, and Click Cuts keeps it for that printer and material. Until then it starts at a clearance that suits your material, from 0.10 mm for resin to 0.30 mm for TPU.
- Check: every part is green (fits, watertight, enough wall around the holes), orange or red, with the reason.
- Draw cut: after Split to fit, click a part, press Draw cut and drag a line where you want it cut, for example under the chin or at the shoulder. The part that comes off lights up white before you cut. Or add a free cut and set it with G, R and S.
- Lay parts flat: on export, every part is turned so a flat face, usually a cut face, lies on the bed, if it still fits your printer. On by default.
- Make watertight when the model has holes, on a copy.
- Export all parts and pins as STL or 3MF in millimeters. Wrong unit is caught at once, with Convert to mm.
- Pins or magnets. Round pins with your own clearance, printed separately. Or switch Joint to Magnets: a hole for a disc magnet on both sides of each cut where it fits (5x2, 6x2, 6x3, 8x3 or 10x3 mm), with at least 1.2 mm wall around it. Magnets are not included.
- Blender 4.2 and newer. Tested in Blender 4.2 and 5.3 on every change.

Where to find it: press N in the 3D viewport and open the Click Cuts tab.

INSTALL

Download the zip and do not unpack it. In Blender: Edit > Preferences > Get Extensions > the arrow at the top right > Install from Disk, and pick the zip. Then press N in the 3D viewport and open the Click Cuts tab.

QUESTIONS

Why not just use my slicer's cut tool? A slicer cuts one plane at a time, and you set every cut and connector yourself. Click Cuts plans all the cuts so every part fits your bed, checks each part (green fits, orange or red tells you why), numbers the parts, and uses the clearance from your own fit test print.

Which connectors? Printed pins (round, or a D-pin with one flat side where a face only has room for one pin, so the part cannot spin), or holes for disc magnets (5x2, 6x2, 6x3, 8x3 or 10x3 mm; you buy the magnets). The magnet hole gets your clearance on the diameter and 0.3 mm extra depth for glue. No dovetails or snap keys.

Do parts lie flat for printing? Yes. Lay parts flat (on by default) turns every part on export so a flat face, usually a cut face, lies on the bed, if it still fits your printer. Otherwise the part keeps its own way up.

Can I choose where it cuts, so it does not go through a character's face? Yes. Split to fit cuts along the X, Y and Z axes. After splitting, click a part, click Draw cut and drag a line where you want it cut, for example an arm at the shoulder or under the chin. The part that comes off lights up white before you cut, and it gets pins and numbers like the other cuts. Click Cuts does not find those places by itself.

Does it fix broken meshes? Make watertight makes a closed copy (voxel remesh). Very large or detailed models may need to be cleaned first.

Thin or hollow models? Some joints have no room for a pin or magnet; Click Cuts tells you which ones to glue.

How fast is it? Tested on a 1 million face scan in Blender 5.3: about 40 seconds (2-core test machine). In Blender 4.2 to 4.4 the same scan takes about 3 minutes. Big models show a time estimate under Split to fit.

Does it work with Click Joints Pro? Yes, side by side. Splitting makes it fit on the bed. Click Joints Pro makes it move: https://thijs-dortus.itch.io/click-joints-pro

HELP AND LICENSE

Questions or bugs: mail thijs@dortus.com or leave a comment below. Please mention your Blender version and, if you can, send the model or a screenshot of the panel.

Version 1.1.15. GPL-3.0-or-later. Made by Dortus.
```
Zet de koppen (WHAT YOU GET, INSTALL, QUESTIONS, HELP AND LICENSE) in de editor op "Heading" en haal de hoofdletters dan weg, zoals bij Pro.

## Elke bewering naast de bron
| Zin | Bron |
|---|---|
| Alles van "Pick your printer" tot en met "Does it work with Click Joints Pro? ... makes it move." | letterlijk de live Gumroad-pagina van Click Cuts (curl vr 4 dec 06:10, `description_html`, GEZIEN), behalve de twee regels hieronder |
| "Which connectors? Printed pins (round, or a D-pin ...)" | `winkel/faq.md` op main (D-pen sinds 1.1.13, Daan ja 8 #715), staat zo op dortus.com/click-cuts/; Gumroad heeft nog de oude zin van vóór de D-pen. De zip is 1.1.15, dus de nieuwe zin klopt |
| ": https://thijs-dortus.itch.io/click-joints-pro" achter de laatste vraag | de live itch-pagina van Pro (200, GEZIEN curl vr 4 dec); koper blijft in dezelfde winkel |
| Blok INSTALL | dezelfde zin als op de itch-pagina van Pro (Daan ja #772), met de tabnaam Click Cuts; zo installeert elke extensions-zip in Blender 4.2 en nieuwer |
| "Questions or bugs: ... thijs@dortus.com ..." | `winkel/docs.md` r. 97 (Support), "send a message through the store" wordt "leave a comment below" |
| Version 1.1.15, GPL-3.0-or-later | `split_joints/blender_manifest.toml` op 9b94fbc |
| Weggelaten van Gumroad | "Intro price: $19 through December 14." (geldt alleen op Gumroad) en de vragen over magneten lijmen, geheugen en Blender-versie (houdt de pagina kort; de gids op dortus.com heeft ze) |

Geen "print tested", geen "printed", geen AI in de tekst (regel 5).

## Controle vóór je op Save drukt (hoofdchat)
1. Paid, $19.00.
2. Het bouwscript zei `GELIJK aan de geteste zip` en de bestandsnaam is `click_cuts-1.1.15.zip`.
3. Nergens "print tested", "printed" of "AI" in titel, tagline of beschrijving; AI disclosure op AI Assisted (Code, Text).
4. Visibility eerst "Draft", één keer bekijken, dan "Public". Daarna pas de sale (alleen tot en met zo 6 dec).
5. Controle met curl na Public: `curl -s https://thijs-dortus.itch.io/click-cuts | grep -c "Split to fit"` geeft 1 of meer.
6. Regel in `commercie/geplaatst.md` met de link, en een reactie in #827.
7. **Alleen na Daans ja in #844:** op de itch-pagina van Click Joints Pro (https://thijs-dortus.itch.io/click-joints-pro, Edit game, beschrijving), direct onder de regel "Not sure yet? Try the free Click Joints first: https://thijs-dortus.itch.io/click-joints", één nieuwe alinea:
```
Model too big for your printer? Click Cuts splits it into parts that fit your bed, with pins and a number on every part: https://thijs-dortus.itch.io/click-cuts
```
   Controle: `curl -s https://thijs-dortus.itch.io/click-joints-pro | grep -c "thijs-dortus.itch.io/click-cuts"` geeft 1 of meer.

## Daarna (Bram)
- Regel naar Click Cuts op de itch-pagina van Pro: staat nu als stap 7 hierboven, wacht op Daan (#844).
- In de volgende Click Cuts-versie: een itch-zip met `winkel.txt` = `itchio`, zodat de vraag om een review naar de itch-pagina linkt (zoals de Superhive-zip, #637). Tot dan krijgt een itch-koper de Gumroad-link.

Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.
