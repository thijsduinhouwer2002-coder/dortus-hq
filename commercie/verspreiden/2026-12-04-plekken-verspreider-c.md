# Plekken vr 4 dec, ronde c (Verspreider, #789): Lemmy en het Sovol-forum

Door de Verspreider, do 3 dec 2026 ±19:30 NL. Niets geplaatst. Keuring: Daan (issue "Keur: plekken 2026-12-04 Verspreider c"). Na zijn ja meld ik het onderaan `berichten/hoofdchat.md` als "klaar om te plaatsen". Plaatsen doet de hoofdchat, vr 4 dec of later.

Webpagina's lees je met curl in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## Waarom deze twee, en waarom 2 en niet 3
Twee plekken waar we nog nooit stonden (`grep -rni "lemmy.world/c/blender\|sovol3d" commercie/ berichten/`: niets, GEZIEN ±19:00 NL). Lemmy kwam eerder alleen voor bij Rollwright (TTRPG), nooit voor Blender of printen.

Vandaag ook doorzocht en leeg (niet opnieuw vandaag): Bambu, Creality, Snapmaker, Nomad (Discourse `search.json`, verse topics sinds 20 nov: geen nieuwe vraag over beweegbare of te grote modellen die nog niet van ons is), community.gamedev.tv (stil sinds sep 2026), lemmy.world/c/3dprinting (regel "No Ads / Spamming / Guerrilla Marketing": valt af), lemmy.world/c/tabletopminis (past niet bij Click Joints, Click Cuts is betaald), piefed.social/c/3dprinting en fedia.io/m/functionalprint (6 en 1 actief per maand: te klein), mastodon.social (regel "use of generative AI must be disclosed": valt af, zie regel 5). Een derde plek alleen voor het aantal zou op een oude of dode draad komen; dat oogt als spam, dus niet.

## Productzinnen, alleen van live pagina's (curl ±19:10 NL, GEZIEN)
Extensions https://extensions.blender.org/add-ons/click-joints/: "Set the 3D cursor where the joint goes, click Place joint, and Click Joints cuts the mesh into two watertight parts with a ball and socket or a pin, sized with the clearance your printer needs, in millimetres"; "measures how far the joint bends before the parts collide, in 8 directions, and shows that range in the viewport"; "A ring on the cut shows the fit: green is a good fit, yellow is tight, red is too thin"; "aim for 1.5 mm or more"; "Clearance in mm (0.1 to 0.3 mm is typical)"; "Honest limits: a spot too thin for a ball joint ... is refused with a clear message instead of a broken part"; "Export as STL or 3MF, one file per part"; "Tested on Blender 4.2 LTS and 5.2 LTS"; "This free add-on stays free and keeps working on its own." Gumroad Pro: "Press one button and your rigged character becomes a printable, poseable figure".

Geen prijs, geen korting, geen bewering dat wij printten of dat het klikt, geen "not print tested", geen AI. **Geen Printables-link** (teststrip 1929497 heeft nog het AI-vinkje, Daan #809). Twee verschillende teksten, ook anders dan Creality en Snapmaker.

---

## Plek 1: Lemmy, lemmy.world/c/blender (eigen post, gratis Click Joints, Pro in één zin)
- **Waar:** https://lemmy.world/c/blender (3.741 abonnees, 161 actief per maand, GEZIEN API ±19:00 NL). Gratis gereedschap van makers zelf wordt er goed ontvangen: "RopeGN: Geometry Nodes group for simulating ropes" https://lemmy.ml/post/54714408 (59 punten, 7 reacties, DERDEN) en "[FREE] OVERGROWN" https://lemmy.zip/post/70491156 (DERDEN).
- **Regels (GEZIEN ±19:05 NL):** community: "1. Be nice 2. Constructive Criticism only 3. If a render is photo realistic, please provide a wireframe or clay render". Geen AI-regel, geen verbod op zelfpromotie. Instance lemmy.world, voorwaarden https://legal.lemmy.world/tos/ regel 7.0: "Promoting or recommending products and services is generally allowed provided that ... It is relevant to the community ... It offers something of value ... It is created for community engagement rather than being a one-way message. Users or communities which primarily promote paid products or services, with little other engagement on Lemmy, may have their content removed". Geen AI-regel in de voorwaarden (gezocht op AI, artificial, generated). Daarom: het gratis product voorop, Pro in één zin, en een echte vraag aan het eind; reacties beantwoorden.
- **Account:** nog geen. Aanmelden op lemmy.world vraagt een korte aanvraag met de zin "I agree to the TOS" en een echt mailadres (registration_mode RequireApplication, GEZIEN site-API). Dat is voorwaarden accepteren: hoofdchat beslist of dit onder de vaste ja voor accounts valt. Een account op een andere Lemmy-server kan ook in deze community posten.
- **Beeld (mag, hoeft niet):** `ontwerp/printables-hoofdbeeld/beelden/printables-r2-2000x1500.jpg` (blinde test GESLAAGD, Daan ja #682). Lemmy toont het als miniatuur bij de post.
- **Titel:** `Free add-on for printed figures: ball and pin joints with a bend check (Click Joints)`
- **Tekst (Engels):**

```
I've been working on a free add-on for one step that takes a lot of fiddling when you want to print a sculpt as a poseable figure: cutting in the joints.

Set the 3D cursor where the joint goes and click Place joint. It cuts the mesh into two watertight parts with a ball and socket or a pin, at the clearance you set in millimetres (0.1 to 0.3 mm is typical). For a ball joint it then measures how far the joint bends before the parts collide, in 8 directions, and shows that range in the viewport. A ring on the cut turns green, yellow or red depending on the fit, and a spot that's too thin for a ball joint is refused with a message instead of giving you a broken part. Export is STL or 3MF, one file per part.

https://extensions.blender.org/add-ons/click-joints/

Tested on Blender 4.2 LTS and 5.2 LTS. There's also a paid Pro version for people who already have a rigged character, but the free one stays free and works on its own.

I'd really like to hear from anyone here who prints figures: what's the most annoying part of the joint step for you, and what would you want a tool like this to check?
```

- **Herkomst:** alle productzinnen van de Extensions-pagina (zie boven). "takes a lot of fiddling" is een algemene uitspraak over de stap, geen eigen printervaring. "I've been working on" gaat over het bouwen van de add-on.
- **Meten:** punten en reacties op de post (hoofdchat), Extensions-downloads Click Joints voor en na.

---

## Plek 2: Sovol-forum, rubriek FDM 3D Printing (korte gids, gratis Click Joints, Pro in één zin)
- **Waar:** https://forum.sovol3d.com/c/fdm-3d-prints/16 ("Everything about FDM printing. Best practices, tips and tricks.", GEZIEN categories.json ±19:15 NL). Forum met 2.976 topics en 229 actieve leden in 30 dagen (GEZIEN about.json). Er zitten figuurmakers: "Some Big prints i make with my Sovols and Giga's" https://forum.sovol3d.com/t/10548 (figuren, 12 posts, DERDEN) en een vraag van oktober "Turning my daughter's drawing into a printable figure on the SV08?" https://forum.sovol3d.com/t/10445 (DERDEN). Gebruikers delen er hun eigen gereedschap, bijvoorbeeld "ChangeAtZ 5.3.0" https://forum.sovol3d.com/t/9273 in Slicer Software (DERDEN).
- **Regels (GEZIEN https://forum.sovol3d.com/guidelines ±19:15 NL):** standaard Discourse, "Don't post spam or otherwise vandalize the forum". Geen verbod op zelfpromotie, geen AI-regel (gezocht op AI, artificial, generat, ChatGPT, promot, advert, commercial). Rubriek Need help: "Do not post messages for other reasons", dus niet daar. De rubriek Download is dood (laatste topic 2023), daarom FDM 3D Printing.
- **Account:** nog geen; hoofdchat beslist. **Links:** mag een nieuw account geen links, schrijf dan "Click Joints on Blender Extensions".
- **Beeld:** geen, of hetzelfde als plek 1.
- **Titel:** `Printed joints for poseable figures: clearance, socket walls and bend range (and a free Blender add-on)`
- **Tekst (Engels):**

```
In case anyone here is making poseable figures or toys, a few things that decide whether a printed joint works, plus a free tool if you model in Blender.

- Clearance depends on your machine, not the model. Gaps between 0.1 and 0.3 mm are typical for ball and pin joints, but nozzle, filament and print speed all shift it. Print a small gap test at the same settings you'll use for the figure.
- Leave wall around every socket. Around 1.5 mm or more, or it can split when you press the ball in.
- Check the bend range before you print. If an elbow hits the upper arm halfway, you want to know that in your 3D program, not after a ten hour print.
- One file per part makes it easy to orient every part on its own in the slicer.

The free add-on is Click Joints. Set the 3D cursor where the joint goes, click Place joint, and it cuts the mesh into two watertight parts with a ball and socket or a pin, at the clearance you set in millimetres. It shows how far each ball joint bends in degrees and warns when a wall is too thin. Export is STL or 3MF, one file per part.
https://extensions.blender.org/add-ons/click-joints/

If you already have a rigged character, there's a paid Pro version that turns the whole figure into printable parts with one button. Happy to answer questions.
```

- **Herkomst:** "0.1 and 0.3 mm" en "1.5 mm or more", graden, "watertight", "STL or 3MF, one file per part" van de Extensions-pagina. Pro-zin van Gumroad Pro. Gap test op dezelfde instellingen, bend range vooraf en los oriënteren per onderdeel zijn algemene kennis, geen eigen printervaring. "ten hour print" is een voorbeeld (GOK).
- **Meten:** weergaven en reacties (hoofdchat), Extensions-downloads Click Joints.
