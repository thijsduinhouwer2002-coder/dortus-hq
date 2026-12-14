# Afkijken: sites en winkelpagina's van Blender-add-ons die al verkopen (14 dec 2026)

Opdracht van Thijs (14 dec): "alles afkijken bij mensen die al succes hebben". Alles gelezen met curl op 14 dec 2026 rond 12:00 NL, geen browser en geen schermafbeeldingen. Ik heb dus de HTML, de CSS, de woorden en de media gemeten, niet het beeld. Meetscripts (eigen, kleine Python) en de opgehaalde HTML staan niet in de repo. "Woorden" telt alle zichtbare woorden in de body (zonder script en style), op Superhive alleen de About-tab, op Gumroad alleen de beschrijving. Wat al in `commercie/concurrentie/2026-12-12-winkels.md` en `-sites.md` staat (schermafbeeldingen van 12 dec) herhaal ik niet; dit stuk gaat over **opbouw, stijl en lengte**.

Bronlabels: GEZIEN = zelf met curl gelezen op 14 dec. DERDEN = iemand anders, met link. GOK = mijn oordeel.

## (a) Acht voorbeelden

**1. FLIP Fluids** (vloeistof-simulatie, 2 makers). Site https://flipfluids.com/ , winkel https://superhivemarket.com/products/flipfluids
- Winkel: Sales 19200+, 106 ratings, $79, één prijs (GEZIEN). Eerste beeld in de galerij is een YouTube-video, daarna 13 beelden.
- Beschrijving 2241 woorden, maar strak ritme: kop, dan beeld of korte video, dan kop, dan beeld (13 korte `<video>`-loops, tientallen beelden). Nooit twee koppen zonder beeld ertussen (GEZIEN).
- Halverwege een blok "Why have thousands of artists chosen..." met 28 beelden van werk van gebruikers (GEZIEN).
- Site: licht (wit, blauw #1863dc). Telt bewijs met grote cijfers: "12 000+ Sales, since 2018", "5+ Years of development", "5 STARS Average rating", plus de twee makers met foto en hun verhaal ("Two ordinary people") (GEZIEN).
- Maker over wat werkt: presentatie en de eerste indruk, "the first thing people saw about our product were some awesome animations"; snel en vriendelijk antwoorden op elke vraag (DERDEN, interview: https://superhivemarket.com/posts/flip-fluids-creators-blender-is-becoming-incredibly-powerful).

**2. Auto-Rig Pro** (rigging, solo-maker). Winkel https://superhivemarket.com/products/auto-rig-pro , docs https://www.lucky3d.fr/auto-rig-pro/doc/
- Sales 72700+, 449 ratings; Lite $25, Full $50, plus 10 en 20 plaatsen (GEZIEN).
- Eerste galerijbeeld: YouTube-video; 8 galerijbeelden; 24 gifs in de beschrijving (GEZIEN).
- Beschrijving 1186 woorden, opbouw: "What is it?", dan per functie een korte kop met een gif eronder, dan License en Updates onderaan (GEZIEN).
- Geen aparte verkoopsite: de "eigen site" is alleen documentatie (280 woorden op de startpagina). De winkelpagina is de verkoopsite (GEZIEN).
- Bovenaan een rijtje links (demo, docs, FAQ, YouTube, gratis voorbeeld), al genoteerd op 12 dec.

**3. KIT OPS** (kitbashing, Chipp Walters). Site https://chippwalters.com/kit-ops.html , winkel https://superhivemarket.com/products/kit-ops , ook Gumroad
- Winkel: Sales 2700+, 63 ratings, prijzen $0 (gratis versie) en $35. Beschrijving maar 201 woorden en één video (GEZIEN).
- Site: donker (#10131a) met één felle kleur (oranje #fe4023), Space Grotesk plus IBM Plex Mono. 1497 woorden, 11 koppen, 7 YouTube-video's (GEZIEN).
- Eerste scherm: H1 "KIT OPS PRO", één zin wat het doet, drie knoppen: kopen, "Try it FREE", Documentation; daaronder het productbeeld (GEZIEN).
- Volgorde: video van 4 minuten, wat het doet (6 korte functies), bezwaar als kop ("Doesn't Blender already have this?"), nog een video, twee edities naast elkaar, eerlijke prijs, support, slotknop (GEZIEN).
- Koppen zijn korte beloftes, geen labels: "Detail without the destruction.", "Fair pricing, no surprises." (GEZIEN).

**4. Botaniq** (bomen en gras, polygoniq, klein team). Site https://polygoniq.com/3d/botaniq/ , winkel https://superhivemarket.com/products/botaniq-trees
- Winkel: Sales 32000+, 155 ratings, licenties van $1.99 tot $299.99 (GEZIEN). Galerij 16 beelden, eerste is een video.
- Site: het eerste element in de body is een video die vanzelf speelt (autoplay, muted, loop), daarna H1 "botaniq: tree and grass library for Blender" en drie knoppen: Documentation, Buy on Superhive, Buy on Gumroad (GEZIEN).
- Maar 510 woorden op de site; per functie een korte kop, twee zinnen en een eigen videoloop (7 video's) (GEZIEN).
- De site verkoopt niet zelf: de knoppen sturen naar de winkels (GEZIEN).
- Site: wit en zwart, Tailwind-klassen, geen eigen accentkleur in de HTML gevonden (GEZIEN).
- Winkelpagina eindigt met "About Us", "We Care!", "Frequent Updates", "Thank you!": de makers en hun belofte (GEZIEN).

**5. Physical Starlight and Atmosphere** (lucht en licht, solo-maker Martins Upitis). Site https://www.physicaladdons.com/psa/ , winkel https://superhivemarket.com/products/physical-starlight-and-atmosphere
- Winkel: Sales 17200+, 153 ratings, $70, $142 (team), $350 (GEZIEN).
- Site: donker (#191919 met lichtgrijs #f5f5f5, één accent #312dff), lettertype Inter. 854 woorden, 6 koppen (GEZIEN).
- Eerste scherm: H1 met de belofte ("Cinematic atmosphere one click away"), direct 6 resultaatbeelden (presets), één knop Buy. Pas daarna "How it works" met één video (GEZIEN).
- Sociaal bewijs met gezicht: blok "Featured Artists" en vijf bekende makers met portretfoto en citaat (GEZIEN, bestandsnamen `testimonials/...-200.jpg`).
- "Our Story": de maker met een jeugdfoto en een foto van nu; slot "Buy it once, use it forever" met drie prijzen naast elkaar (GEZIEN).

**6. Hard Ops en BoxCutter** (hard-surface, masterxeon1001 en team). Gumroad https://masterxeon1001.gumroad.com/l/hardops , Superhive https://superhivemarket.com/products/boxcutter , docs https://hardops-manual.readthedocs.io/
- Hard Ops op Gumroad: 925 ratings, gemiddeld 5.0; $19 plus studio- en universiteitslicenties (GEZIEN).
- De eerste drie "covers" op Gumroad zijn video's (oembed), daarna twee beelden en weer een video (GEZIEN).
- Beschrijving 673 woorden; begint met "The users tell the tale best." en "Free Updates", daarna korte vragen als koppen: "What is Hard Ops?", "Why did you make Hard Ops?", "How do you install it?" (GEZIEN).
- BoxCutter op Superhive: Sales 11500+, 51 ratings, één prijs $20, 917 woorden met beelden tussen de koppen (GEZIEN).
- De "site" is een handleiding met 13 YouTube-video's; verkopen doen de winkels (GEZIEN).

**7. MACHIN3tools** (gereedschap, solo-maker MACHIN3). Gumroad https://machin3.gumroad.com/l/MACHIN3tools , site machin3.io (gaf 403 op curl, niet gezien)
- 4086 ratings, gemiddeld 4.9. Gratis basis ($0+), Prime $8, DeusEx $20, studio $80 en $333 (GEZIEN).
- Beschrijving maar 234 woorden. Bovenaan de versie en de Blender-versie ("1.14.1 works in Blender 4.2..."), dan 8 video's achter elkaar (GEZIEN).
- De duizenden ratings komen van gratis downloaders (zie ook 12 dec).
- Geen verhaal van de maker op de Gumroad-pagina; wel een link "Discuss @ blenderartists" in de eerste zin (GEZIEN).
- Les voor ons: korte tekst, video's tonen het werk, de gratis basis bouwt de ratings op (GOK).

**8. Cleave** (knippen voor 3D-print, solo-maker, klein en dicht bij ons). Winkel https://superhivemarket.com/products/cleave
- Sales 700+, 6 ratings, 3 maanden oud; $23 (in de actie $19.55), steun $28 (GEZIEN).
- Eerste galerijbeeld is een stilstaand beeld (geen video); 11 galerijbeelden (GEZIEN).
- Beschrijving 1154 woorden met 40 beelden en 2 YouTube-video's: bijna alles wordt getoond, weinig uitgelegd (GEZIEN).
- Eigen stijl op Superhive: donker met één accent (#5ce3f0), via eigen kleuren in de beschrijving (GEZIEN).
- Les voor ons: ook een nieuwe solo-add-on met 6 ratings verkoopt 700+ keer met veel beelden en een eigen kleur (GOK over oorzaak).

**Ter vergelijking, wij (GEZIEN):**
- **dortus.com/click-joints/**: 3397 woorden, 16 H2-koppen, 10 eyebrow-regeltjes boven koppen, 7 inschuif-animaties (`enter`), 88 losse `style="..."` in de HTML, 26 knoppen, 4 knoppen naast elkaar in het eerste scherm. Stijl: `/styles.css` van onze oude Atlassian-apps. Het hoofdblok gebruikt `.world-hero-blue`, die zonder winkelwereld wordt overschreven met "Mermaid lavender": achtergrond #f5f4ff met een raster van 24 px in #ecebfd. Letters Archivo en Public Sans.
- **dortus.com (home)**: 801 woorden, 5 H2. Donker aubergine (#1d1426), goud (#ffd25c) en lila (#a58cff), letters Bricolage Grotesque en Inter, alles in de pagina zelf (geen `styles.css`). Dus twee huisstijlen op één domein.
- **Gumroad Pro**: 2062 woorden, 0 ratings, eerste cover een gif, 12 koppen waaronder "Guide: from VRM to STL", "Good to know", "After you buy", "Changelog".
- **Superhive Pro**: 1279 woorden, geen teller voor verkopen, 0 ratings, 1 hoofdbeeld plus 4 galerijbeelden en een video, en in de beschrijving 1 video en **0 beelden**: alleen tekstblokken onder H3-koppen.

## (b) Tien patronen die bij bijna alle succesvolle terugkomen

1. **Eerst het resultaat in beweging.** Video of korte loop als eerste beeld: FLIP, ARP, KIT OPS, Botaniq, PSA (winkel), Hard Ops (3 video's voorop). Alleen Cleave begint met een stilstaand beeld. Superhive zelf: "do not use GIFs for your featured image" (DERDEN, https://superhivemarket.com/posts/anatomy-of-the-perfect-product-page).
2. **Eén zin wat het is, voor wie, direct onder de titel**, de "elevator pitch": "Most customers will not scroll through your entire product page" (DERDEN, zelfde Superhive-stuk). KIT OPS, Botaniq, PSA: H1 plus één zin.
3. **Eén hoofdknop, hooguit één of twee rustige ernaast.** KIT OPS: kopen, gratis proberen, docs. Botaniq: docs en twee winkels. PSA: alleen Buy. Evil Martians, 100 sites: de tweede knop "always visually distinct" (DERDEN, https://evilmartians.com/chronicles/we-studied-100-devtool-landing-pages-here-is-what-actually-works-in-2025).
4. **Ritme kop, beeld, kop, beeld.** FLIP, ARP, Botaniq, BoxCutter, Cleave: onder elke functie een beeld of loop. "Each feature is a screenshot with short description" (DERDEN, Evil Martians).
5. **Weinig woorden per blok.** Sites: 510 (Botaniq), 813 (FLIP-site, GEZIEN), 854 (PSA), 1497 (KIT OPS). Gumroad: 234 (MACHIN3) en 673 (Hard Ops). Lange pagina's (FLIP 2241) zijn lang door beelden, niet door tekst.
6. **Bewijs met een getal of een gezicht.** Teller van verkopen en ratings bij allemaal; FLIP "12 000+ Sales"; PSA vijf artiesten met foto; Hard Ops "The users tell the tale best". Evil Martians: bijna allemaal "curated testimonials" met naam en avatar.
7. **De maker is zichtbaar.** FLIP ("Two ordinary people", foto van het team), PSA ("Our Story", foto's van de maker), Botaniq ("About Us", "We Care!"), Hard Ops ("Why did you make Hard Ops?"), KIT OPS ("Support that actually answers").
8. **Gratis instap naast betaald.** KIT OPS ($0 en "Try it FREE"), MACHIN3tools ($0+ met 4086 ratings), FLIP (demo-add-on, 12 dec). Ook 3dxdev: "a genuinely useful free tier that builds trust" (DERDEN, https://3dxdev.com/how-to-sell-blender-add-ons-and-3d-assets-in-2026/, kleine bron).
9. **Eén stijl, donker of licht, met één accentkleur.** KIT OPS donker plus oranje, PSA donker plus blauw, Cleave donker plus cyaan, FLIP licht plus blauw. Geen enkele gebruikt een raster of een tweede palet op dezelfde site (GEZIEN in hun CSS).
10. **Prijs, licentie en updates onderaan, kort.** ARP "License:" en "Updates:" als laatste koppen; PSA drie prijzen in het slotblok; KIT OPS "Fair pricing, no surprises."; Botaniq "Frequent Updates". De FAQ zit in de FAQ-tab van de winkel, niet in de beschrijving.

## (c) Waarom onze /click-joints/ "AI-website" oogt (GOK, onderbouwd met de metingen hierboven)

Ik vond met curl geen betrouwbare derde bron over "hoe herken je een AI-site" (zoekmachines blokkeerden na een paar vragen). Dit is dus mijn oordeel, maar elk punt is gemeten:
- **Het raster en het lichtpaars** (#f5f4ff met 24 px-raster) is de stijl van onze oude Confluence-apps, niet van Click Joints. Geen enkel voorbeeld gebruikt een raster; ze gebruiken een effen achtergrond met één accent.
- **Tien eyebrow-regeltjes** ("Real results", "Your prints", "For creators", "Free Pro demo") boven elke kop, plus 7 inschuif-animaties. Dat is precies het sjabloonpatroon van gratis landingspagina's (https://github.com/cruip/tailwind-landing-page-template , 4542 sterren volgens de GitHub-API op 14 dec, GEZIEN: Hero, categorieën, features, testimonial, CTA). De voorbeelden hebben gewoon een korte kop met een belofte (KIT OPS).
- **Te veel tekst en te veel koppen**: 3397 woorden en 16 H2, vier keer zoveel als PSA en FLIP-site. Het eerste scherm heeft een lede van 80 woorden, 4 knoppen en dan nog een alinea van 60 woorden.
- **Uitleg in plaats van tonen**: 16 beelden en 2 video's voor 3397 woorden; FLIP heeft een beeld per 50 tot 100 woorden.
- **Geen mens**: geen maker, geen koper met naam, geen foto van een print. Bij PSA, FLIP en Botaniq staat de maker er met gezicht of verhaal.
- **Twee huisstijlen op één domein**: de homepage is donker aubergine met goud en Bricolage Grotesque; /click-joints/ is wit-lavendel met Archivo. Een koper die doorklikt, lijkt op een andere site te komen.

## (d) Kopieerplan

Alleen patronen overnemen, nooit teksten, beelden of merk van een ander. Geen v1.3-functies noemen, label "Render" laten staan, niets beweren over printen of klikken (CLAUDE.md regel 5).

### dortus.com/click-joints/

**Stijl: één stijl, die van de homepage.**
1. Haal `/styles.css` en `.world-hero-blue` weg van deze pagina en gebruik de variabelen en lettertypes van de homepage (`index.html`): achtergrond #1d1426, tekst #fff4e0, accent goud #ffd25c voor de hoofdknop, lila #a58cff alleen voor links. Letters Bricolage Grotesque (koppen) en Inter (tekst). Het beste: die stijl uit `index.html` naar één eigen bestand (bijvoorbeeld `/click-joints/cj.css`) dat home en /click-joints/ allebei laden. Bron: patroon 9 (KIT OPS, PSA, Cleave: donker met één accent).
2. Geen raster, geen eyebrows, geen inschuif-animaties, geen `style="..."` in de HTML. Bron: patroon 9 en KIT OPS (korte kop als belofte, geen label erboven).

**Blokvolgorde (van 14 naar 7 blokken):**
1. **Eerste scherm**: korte video-loop van het resultaat (de bestaande `pro-rig-loop.mp4` of de droomvideo, met label Render), H1 met de droom, één zin wat het is en voor wie, één gouden knop "Get Click Joints Pro, $19" en één rustige knop "Try it free". Eronder één regel: "$19 once, 14-day money back guarantee on Gumroad" (de garantie geldt op Gumroad; Superhive heeft een eigen beleid, dus niet algemeen beloven). De knoppen "zip", "Blender Extensions" en "How to install" gaan naar blok 6. Bron: Botaniq (video eerst), PSA (H1, resultaat, één knop), KIT OPS (drie knoppen, één opvallend), patroon 1 tot 3.
2. **Hoe het werkt in 3 stappen**, elk één zin met een beeld (de Quick Start-beelden stap 1 tot 3 die al gekeurd zijn). Bron: PSA "How it works", ARP (kop plus gif).
3. **Wat je krijgt**: 3 tot 4 functies, elk een korte kop als belofte, twee zinnen en een beeld of loop (bend.jpg, panel.jpg, de vergelijking van gewrichten). Bron: FLIP en Botaniq, patroon 4.
4. **Bewijs**: nu eerlijk wat er is: het aantal gratis downloads en gratis updates (getallen met bron), en de testresultaten op twee figuren in één regel met een link naar de volledige tabel. Zodra er een koper of printfoto is met toestemming: één citaat met naam en foto bovenaan dit blok. Bron: FLIP (grote getallen), PSA (gezichten), patroon 6.
5. **Prijzen**: Free, Pro $19, Studio $49 naast elkaar, zoals op de homepage (dat blok kan één op één over). Bron: PSA slotblok, patroon 10.
6. **Installeren en FAQ**: zip, Blender Extensions, de installatiestappen en 5 tot 6 vragen als uitklapblok. Bron: ARP en Evil Martians ("You probably only need an FAQ").
7. **Wie maakt dit**: twee of drie zinnen over Dortus, hoe je ons bereikt, en de affiliate (40%) als één regel met link. Of hier een foto of naam van Thijs komt, beslist Thijs (regel 2: geen persoonsgegevens zonder ja). Bron: PSA "Our Story", FLIP "Two ordinary people", patroon 7.

**Wat eruit moet of naar een eigen pagina gaat**: het blok "In short" (dubbel met de H1), "Print this first" (naar de docs), de lange tabel "What Pro did on two characters" (naar /click-joints/results/ of de docs), "Send us your character" en "Printed a figure? Show us" (één regel in blok 7), Privacy (naar /privacy.html), "Updates by email" (één veld in blok 7). Doel: rond 800 woorden, zoals home en PSA. De verborgen band "You came here from Blender" mag blijven, maar in dezelfde stijl.

### Gumroad (Click Joints Pro)

1. **Eerste cover een video (mp4 of YouTube), niet de gif.** Bron: Hard Ops (3 video's voorop), Superhive-advies "do not use GIFs for your featured image" (DERDEN, link bij patroon 1).
2. **Beschrijving van 2062 naar rond 600 woorden.** Volgorde: één zin wat het is, 3 stappen met beeld, wat je krijgt (4 regels), Free, Pro of Studio (3 regels), licentie en updates (2 regels). Bron: Hard Ops (673 woorden), MACHIN3tools (234), patroon 5.
3. **Eruit naar de docs**: "Guide: from VRM to STL", "Good to know", "After you buy", "Changelog" (vervangen door één regel "15 free updates since 19 Nov 2026" met link). Bron: MACHIN3tools zet alleen de versie bovenaan; ARP zet updates onderaan in één kop.
4. **Ratings verzamelen via de gratis Gumroad-pagina** (staat al in het plan van 12 dec, punt 2): bron MACHIN3tools 4086 ratings met $0+.

### Superhive (Click Joints Pro)

1. **Galerij van 1 plus 4 naar 8 tot 12 beelden**, video eerst, dan het resultaat in een pose, de 3 Quick Start-stappen, losse delen, het paneel, Free/Pro/Studio. Allemaal 2:1, eigen renders, geen viewport-schermpjes waar het kan (Superhive: "2:1 ratio renders (not just viewport screenshots)"). Bron: FLIP 14, Botaniq 16, Cleave 11, ARP 8, en het Superhive-stuk (DERDEN, link bij patroon 1).
2. **Onder elke H3 in de beschrijving een beeld.** Nu 0 beelden in 1279 woorden. Bron: FLIP, ARP, BoxCutter, Cleave (40 beelden), patroon 4.
3. **Beschrijving naar rond 700 woorden**, volgorde zoals Gumroad hierboven; "Questions before you buy" naar de FAQ-tab, licentie onderaan. Bron: PSA op Superhive (948 woorden, GEZIEN), BoxCutter (917), patroon 10.
4. **Eén stijl met de site**: in de beschrijving dezelfde koppen en, het goud als accent: eigen kleuren in de beschrijving kunnen, Cleave gebruikt zijn cyaan #5ce3f0 tientallen keren in zijn beschrijving (GEZIEN); dus als accent. Bron: Cleave (eigen kleuren in de beschrijving), Superhive-stuk over herkenbare branding (DERDEN, https://superhivemarket.com/posts/creating-good-featured-images).

## Wat ik niet kon zien

- Geen schermafbeeldingen (geen browser). Hoe het eerste scherm er écht uitziet, staat in de schermafbeeldingen van 12 dec bij Thijs.
- machin3.io gaf 403. Ondertitels van YouTube-talks ("Building a Market for Blender Products", Jonathan Lampel, Blender Conference 2016, https://www.youtube.com/watch?v=ZiIHUdeLFys) kwamen leeg terug met curl, dus niet gebruikt.
- Of deze wijzigingen meer verkopen geven: GOK. Meten met de bestaande utm-links en Umami-knoppen, voor en na.
