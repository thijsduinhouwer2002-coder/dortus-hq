# D26 · Hulppagina laat zien wat Pro met een rig doet · wo 23 dec 2026 · concept, niets live
**Uitslag:** patch klaar op de live versie van https://dortus.com/click-joints/free/ (live en worktree gelijk, blob `77b7a0e`, GEZIEN). Eerst keuren en in een browser bekijken.
**Plaatsen:** in de map van de site: `git apply --binary <pad>/d26-hulppagina-2312.patch`. Hij vervangt `concept-0115/hulppagina.patch`: die niet ook toepassen. Komt hij na 23 dec live, zet dan `lastmod` van `/click-joints/free/` in `sitemap.xml` op die dag.

## De grens, vooraf (niet meer verschuiven)
Vraag: wil iemand met de gratis versie zien wat Pro met zijn eigen figuur doet?
- Meten: event `hulp-pro-rig` (plek `boven` en `onder` samen) gedeeld door bezoek aan `/click-joints/free/`, vanaf de dag van plaatsen. Eigen bezoek en automaten eraf.
- Stand opmaken bij **60 bezoeken of op 20 januari**, wat het eerst komt. **6 of meer kliks: door. 0 of 1: stoppen.** 2 tot 5: doormeten tot 120 bezoeken. Minder dan 30 bezoeken op 20 januari: geen uitslag, dan is de weg naar de pagina het probleem.
- Regel voor `KNOPPEN` in `meters/bronnen.py`: `"hulp-pro-rig": ("Hulppagina gratis: See what Pro does with a rig (23 dec)", False),`
- Prijs van deze keuze: `utm_source=dortus-gratis-hulp` vervalt. Een verkoop via deze pagina is daarna niet meer aan de utm te zien, alleen de klik.

## Wat er verandert
1. De drie zinnen uit `hulppagina.patch` (N, en twee keer naar Place joint scrollen).
2. Onder de inleiding: links "Free: one joint per round", rechts "Pro: reads the rig", met "3D renders of our sample robot". Uitsnedes van beeld 8 (`free-def/8-en-1920x1080.jpg`, gekeurd met een 8). Links echt gesneden met gratis 0.1.14 (`robot-free.log`). "The steps" in de inleiding springt nu naar de negen stappen.
3. Knop "See what Pro does with a rig" naar `/click-joints/`, boven en onder.
4. Koopknop, prijs, kerstregel en kortingsscript weg. Op deze pagina staat geen link naar een winkel meer. `/click-joints/` zelf heeft nog wel koopknoppen.
5. Tafelfiguurtjes: rond 32 mm te klein, vanaf ongeveer 25 cm het best. Verkooprecht: tekst van de Studio-kaart op `/click-joints/`. Er staat bewust "with Pro": de gratis versie is GPL en verbiedt verkopen niet (docs, vergelijkingstabel).
6. Extra in het Pro-deel, voor de eerlijkheid: eerst schalen en Make watertight, het kan tien minuten of langer duren, Blender 4.5 of nieuwer werkt het best.

## Welke figuur gaf welke uitslag (Pro 1.2.30, Blender 5.3.0, 30 cm, GEZIEN)
- **AvatarSample_D: 9 van 9**, 264 s (`week-1218/A1/bron.md`). De CI eist negen op drie maten en was groen (run 49632296952). **AvatarSample_E: 9 van 9**, 695 s (`A2/bron.md`).
- **AvatarSample_G, die van de nieuwe film: 8**, nek overgeslagen (`winkelset-2212/figuren/vroid-g.log`).
- De zin met 9 en 8 klopt dus voor de verkochte versie. Nameten hoeft niet, daarom geen nieuw script. Toch zien: `pro_run.sh <D als .glb> 300 D` in `commercie/filmpjes/sjabloon/`. Let op: de code op main na 1.2.30 slaat bij D de nek over (`reis-d/uitslag.md`). Een nieuwe Pro-zip vraagt dus een nieuwe meting.

## Getoetst en niet getoetst
Goed: patch past, tags sluiten, geen dubbele id's, interne links 200 (de twee plaatjes nog 404 tot plaatsing), sitemap geldig. Nagerekend met ons eigen lettertype op 320, 360, 390 en 430 px: knop en koppen passen; het blok is ongeveer 550 tot 600 px hoog. **Niet gezien:** de pagina in een browser.

## Live, 23 dec 18:01 NL (site a9b531a)
B1 tot B3 van de keurder verwerkt, bekeken op 360 px en 1200 px. Er is geen knop meer bovenaan, wel een tekstlink (`hulp-naar-pro`). **Grens daarom vooraf aangepast (GOK): bij 60 bezoeken of op 20 januari is 4 of meer klik op `hulp-pro-rig` doorgaan, 0 of 1 stoppen, daartussen doormeten tot 120.** Minder dan 30 bezoeken is geen uitslag.
