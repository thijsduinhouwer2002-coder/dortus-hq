# V1: correctie van ons eigen bericht 48 op Blender Artists (t/1637109), ma 21 dec 2026 ±21:15 NL
Rol-verkoper (V1). Alleen een voorstel; de bewerking doet de hoofdchat in Chrome. Webpagina's gelezen met curl, niets geplaatst, niet ingelogd.

## Het bericht
- **Plek:** https://blenderartists.org/t/1637109/48 (draad "Fun with 3D printing?"), account Thijs-Dortus, post-id 5890239.
- **Geplaatst:** 3 dec 2026 08:05:32 UTC, nooit bewerkt (updated_at gelijk aan created_at, version 1). Bron: `curl https://blenderartists.org/t/1637109/48.json` en de ruwe tekst via `https://blenderartists.org/raw/1637109/48`, 21 dec 21:10 NL (GEZIEN). Log: `commercie/geplaatst.md` r200.
- **Account:** vertrouwensniveau 0 (trust_level in `/t/1637109.json`, GEZIEN).

## Wat de forumregels zeggen over bewerken
| # | Regel | Bron (curl 21 dec) | Gevolg |
|---|---|---|---|
| R1 | Bewerken hoort bij de gewone middelen: "bookmarks, likes, flags, replies, edits, and so forth. Use these tools to improve your own experience" | https://blenderartists.org/guidelines | Eigen bericht verbeteren mag. Een bewerking is geen nieuw bericht en zet de draad niet bovenaan als nieuw antwoord. |
| R2 | Bewerken kan alleen een beperkte tijd: "I recently reset that setting back to the Discourse default (they allow editing for a limited time only to prevent spam)" (staf, 19 feb 2021) | https://blenderartists.org/t/1285286 | Ons bericht is 18 dagen oud. De precieze termijn is van buiten niet te lezen (`/site.json` geeft hem niet). GOK of de knop er nog is. |
| R3 | Wie op een laag vertrouwensniveau zit, ziet soms geen bewerkknop: "You need to elevate your trust level by spending time browsing the forum ... Then you can edit" (staf, 29 mrt 2025) | https://blenderartists.org/t/1586521 | Ons account is niveau 0. Grote kans dat er geen potloodje staat. |
| R4 | AI: "Using AI to write a reply is not- you did not ideate those words." | https://blenderartists.org/t/1598841 | Ook nieuwe zinnen in een bewerking zijn door een Claude geschreven. Daarom bestaat de correctie hieronder bijna alleen uit **weghalen**, plus één woord dat wordt vervangen. Er komt geen nieuwe uitleg bij. Gevolg van de regel zelf: geen straf voor het account; de inhoud wordt weggehaald of de draad gesloten en uit de lijsten gehaald (t/1598841). |

## De correctie per zin
De oude zinnen staan er letterlijk zoals ze live staan (ruwe tekst, curl 21 dec).

| # | Oude zin (live) | Regel uit de claimlijst | Nieuwe zin |
|---|---|---|---|
| 1 | "A ball that sits in its socket with a little clearance, plus one slightly narrower ring at the socket opening, holds a pose much longer than a ball that is tight everywhere." | C3: "holds a pose" verboden (`claimlijst.md` sectie C) | **Weghalen.** Het punt wordt dan: "Give the joint a small gap and let friction come from a tight spot, not from the whole surface." |
| 2 | "Upright pegs in PLA tend to snap at the neck long before they wear out." | C3: "snap" verboden | "Upright pegs in PLA tend to break at the neck long before they wear out." (alleen "snap" wordt "break") |
| 3 | "For a figure around 15 cm, balls of 6 to 10 mm are a good place to start." | CLAUDE.md regel 5: niet meer beloven dan getest. Het botst met de wand van 1,5 mm en met Auto (60% van de smalste breedte) in de docs (keuring, moet 1) | **Weghalen.** |
| 4 | "And a free clearance test with ball joints from 0.10 to 0.30 mm: https://www.printables.com/model/1929497" | B3: geen gratis strip aanbevelen, de download staat op pauze (ingetrokken 21 dec 18:39 NL, PRO-2112-K3) | **Hele regel weghalen**, met de link. |

Blijft ongewijzigd (getoetst):
- "it cuts the mesh into two watertight parts with a ball and socket or a pin, at the clearance you set in millimetres". Docs: "The mesh is cut into two watertight parts, part A and part B" en "Step 2: Joint (ball and pin)" (curl 21 dec). Klopt, ook voor de gratis versie.
- "A small test print with a few gaps tells you which one turns smoothly without wobble before you print the whole figure." Dat is algemeen advies over een eigen proefprint, zonder ons product of een download. Het valt onder wat C3 toestaat ("test one joint ... before printing the whole figure").
- "Keep at least about 1.5 mm of wall around every socket". Docs: "Good fit: The thinnest wall around the joint is 1.5 mm or more."
- De link naar https://extensions.blender.org/add-ons/click-joints/ (200, curl 21 dec) en de zin "Full disclosure: I made a free add-on" (eigen belang vooraf).

## Zo ziet het bericht eruit na de correctie (ter controle, alleen weggehaald en één woord vervangen)
```
That little green man would make a great action figure. On the PLA wear you saw with the skull jaws, a few things that usually help:

- Make the moving parts bigger than looks necessary. A pin or ball that is twice as thick spreads the load over much more surface, so it wears far slower.
- Give the joint a small gap and let friction come from a tight spot, not from the whole surface.
- Print pins and ball necks lying down where you can, so the layers run along them. Upright pegs in PLA tend to break at the neck long before they wear out.
- Keep at least about 1.5 mm of wall around every socket, or it cracks when you push the ball in.
- The right clearance depends on the printer and filament, often somewhere between 0.1 and 0.3 mm. A small test print with a few gaps tells you which one turns smoothly without wobble before you print the whole figure.

Full disclosure: I made a free add-on for the joint step, Click Joints. Put the 3D cursor where the joint goes, click Place joint, and it cuts the mesh into two watertight parts with a ball and socket or a pin, at the clearance you set in millimetres: https://extensions.blender.org/add-ons/click-joints/

Looking forward to seeing where he ends up.
```

## Voor de hoofdchat in Chrome (vier wijzigingen: rij 1 tot 4)
1. Open https://blenderartists.org/t/1637109/48 ingelogd als Thijs-Dortus. Kijk of er een potloodje (bewerken) staat.
2. Staat het er: voer de vier wijzigingen uit. Geen bewerkreden die als nieuwe tekst leest; laat het veld leeg of zet "removed outdated link". Controleer daarna met curl `/raw/1637109/48` dat het resultaat gelijk is aan het blok hierboven.
3. Staat het er niet (R2 of R3): niet als nieuw antwoord plaatsen en geen bericht aan moderatoren zonder ja van Thijs. De blokkade "bewerken niet mogelijk, niveau 0" melden.
4. Overweging voor Thijs (niet zelf doen): het hele bericht is door een Claude geschreven, dus het valt zelf ook onder R4. Het bericht verwijderen, als het account dat mag, past het best bij die regel. Dat beslist Thijs.
