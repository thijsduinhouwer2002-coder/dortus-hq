# Plakkaart FlippedNormals: Click Joints Pro (2 dec 2026)

**Status: wacht op Daan**

**Voor:** hoofdchat en Thijs. **Kort: een eigen winkel openen op FlippedNormals kan niet meer.** De open markt met winkels voor makers (95% en 75%) is op 31 maart 2026 gesloten. Wat er nu is, is een lijst "Discover" met producten die elders verkocht worden (Gumroad, Superhive), met een affiliatelink van FlippedNormals. Deze kaart zegt wat er wel kan, en heeft de productinhoud klaar voor als FlippedNormals ja zegt.

**Correctie op `onderzoek/overal/0-advies.md` (laag 1, punt 5) en `onderzoek/overal-platformen.md`:** "95% bij eigen verkoop, 75% als zij verkopen" en "aanvraag" kloppen niet meer. De hulppagina's van FlippedNormals noemen die cijfers nog wel (https://help.flippednormals.com/article/13-how-much-do-i-earn-per-sale, GEZIEN curl 2 dec), maar de knop "Sign up here" (https://flippednormals.com/open-store) geeft 404 (GEZIEN curl 2 dec).

## (a) Een winkel openen: wat er nu nodig is

### Wat er gebeurde
- "The FlippedNormals Marketplace will stop accepting new orders on March 31, 2026. ... The last creator payout happens on April 15, 2026. ... the Creator Dashboard shuts down" op 30 april (DERDEN, Digital Production 20 mrt 2026, https://digitalproduction.com/2026/03/20/flippednormals-marketplace-closes-march-31/).
- Eigen FAQ van FlippedNormals: "March 31 - This is the last day the marketplace is live. ... We are going to launch a new website soon focusing on FlippedNormals Exclusives and FlipBoxes." (GEZIEN, https://help.flippednormals.com/article/130-flippednormals-marketplace-closing-down-faq).
- De nieuwe site (Shopify) heeft vier rubrieken: FlipBox, Exclusives, Discover, Free (GEZIEN, curl flippednormals.com 2 dec).

### Wat "Discover" is (GEZIEN, curl 2 dec)
- https://flippednormals.com/collections/discover : 300 producten (250 plus 50 via `products.json`), **allemaal** met de tag `external`. Van de eerste 250: 191 met `platform:gumroad`, 118 met `platform:superhive`; 91 van het type `Addon-Tool`, 153 `Course`.
- De koopknop gaat naar de winkel van de maker, met een affiliatecode van FlippedNormals: bij Gumroad `?affiliate_id=...`, bij Superhive `?ref=...` (GEZIEN op de pagina van "Painterly V.3", Doughy Animation Studios, en in de HTML van de homepage).
- Er staan Blender-add-ons (VFX Grace, Light Wrangler, Painterly, Animately) en al drie cursussen over 3D-print van Oasim Karmieh, plus "Surface Lab - 3D Print Textures". Geen gewrichten-tool (GEZIEN, zoeken in titel en tekst van de 250 op "3d print", "articulated", "ball joint").
- Alle producten in Discover zijn van nov en dec 2026 (GEZIEN, `published_at`): de lijst is nieuw.

### Hoe kom je in Discover
**Niet vastgesteld.** Er is geen aanmeldpagina (GEZIEN: `/pages/sell`, `/pages/creators`, `/pages/apply`, `/pages/open-store` geven allemaal 404) en geen nieuwsbericht (de blog is leeg, GEZIEN). Twee mogelijke wegen:
1. **Gumroad Affiliates:** "anyone can generate affiliate links for Gumroad Discover, specific products, and creator profile pages", vaste 10% commissie, de maker kan zich afmelden (DERDEN, https://gumroad.com/help/article/333-affiliates-on-gumroad). Pro staat in Gumroad Discover (categorie 3D > 3D Assets > Blender, GEZIEN `commercie/geplaatst.md` 28 nov). FlippedNormals kan Pro dus zonder ons toevoegen (GOK dat ze zo werken: de `affiliate_id` past bij dit programma).
2. **Superhive-affiliate** (`?ref=`): Pro staat ook op Superhive. Hoe Superhive affiliates betaalt: niet nagekeken.

### Wat Thijs moet doen
- **Geen account, geen uitbetaling, geen geld.** Verkopen via Discover lopen via onze Gumroad of Superhive; het geld komt daar binnen zoals nu.
- **Wel:** een ja op de tekst van een korte mail aan FlippedNormals (regel 4: een mail aan personen onder zijn naam die geen outreach-mail met code is). Concept hieronder. Zonder die ja: niets sturen, en alleen af en toe kijken of Pro uit zichzelf in Discover verschijnt.

### Concept-mail (alleen na ja van Thijs op deze tekst; versturen doet de hoofdchat vanaf thijs@dortus.com)
Aan: support@flippednormals.com (staat in hun FAQ, GEZIEN). Onderwerp: `Click Joints Pro for Discover (Blender add-on for 3D print figures)`
```
Hi FlippedNormals team,

I make Click Joints Pro, a Blender add-on that turns a rigged character into a printable, poseable figure: hinges with an end stop at elbows and knees, ball joints at shoulders, hips and neck, and the bend range of every joint in degrees before you print.

I saw that Discover lists add-ons sold on Gumroad and Superhive, and already has several 3D printing courses. Would Click Joints Pro fit there? It is $19 on Gumroad and Superhive:
https://duinhouwer8.gumroad.com/l/click-joints-pro
https://superhivemarket.com/products/click-joints-pro

Images, a video and the full description are on those pages. Happy to send anything else you need.

Thanks,
Thijs (Dortus)
```
Bron: productzinnen uit de gekeurde Pro-tekst (zie de tabel onderaan); de rest is een gewone vraag, geen productbelofte.

### Geld (als FlippedNormals Pro opneemt)
- Via Gumroad Affiliates: 10% voor FlippedNormals; "Fees on affiliate purchases are split between the affiliate and the creator proportional to the affiliate's commission" (DERDEN, Gumroad help 333). Per verkoop van $19 houden wij ongeveer $14 tot $15 over (GOK: $19 min $1,90 affiliate, min ons deel van de Gumroad-kosten).
- Via Superhive-ref: niet vastgesteld.
- Verwacht bereik: klein tot onbekend (GOK; de lijst is een maand oud, er is geen bezoekcijfer).

## (b) De productpagina voor Click Joints Pro (klaar voor als ze erom vragen)
Discover neemt titel, tekst en beelden over van de pagina bij Gumroad (GEZIEN: de tekst van "Painterly V.3" in Discover is die van zijn Gumroad-pagina, 6 beelden). Als FlippedNormals zelf iets vraagt, dit sturen.

- **Titel:** `Click Joints Pro: Poseable 3D Print Figures from Your Rig`
- **Prijs:** $19 (Gumroad Personal, GEZIEN `price_cents 1900` curl 2 dec; Superhive Personal $19 sinds 2 dec 10:10, GEZIEN `commercie/geplaatst.md`).
- **Korte zin:** `One button reads your rig: hinges with end stops at elbows and knees, ball joints at shoulders, hips and neck`
- **Video:** https://www.youtube.com/watch?v=GBSOitt9sl4
- **Beelden** (download door `https://raw.githubusercontent.com/thijsduinhouwer2002-coder/dortus-hq/main/` voor het pad te zetten):
  1. Hoofdbeeld: `ontwerp/pro-hoofdbeeld-held/beelden/held-knie-r4-gumroad-1920x1080.jpg` (blinde test GESLAAGD, `organisatie/blindtest/uitslag/click-joints-pro-gumroad-held-r4-2026-11-28-0849.md`, "held knie: GESLAAGD", GEZIEN; staat nu bovenaan Gumroad Pro).
  2. `ontwerp/pro-galerij/beelden/klik-1920x1080.jpg`
  3. `ontwerp/pro-galerij/beelden/bereik-1920x1080.jpg`
  4. `ontwerp/pro-galerij/beelden/strip-v2-1920x1080.jpg`
  Vierkant nodig? `producten/blender-gewrichten/winkel/blendkit/blendkit-pro-vierkant-r1-1200x1200.jpg` (GESLAAGD, `click-joints-pro-blendkit-vierkant-2026-12-02-0614.md`).
  Let op: de oude regels van FlippedNormals voor een thumbnail ("✖ Text & UI elements", eigen sjabloon met hun lettertype, https://help.flippednormals.com/article/102-how-to-make-great-thumbnails, GEZIEN) golden voor de gesloten markt. Vraagt FlippedNormals nu een beeld zonder tekst: dat is een nieuw beeld, dus eerst de blinde test (regel 9).
- **AI:** FlippedNormals verbiedt beelden en 3D-modellen gemaakt met AI; "utility-based AI products such as scripts ... that assist but do not replace the artist's creative process are permitted" (GEZIEN, https://help.flippednormals.com/article/119-flippednormals-ai-policy). Onze beelden zijn renders uit Blender, geen AI-beelden.
- **Zip:** niet nodig (de koper koopt bij Gumroad of Superhive). Vraagt FlippedNormals toch een bestand om te bekijken: de hoofdchat haalt de Pro-zip 1.2.12 uit de Gumroad-bibliotheek van Thijs (niet zelf zoeken of bouwen voor deze kaart) en stuurt hem alleen na een ja van Thijs.
- **Beschrijving** (Engels, letterlijk de gekeurde Pro-tekst van itch.io; alleen de regel naar de gratis itch-pagina is weg):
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

- Works best on figures with separate arms and legs, at about 200 mm tall or more. On a realistic figure at 150 mm the arms are too thin for a hinge; the list says so.
- On figures where the legs touch (trousers, tunic), hips are skipped with a reason; knees still work.
- Blender 4.2 or newer, tested on 4.2 LTS, 5.2 LTS and 5.3. Best in Blender 4.5 and newer; in 4.2 some joints may need to be placed by hand (the list tells you which).
- Already split your model with another tool? Keep those parts: put the 3D cursor on the knee or elbow and Pro cuts the joint right there.
- Pro includes everything in the free Click Joints. No account, licence key or extra download needed.

INSTALL

Download the zip and do not unpack it. In Blender: Edit > Preferences > Get Extensions > the arrow at the top right > Install from Disk, and pick the zip. Then press N in the 3D viewport and open the Click Joints tab.

HELP AND LICENSE

Report a problem: https://github.com/thijsduinhouwer2002-coder/click-joints/issues (your Blender version, what you clicked and the message the panel showed). Email: thijs@dortus.com

Version 1.2.12. GPL-3.0-or-later. Made by Dortus.
```

## Bron per zin
| Zin of veld | Bron (gekeurd) |
|---|---|
| Titel, korte zin, video, beschrijving | letterlijk `plak-itchio.md` pagina 1 (Daan ja 8, #772), die weer de Blendkit-Pro-tekst is (Daan ja 8, #769) met INSTALL erbij |
| Mail, zin 1 "turns a rigged character into a printable, poseable figure: hinges with an end stop ... ball joints ... bend range ... in degrees before you print" | Pro-tekst alinea 2 en "Figure from rig" (#769, #772), ingekort |
| Mail, "$19 on Gumroad and Superhive" | GEZIEN Gumroad `price_cents 1900` en `commercie/geplaatst.md` 2 dec 10:10 |
| Weggelaten | "Not sure yet? Try the free Click Joints first: [link]" (hoort bij itch.io) |

## Na plaatsen
1. **Mail verstuurd (na ja Thijs):** regel onderaan `commercie/geplaatst.md`: `- <dag> ±HH:MM NL (hoofdchat; plakkaart producten/blender-gewrichten/winkel/plak-flippednormals.md, Daan ja #..., ja Thijs <tijd>): mail aan FlippedNormals over Click Joints Pro in Discover (GEZIEN in Verzonden).` Antwoord: de zakelijke kern in `commercie/outreach/antwoorden.md`.
2. **Meten:** elke week `curl -s "https://flippednormals.com/collections/discover/products.json?limit=250" | grep -i "click joints"` (en `&page=2`). Staat Pro erin: regel in `commercie/geplaatst.md` met de link. Verkopen via FlippedNormals zie je in Gumroad als affiliateverkoop (kolom affiliate) en in Superhive als ref-verkoop (GOK hoe Superhive dat toont).
3. Geen antwoord na 14 dagen: niet opnieuw mailen.

Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.
