# Keuring Maze Gift (E5), 24 dec, 01:50 NL, D63
Gekeurd: `producten/maze-gift` (werkmap) en de tekst in de proefbouw van 00:07. **Akkoord: nee. Cijfer 7.** De vorm is goed, de pagina nog niet. Na punt 1 tot 6 en een blik in een echte browser: verwacht 8 (GOK). Beeld is niet bekeken, alleen code.

## Gemeten (GEZIEN, zelf in node; berekend, niets geprint)
- 16 doosjes. Netjes geweigerd: 21 tekens, 🎁, さ, م en NaN. Goed: 20 tekens, Zoë Łukasz Åsa, Nguyễn, lege naam, kleinste en grootste maat, alle drie de moeilijkheden, nummer 4321 en 9999. -5 en 1e9 worden stil de grens; op de pagina kan dat niet, daar zijn het schuiven.
- Drie STL's nagemeten met eigen code: 0 foute randen, 2 losse delen. Wand doos dunst 1,38 mm, deksel 2,40 mm, 1,60 onder de boodschap (alleen letterranden dunner; bij 20 tekens op de kleinste doos ligt 1,6% onder 0,8 mm). Pen tot gleuf: 0,400 bij 0,4 en 0,300 bij 0,3 gevraagd (twee doosjes op 0,4, een op 0,3).
- Schuine kanten in de gleuf hangen 59 graden uit het lood, 18 cm2 bij de standaarddoos. Boven de vuistregel van 45, dus een slicer kan er steun in zetten. De pagina zwijgt daarover.
- Rekentijd standaarddoos: 0,8 tot 2,3 s processor, op deze volle pc 10 tot 19 s op de klok.
- Andere ruimte, maat of hoogte geeft een ander doolhof (20 kolommen bij 0,4, 19 bij 0,5). Wie na een klemmend deksel alleen het deksel opnieuw print, heeft delen die niet passen.

## Maten
- Cadeaukaart klopt: 85,60 x 53,98 mm (ISO 7810), past in 56 x 90 met ongeveer 1 mm ruimte aan elke kant. Niet met kartonnen hoes. 54 breed is te krap en dat ziet de pagina zelf.
- Dollar klopt: 156 x 66,3 mm. Euro nu: tot 77 mm hoog, past in 80. **Fout:** oude 100 en 200 euro zijn 82 mm (Wikipedia, DERDEN) en blijven geldig, die passen niet. Zet briefgeld op hoogte 85 en pas de uitleg bij `ROLL` in contents.ts aan.

## Moet
1. **Wachten is onzichtbaar.** Na elke wijziging wordt de knop alleen grijs en blijft het oude doosje staan. Knop tijdens rekenen: `Making your box...`, ook voorgelezen (role="status").
2. **Doolhof raakt kwijt.** Iedereen begint met nummer 1, en wie het nummer niet noteert, is de weg kwijt. Begin met een willekeurig nummer en zet alles in de naam: `maze-gift-emma-4321-hard-36x80-gap04.stl`.
3. **Eerlijk over passen**, onder de knop: `We check every file by computer: closed walls, and room for the pin all the way. How easily the lid turns depends on your printer, so print it a few days early and try it before you wrap it.`
4. Bij de schuif, label `Space between box and lid`: `Lid too tight? Choose more space and print both parts again. The maze changes with it.`
5. **Stappen** vervangen door: `1. Print both parts the way they lie in the file. The slopes in the maze are drawn to print without supports, and supports in there are hard to get out.` `2. Put the gift in. Roll cash up from the short side, so the roll stands as tall as the note's short side.` `3. Close it through the maze: hold the name above the opening in the rim and follow the blue line down. Slide the bar under the preview from right to left to see each turn.`
6. Briefgeld naar hoogte 85.

## Kan
- Onder de kop: `Type a name, download one file and print it. The maze is hidden under the lid, so they have to feel their way out.` Nu staat nergens dat je blind zoekt, en dat is juist de grap.
- `Rolled cash` wordt `Cash`; `Maze` wordt `How hard is the maze?`; `Size and fit` wordt `Change the size or fit`; `Colors in the preview` wordt `Preview colors (your filament decides the real ones)`.
- Nummerhint: `Keep this number. Enter it here with the same level, size and space, and the preview shows the way out.`
- Afkeurzinnen: `We checked this box and` wordt `Our computer check found that`, met daarna `the lid would get stuck` of `the shape has a fault`. "Checked" alleen klinkt als een proefprint.
- Nergens staat van wie de pagina is, of je de prints mag verkopen, en een link naar Click Joints. Zonder link levert bezoek niets op (E16).

## Tegen me.uk/puzzlebox (GEZIEN, curl)
Wij winnen: 3D-beeld met de route, 3 keuzes in plaats van rond 40 velden met namen als `m` en `X`, en cadeaumaten. Zij winnen: 2 tot 6 delen, doolhof binnenin, 2 nokken (wij 1 pen), een klikrand bij dicht, en jaren aan echte prints. Hun ruimte is ook 0,4 mm. **Zwakste plek: geen enkele print met onze ene pen**; breekt die, dan is het slot weg. Volgens ons register staat er ook een gratis versie op MakerWorld (niet nagekeken).

## Toegankelijkheid en telefoon (uit de code, niet gezien)
- Goed: echte labels, knoppen van 44 px, zichtbare focus, beweging uit als de gebruiker dat wil, foutmelding wordt voorgelezen. Tekstcontrast 6,3 of hoger.
- Rand van velden en keuzes 1,49 op wit, 3 is nodig: `--line` donkerder, bijvoorbeeld #94828f. De schuif onder het beeld leest "0 tot 1000" voor: geef aria-valuetext `40% open`. Doolhofnummer-fout wordt niet voorgelezen: hint koppelen en role="status".
- Telefoon: beeld 46% van de hoogte en de knopbalk blijven staan, dus op 667 px blijft rond 280 px over; met toetsenbord open bijna niets (GOK). Laat het beeld los zodra een tekstveld actief is. Op 320 px lopen de drie keuzes bij "What goes inside" vermoedelijk over de rand (GOK).
- Proefbouw is ouder dan `travel.ts` (00:10). Opnieuw bouwen voor plaatsing.
