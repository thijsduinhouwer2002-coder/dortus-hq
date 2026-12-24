# E16 · Maze Gift op dortus.com/tools/maze-puzzle-box/ · do 24 dec 2026 · KLAARGEZET, niets live
**Uitslag:** de pagina staat klaar als map plus een commando. Het commando pakt altijd de nieuwste `producten/maze-gift`, dus er zit geen oude proefbouw in deze levering. Een kant-en-klare patch is 1,5 MB (programma en rekendeel), daarom maakt het script hem.

## Stappen voor de hoofdchat
1. `node organisatie/codex/team/rollen-2112/e16-maze-gift/maak.mjs`
   Haalt de pakketten op met `npm ci`. Zonder internet voor pakketten: zet er `MODULES=<map node_modules>` voor, bijvoorbeeld die in kladmap `E16/bron`. Duurt hier 1 tot 2 minuten.
2. Bekijken met de regel "Bekijken" die het script toont: computer, en telefoon op 320 en 390 breed en 667 hoog. Letten op: wachten zichtbaar, doosje draait, knop onderin, rest van de pagina normaal.
3. Keuring D66: 8, akkoord; de vier punten en de kan-punten zijn verwerkt. Daarna de regel bij "Live": die zet de commit eerst op de nieuwste live versie (nagespeeld op een kopie die achterliep, niet gepusht).
4. Na het plaatsen: `curl -I https://dortus.com/tools/maze-puzzle-box/` en in Umami een proefdownload nakijken.

## Wat het script doet
Bouwt losse bestanden, laat ze draaien in node, maakt een schone kopie van de live site, zet pagina, kaart op `/tools/`, sitemapregel en regel in `llms.txt` erin, controleert links, ankers, h1, vragenblok en verboden zinnen, en proeft de patch op de live versie. Stopt met reden bij de eerste fout. Commit en pusht niets.

## Wat er op de pagina staat
- Korte kop, dan meteen het programma. Daaronder: hoe het werkt, maten, printinstellingen als voorstel, klemmend deksel, "they can't open it", zeven vragen.
- Titel "Maze puzzle box generator: free STL with a name", beschrijving, canonical, deelbeeld (eigen tekening, png 1200 x 630, want sociale sites tonen geen svg).
- Punten van D63: maker en licentie onder het programma, rustige link naar Click Joints, briefgeld 36 x 85 mm, soepel draaien hangt van de printer af, en "Making your box..." over het beeld en op de knop. Op een telefoon blijven die twee staan.
- Maten in de tekst komen uit het gebouwde doosje (GEZIEN, berekend): briefgeld buiten 51 x 90 mm, cadeaukaart 71 x 95 mm. Nergens dat er geprint of getest is, geen prijs.
- Wieltje en omhoog vegen schuiven de pagina; Ctrl plus wieltje zoomt.

## Meten (Umami)
`mazepuzzlebox-klaar` (eerste doosje), `mazepuzzlebox-download` (alleen niveau en maat), `mazepuzzlebox-melding` (eerste foutmelding), `naar-tools-maze-puzzle-box` op `/tools/`. De naam op het doosje gaat niet mee (getoetst).

## Laadgrootte (GEZIEN, gzip)
516 kB: programma 153, rekendeel met letters 139, manifold 229, pagina en stijl de rest. Daarbij komen styles.css en twee letters van de site. Uitgepakt 1,7 MB. GitHub Pages pakt .wasm in (GEZIEN bij een andere Pages-site).

## Lettertypen en licenties
Nunito Black (letters op het doosje) en de sitelettertypen Public Sans en Archivo: alle drie SIL OFL 1.1, meeleveren mag. Bricolage Grotesque uit het programma gaat niet mee. Nunito, manifold-3d (Apache 2.0) en three.js (MIT) staan in `licenses.txt` bij de pagina.

## Niet getest
- Geen echte browser: beeld, 3D, telefoon en de regels van de browser (CSP) zijn niet gezien. Wel in node met een nagemaakte pagina: starten, wachten, cadeaukaart kiezen, naam typen, STL downloaden, meten.
- `npm ci` in stap 1 (ik mocht niets installeren). Rekentijd op een telefoon; op deze volle pc 11 tot 13 s voor het eerste doosje.

## Besloten door de hoofdchat
Verkopen eerst vragen; adres `/tools/maze-puzzle-box/`. Het STL-bestand heet op de site ook `maze-puzzle-box-...`.

## Dunne accenten (in `producten/maze-gift`, `src/shape/stroke.ts` en `text.ts`)
Ja, zelfde fout als bij de naamdraak: bij een hoofdletter van 7 mm zijn Å en ç 0,73 mm, Ả 0,67 en Ẩ 0,63 (berekend), en het hart liep uit in een naald. Nu maakt het programma zo'n naam groter (François, Åsa passen). Kan dat niet, dan weigert het met uitleg en een alternatief. Het hart heeft geen naald meer. Gewone letters in heel lange namen (hoofdletter onder 7 mm) kunnen nog onder 0,8 mm komen; dat was zo en is niet veranderd.
Een git-actie in de gedeelde map zette dit om 04:25 terug. Daarom ligt het ook als `e16-maze-gift/accenten.patch` klaar en stopt `maak.mjs` als het mist.
