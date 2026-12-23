# Keuring D26, hulppagina gratis Click Joints, wo 23 dec 2026 17:50 NL, aparte Claude-keurder
Wat ik keurde: `d26-hulppagina-2312.patch` op een kopie; live `/click-joints/free/` was byte voor byte gelijk aan de basis (GEZIEN, curl).
**Akkoord: nee. Cijfer 7.** Neem B1 tot B3 letterlijk over, dan is het akkoord zonder nakeuring. Wel eerst in een browser bekijken.
## Moet
**B1. Pro staat voor de eerste gratis stap.** Het blok is op 360 px ongeveer 570 px hoog (nagerekend); de eerste grote knop is van Pro en de negen stappen beginnen pas rond 1.500 px. De keuring van 0.1.15 vond de pagina eerlijk omdat Pro onderaan stond. Haal bovenin het hele `<div class="vs">...</div>` weg en zet daar:
`<p>Does your character already have a rig? <a href="#pro" data-umami-event="hulp-naar-pro" data-umami-event-pagina="gratis-hulp">See what Pro does differently</a>.</p>`
Zet het blok direct onder `<h2 id="pro">`, zonder de knop "boven" (de knop "onder" blijft). Eerste alinea in `vs-text` wordt:
`<p>On one VRoid sample avatar at 30 cm, Pro placed all 9 joints with one click on <em>Figure from rig</em>. On another it placed 8 and skipped the neck. Yours may get fewer.</p>`
In de stijl van `.vs`: vervang `margin-top: 1.6rem; padding-top: 1.4rem; border-top: 1px solid var(--line-strong);` door `margin-bottom: 1.4rem;`
**B2. Bijschriften leggen het verschil niet uit.** "Round" is nog niet uitgelegd en "reads the rig" noemt geen resultaat. Wordt, gelijk aan de prijskaarten: `Free: one joint at a time` en `Pro: joints from your rig in one click`
**B3. De uitsnede verliest een eerlijke regel.** Het gekeurde beeld 8 zegt "3D render · STL files, no color". Wordt: `<p class="small">Pictures: 3D renders of our sample robot. STL files have no color.</p>`
## Klopt (GEZIEN, tenzij anders vermeld)
- Pro 1.2.30, Blender 5.3.0, 30 cm: D 9 van 9 in 264 s, E 9 van 9 in 695 s (`bron.md`), G 8 met de nek overgeslagen (`vroid-g.log`). "Ten minutes or more" klopt dus.
- 25 cm en Blender 4.5 staan zo op `/click-joints/`. 32 mm is te klein: bij 17 cm lukten al maar 4 van 9 (`vroid-17cm-2212.md`). De tekst over Studio is gelijk aan de prijskaart. Pro zet de gratis versie uit en verwijdert niets (code).
- Engels: gewone taal, geen fouten, geen printbelofte.
- Beelden: cijfer 8. Links één kogel, gesneden met gratis 0.1.14 (`robot-free.log`), rechts negen gewrichten. Zelfde robot, licht en maat, scherp op een telefoon.
- Regel 6.1 gaat over reclame in Blender zelf. De pagina heeft geen winkellink, prijs of actie meer: past, mijn lezing. Pro bovenaan maakt dat zwakker, nog een reden voor B1. `/click-joints/`, een klik verder, heeft wel koopknoppen.
- 360 px: inhoud 325 px, knoppen 246 en 318 px breed en 43 px hoog, niets te breed. Op 320 px breekt "Not sure? ..." in twee regels (was al zo).
- Telling: `hulp-pro-rig` heeft dezelfde vorm als de andere knoppen en `bronnen.py` telt hem. De meter splitst alleen koopknoppen per plek. Tags sluiten, ook met B1 tot B3 erin; ankers en links bestaan.
## Kan
- Na "That can take ten minutes or more.": `Blender can look frozen while it works.` (staat zo in de docs)
- "Scale it" bij een rig: `Select the armature and scale it until the character is about 30 cm tall.`
- Zonder knop boven komen er waarschijnlijk minder kliks (GOK). De maker legt voor plaatsing vast of de grens van 6 op 60 blijft.
## Niet gecontroleerd
De pagina in een browser, de klik in Amami zelf, de stappen in Blender en het oordeel van het platform.
