# Keuring E16, pagina Maze Gift, do 24 dec, 03:17 NL, D66
Gekeurd: de gebouwde site van 02:44, de patch, `pagina.html`, `maak.mjs`, de bron van het programma en de schermfoto van 02:57.
**Akkoord: ja, zodra moet 1 tot 4 klaar zijn. Cijfer 8.** Na wijziging geen nieuwe keuring nodig als de teksten letterlijk zijn overgenomen.

## Moet (alles in `e16-maze-gift/pagina.html`, tenzij anders staat)
1. **Stap 2 klopt niet met het scherm.** Het doosje opent na de start vanzelf, dus op de knop staat dan "Close the box" (GEZIEN, computer en telefoon). Vervang de hele regel door:
   `<li>Watch the lid find its way in the preview. Drag the bar under it to go through the maze yourself.</li>`
2. **Licentie zegt niet wat niet mag.** Onder het programma staat niets over verkopen, en het antwoord op "Can I sell" zegt geen ja of nee.
   - Onder het programma: `Print as many boxes as you like for yourself and as gifts. Want to sell them? <a href="/support.html">Write to us</a> first.`
   - Antwoord: `Not without asking us first. For yourself and as gifts you can print as many as you like. If you want to sell them, <a href="/support.html">write to us</a>.`
   - Antwoord bij "Is it free?": `Yes, for yourself and for gifts. There is no account and no watermark.`
3. **Adres wisselen voor plaatsing: `/tools/maze-puzzle-box/`.** Google vult "maze puzzle box generator" aan (GEZIEN door E7), de titel begint er al mee, en `/tools/hinge-box/` heet ook naar het ding zelf. Het effect op de plek in Google is klein (GOK), maar nu kost het niets en later een doorverwijzing. In de map `e16-maze-gift`:
   `sed -i 's#tools/maze-gift#tools/maze-puzzle-box#g' pagina.html maak.mjs kijk.mjs main.ts`
   Op een kopie van de eerste drie nagespeeld: canonical, og:url, deelbeeld, kaart, sitemap en llms.txt gaan mee, de meetnamen blijven gelijk en `maak.mjs` is nog geldige code. Niet helemaal gebouwd.
4. **Opnieuw bouwen en een keer kijken op 320 en 390 breed bij 667 hoog, ook met een tekstveld actief.** De telefoonfoto is 1700 hoog en zegt daar dus niets over. De regel "Live" uit de oude bouw niet gebruiken: de site is nu 6071a4a, dus die push wordt geweigerd.

## De zes punten van D63: alle zes opgelost (GEZIEN in de code; de bouw komt uit dezelfde bron)
1 wachten staat op de knop, over het beeld en in role="status". 2 willekeurig nummer bij de start, en naam, nummer, niveau, maat en ruimte in de bestandsnaam. 3 eerlijke zin onder de knop, op de telefoon in het formulier. 4 uitleg bij de schuif voor de ruimte. 5 de drie nieuwe stappen. 6 briefgeld 36 x 85. Een oud doosje kan niet onder een nieuwe naam gedownload worden: de knop wacht en de rekenaar gooit verouderde uitslagen weg.

## Klopt
- **Maten** zelf nagerekend uit `size.ts`: briefgeld binnen 36 x 85, buiten 51 x 90; cadeaukaart 56 x 90, buiten 71 x 95. Op het bed 110 x 51 en 150 x 71 past daarbij. Schuiven gaan tot 40 mm hoog en per 0,05 mm, zoals de tekst zegt. Euro 77 en 82, dollar 66: goed.
- **Vragen:** alle zeven in de gestructureerde gegevens zijn gelijk aan de zichtbare tekst. Na moet 2 regelt het script dat weer zelf.
- **Patch** past op 6071a4a (na 35c0bd9), nagespeeld in een eigen kopie. Alle links die ik opende geven 200, een canonical, een h1, een regel in de sitemap.
- **Beveiliging en meten:** strenger dan de hinge box (geen jsdelivr), rekendeel en wasm zijn eigen bestanden, zelfde meetscript en site-id. De naam gaat niet mee met de download. Dat er een doosje op de foto staat, laat zien dat het in een echte browser start.
- **Taal:** gewoon Engels, nergens een belofte dat het soepel draait of geprint is.

## Kan
- Steunzin is krom ("sloped for that"). Vervang vanaf "The sides": `The grooves have sloped sides, drawn to print without supports. They lean further than 45 degrees, so your slicer may still suggest them.`
- Wie via Google komt, ziet boven de vouw nergens "puzzle box". Regel boven de kop: `Free maze puzzle box generator &middot; no account`
- Click Joints staat pas onder de zeven vragen. Begin de regel onder het programma met: `Made by <a href="/">Dortus</a>. We also make <a href="/click-joints/" data-umami-event="naar-click-joints" data-umami-event-pagina="tools-maze-gift" data-umami-event-plek="onder-programma">Click Joints</a>, a Blender add-on for figures you can pose.`
- `Rolled cash` wordt `Cash, rolled up` (de knop heet Cash). `This can take a few seconds on a phone.` wordt `This can take a little while on a phone.` (niet gemeten, op een volle pc 11 tot 13 s).
- **Voor E5:** na plaatsing het doolhof nooit meer anders laten uitrekenen, anders wijst een oud nummer de verkeerde weg. En E4 vond in de naamdraak te dunne accenten (Å, Ů); of dat hier ook speelt is niet gemeten.

## Cijfers
Uiterlijk 8, zelf gebruiken 8, trots 8. Beeld van me.uk/puzzlebox niet ernaast gelegd, alleen de beschrijving van D63 en E7. Niet bekeken: "On the printer", foutmelding, open maatdeel.
