# 11 nieuwe plekken (Plekkenzoeker, vr 4 dec 2026)

Door de Plekkenzoeker, vr 4 dec 2026 ±12:00 NL. Niets geplaatst. Keuring: Daan (issue "Keur: 11 nieuwe plekken en 15 mails, Plekkenzoeker"). Plaatsen doet de hoofdchat, na zijn ja. Overzicht van alles wat er al lag: `plekken-overzicht.md`.

Webpagina's lees je met curl in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## Waarom deze plekken anders zijn dan de vorige
Tot nu toe gingen we naar algemene Blender- en 3D-printplekken. Daar heeft bijna niemand een geriggd personage, en juist dat is waar Pro mee begint ("Rig in. Joints out."). Deze ronde zoekt drie dingen die we nog niet deden:
1. **Lijsten en winkels waar mensen al naar add-ons zoeken** (plek 1 tot 3): blijven staan, geen bericht dat wegzakt.
2. **Makers van VRChat-avatars en VTuber-modellen** (plek 5 tot 9): die riggen hun personage al in Blender. Nergens in de repo eerder genoemd voor marketing (`grep -ri vrchat commercie/`: 0, GEZIEN).
3. **Een kanaal voor open-source projecten** (plek 10) voor de gratis versie, die GPL is.

Gecontroleerd voor elke plek: niet in `commercie/` of `organisatie/archief/` (grep op naam, GEZIEN), geen nieuw wachtwoord of geld nodig. Discord leverde tot nu toe niets meetbaars op (zie `plekken-overzicht.md`). Daarom: de Discord-plekken hier staan achteraan, alleen servers die in hun eigen beschrijving een kanaal voor advertenties of eigen werk noemen, en elke link heeft een eigen utm zodat we na een week weten of het iets deed.

## Productzinnen, alleen van live pagina's (curl vr 4 dec ±09:10 NL, GEZIEN)
- Click Joints Pro, https://duinhouwer8.gumroad.com/l/click-joints-pro : "Rig in. Joints out."; "Press one button and your rigged character becomes a printable, poseable figure: a hinge at every elbow and knee that stops where your rig stops, and a ball joint at the shoulders, hips and neck, with the clearance you set in millimetres. You see how far each joint bends, in degrees, before you print, and the Fit test strip tells you which gap fits your printer."; "Rigged your character already? Then the hard part is done."
- Click Joints Pro op itch.io, https://thijs-dortus.itch.io/click-joints-pro : "One button reads your rig: hinges with end stops at elbows and knees, ball joints at shoulders, hips and neck" (curl ±11:00 NL, GEZIEN).
- Gratis Click Joints, https://extensions.blender.org/add-ons/click-joints/ : "Set the 3D cursor where the joint goes, click Place joint, and Click Joints cuts the mesh into two watertight parts with a ball and socket or a pin, sized with the clearance your printer needs, in millimetres. For a ball joint it then measures how far the joint bends before the parts collide"; "Export as STL or 3MF, one file per part, in millimetres". Code: https://github.com/thijsduinhouwer2002-coder/click-joints (200, GEZIEN).
- Click Cuts, https://duinhouwer8.gumroad.com/l/click-cuts en https://dortus.com/click-cuts/ : "Press Split to fit and Click Cuts plans every cut for you, so each part fits your bed, with pins, pin holes and an engraved part number on the cut faces"; "Print the small fit test block first and you know which clearance fits your printer"; "Made for busts, cosplay props, terrain and statues that are too big for one print"; "Or switch Joint to Magnets"; "It works in Blender 4.2 or newer".
- Geen prijs in de teksten (de introprijs stopt zo 6 dec; deze plekken zijn voor daarna). Geen eigen print, geen "het klikt", geen AI, geen "not print tested". Geen Printables-link (AI-vinkje op de strip).

---

## Plek 1: 3d-resources op GitHub (alle drie, één issue)
- **Link:** https://github.com/devanshutak25/3d-resources (formulier: https://github.com/devanshutak25/3d-resources/issues/new?template=suggest-resource.yml)
- **Grootte:** 1.042 sterren, laatste push 4 dec 2026, "4,800+ tools", eigen site 3d.devanshutak.xyz (DERDEN, GitHub API en README, 4 dec ±10:00 NL).
- **Regel:** CONTRIBUTING.md: "Open an issue (if editing YAML is a barrier)" met naam, URL, één zin, categorie en licentie (free / freemium / paid). Betaalde tools staan er al in (Blender Market, Animatica Marionette met label Paid). Stijl: "one plain sentence saying what the resource is and does. No em-dashes, no hype words" (DERDEN, CONTRIBUTING.md).
- **Waarom:** de lijst heeft een kop "Blender: Plugins & Addons" (221 items) en daar staat al SnapSplit, een add-on die modellen splitst met pinnen (GEZIEN, README regel 925). Wie daar zoekt, zoekt dit. Click Joints en Click Cuts staan er niet in (grep, GEZIEN).
- **Account:** GitHub-account van Thijs (zelfde als de openbare repo's). Let op: daar staat zijn naam bij, net als bij de repo's zelf; zelfde account als awesome-blender PR #141.
- **Titel:** `Suggest: Click Joints, Click Joints Pro and Click Cuts (Blender add-ons for 3D printing)`
- **Tekst (Engels, plakken):**

```
Three Blender add-ons for 3D printing. Disclosure: I make them.

1. Click Joints
URL: https://extensions.blender.org/add-ons/click-joints/
Description: Free Blender extension that cuts a mesh into two watertight parts with a ball and socket or a pin joint at the clearance you set, and shows how far a ball joint bends before the parts collide.
Category: Blender: Plugins & Addons
License: Open Source (GPL), code at https://github.com/thijsduinhouwer2002-coder/click-joints

2. Click Joints Pro
URL: https://duinhouwer8.gumroad.com/l/click-joints-pro
Description: Paid Blender add-on that turns a rigged character into printable parts with hinges at elbows and knees that stop where the rig stops and ball joints at shoulders, hips and neck.
Category: Blender: Plugins & Addons
License: Paid

3. Click Cuts
URL: https://duinhouwer8.gumroad.com/l/click-cuts
Description: Paid Blender add-on that splits a model that is too big for the print bed into parts that fit, with pins or magnet holes and an engraved part number on each cut face.
Category: Blender: Plugins & Addons
License: Paid

Thanks for keeping the list up.
```

## Plek 2: BlenderKit, Click Cuts als betaalde add-on (winkel, bestaand account)
- **Link:** https://www.blenderkit.com/ (zelfde account als Pro, live sinds 4 dec: https://www.blendkit.com/asset-gallery-detail/fb0fe19a-4159-4f46-9620-7528c3351963/)
- **Grootte:** "154,001 assets" (DERDEN, blenderkit.com voorpagina, 4 dec). Verkopen van Pro daar: nog niet gemeten.
- **Regel:** betaalde add-ons mogen; Pro werd gevalideerd als "Paid $19" (GEZIEN door Bram via de asset-API, `geplaatst.md` 4 dec 02:15). Les van Pro: de Gumroad-zip werd geweigerd, er moet een zip met een eigen id komen (`producten/blender-gewrichten/winkel/blendkit-zip.sh`).
- **Waarom:** BlenderKit zit in Blender zelf; mensen bladeren daar door add-ons zonder naar een site te gaan. Click Cuts staat nog alleen op Gumroad (Superhive Pending sinds 27 nov, Extensions alleen de Lite in de rij). Een tweede winkel waar Click Cuts gekocht kan worden, terwijl Superhive blijft hangen.
- **Wie:** Bram maakt de zip met eigen id en een plakkaart (zoals `plak-blendkit-pro.md`); de hoofdchat plakt. Prijs: zoals Gumroad na de intro ($19, net als Pro daar). Dit is geen post maar een winkelplek; keuring van de plakkaart volgt dan apart.
- **Tekst (eerste blok, Engels, uit de live Gumroad-pagina):**

```
Pick your printer. Click once. Every part fits.

Press Split to fit and Click Cuts plans every cut for you, so each part fits your bed, with pins, pin holes and an engraved part number on the cut faces. Each part turns green when it fits, is watertight and has enough wall around its holes, or orange or red with the reason.

Print the small fit test block first and you know which clearance fits your printer, so pins are not loose or stuck. Made for busts, cosplay props, terrain and statues that are too big for one print.

Step-by-step guide: https://dortus.com/click-cuts/
```

## Plek 3: Hackaday.io, projectpagina voor de gratis Click Joints (open source)
- **Link:** https://hackaday.io/ (nieuw project)
- **Grootte:** de voorpagina toont o.a. "Hack Chat 6,515 members" (DERDEN, hackaday.io, 4 dec). Hoeveel mensen een projectpagina zien: GOK, laag tot middel; de redactie van Hackaday kiest soms projecten voor de blog (GOK).
- **Regel:** inloggen kan met GitHub of Google (GEZIEN, aanmeldpagina), dus geen nieuw wachtwoord. Een regelpagina kon ik met curl niet lezen (/terms geeft de voorpagina terug, GEZIEN). Hoofdchat: bij het aanmaken de voorwaarden lezen; verbieden ze promotie of door AI geschreven tekst: niet plaatsen, melden.
- **Waarom:** Hackaday.io is voor makers die open hardware en software delen. De gratis Click Joints is GPL met de code op GitHub; dat past. Onze tip aan de Hackaday-redactie ligt sinds 24 nov stil (`plekken-overzicht.md`); een projectpagina is iets wat de redactie zelf kan vinden.
- **Beeld:** `ontwerp/printables-hoofdbeeld/beelden/printables-r2-2000x1500.jpg` (blinde test GESLAAGD, zie `2026-12-07-plekken-verspreider-discord.md`), met in het onderschrift "Render from Blender".
- **Titel:** `Click Joints: ball and pin joints for 3D printed figures, inside Blender`
- **Samenvatting (één regel):** `Free, open-source Blender add-on that cuts a sculpt into jointed parts at the clearance your printer needs.`
- **Tekst (Engels, plakken):**

```
Click Joints is a free, open-source Blender add-on (GPL) for people who want to print an articulated, poseable figure: an action figure, a toy, a doll or a figurine.

Set the 3D cursor where the joint goes, click Place joint, and Click Joints cuts the mesh into two watertight parts with a ball and socket or a pin, sized with the clearance your printer needs, in millimetres. For a ball joint it then measures how far the joint bends before the parts collide, and shows that range in the viewport. A ring on the cut shows the fit: green is a good fit, yellow is tight, red is too thin. Export is STL or 3MF, one file per part, in millimetres.

Every printer is different, so test the clearance on yours first.

Get it: https://extensions.blender.org/add-ons/click-joints/
Code: https://github.com/thijsduinhouwer2002-coder/click-joints

For a rigged character there is a paid version, Click Joints Pro, that does the whole figure with one button: https://duinhouwer8.gumroad.com/l/click-joints-pro?utm_source=hackadayio

The images are renders from Blender.
```

## Plek 4: itch.io community, bord 3D Art (Pro, voor makers van games)
- **Link:** https://itch.io/board/10096/3d-art (account thijs_dortus, zelfde als onze itch-pagina's)
- **Grootte:** het bord had nieuwe draden op 30 nov, 2 dec en 3 dec (GEZIEN, datums op de bordpagina 4 dec); ledental niet zichtbaar.
- **Regel:** makers zetten er eigen werk en eigen pakketten neer, bijvoorbeeld "54 Christmas models, ready to drop into your game" en "Free CC0 low-poly library" (GEZIEN, titels op het bord). Een aparte regelpagina vond ik niet (404 op /docs/creators/community, GEZIEN). Eén draad, niet bumpen.
- **Waarom:** wie een game maakt heeft vaak al een geriggd personage. Een figuur van je eigen hoofdpersoon (voor jezelf, een beloning bij een crowdfunding of een beurs) is precies "Rig in. Joints out.". De link blijft op itch, waar ze al een account hebben.
- **Beeld:** hetzelfde printables-r2-beeld als plek 3.
- **Titel:** `Turn your rigged game character into a poseable 3D print (Blender add-on)`
- **Tekst (Engels, plakken):**

```
If you made a character for your game and rigged it in Blender: I make an add-on that turns that rig into a printable, poseable figure. It's called Click Joints Pro.

Press one button and your rigged character becomes printable parts: a hinge at every elbow and knee that stops where your rig stops, and a ball joint at the shoulders, hips and neck, with the clearance you set in millimetres. You see how far each joint bends, in degrees, before you print.

https://thijs-dortus.itch.io/click-joints-pro

No rig yet, or just want to try one joint? The free Click Joints does ball and pin joints one at a time: https://thijs-dortus.itch.io/click-joints

Print the Fit test strip first: every printer is different. Happy to answer questions here.
```

## Plek 5 (Discord): Kaito's Avatar Club (Pro)
- **Link:** https://discord.com/servers/kaitos-avatar-club-941704123026399283
- **Grootte:** 4.096 leden, 1.647 online (DERDEN, serverpagina 4 dec).
- **Regel:** About: "a platform for VRC creators to advertise and share there 3D Modelling work! This includes a work in progress channel, an advertisement channel to advertise personal store's" (DERDEN, serverpagina). Alleen in dat advertentiekanaal. Server heeft de vlag voor leeftijdscontrole (16+, DERDEN); vraagt de server een leeftijdscheck of telefoon: overslaan.
- **Waarom:** VRChat-makers riggen hun avatar al in Blender; een figuur van je eigen avatar is het eerste wat je met Pro kunt doen.
- **Beeld:** printables-r2 (zie plek 3).
- **Tekst (Engels, plakken):**

```
For avatar creators who rig in Blender: ever wanted your avatar as a real, poseable figure on your desk? I make a Blender add-on for that, Click Joints Pro. Press one button and your rigged character becomes a printable figure: a hinge at every elbow and knee that stops where your rig stops, and a ball joint at the shoulders, hips and neck, with the clearance you set in millimetres. You see how far each joint bends before you print.
<https://duinhouwer8.gumroad.com/l/click-joints-pro?utm_source=discord&utm_medium=kaitosavatarclub>

Print the Fit test strip first: every printer is different. Questions welcome.
```

## Plek 6 (Discord): Cakeu's Shrine (Pro)
- **Link:** https://discord.com/servers/---1082933601437491210 (uitnodiging discord.gg/cakeushrine)
- **Grootte:** 4.536 leden, 2.618 online (DERDEN, serverpagina 4 dec).
- **Regel:** "Avatar Creator server for VRChat, 16+ community, giveaways, Avatars, and self promo" (DERDEN, beschrijving). Alleen in het kanaal voor zelfpromotie; 16+ en vlag voor leeftijdscontrole: bij een check overslaan.
- **Waarom:** zelfde als plek 5.
- **Tekst (Engels, plakken):**

```
For VRChat creators who rig in Blender: I make an add-on that turns a rigged character into a printable, poseable figure, Click Joints Pro. One button: a hinge at every elbow and knee that stops where your rig stops, and a ball joint at the shoulders, hips and neck, with the clearance you set in millimetres. You see how far each joint bends before you print.
<https://duinhouwer8.gumroad.com/l/click-joints-pro?utm_source=discord&utm_medium=cakeushrine>

Print the Fit test strip first: every printer is different. Happy to help if you try it.
```

## Plek 7 (Discord): Bambi's Meadow (Pro)
- **Link:** https://discord.com/servers/bambis-meadow-844628623884681268 (discord.gg/bambi)
- **Grootte:** 9.518 leden, 4.016 online (DERDEN, serverpagina 4 dec).
- **Regel:** "A server about Bambi's 3D Models for VR! Follow my work, share your own, ask for assistance" (DERDEN). "share your own" gaat over eigen werk: alleen plaatsen als er een kanaal voor eigen tools of advertenties is, niet in het kanaal voor modellen van anderen.
- **Waarom:** makers van VR-modellen, zelfde publiek als plek 5.
- **Tekst:** als plek 6, met `utm_medium=bambismeadow`.

## Plek 8 (Discord): VRoid Boutique (Pro)
- **Link:** https://discord.com/servers/vroid-boutique-878617439036923915
- **Grootte:** 2.309 leden, 644 online (DERDEN, serverpagina 4 dec).
- **Regel:** "A community for people who use and make VRoid avatars for various reasons, whether it's to be a VTuber or to use it for game development" (DERDEN). Zelfpromotie wordt niet genoemd: alleen plaatsen als er een kanaal voor eigen werk, tools of resources is; anders overslaan.
- **Waarom:** wie een VRoid-model naar Blender haalt en riggt, heeft precies wat Pro nodig heeft. We beweren niet dat elk VRoid-model meteen printbaar is.
- **Tekst (Engels, plakken):**

```
If you bring your VRoid model into Blender and rig it there: I make an add-on that turns a rigged character into a printable, poseable figure, Click Joints Pro. Rigged your character already? Then the hard part is done. One button gives a hinge at every elbow and knee that stops where your rig stops, and a ball joint at the shoulders, hips and neck, with the clearance you set in millimetres.
<https://duinhouwer8.gumroad.com/l/click-joints-pro?utm_source=discord&utm_medium=vroidboutique>

Print the Fit test strip first: every printer is different. Questions welcome.
```

## Plek 9 (Discord): VTuber Academy (Pro)
- **Link:** https://discord.com/servers/vtuber-academy-747485611409145889 (discord.gg/vta)
- **Grootte:** 8.988 leden, 2.019 online (DERDEN, serverpagina 4 dec); geen vlag voor leeftijdscontrole (DERDEN, zoekpagina).
- **Regel:** "A learning and networking community for aspiring VTubers, active creators, and artists to improve, collaborate, and grow together" (DERDEN). Zelfpromotie niet genoemd: alleen in een kanaal voor eigen werk, tools of resources.
- **Waarom:** een 3D-VTuber heeft een geriggd model; een figuur ervan is merch die je zelf kunt printen.
- **Tekst:** als plek 8, eerste zin "If you have a 3D VTuber model rigged in Blender:", met `utm_medium=vtuberacademy`.

## Plek 10 (Discord): Voidstar Lab (gratis Click Joints, open source)
- **Link:** https://discord.com/servers/voidstar-lab-771523295387582514 (discord.gg/voidstarlab)
- **Grootte:** 32.172 leden, 7.738 online (DERDEN, serverpagina 4 dec); geen vlag voor leeftijdscontrole (DERDEN).
- **Regel:** "this server is about, well, projects! You can find help channels for everything from 3D printing to electronics ... and contribute to many open source hardware and software projects" en "sharing your projects" (DERDEN, About). Alleen in het kanaal voor projecten of show and tell, niet in een hulpkanaal.
- **Waarom:** makers met printers (kanaal van Zack Freedman); de gratis versie is open source, dus het is een project, geen advertentie. Pro alleen in één zin.
- **Tekst (Engels, plakken):**

```
Sharing an open-source Blender add-on I make for printed joints: Click Joints (GPL). Set the 3D cursor where the joint goes, click Place joint, and it cuts the mesh into two watertight parts with a ball and socket or a pin, at the clearance your printer needs in millimetres. For a ball joint it measures how far it bends before the parts collide.
Free on Blender Extensions: <https://extensions.blender.org/add-ons/click-joints/>
Code: <https://github.com/thijsduinhouwer2002-coder/click-joints>

Every printer is different, so test the clearance on yours first. Feedback and issues on GitHub are very welcome.
```

## Plek 11 (Discord): StationForge (Click Cuts)
- **Link:** https://discord.com/servers/stationforge-856913771914199081 (discord.gg/stationforge)
- **Grootte:** 8.884 leden, 1.750 online (DERDEN, serverpagina 4 dec); geen vlag voor leeftijdscontrole (DERDEN).
- **Regel:** "Tabletop Miniature community, 3D printing & Painting!", trefwoorden 3d-printing, modelling, terrain (DERDEN). Geen About-tekst: alleen plaatsen als er een kanaal voor zelfpromotie of eigen werk is, anders overslaan.
- **Waarom:** "terrain and statues that are too big for one print" staat letterlijk op de Click Cuts-pagina. Les van Daan (#837): veel printers werken niet in Blender, dus de tekst opent met Blender.
- **Beeld:** `ontwerp/cuts-hoofdbeeld/beelden/paard-vierkant-1200x1200.jpg` (blinde test GESLAAGD).
- **Tekst (Engels, plakken):**

```
For anyone who models terrain or big centrepieces in Blender: I make an add-on called Click Cuts that splits a model that is too big for your printer. Press Split to fit and it plans every cut so each part fits your bed, with pins, pin holes and an engraved part number on the cut faces. Or switch to magnet holes.
<https://duinhouwer8.gumroad.com/l/click-cuts?utm_source=discord&utm_medium=stationforge>

Print the small fit test block first: every printer is different. Feedback welcome.
```

---

## Afgevallen deze run (niet opnieuw proberen)
- **Fora:** Bambu-forum (alle passende draden na 10 nov al van ons of over iets anders, GEZIEN search.json), Nomad-forum (alleen onze eigen draden), Snapmaker (geen vraag over splitsen of gewrichten), ZBrushCentral (inlog met Discord kan, maar ZBrush-gebruikers werken niet in Blender en de categorie Community is stil: 1 draad deze week, DERDEN categories.json).
- **GitHub:** awesome-blender (Click Joints staat er al), awesome-3d-printing (eist 4 maanden en 100 sterren), awesome-vrchat (laatste push dec 2024), kleine lijsten onder 5 sterren. GitHub Discussions van Orca, Bambu Studio en PrusaSlicer: met curl niet te lezen.
- **Sites die alleen met een nieuw account kunnen:** ask.vrchat.com (VRChat-account), Lemmy-gemeenschappen, The RPF en 405th (eigen account met wachtwoord). VRChat-forum is wel een goede plek voor later als Thijs een account wil (categorie "Tools, and Resources", DERDEN site.json).
- **Discord:** VRChat (420k), VRCMods, VRC Traders, IDBI Avatars, Live2D Community (2D, past niet), Art Club (betaald lidmaatschap), Polymaker en Anycubic (showcase alleen voor prints).
- **AlternativeTo:** vanuit de cloud niet te lezen (403, eerder gezien in `platformen/ideeen/marketing-2026-11-18/B-communities.md`).

## Volgorde voor de hoofdchat
1. Plek 1 (GitHub, 2 minuten) en plek 4 (itch, 2 minuten): elke dag mogelijk.
2. Plek 2: issue voor Bram (zip met eigen id plus plakkaart), daarna plakken.
3. Plek 3: alleen als de voorwaarden van Hackaday.io het toelaten.
4. Discord plek 5 tot 11: hooguit 2 servers per dag vanaf ma 7 dec, niet op dezelfde dag als de geplande Discord-plekken van 7 en 8 dec. Eerst regels lezen, zie de werkwijze in `2026-12-07-plekken-verspreider-discord.md`.

## Meten
Gumroad-verwijzers met `utm_source=discord` en per server `utm_medium`; `utm_source=hackadayio`; itch-analytics voor de Pro-pagina (verwijzer itch.io/board); reacties op het GitHub-issue. Na 7 dagen: had geen enkele Discord-server van deze ronde een klik, dan stoppen we met Discord voor Pro en zeggen dat eerlijk in het dagrapport.
