# Keuring lithofaanmaker vorm Lamp, 2026-12-09, aparte keurder (Claude)
Wat ik keurde: ongecommitte wijzigingen in dortus, tak webtool-litho-lamp (vanaf origin/webtool-lithophane): tools/lithophane/litho.js (buildLamp, thicknessMap sides), app.js, index.html, tools/index.html. Issue #1257.
Akkoord: nee

Zelf opnieuw gedraaid: test-lamp.mjs plus lamp_check.py (ALLES GOED), rook-lamp.cjs op 1366 en 390 (ALLES GOED, 0 consolefouten, geen zijwaartse scroll), de vier downloads met trimesh (dicht, winding goed, 1 stuk), een eigen Node-check voor de leesrichting en een eigen Chromium-test met een staande telefoonfoto (900 x 1600).

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Volle cilinder van 360 graden, kolom i en kolom cols delen dezelfde punten, dus geen naadrand in het gaas. | Feit (code plus trimesh: watertight, 1 body) | hoog | |
| A2 | Dichte bodem van 2 mm: straal vanuit het midden raakt z=0 en z=2, bovenkant open. | Feit (lamp_check.py, zelf gedraaid) | hoog | |
| A3 | Binnenmaat klopt: 30, 40, 60, 80 mm gemeten als 30.00, 40.00, 60.00, 79.96 mm. Downloads uit de browser ook dicht (60 mm: 66 x 66 x 127.66; 45 mm: 51 x 51 x 96.25). | Feit | hoog | |
| A4 | Foto leest goed van buitenaf: een donker blok linksboven in de foto komt bovenaan, 18 graden rechts van de voorkant (gezien van buiten). Niet gespiegeld, niet ondersteboven. | Feit (eigen Node-check op buildLamp) | hoog | Een echte print met tekst |
| A5 | Staande foto (telefoon, 9:16) bij 60 mm binnenmaat geeft een buis van 336.9 mm hoog; de test "lamp-hoog" (80 mm) geeft 1004.8 mm en telt als goed. Er is geen hoogte-instelling. De tool zegt "Make it smaller, or cut it into parts with the free splitter", maar kleiner kan alleen via de diameter (minimaal 30 mm geeft nog 168 mm hoog, en dan past een theelicht niet meer), en een lamp in stukken knippen is geen echte oplossing. De meeste telefoonfoto's zijn staand. | Feit (eigen Chromium-test, sizehint en verdict gelezen) | hoog | |
| A6 | Ook een vierkante foto geeft al een buis van ongeveer 188 mm hoog bij 60 mm breed: smal en diep. Een LED-theelicht met de knop aan de onderkant zet je dan aan door het lampje eruit te kiepen of met je vingers 12 tot 19 cm diep te reiken. | Vermoeden (rekensom omtrek x hoogte/breedte, niet geprint) | midden | Een buis van 60 x 190 mm in de hand |
| A7 | Alles draait in de browser; geen nieuwe netwerkverzoeken in de diff. | Feit (diff gelezen) | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Tests zijn nieuw (test-lamp.mjs, lamp_check.py, rook-lamp.cjs), niets aangepast om te slagen. Wel: de test lamp-hoog keurt een buis van 1 meter goed; dat is een test die het probleem uit A5 verbergt in plaats van vangt. | Feit | hoog | Tests niet aanpassen om te slagen |
| B2 | Bestanden onder 400 regels (app.js 193, litho.js 185, index.html 209). | Feit | hoog | |
| B3 | Geen persoonsgegevens, nergens AI, geen bewering dat wij printten of dat het werkt. "We check that with trimesh in our own tests" klopt (zelf gezien). | Feit | hoog | Eerlijk |
| B4 | Veiligheidstekst klopt en is voorzichtig: "Most printing plastics soften from the heat of a flame, and an open flame inside plastic is a fire risk", plus "Use an LED tea light inside, never a flame" in het oordeelvak. PLA wordt zacht rond 55 tot 60 graden (algemeen bekend, DERDEN zonder link hier), dus de waarschuwing is terecht. | Feit (tekst), gangbare kennis | hoog | |
| B5 | og:title van de lithofaanpagina zegt nog "flat or curved"; op tools/index.html staat bij de kaart nog het feitje "Flat or curved". Klein, ongelijk met de rest. | Feit | hoog | |
| B6 | Geen cijfers zonder bron op de pagina; maten komen uit de berekening. | Feit | hoog | |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Staande foto geeft een onbruikbaar hoge lamp (A5). Dit is het eerste wat veel mensen proberen. | Een hoogte-invoer voor de lamp (bijv. 60 tot 200 mm, standaard rond 100), en de foto daarop passen: bijsnijden in het midden, of de foto meerdere keren rond laten gaan, of de rest van de omtrek als gewone wand. Toon dan in de hint welk deel van de foto overblijft. | midden |
| C2 | In het standaard 3D-beeld kijk je recht op de plek waar linker- en rechterrand van de foto elkaar raken (in het voorbeeld de bomen van beide randen naast elkaar); het midden van de foto (de zon) zit achter. | Kolom 0 een halve slag draaien (hoek pi + ...) zodat het midden van de foto naar de camera wijst, of de camera aan de andere kant zetten. | klein |
| C3 | Geen houvast voor de maat van een gangbaar LED-theelicht. De FAQ zegt "a few millimeters wider than your LED light" maar noemt geen maat. Een gewoon theelicht is ongeveer 38 mm breed (GOK, gangbare maat, niet gemeten); 30 mm als minimum is smaller dan dat. | Onder het veld: "A standard tea light is about 38 to 40 mm wide; measure yours." (met eigen meting of bron), of een knop "tea light (40 mm)". | klein |
| C4 | Alleen een dichte bodem. Veel mensen zetten een lithofaanbuis óver het lampje heen (open onderkant, lampje makkelijk aan en uit), en itslitho.com biedt "Close bottom" als keuze. | Vinkje "Closed floor" (aan) / open onderkant. | klein |
| C5 | Het spiegelvinkje "to view it from the smooth side" blijft zichtbaar bij Lamp, waar het geen zin heeft. | Verbergen bij Lamp. | klein |
| C6 | Een lamp van 10.8 MB met 216.000 driehoeken is prima voor een slicer, geen probleem. | | |

## Deel C: is het goed genoeg?
Vergeleken met itslitho.com (curl gelukt: vormen Plane, Arc, Vase, Bell, Cylinder, Modern Lamp, Sphere, opties Candle Holder, Close bottom, Lamp Shade Light Holder, Puck Light holder) en 3dp.rocks/lithophane (curl gelukt: o.a. "Solid Cylinder", Heart, Dome). Beelden van die sites heb ik niet naast elkaar gelegd; alleen hun tekst gelezen.
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 7 | Pagina netjes en gelijk op 1366 en 390, de buis ziet er strak uit. Maar itslitho heeft hoogte en open/dichte bodem in te stellen; hier bepaalt de foto de hoogte. https://itslitho.com/ |
| Zou ik het zelf kopen of bekijken op basis van dit? | 6 | Met een liggende foto ja. Met mijn telefoonfoto krijg ik 34 cm hoog en kan ik niets. |
| Zou Thijs er trots op zijn? | 7 | Techniek goed (dicht, maat exact, leesrichting goed), maar de eerste echte foto loopt vast. |

## Moet (blokkeert akkoord)
1. Hoogte van de lamp los van de foto instelbaar (of een andere oplossing), zodat een staande telefoonfoto bij een gewone binnenmaat een printbare lamp onder 256 mm geeft. Pas dan de test lamp-hoog aan zodat hij een te hoge lamp juist afkeurt, en laat de "big"-tekst bij Lamp niet naar de splitter verwijzen.

## Kan (mag later)
1. Midden van de foto naar de camera draaien in het 3D-beeld (C2).
2. Maat van een gangbaar LED-theelicht noemen onder het veld (C3), met bron of eigen meting.
3. Keuze open onderkant (C4).
4. Spiegelvinkje verbergen bij Lamp (C5).
5. og:title en het kaartfeitje "Flat or curved" op tools/index.html bijwerken (B5).

## Nakeuring (2026-12-09, zelfde keurder)
Wat ik keurde: nieuwe ongecommitte diff in dortus, tak webtool-litho-lamp. Alleen Moet 1 plus de meegenomen Kan-punten.
Akkoord: ja

| # | Bevinding | Feit of vermoeden | Zekerheid |
|---|---|---|---|
| N1 | Moet 1 opgelost. Bij Lamp is er een veld Height (mm), 30 tot 250, standaard 100. Het rooster krijgt de vorm omtrek x hoogte en de foto wordt in het midden bijgesneden (cover). Een staande foto (900 x 1600, zelf gemaakt) geeft in Chromium 66 x 66 x 99.8 mm, "ready for your slicer", op 1366 en 390. | Feit (rook-lamp.cjs zelf gedraaid) | hoog |
| N2 | Grootste mogelijke lamp: 150 mm binnen, 250 mm hoog, gemeten 154.8 x 154.8 x 250.02 (bij 2.4 dik). Met 10 mm dik 170 x 170 x 250, dus nooit boven 256 mm. Daarmee is de splitter-tekst bij Lamp nooit zichtbaar. | Feit (test plus rekensom) | hoog |
| N3 | test-lamp.mjs keurt nu af als de hoogte niet de gekozen hoogte is of de lamp boven 256 mm komt; lamp-hoog is 150 x 250. Alle vier lampen dicht, winding goed, binnenmaat 30.00, 40.00, 60.00, 150.00 mm, vloer z=0 en z=2. De zes browserdownloads (ook de staande foto) dicht, één stuk. | Feit (zelf gedraaid) | hoog |
| N4 | Leesrichting na de draai nog goed: een blok in het midden van de foto zit bovenaan recht voor (y=-22.8), een blok links van het midden zit links gezien van voren. Niet gespiegeld, niet ondersteboven. Naad achter. In het 3D-beeld zie je nu het midden (heuvels), niet meer de bomen van beide randen. | Feit (eigen Node-check, schermafdruk bekeken) | hoog |
| N5 | Spiegelvinkje weg bij Lamp (gezien op beide schermafdrukken), og:title en kaartfeitje "Flat, curved or lamp" bijgewerkt, hint zegt "cropped in the middle to fit; its edges meet at the back". Het voorbeeld met licht erachter toont het bijgesneden stuk, dus wat je ziet is wat er op de lamp komt. | Feit | hoog |
| N6 | 0 consolefouten, geen zijwaartse scroll op 390. Pagina ziet er op 1366 en 390 netjes uit. | Feit | hoog |

Nog open (Kan, blokkeert niet): maat van een gangbaar LED-theelicht onder het veld (met bron of eigen meting), keuze open onderkant.

Deel C opnieuw: 8 / 8 / 8. Techniek klopt en een gewone telefoonfoto geeft nu een lamp die je kunt printen. Wat itslitho nog extra heeft (open onderkant, houders voor lampjes) mag later.

Akkoord: ja
