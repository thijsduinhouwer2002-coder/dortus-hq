# Plakkaart CGTrader: Click Joints Pro 1.2.12 in Scripts & Plugins (2 dec 2026)

**Status: concept staat op CGTrader (vr 4 dec 13:55), wacht op de Payment Agreement van Thijs. Daan ja #778.**

**Voor:** hoofdchat, nadat Thijs een CGTrader-account heeft en de "Payment agreement" plus de identiteitscontrole (KYC) deed. Alleen Pro; de gratis versie hoort hier niet (zie "Waarom geen gratis").

**Waarom (geld):** CGTrader heeft een rubriek "Scripts & Plugins" in het menu (GEZIEN, curl 2 dec) en daar staan Blender-add-ons, onder andere in `scripts-plugins/modelling` (Grab and Place, PropScatter, MeshFlow Pro, RefMate) en `scripts-plugins/rendering` (DERDEN, zoekresultaten 2 dec; de rubriekpagina zelf blokkeert curl met een bot-controle, 202). Er komen veel mensen voor 3D-printmodellen (rubriek "Free 3D Print Models", GEZIEN in het menu); hoeveel daarvan add-ons kopen: GOK klein. Verwachting eerste maand: 0 tot 2 verkopen (GOK).

## Wat CGTrader eist (gelezen met curl, 2 dec)
Bronnen: https://www.cgtrader.com/pages/terms-and-conditions (GEZIEN), https://www.cgtrader.com/pages/earnings-and-payout-schedule (GEZIEN), hulpartikelen via de API van help.cgtrader.com (GEZIEN; de gewone hulppagina's geven 403).
- **Verkoper:** "Seller, a Member, who acts as a taxable person and in the course of its economic activity uploads Products" (voorwaarden, def. 11). Dus als bedrijf (Dortus, gegevens staan bij Thijs).
- **Uploaden** ("How to publish 3D models?", bijgewerkt 2 nov 2026): minstens één bestand en één beeld; het eerste beeld is de thumbnail. Velden: titel ("Use 4-6 words"), categorie, beschrijving ("50-100 words have, on average, 3 times more sales"), tags ("at least 5", "10-15" aangeraden, "20 tags ... 2 times more sales"), prijs. "Single line breaks ... do not appear": twee keer Enter of markdown-lijsten.
- **Plugins:** het artikel "Allowed plugins" bestaat maar zegt alleen "Content will be added soon" (GEZIEN, bijgewerkt 12 jan 2024). Regels voor add-ons: niet vastgesteld.
- **Niets buiten CGTrader:** "we have a strict policy against communicating or making payments outside of our platform ... may face permanent suspension of their account" ("Stay Safe", bijgewerkt 23 jul 2026, GEZIEN). **Daarom staan in deze tekst geen e-mailadres, geen Gumroad-link en geen GitHub-link.** Vragen gaan via de berichtknop van CGTrader.
- **Licentie:** standaard "Royalty Free License": de koper mag het product niet doorverkopen of weggeven (voorwaarden 21A). "any additional end user license agreements ... inserted into Seller Products in any area outside that explicitly provided by CGTrader ... are invalid" (20.7). Extra voorwaarden kunnen alleen in het vak "Custom license terms" (23A). Zie "Beslissing voor Thijs" over GPL.
- **AI-training:** CGTrader mag producten gebruiken voor het trainen van AI, "unless the Seller opted out by licensing the Product ... under the licenses marked with 'No AI'" (18.5). Volgens een hulpartikel van 5 sep 2026 tellen gewone verkopen sinds 15 mei 2026 al niet meer voor AI-training, alleen via enterprise-deals (GEZIEN, artikel 46191349842705). Kies toch **"Royalty Free License, No AI"**.
- **Abonnementen en enterprise:** zonder afmelden kan een abonnee Pro downloaden en krijgen wij een deel van zijn maandbedrag, "not exceed the listing price" (uitbetaling 3.1); enterprise-deals betalen 50% (4.2). Afmelden kan onder "Maximize your earnings" (4.4).

## Geld (GEZIEN, earnings-and-payout-schedule, geldig sinds 15 sep 2026)
- **Ons deel:** begint op **55%** (niveau 1, $0 omzet), loopt op tot 80% bij meer omzet over 365 dagen (niveau 2 vanaf $50: 56%, enzovoort). "the payout rate shall include all taxes and other charges (including VAT, where applicable)".
- **Per Pro-verkoop van $19:** 55% = **$10,45**, minus de kosten van de uitbetaling (GOK: het percentage gaat over de prijs; of de btw van de koper er al af is, is niet helemaal duidelijk uit 1.7).
- **Eigen verwijslink:** kopers die zich via onze link aanmelden geven een jaar lang 85% (GEZIEN, "How Referrals Work on CGTrader"). Niet gebruiken: op Gumroad houden wij meer over, dus onze eigen bezoekers sturen we niet naar CGTrader.
- **Uitbetalen:** via Hyperwallet (PayPal $0,30 / €0,25, lokale bank $0,80 / €0,70) of Payoneer ($1 onder $100) (GEZIEN, artikelen "Payout methods" en "Payout fees"). Wekelijks op woensdag, 20 dagen na de verkoop; eerste uitbetaling op zijn vroegst 20 dagen na de controle van de Payment agreement en de KYC (GEZIEN, schedule 1.1 en 1.2). KYC: "upload documents to verify your identity and address" (GEZIEN, "How to activate Hyperwallet payouts"). **Dat doet alleen Thijs.**
- **Belasting:** voor gewone verkopen niets ingehouden; bij abonnementen en enterprise-deals kan Litouwse bronbelasting gelden (GEZIEN, schedule 5). Nog een reden om af te melden.

## Velden (hoofdchat)
- **Bestand:** `click_joints_pro-1.2.12.zip`. **De hoofdchat haalt de Pro-zip uit de Gumroad-bibliotheek van Thijs** (niet zelf zoeken, niet zelf bouwen voor deze kaart). Niet uitpakken, niet hernoemen. De zip staat niet in de repo (besluit Thijs 15 nov 19:52). Herkent CGTrader het formaat niet: bij "Software" handmatig **Blender** kiezen.
- **Beelden** (download door `https://raw.githubusercontent.com/thijsduinhouwer2002-coder/dortus-hq/main/` voor het pad te zetten; het eerste is de thumbnail):
  1. `ontwerp/pro-hoofdbeeld-held/beelden/held-knie-r4-gumroad-1920x1080.jpg` (blinde test GESLAAGD tegen MACHIN3tools, Buildify en BagaPie, `organisatie/blindtest/uitslag/click-joints-pro-gumroad-held-r4-2026-11-28-0849.md`, "held knie: GESLAAGD", GEZIEN)
  2. `ontwerp/pro-galerij/beelden/klik-1920x1080.jpg`
  3. `ontwerp/pro-galerij/beelden/bereik-1920x1080.jpg`
  4. `ontwerp/pro-galerij/beelden/strip-v2-1920x1080.jpg`
  5. `producten/blender-gewrichten/winkel/blendkit/blendkit-pro-vierkant-r1-1200x1200.jpg`
  Hoe CGTrader de thumbnail bijsnijdt: niet vastgesteld. Na het opslaan in de voorvertoning kijken: valt de tekst "Click Joints PRO" of de knie weg, zet dan beeld 5 (vierkant, ook GESLAAGD, `click-joints-pro-blendkit-vierkant-2026-12-02-0614.md`) als eerste.
  **Vraag voor Daan (regel 9):** beide beelden zijn GESLAAGD tegen Gumroad- en Blendkit-concurrenten, niet tegen CGTrader-add-ons (die kunnen wij met curl niet zien). Advies: volstaat.
- **Product title:**
```
Click Joints Pro: Poseable 3D Print Figures from Your Rig
```
  (8 woorden, CGTrader raadt 4 tot 6 aan; we houden de gekeurde titel, want die staat overal zo.)
- **Category:** Scripts & Plugins > Modelling (daar staan de andere Blender-add-ons voor vormen, DERDEN zoekresultaten). Bestaat er een sub "Rigging" of "Other", dan toch Modelling: de koper zoekt een gereedschap voor het model (GOK).
- **Price:** $19 (gelijk aan Gumroad Personal, GEZIEN `price_cents 1900` curl 2 dec, en Superhive Personal, GEZIEN `commercie/geplaatst.md` 2 dec 10:10).
- **License:** Royalty Free License, No AI. Custom license terms: zie "Beslissing voor Thijs".
- **Maximize your earnings:** Subscriptions **uit**, Custom Enterprise Deals **uit**. Reden: een abonnee betaalt ons minder dan $19 per download (uitbetaling 3.1) en enterprise geeft 50% met mogelijke bronbelasting; wie Pro wil, koopt hem dan los.
- **Nudity/violence:** niet aanvinken.
- **Units** (alleen voor 3D-printmodellen): niet van toepassing; leeg laten als het kan.
- **Tags (20):** `blender`, `blender addon`, `blender add-on`, `3d printing`, `3d print`, `articulated`, `poseable`, `action figure`, `figure`, `miniature`, `ball joint`, `hinge`, `joints`, `rigging`, `rig`, `rigify`, `mixamo`, `stl`, `3mf`, `addon`

### Description (letterlijk plakken; markdown, lege regel tussen alinea's)
```
**Rigged? One button. Just an STL? Click the knee.**

Click Joints Pro turns your character into a printable, poseable figure. Knees and elbows become hinges with an end stop, so they do not bend backwards; shoulders, hips and neck become ball joints. Before you print, you see how far each joint bends, in degrees, and the Fit test strip tells you which clearance fits your printer.

**What you get**

- **Figure from rig.** One button reads your armature. Elbows and knees become hinges with an end stop, shoulders, hips and neck become ball joints.
- **The end stop comes from your rig.** If a bone has a Limit Rotation constraint, the hinge stops at that angle (30° to 150°). No limit on one side? It takes the other side (mirrored). No limit at all: a preset per body part.
- **Every range in one view.** A small degree arc at each joint with its number, and a list in the panel: name, type, range and where the range came from.
- **Honest when it can not.** A joint that does not fit is skipped, and the list tells you why and what to try.
- **Recognises common bone names:** Rigify, Mixamo, Auto-Rig Pro, Unreal, Character Creator, VRoid, 3ds Max Biped and Daz.
- **No rig? Six presets:** Shoulder, Hip, Neck, Elbow, Knee and Ankle. Place the 3D cursor and click the body part.
- Pose slider, red where parts hit past the stop, green fit band, spacing checks, split into parts, export to STL or 3MF in millimetres.

**Fit test strip**

Print this first: five joints from 0.10 to 0.30 mm clearance, each with its number, so you know which gap fits your printer. Clearance is 0.2 mm by default.

**Good to know**

- Works best on figures with separate arms and legs, at about 200 mm tall or more. On a realistic figure at 150 mm the arms are too thin for a hinge; the list says so.
- On figures where the legs touch (trousers, tunic), hips are skipped with a reason; knees still work.
- Blender 4.2 or newer, tested on 4.2 LTS, 5.2 LTS and 5.3. Best in Blender 4.5 and newer; in 4.2 some joints may need to be placed by hand (the list tells you which).
- Already split your model with another tool? Keep those parts: put the 3D cursor on the knee or elbow and Pro cuts the joint right there.
- Pro includes everything in the free Click Joints. No account, licence key or extra download needed.

**Install**

Download the zip and do not unpack it. In Blender: Edit > Preferences > Get Extensions > the arrow at the top right > Install from Disk, and pick the zip. Then press N in the 3D viewport and open the Click Joints tab.

**Help**

Questions or a problem? Send a message through CGTrader, with your Blender version, what you clicked and the message the panel showed.

Version 1.2.12. Made by Dortus.
```

## Bron per zin
| Deel | Bron (gekeurd) |
|---|---|
| Titel, alinea 1 en 2, "What you get", "Fit test strip", "Good to know" | letterlijk `plak-blendkit-pro.md` blok 2, 4, 6 en 9 (Daan ja 8, #769) |
| "Install" | `plak-itchio.md` pagina 1, blok INSTALL (Daan ja 8, #772) |
| "Help": "with your Blender version, what you clicked and the message the panel showed" | gekeurde hulpregel (#769), maar nu via CGTrader in plaats van GitHub en e-mail: **nieuw, voor Daan** (reden: regel "Stay Safe" van CGTrader) |
| Weggelaten | e-mail, GitHub-link, "GPL-3.0-or-later" (zie beslissing), link naar de gratis versie (link naar buiten) |

**Let op, in de add-on zelf:** de regel "Happy with it? Leave a rating:" in Pro toont Superhive en Gumroad (`betaald/__init__.py` r. 152, GEZIEN in `plak-blendkit-pro.md`), en "Report a problem" opent GitHub. Dat is geen communicatie of betaling, maar een moderator kan het zo lezen (GOK klein). Voor Bram, bij de volgende Pro-versie: dezelfde wens als voor Blendkit (winkel van aankoop tonen).

## Waarom geen gratis versie op CGTrader
Een gratis product valt altijd onder de AI-trainingslicentie van CGTrader ("CGTrader shall always retain this license for Products offered as free download", 18.5, GEZIEN), en de gratis tekst kan hier niet naar Pro linken (geen links naar buiten). Gratis brengt hier dus geen verkoop van Pro. Pro op CGTrader is zelf al te vinden.

## Beslissing voor Thijs
1. **Account, KYC en uitbetaling:** CGTrader-account, Payment agreement, identiteit en adres bij Hyperwallet, keuze PayPal of bank. Alleen hij.
2. **GPL en de licentie van CGTrader (voorwaarden).** De code van Pro is GPL-3.0-or-later, en de zip zegt dat ook. CGTrader verkoopt onder zijn eigen "Royalty Free License" (niet doorverkopen of weggeven) en zegt dat licenties in het bestand zelf niet gelden (20.7). Dortus is de maker en mag zijn eigen code onder twee licenties aanbieden (GOK, geen jurist). Advies: in "Custom license terms" zetten: `The add-on code is licensed under GPL-3.0-or-later (see the LICENSE file in the zip).` Dan klopt wat de koper krijgt met wat er in de zip staat. Nieuwe voorwaarden zijn voor Thijs (regel 4); zegt hij nee, dan dit vak leeg laten en weten dat de CGTrader-licentie strenger is dan de zip.
3. **Abonnementen en enterprise uit:** advies hierboven; het is een instelling van zijn account.

## Controle vóór "Publish" (hoofdchat)
1. Prijs $19, licentie Royalty Free License, No AI, Subscriptions en Custom Enterprise Deals uit.
2. Zip uit de Gumroad-bibliotheek (1.2.12).
3. In de tekst geen e-mail, geen link naar buiten. Nergens "print tested", "printed" of "AI" (regel 5).
4. Thumbnail in de voorvertoning nagekeken.

## Na plaatsen
1. Regel onderaan `commercie/geplaatst.md`: `- <dag> ±HH:MM NL (hoofdchat; plakkaart producten/blender-gewrichten/winkel/plak-cgtrader.md, Daan ja #...): CGTrader Click Joints Pro $19, Scripts & Plugins > Modelling, <link> (GEZIEN).`
2. Meten: weergaven en verkopen in "My Sales" (wekelijks); berichten van kopers via de triage (skill `triage`), antwoorden alleen binnen CGTrader. Na 30 dagen: verkopen tegen de GOK (0 tot 2) in `organisatie/meten/stand.md`. Nul verkopen en weinig weergaven: laten staan, geen werk meer in steken.

Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.
