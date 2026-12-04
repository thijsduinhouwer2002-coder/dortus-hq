# Plakkaart Blendkit: Click Joints Pro 1.2.12 als For Sale (Bram, 2 dec 2026, issue #767)

**Voor:** hoofdchat (Chrome op de HP, Blendkit-account van Thijs is al ingelogd). Nieuwe add-on-pagina, los van de gratis "Click Joints" (die staat sinds 2 dec 04:55 als "uploaded (awaiting validation)", GEZIEN `commercie/geplaatst.md`).
**Status:** **klaar om te plakken** (2 dec 08:15 NL; zip met eigen id 3 dec, zie Zip; Daan ja op de zip, cijfer 8, #790, GEZIEN). Hoofdbeeld GESLAAGD in de blinde test (gemiddelde plek 1,0, twee keer plek 1 tegen Printwright, BedSplit en RegoSplit, `organisatie/blindtest/uitslag/click-joints-pro-blendkit-vierkant-2026-12-02-0614.md`, GEZIEN). Daan akkoord ja, kwaliteitscijfer 8 (`platformen/blender/keuring/2026-12-02-plakkaart-blendkit-pro-769.md`, #769, GEZIEN).

**Waarom (geld):** op Blendkit houdt de maker 75%, met 4% betaalkosten en $0,50 per verkoop; Blendkit geeft er zelf 15% korting op zonder dat het onze commissie raakt (DERDEN, https://www.blendkit.com/add-ons-upload-beta/, curl 2 dec). Er staat geen enkele gewrichten-add-on voor figuren; wel betaalde print-add-ons van $8 tot $24 voor knippen, verbinders, 3MF en afwerking (GEZIEN, zoek-API `asset_type:addon` met "print", "3d print", "joint", "split", curl 2 dec). Weekdoel: 3 nieuwe Pro-verkopen vóór zo 6 dec. Per verkoop houden wij ongeveer $13 over (GOK: 75% van $19 is $14,25, min 4% en $0,50, als die van ons deel afgaan).

## Wat Blendkit eist (gelezen met curl, 2 dec, GEZIEN)
Bron: https://www.blendkit.com/docs/guidelines-for-add-on-creators/ en https://www.blendkit.com/add-ons-upload-beta/
- Alleen gratis of eenmalig betaalde add-ons in het extensions-formaat, met geldig manifest, zonder maximale Blender-versie. Pro 1.2.12: `blender_version_min = "4.2.0"`, geen maximum, GPL-3.0-or-later (GEZIEN in de zip).
- "Do not obfuscate the code or upload it as binaries": Pro is gewone Python (GEZIEN, 50 bestanden).
- "Add-ons must be capable of performing everything claimed in the add-on description and thumbnail." Elke zin hieronder komt uit de live Gumroad-tekst van 1.2.12 (gekeurd, curl 2 dec) of uit de toetsen in `e2e/test_betaald.py`.
- Prijs: "should reasonably reflect the scope". Wij $19, gelijk aan Printwright ($19) en onder BedSplit ($22) en RegoSplit ($24) (GEZIEN).
- Wat extra nodig is (registratie, licentiesleutel, downloads) moet in de beschrijving. Bij Pro: niets.

## 1. Hoofdbeeld (Featured image, vierkant)
- Bestand: `producten/blender-gewrichten/winkel/blendkit/blendkit-pro-vierkant-r1-1200x1200.jpg`
- Raw: https://raw.githubusercontent.com/thijsduinhouwer2002-coder/dortus-hq/main/producten/blender-gewrichten/winkel/blendkit/blendkit-pro-vierkant-r1-1200x1200.jpg
- Wat erop staat: "Click Joints PRO", "Rig in. Joints out.", pillen "Hinges + end stops" en "Ball joints", het figuur uit Human Base Meshes (CC0) zoals Figure from rig het knipte, en een inzet van de rechterknie op de stop van 135° met de gradenboog van de add-on zelf, met een lijn naar dezelfde knie. Geen nieuwe render, geen AI-beeld: opgebouwd uit het Pro-vierkant en de knie-inzet van held-knie-r4 (Beeldmaker, #285). Maken: `python3 producten/blender-gewrichten/winkel/blendkit/vierkant_pro.py <map> r1`.
- Kan-punten van Daan uit #765 verwerkt: inzet is dezelfde knie en hoek als de boog zegt, kop leesbaar op 256 px (`blendkit-pro-vierkant-r1-256x256.jpg`), buiging (135°) in beeld.
- Blinde test: `organisatie/blindtest/sets/click-joints-pro-blendkit-vierkant.json` tegen Printwright ($19), BedSplit ($22) en RegoSplit ($24), de betaalde print-add-ons op Blendkit. Uitslag 2 dec 06:14: GESLAAGD, gemiddelde plek 1,0 (ronde 1 en 2 plek 1, Gemini 3.5 flash). Wens van Gemini: een foto van een geprinte, gelede figuur. Die hebben wij niet en verzinnen we niet (regel 5); kan pas als er een echte print is.

## 2. Velden bovenaan
- **Naam:** `Click Joints Pro: Poseable 3D Print Figures from Your Rig`
- **Korte beschrijving:**
```
One button reads your rig: hinges with end stops at elbows and knees, ball joints at shoulders, hips and neck
```
- **Tags:** `3DPrint`, `BallJoint`, `Hinge`, `Articulated`, `ActionFigure`
- **Categorie:** dezelfde als de gratis pagina (Mesh als die bestaat, anders Modeling).
- **Status:** For Sale. **Prijs:** $19 (gelijk aan Gumroad Personal, GEZIEN `price_cents 1900` curl 2 dec; Superhive gaat ook naar $19, besluit 24 nov). Kopers op Blendkit zien $16,15 door de 15% van Blendkit zelf; die korting betaalt Blendkit, niet wij, en we kunnen hem niet uitzetten (DERDEN, add-ons-upload-beta). Dat Blendkit daardoor iets goedkoper is dan Gumroad, nemen we voor lief.
- **Meedoen aan Blendkit-sales (los van de 15%):** nee, voor nu. Reden: elke extra korting bovenop de 15% maakt het verschil met Gumroad en Superhive, waar mensen al voor $19 kochten, nog groter. Na de eerste verkopen opnieuw bekijken (Bram).
- **Zip (nieuw 3 dec, #767):** `click_joints_pro_blendkit-1.2.12.zip`. Blendkit weigerde de gewone Pro-zip: "An add-on with the ID click_joints already exists on Blendkit" (GEZIEN hoofdchat 3 dec 05:52). Deze zip is dezelfde Pro 1.2.12 (zelfde 50 bestanden als op Gumroad en Superhive), alleen met `id = "click_joints_pro"` in het manifest; de code gebruikt overal `__package__`, dus verder verandert er niets (GEZIEN, `diff -r` geeft alleen die ene regel). De zip staat niet in de repo (besluit Thijs 15 nov 19:52). Bouwen in een kloon van dortus-hq:
  ```
  bash producten/blender-gewrichten/winkel/blendkit-zip.sh click_joints_pro_blendkit-1.2.12.zip
  ```
  Laatste regel moet `GELIJK aan de geteste Blendkit-zip` zijn, inhoud-hash `249e7af882ed23242abcdc3e7cd9ff9c2e718de7d9668098dd6de18e08715c3a` (50 bestanden). De zip-sha256 verschilt per bouw door tijdstempels; dat is niet erg, de inhoud-hash telt. Getest in echte Blender: workflow `click-joints-pro-blendkit.yml` (valideren zoals Blender Extensions en de betaalde toetsen van 1.2.12, ook met de gratis ernaast). Niet uitpakken, niet hernoemen. Upload in het bestaande concept: https://www.blendkit.com/creators/addons/update/aaa840a4-2f22-4ee1-932f-9ec8439f4ee2/

**Id van de extensie:** op Blendkit heet Pro `click_joints_pro`, de gratis `click_joints`. Zet iemand Pro aan terwijl de gratis aan staat, dan zet Pro de gratis netjes uit (#114, werkt omdat Pro zoekt op modules die op `.click_joints` eindigen). Wie Pro van Gumroad en van Blendkit allebei aanzet, krijgt twee keer dezelfde knoppen; dat is een randgeval van iemand die twee keer kocht (GOK: komt bijna niet voor).

## 3. Inhoudsblokken (in deze volgorde)
Op de gratis pagina werden koppen `##` in het tekstblok; dat mag hier ook.

**Blok 1, YouTube:** `https://www.youtube.com/watch?v=GBSOitt9sl4` (heldenfilm, staat bovenaan Gumroad en Superhive sinds 30 nov, GEZIEN `commercie/geplaatst.md`).

**Blok 2, tekst:**
```
**Rigged? One button. Just an STL? Click the knee.**

Click Joints Pro turns your character into a printable, poseable figure. Knees and elbows become hinges with an end stop, so they do not bend backwards; shoulders, hips and neck become ball joints. Before you print, you see how far each joint bends, in degrees, and the Fit test strip tells you which clearance fits your printer.
```

**Blok 3, beeld:** `ontwerp/pro-hoofdbeeld-held/beelden/held-knie-r4-gumroad-1920x1080.jpg` (vanaf de repo-root; download: https://raw.githubusercontent.com/thijsduinhouwer2002-coder/dortus-hq/main/ontwerp/pro-hoofdbeeld-held/beelden/held-knie-r4-gumroad-1920x1080.jpg)

**Blok 4, tekst:**
```
## What you get

- **Figure from rig.** One button reads your armature. Elbows and knees become hinges with an end stop, shoulders, hips and neck become ball joints.
- **The end stop comes from your rig.** If a bone has a Limit Rotation constraint, the hinge stops at that angle (30° to 150°). No limit on one side? It takes the other side (mirrored). No limit at all: a preset per body part.
- **Every range in one view.** A small degree arc at each joint with its number, and a list in the panel: name, type, range and where the range came from.
- **Honest when it can not.** A joint that does not fit is skipped, and the list tells you why and what to try.
- **Recognises common bone names:** Rigify, Mixamo, Auto-Rig Pro, Unreal, Character Creator, VRoid, 3ds Max Biped and Daz.
- **No rig? Six presets:** Shoulder, Hip, Neck, Elbow, Knee and Ankle. Place the 3D cursor and click the body part.
- Pose slider, red where parts hit past the stop, green fit band, spacing checks, split into parts, export to STL or 3MF in millimetres.
```

**Blok 5, beeld:** `ontwerp/pro-galerij/beelden/klik-1920x1080.jpg` (vanaf de repo-root; download: https://raw.githubusercontent.com/thijsduinhouwer2002-coder/dortus-hq/main/ontwerp/pro-galerij/beelden/klik-1920x1080.jpg)

**Blok 6, tekst:**
```
## Fit test strip

Print this first: five joints from 0.10 to 0.30 mm clearance, each with its number, so you know which gap fits your printer. Clearance is 0.2 mm by default.
```

**Blok 7, beeld:** `ontwerp/pro-galerij/beelden/strip-v2-1920x1080.jpg` (vanaf de repo-root; download: https://raw.githubusercontent.com/thijsduinhouwer2002-coder/dortus-hq/main/ontwerp/pro-galerij/beelden/strip-v2-1920x1080.jpg)

**Blok 8, beeld:** `ontwerp/pro-galerij/beelden/bereik-1920x1080.jpg` (vanaf de repo-root; download: https://raw.githubusercontent.com/thijsduinhouwer2002-coder/dortus-hq/main/ontwerp/pro-galerij/beelden/bereik-1920x1080.jpg)

**Blok 9, tekst:**
```
## Good to know

- Works best on figures with separate arms and legs, at about 200 mm tall or more. On a realistic figure at 150 mm the arms are too thin for a hinge; the list says so.
- On figures where the legs touch (trousers, tunic), hips are skipped with a reason; knees still work.
- Blender 4.2 or newer, tested on 4.2 LTS, 5.2 LTS and 5.3. Best in Blender 4.5 and newer; in 4.2 some joints may need to be placed by hand (the list tells you which).
- Already split your model with another tool? Keep those parts: put the 3D cursor on the knee or elbow and Pro cuts the joint right there.
- Pro includes everything in the free Click Joints. No account, licence key or extra download needed.
```

**Blok 10, tekst:**
```
## Help and license

Open the panel: in the 3D viewport press `N` and open the **Click Joints** tab.

Report a problem: https://github.com/thijsduinhouwer2002-coder/click-joints/issues (your Blender version, what you clicked and the message the panel showed). Email: thijs@dortus.com

Version 1.2.12. GPL-3.0-or-later. Made by Dortus.
```

## Elke bewering naast de add-on
- Figure from rig, eindstop uit Limit Rotation (30° tot 150°), gespiegeld, preset: live Gumroad-tekst 1.2.12, toetsen `e2e/test_betaald.py` (`[cj-betaald] klaar: 0 FOUT` in run 46240987322, GEZIEN in `plak-1.2.12.md`).
- Botnamen: live Gumroad-tekst; Rigify en Mixamo in de e2e (`[cj-rigify]`), de andere uit de namenlijst in de code.
- Zes presets: sinds 1.1, op de huid na Shift + rechtsklik sinds 1.2.10 (#410, #419, GEZIEN in e2e).
- Fit test strip 0,10 tot 0,30 mm: sinds 1.2.2.
- "Pro includes everything in the free Click Joints": de gratis code zit in de Pro-zip (zip-controle in de e2e).
- Geen "print tested", geen "printed", geen AI.
- Niet beloofd: dubbele scharnieren, vrije as, betere schouders (vraag van een gebruiker, komt na het weekdoel).

## Controle vóór je op Save drukt (hoofdchat)
1. Status For Sale, prijs $19, meedoen aan extra sales uit.
2. Zip: het bouwscript zei GELIJK (id click_joints_pro). Niet de zip uit de Gumroad-bibliotheek: die heeft id click_joints en Blendkit weigert hem.
3. Nergens "print tested", "printed" of "AI" (regel 5).
4. Opslaan, dan gaat hij naar de validatie van Blendkit (tot een paar dagen).
5. Regel in `commercie/geplaatst.md` met de link, en een reactie in #767.

## Daarna (Bram)
- **LIVE sinds vr 4 dec (gezien 02:10 NL):** Pro staat openbaar op Blendkit: verificationStatus `validated`, Paid, basePrice 19.00, isForSale true, 8 blokken (GEZIEN, curl op `https://www.blendkit.com/api/v1/assets/fb0fe19a-4159-4f46-9620-7528c3351963/`). Pagina: https://www.blendkit.com/asset-gallery-detail/aaa840a4-2f22-4ee1-932f-9ec8439f4ee2/ (vast adres; het versie-adres fb0fe19a stuurt hierheen door; 200, titel "Click Joints Pro: Poseable 3D Print Figures from Your Rig", GEZIEN). De gratis staat ook live: https://www.blendkit.com/asset-gallery-detail/68a1de8c-9c32-4df5-90c2-cb444d64cab8/ (validated, Free, GEZIEN). Let op: het concept-id `aaa840a4...` is het assetBaseId; de publieke API kent alleen het asset-id `fb0fe19a...`.
- **Klaar om te plakken (hoofdchat, gratis Blendkit-pagina):** open de gratis add-on in my-assets, het tekstblok dat begint met `## How to use` (op de live pagina blok 6 van 6, het staat onder "Want a whole figure that moves?"). Vervang alleen de laatste link, de rest blijft letterlijk staan:
  - weg: `[Click Joints Pro on Gumroad](https://duinhouwer8.gumroad.com/l/click-joints-pro?option=1mHrvgaPRTHFGYM4QWZSCA%3D%3D&utm_source=blendkit&utm_medium=referral&utm_content=free-page)`
  - erin: `[Click Joints Pro on Blendkit](https://www.blendkit.com/asset-gallery-detail/aaa840a4-2f22-4ee1-932f-9ec8439f4ee2/)`
  - Waarom dit adres (vr 4 dec 04:15, Bram, kan-punt Daan #834): `aaa840a4` is het vaste basis-id (assetBaseId), `fb0fe19a` is het id van alleen versie 1.2.12. Het versie-adres stuurt nu met een 302 door naar het basis-adres, dat zelf 200 geeft (GEZIEN, curl). Bij een nieuwe Pro-versie krijgt Blendkit een nieuw versie-id; het basis-adres blijft dan werken, het versie-adres misschien niet (GOK).
  - Waarom: de koper blijft in dezelfde winkel (zelfde account, betaalt in Blender of op Blendkit), en wij houden daar 75% (DERDEN, add-ons-upload-beta). Gumroad blijft de link op dortus.com, Superhive en de gratis add-on zelf.
  - Controle na opslaan: `curl -s https://www.blendkit.com/api/v1/assets/68a1de8c-9c32-4df5-90c2-cb444d64cab8/ | grep -c aaa840a4` geeft 1 of meer en `grep -c gumroad.com/l/click-joints-pro` geeft 0. Stand vr 4 dec 04:10: nog niet geplakt (aaa840a4 0 keer, Gumroad-link 2 keer, GEZIEN). Let op: opslaan kan Blendkit een nieuw asset-id voor de gratis geven; zoek dan met `curl -s 'https://www.blendkit.com/api/v1/search/?query=asset_type:addon+click+joints'`. Let op: opslaan kan een nieuwe validatie geven; dan blijft de oude tekst zichtbaar tot die klaar is.
- In de volgende Pro-versie: de regel "Happy with it? Leave a rating:" toont nu Superhive en Gumroad (`betaald/__init__.py` r. 152, GEZIEN); voor wie via Blendkit kocht, hoort daar Blendkit te staan.

Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.
