# Keuring lithofaanmaker, 2026-12-09, aparte keurder (Claude)
Wat ik keurde: tak webtool-lithophane van dortus, nog niet gecommit: tools/lithophane/ (index.html, app.js, litho.js), nieuwe kaart in tools/index.html, regel in sitemap.xml. Opdracht: issue #1253. Lokaal op http://localhost:8765/tools/lithophane/.
Akkoord: ja (na nakeuring, zie onderaan; eerste keuring was nee)

Wat ik zelf deed: test-litho.mjs en rook.cjs opnieuw gedraaid (beide ALLES GOED, 0 consolefouten, 0 zijwaarts scrollen op 1366 en 390). Alle vier downloads met trimesh nagekeken. Eigen playwright-test met een staande foto (1200 x 1600, zoals van een telefoon), een heel hoge foto (1000 x 4000) en een nepbestand. Schermafdrukken bekeken op 1366 en 390, naast tools/mirror/ gelegd.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Download is dicht: alle vier STL's (vlak en boog, 1366 en 390) zijn waterdicht, winding klopt, is_volume, één stuk, geen platte driehoeken. | Feit (GEZIEN, trimesh) | hoog | |
| A2 | Maten kloppen: vlak 100 x 66,67 x 3,00 mm; boog 120 graden: 87,9 x 26,9 x 66,7 mm, binnenstraal 47,7 mm (100 / 2,094). Ligt op z = 0. | Feit (GEZIEN) | hoog | |
| A3 | Donker is dik: in de vlakke download zijn de bomen 2,77 mm, de zon 0,83 mm, de rand 3,00 mm. Klopt met dun 0,8 en dik 3. | Feit (GEZIEN, trimesh) | hoog | |
| A4 | **Helderheid en contrast ontbreken.** Het issue vraagt ze letterlijk ("helderheid en contrast"); er is geen schuif of veld voor. Een te donkere of vlakke telefoonfoto geeft zo een lithofaan zonder detail, en de gebruiker kan er niets aan doen. | Feit (code en pagina) | hoog | Twee velden of schuiven die de grijswaarden aanpassen, met het lichtvoorbeeld mee |
| A5 | **Raster is alleen in de breedte begrensd, niet in de hoogte.** Issue: "Raster begrensd zodat de download klein blijft." Een gewone staande telefoonfoto op 100 mm geeft al 430.120 driehoeken, 21,5 MB. Een hoge foto (1:4) geeft 1.285.576 driehoeken, 64,3 MB, en de pagina hangt 7,5 s. Bij breedte 400 wordt het paneel 400 x 1600 mm, en toch staat er groen "Closed STL, ready for your slicer". | Feit (GEZIEN, eigen test) | hoog | Begrens de langste zijde (bijv. 400 punten) en waarschuw (de klasse sc-verdict.is-big staat al klaar maar wordt niet gebruikt) als het paneel groter is dan een gewoon bed |
| A6 | Vorm vlak of boog, breedte, dun en dik, rand, spiegelen: allemaal aanwezig en werken. Nepbestand geeft een nette foutmelding; dik kleiner dan dun zet de knop uit. | Feit (GEZIEN) | hoog | |
| A7 | "Voorbeeld in 3D met licht erachter": het 3D-beeld is een wit reliëf met licht van voren, het licht-erachter-beeld is een los 2D-plaatje. Samen dekt het de belofte, het 2D-plaatje is goed en eerlijk ondertiteld ("an estimate on screen"). | Feit | hoog | |
| A8 | Links: Click Cuts met utm_source=lithotool, knipper intern. Klopt met het issue. | Feit | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Alles in de browser: geen enkele POST of ander niet-GET-verzoek tijdens laden, foto inladen en downloaden. | Feit (GEZIEN, playwright) | hoog | niets geüpload |
| B2 | Geen "we printed", geen "clicks", geen AI, geen "not print tested". Drukadvies (wit filament, 100% vulling) is algemeen advies, geen bewering dat wij printten. "We check that with trimesh in our own tests" is waar. | Feit | hoog | eerlijk |
| B3 | Geen persoonsgegevens. Voorbeeldplaatje wordt op een canvas getekend, geen beeld van derden, geen AI-beeld. | Feit | hoog | regel 2 en 5 |
| B4 | Bestanden 196, 175 en 137 regels; rekenwerk los in litho.js en zo door Node getest. CSP-hash klopt met de importmap (zelf nagerekend). Zelfde three@0.170.0 en opbouw als mirror. | Feit | hoog | onder 400 regels |
| B5 | Tests zijn niet aangepast om te slagen; test-litho.mjs test alleen tot 400 x 267, dus de te grote hoogte (A5) valt erbuiten. | Feit | midden | |
| B6 | Kaart en sitemapregel netjes, umami-events in dezelfde stijl als de andere kaarten. | Feit | hoog | |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Het licht-erachter-plaatje is het mooiste deel en laat meteen zien wat je krijgt. | Zet het bovenaan of naast het 3D-beeld, het 3D-reliëf zegt een leek weinig | klein |
| C2 | Het 3D-reliëf van het voorbeeld leest als een lijntekening (vlakke kleurvlakken geven alleen randjes). | Voorbeeld met zachte overgangen, of 3D-beeld met licht van achteren (zoals ItsLitho) | midden |
| C3 | Geen bijsnijden: een staande foto wordt een hoog paneel, iemand die een vierkant of liggend lampje wil moet eerst zelf knippen. | Verhouding kiezen (vrij, 1:1, 4:3) | midden |
| C4 | Grote foto's laten de pagina seconden hangen zonder teken van leven. | Na het begrenzen (A5) vanzelf minder; anders een "Building..." die echt zichtbaar is voor het rekenen begint | klein |
| C5 | Alleen vlak en boog; bekende gratis makers hebben ook cilinder, hart en lampenkap. Voor een eerste versie prima. | Later volle cilinder (360) voor een theelichtje | midden |
| C6 | Geen hint dat je het 3D-beeld kunt draaien. | "Drag to turn" klein in het beeld, zoals bij andere tools | klein |

## Deel C: is het goed genoeg?
| Vraag | Cijfer | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste? | 7 | Strak, zelfde stijl als mirror, werkt goed op 390. Naast ItsLitho (https://itslitho.com) en 3dp.rocks (https://3dp.rocks/lithophane/) mist het helderheid/contrast en bijsnijden, en het 3D-beeld toont geen licht erachter. |
| Zou ik het zelf gebruiken op basis van dit? | 7 | Voor een nette foto ja, schone dichte STL en niets geüpload. Met een gewone donkere telefoonfoto loop ik vast: niets om bij te stellen, en ik krijg 21,5 MB voor 10 x 13 cm. |
| Zou Thijs er trots op zijn? | 7 | De techniek is degelijk (dicht, maten exact, eerlijke tekst). Met A4 en A5 opgelost wordt dit een 8. |

Cijfers onder 8, dus Akkoord: nee.

## Moet (blokkeert akkoord)
1. **Helderheid en contrast toevoegen** (A4), zoals het issue belooft, met het lichtvoorbeeld en 3D-beeld die meelopen.
2. **Raster ook in de hoogte begrenzen** (A5): langste zijde hooguit ongeveer 400 punten, zodat een staande of hoge foto geen 21 tot 64 MB wordt en de pagina niet hangt. Geef een waarschuwing (is-big) in plaats van groen "ready for your slicer" als het paneel boven een gewoon bed uitkomt (bijv. meer dan 250 mm), met een verwijzing naar de knipper. Voeg een test toe met een hoge foto.

## Kan (mag later)
- Lichtvoorbeeld hoger op de pagina (C1), voorbeeldplaatje met zachte overgangen (C2).
- Bijsnijden of verhouding kiezen (C3), volle cilinder (C5), draaihint in het 3D-beeld (C6).

## Nakeuring (alleen de twee Moet-punten), 2026-12-09
Akkoord: ja

Wat ik zelf deed: code van gridFor, adjust en update gelezen; mijn eigen testfoto's (1200 x 1600, 1000 x 4000, op 100 en 400 mm) opnieuw door de pagina gehaald met playwright op 1366 en 390; downloads met trimesh nagekeken; test-litho.mjs opnieuw gedraaid (ALLES GOED); schermafdrukken bekeken (eigen formulier op 390, en litho-1366-tall.png van de bouwer).

| Moet | Uitslag | Bewijs (GEZIEN) |
|---|---|---|
| 1. Helderheid en contrast | Opgelost | Stap "4. Picture" met twee schuifjes en Reset, ook op 390 netjes. Lichtvoorbeeld van de staande foto: gemiddeld 65 en spreiding 57; brightness 0,5 geeft 129 / 94; contrast 2,5 erbij geeft 125 / 114; Reset geeft weer 65 / 57 en zet de getallen terug op 0 en 1.0. De download met die instellingen is dicht, 100 x 133,4 x 3 mm, dunste plek nog 0,8 mm (dun en dik blijven dus gelden). |
| 2. Raster ook in de hoogte begrensd, waarschuwing bij groot | Opgelost | Staande foto op 100 mm: 242.788 driehoeken, 12,1 MB (was 21,5 MB), klaar in ongeveer 1 s. Hoge foto: 82.792 driehoeken, 4,1 MB (was 64,3 MB en 7,5 s hangen), klaar in 1,3 tot 1,7 s. Op 400 mm breed: rood "Closed STL, but big", noemt de maat, knop "Split it to fit your bed" naar /tools/split/ zichtbaar; onder 256 mm groen en geen knop. Alle downloads dicht (trimesh: waterdicht, volume). Geen zijwaarts scrollen, geen consolefouten, geen verzoeken naar buiten behalve gewone GET's. |

Deel C opnieuw: met deze twee punten opgelost geef ik 8 / 8 / 8. Een donkere telefoonfoto kun je nu zelf bijstellen, en een gekke maat geeft een eerlijke waarschuwing in plaats van een bestand van 64 MB.

Kan (mag later, blokkeert niet):
- Een hoge foto op 100 mm wordt 399 mm hoog in plaats van 400 (het raster wordt op 400 punten afgekapt, verhouding 0,25 procent scheef). Niet te zien, wel netjes om recht te zetten.
- De grens van 256 mm is groter dan sommige bedden (bijv. 220 of 250 mm). De tekst "bigger than most printer beds" is een GOK; liever "bigger than many printer beds", of de bedmaat laten kiezen.
- De knop naar de knipper staat onder het lichtvoorbeeld, ver van het rode oordeel; direct onder het oordeel valt hij meer op.
- De eerdere Kan-punten (lichtvoorbeeld hoger, bijsnijden, cilinder, draaihint) blijven staan.
