# Keuring TikTok "Joints you can print? Part 3" (badeend), 9 dec 2026, aparte keurder
Wat ik keurde: groei/tiktok/joints-3/film-stil.mp4, eerste-beeld.png, LEESMIJ.md, BRON.md, toon.mjs (alleen om de draai na te gaan), met Part 2 (../joints-2/) ernaast
Akkoord: ja, voor de film. Plaatsen pas na de blinde test van het eerste beeld (set groei-tiktok-joints-3.json staat klaar, uitslag is er nog niet).

Hoe ik keek: ffprobe; elke seconde een beeld (raster 6x3); 6 beelden per seconde van 0 tot 1,6 s; 4 per seconde van 1,5 tot 5 s en van 5 tot 7,5 s (klik); 2 per seconde van 9 tot 14 s (snede); losse beelden op 9,4 en 12,4 s op groter formaat; eerste beeld naast dat van Part 2. Meetlink met curl. gewricht.js en toon.mjs gelezen voor de draai en de knik.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | 1080x1920, 30 bps, 538 beelden, 17,9 s, alleen video (stil). | Feit (ffprobe) | hoog | |
| 2 | Hook "Can your print turn its head?" met PART 3 staat vanaf beeld 1 tot ongeveer 1,5 s, en de kop draait al vanaf het eerste beeld. Witte letters met donkere rand, geen geel vlak: duidelijk anders dan Part 1 en 2. | Feit (beelden 0 tot 1,6 s, eerste beeld naast Part 2) | hoog | |
| 3 | Draaien klopt. De kom wordt als kegel rond de as weggesneden (gewricht.js regel 5 en 124 tot 131), bal en kom zijn rond, dus de kop kan om de as van de kom draaien zonder te raken. In toon.mjs draait de kop om de Z-as van het model (de as van de snede, Across Z), binnen de 10 graden gekantelde groep, dus echt om de as van de kom en niet om de schuine beeldas. | Feit (code) | hoog | |
| 4 | Knikken binnen de 30 graden: eendstuk hooguit 18 graden (rotation.x, met volgorde ZXY blijft de hoek tot de as gelijk aan de knik), snede hooguit 25 graden. Op 12,4 s raakt de kop het lijf niet. | Feit (code en beeld 12,4 s) | hoog | |
| 5 | Klik op de hals: muis beweegt, het snijvlak volgt (eerst 59,0 mm, dan 74,2 mm), daarna ingezoomd op Make joint met de muis op de knop, daarna de twee delen met de uitslag van de tool. Echte opname van de tool. | Feit (beelden 5 tot 7,5 s) | hoog | |
| 6 | Cijfers in beeld gelijk aan de tooluitslag in LEESMIJ: 74,2 mm van 118,0 mm, bal 27,5 mm, 0,20 mm, 30 graden, opening 23,4 mm. | Feit | hoog | |
| 7 | Snede: hele eend eerst, dan zakt het snijvlak, lila kop met bal, crème lijf, de kom als donkere holte als de kop even los omhoog gaat. Leesbaar. | Feit (beelden 9 tot 14 s) | hoog | |
| 8 | Eindbeeld 14,4 tot 17,9 s: "dortus.com/tools/joint" groot op geel, goed over te typen, 3,5 s lang. | Feit | hoog | |
| 9 | Meetlink https://dortus.com/tools/joint/?utm_source=tiktok&utm_campaign=joints-3 geeft 200. | Feit (curl) | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen "wij printten", geen "it clicks", geen "not print tested". Posttekst: "Print one joint first and check the fit." | Feit | hoog | eerlijk |
| 2 | Geen AI in tekst of beeld. Model: Rubber Duck Toy, Plat251, Poly Haven, CC0, bron en credit in BRON.md en posttekst. Gewone badeend, geen merk of bekend figuur. | Feit | hoog | licentie, eerlijk |
| 3 | Film is stil, geen geluid uit code; stem volgt via ElevenLabs met de bestaande workflow. AI-vraag van TikTok eerlijk ja als er een gemaakte stem onder staat: staat in LEESMIJ. | Feit | hoog | geluid, eerlijk |
| 4 | check.py: "Controle openbare repo: OK". | Feit | hoog | openbare repo |
| 5 | Blinde test van het eerste beeld: set staat klaar, uitslag ontbreekt nog. | Feit (organisatie/blindtest/) | hoog | blinde test |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Een badeend die meteen zijn kop naar je draait is een sterkere opening dan haai en Part 1: herkenbaar dier, beweging in beeld 1, vraag die je meteen snapt. | Zo laten | |
| 2 | Het oppervlak van de eend is wat hobbelig (ringen en deukjes van het dichtmaken met voxels), vooral op de kop in het eerste beeld. Valt op als je goed kijkt. | Volgende keer fijner raster of meer gladmaken | midden |
| 3 | De rand van het lijf bij de hals is grillig (de kegelsnede op een schuin lijf), op 9,4 s lijkt het even op een gebroken eierschaal. Klopt met het echte deel, maar oogt rommelig. | Mag blijven; eventueel de camera iets lager zodat de rand minder opvalt | klein |
| 4 | Ondertitel "Click the neck." dekt het kopje "2. Where to cut" af; niets belangrijks, de cut-tekst blijft zichtbaar. | Mag blijven | |
| 5 | Kleine donkere driehoeken (achterkant van het lijf) in de snede. Klein. | Mag blijven | |
| 6 | Het blijft een render; joints-1b viel bij de blinde test door ("generic CAD render"). Hier helpen de kleur en het dier, maar het risico blijft. | Bij NIET GESLAAGD "Beter maken" uit de uitslag volgen | |

## Deel C: is het goed genoeg?
Vergeleken met Part 2 (Lotte #1256: 8/8/8) en @nikko_industries (organisatie/lat/tiktok-2026-12-07-middag.md).
| Vraag | Cijfer | Waarom |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste? | 8 | Licht, schaduw, heel model, echte klik en een leesbare snede. Het hobbelige oppervlak houdt het op 8. |
| Zou ik het bekijken op basis van dit? | 8 | Opening is sterker dan Part 2: een draaiende kop in beeld 1 met een vraag. |
| Zou Thijs er trots op zijn? | 8 | Echt, eerlijk, cijfers kloppen met de tool, de bewering over draaien klopt met gewricht.js. |

## Moet (blokkeert plaatsen)
1. Blinde test van `eerste-beeld.png` met set `organisatie/blindtest/sets/groei-tiktok-joints-3.json` en uitslag GESLAAGD. Met GESLAAGD hoeft de film niet opnieuw langs mij.

## Kan
1. Oppervlak van de eend gladder (fijner voxelraster of meer Taubin-rondes) bij een volgende versie.
2. Camera in de snede iets lager zodat de grillige rand bij de hals minder opvalt.
