# Keuring schroefdraadmaker, 2026-12-08, keurder in de run
Wat ik keurde: tak webtool-thread van dortus, commit 39bc08c (tools/thread/index.html, app.js, thread.js, kaart in tools/index.html, regel in sitemap.xml), issue #1245. Ik las alle code, draaide draai.mjs en controle.py van de bouwer (beide ALLES GOED), draaide eigen proeven in Node met manifold-3d (randgevallen, lange draad voor M20 tot M30, aantal delen per bout over veel lengtes) en bekeek de schermafdrukken 1366 en 390.
Akkoord: nee

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen |
|---|---|---|---|---|
| 1 | ISO-maten in SIZES kloppen: grove spoed M3 0,5 tot M30 3,5; sleutelwijdte ISO (5,5 / 7 / 8 / 10 / 13 / 16 / 18 / 24 / 30 / 36 / 46); moerhoogte ISO 4032 max (2,4 tot 25,6); kophoogte ISO 4017 nominaal (2 tot 18,7). | Feit (eigen kennis van de normen) | hoog | normblad naast de tabel |
| 2 | Draadvorm klopt met het ISO-basisprofiel: kerndiameter d min 1,0825 P, top P/8, bodem P/4, flank 5P/16 axiaal, dus 60 graden. Gemeten buiten 7,975 en kern 6,569 bij M8 (verschil met theorie onder 0,08 mm). | Feit | hoog | controle.py, eigen narekening |
| 3 | Rechtsdraaiend: de top draait +90 graden per kwart spoed omhoog, dat is een rechtse helix. | Feit | hoog | controle.py (draai=+90gr bij alle maten) |
| 4 | **Moer pakt niet bij kleine maten.** De speling verschuift het hele profiel naar buiten. Is de speling groter dan de draaddiepte (0,54 x P: M3 0,27 mm, M4 0,38, M5 0,43), dan is de kerndiameter van de moer groter dan de bout en zit er geen draad meer in contact. Met de standaard 0,20 maakt de fit-test voor M3 als derde moer 0,30 mm: die schuift er zonder draad overheen. Ook "jouw speling" 0,20 laat bij M3 maar 0,07 mm draad over. De pagina noemt 0,20 voor elke maat "a good place to start". | Feit (rekensom; controle van de bouwer raakt bij M3 maar 0,02 mm3) | hoog | M3, speling 0,2: moer 3 van de fit-test over de bout schuiven in Node, overlap blijft 0 bij elke draaihoek |
| 5 | **Draadstang soms in twee losse delen.** De bovenste afschuining komt als apart lichaam uit het STL bij M5 x 20, M16 x 20, M8 x 77, M16 x 150 en eigen 40 x 3 x 60 (tak "none"). De delen raken elkaar precies op een vlak (cilinder eindigt op length min ch, kegel begint daar). De bouwertest keek alleen M8 x 40 stang na. | Feit (manifold decompose geeft 2 delen) | hoog | k4.mjs: `bolt(...).decompose().length` |
| 6 | Korte draadstang bij grote maat geeft een lege bout: M30 stang 4 mm en eigen 60 x 6 stang 4 mm geven InvalidConstruction (hoogte cilinder negatief). De pagina meldt "Done." en levert een STL met 0 driehoeken. | Feit | hoog | zelfde proef, status van de bout |
| 7 | Moer op bout, lange draad: M20 x 40, M30 x 60, eigen 40 x 3 x 60 geven 0 mm3 overlap, en de verdraaide controle raakt wel (201 tot 916 mm3). In de bouwertest werden M20, M24, M30, M40x3 en M6x4 niet echt nagekeken (lengte korter dan moer plus 2 spoed, dus overgeslagen, overlap stond op 0 als beginwaarde). | Feit | hoog | eigen proef k.mjs |
| 8 | Speling 0 geeft 0,69 mm3 overlap tussen moer en bout (M8). Logisch bij nul, maar een geprinte moer met speling 0 gaat er nooit op. | Feit | hoog | eigen proef |
| 9 | Eigen maat d 3, spoed 0,75, speling 1: wand tussen draad en zeskant 0,25 mm en de afschuining eet de onderkant van de moer weg (moer begint op z 0,07). Randgeval binnen de grenzen. | Feit | hoog | eigen proef |
| 10 | Rare invoer wordt netjes begrensd (tekst als lengte, negatieve speling, spoed boven d/4). | Feit | hoog | eigen proef |
| 11 | Alles in de browser, niets geüpload: alleen manifold en three van jsdelivr, CSP staat dicht. | Feit | hoog | code |

## Deel B: houdt het zich aan onze regels?
- Bestanden: 169, 148 en 172 regels, ruim onder 400. Goed.
- Geen persoonsgegevens; check.py: OK.
- Eerlijk: nergens "we printed", "fits" of "clicks"; geen AI; "Every printer is different: print the fit test first" is eerlijk. Wel te stellig: "0.20 mm is a good place to start" geldt niet voor M3 en M4 (zie A4), en "nuts 0.1 mm tighter and looser" klopt niet bij speling onder 0,1 (dan +0,1 en +0,2; de tabel toont het wel goed).
- Link naar Click Cuts met eigen utm_source (tool-thread op de pagina, tool-thread-zip in de README), zelfde vorm als pins. Goed.
- Geen gedachtestreepjes in de bestanden. Pagina Engels. Goed.

## Deel C: zou een gebruiker het fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Fit-test met drie moeren op een strip met 1/2/3 puntjes is een echte plus; de meeste gratis draadmakers (OpenSCAD threads-bibliotheken, Customizer-bouten, parametrische modellen op MakerWorld) geven alleen bout en moer. | houden | geen |
| 2 | Opbouw en tekst helder, op 390 breed niets buiten beeld, tabel en bestanden goed leesbaar. | houden | geen |
| 3 | Speling is radiaal; de werkelijke spleet op de flank is maar de helft (c x sin 30). Wie van andere tools komt, denkt misschien in flankspeling. | één zin: "radial, the gap on the flanks is about half" | klein |
| 4 | Draadgat-vorm is precies even lang als de draad, zonder extra lengte of afschuining. Bij aftrekken in CAD krijg je dan een dun vlies of samenvallende vlakken aan de rand. | een spoed extra aan beide kanten of een optie | klein |
| 5 | Wie een DIN-sleutel heeft: M10 en M12 waren onder DIN 934 17 en 19 mm, hier ISO 16 en 18. | "ISO hex sizes" in de tekst noemen | klein |
| 6 | STL's zijn groot (M8 bout 2,4 MB). Werkt, maar zip van 7 MB voor M8. | later minder punten per slag | middel |
| 7 | Bij M3 tot M5 een kleinere speling voorstellen in de hint (bijv. 0,10 tot 0,15). | hint per maat | klein |

## Moet (blokkeert akkoord) / Kan (mag later)
**Moet**
1. Moer zonder draadcontact (A4): begrens de speling per maat onder de draaddiepte (bijv. hooguit de helft van 0,54 x P) of geef een duidelijke melding, en laat de fit-test bij kleine spoed geen moer maken die niet pakt (stappen kleiner maken, bijv. 0,05 bij spoed onder 1). Pas de zin "0.20 mm is a good place to start" aan voor kleine maten.
2. Draadstang in twee delen (A5): laat de cilinder en de bovenste kegel een klein stukje overlappen (zoals 0,01 mm), en voeg in controle.py meerdere stangmaten toe (minstens M5 x 20 en M16 x 20) zodat dit gevangen wordt.

**Kan**
- Lege stang bij grote maat en korte lengte (A6): minimale lengte voor een stang 2 x afschuining plus een spoed, of de afschuining verkleinen.
- Hinttekst "0.1 tighter and looser" kloppend maken bij speling onder 0,1.
- Minimale speling 0,05 in plaats van 0 (A8).
- Wanddikte bewaken bij eigen maat met grote speling (A9).
- Bouwertest: overlap ook nakijken voor M20 tot M30 (langere draad kiezen), niet stil overslaan.
- Deel C punten 3 tot 7.

## Nakeuring, commit d3e4e25
Nakeuring: akkoord ja

Wat ik nakeek: alleen de twee moet-punten, en of de fix iets anders stuk maakt. Ik las de diff, draaide draai.mjs en controle.py opnieuw (beide ALLES GOED, overlap nu ook echt nagekeken voor M24 x 40 en M30 x 45) en draaide eigen proeven.
| # | Bevinding | Feit of vermoeden | Zekerheid |
|---|---|---|---|
| 1 | Moet 1 opgelost: de speling wordt begrensd op de helft van de draaddiepte (M3 0,13, M4 0,18, M5 0,21, M6 0,27, M8 0,33). Bij elke maat en elke gevraagde speling (0 tot 1) blijven alle drie fit-test-moeren tussen 0 en die grens, en jouw speling zit er altijd in. Bij M3 blijft 0,14 mm draad over. De status meldt het verlagen helder, de hint toont grens en stap (schermafdruk M3 op 390 gezien). | Feit | hoog |
| 2 | Moet 2 opgelost: 0 van 114 bouten en stangen in twee delen (alle ISO-maten, kop en stang, lengtes 4/20/53/101, zes eigen maten tot 60 x 6), elk in een eigen Node-proces. controle.py checkt nu delen=1 voor elke bout en stang. | Feit | hoog |
| 3 | Niets nieuws stuk: geen lege STL meer (minimale lengte 3 spoed, M30 stang wordt 11 mm). Bestanden onder 400 regels, geen gedachtestreepjes, check.py OK. | Feit | hoog |

Kan (nieuw, mag later):
- M6 met 0,20: de stap is 0,09 en jouw speling komt aan de ruime kant (0,02 / 0,11 / 0,20), terwijl 0,29 net boven de grens van 0,27 ligt. Beter: de bovenste moer op de grens zetten (0,02 is erg nauw).
- De hint met grens en stap ververst pas na "Make thread", niet al bij het kiezen van een andere maat.
