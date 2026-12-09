# Keuring TikTok "Will it fit your printer? Part 4", 9 dec 2026, aparte keurder (Claude, niet de bouwer)
Wat ik keurde: groei/tiktok/fit-4/ (film-stil.mp4, eerste-beeld.png, LEESMIJ.md, BRON.md, maak_film.py, maak_model.py, rauw/rijen.json, rauw/som.txt, rauw/tijden.json)
Akkoord: nee (versie 1), ja na nakeuring versie 2 (zie onderaan)

Gekeken: ffprobe; 28 losse beelden met Read (0,0 / 1,4 / 1,6 / 2,5 / 3,1 / 4,0 / 5,0 / 5,3 / 5,6 / 6,6 / 6,95 / 7,2 / 7,4 / 8,4 / 9,0 / 9,6 / 10,4 / 11,4 / 11,9 / 12,6 / 13,4 / 14,2 / 15,0 / 15,4 s en eerste-beeld.png), twee beelden uit de ruwe opname zonder ondertitel (rond H2D en A1), scènewissels met ffmpeg, Part 3 op 0,5 en 13,6 s ernaast, curl op api.polyhaven.com en polyhaven.com/license, git check-ignore, geluid_check.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | ffprobe: h264, 1080x1920, 30/1 bps, 546 beelden, 18,20 s, alleen een beeldspoor. Klopt met LEESMIJ | Feit | hoog | ffprobe |
| A2 | Beeld 1 laat het model al in delen zien: de echte kijker met 4 gekleurde, genummerde delen, groot, vraag bovenaan, PART 4, band "Free, in your browser" op y 1450 (boven de onderste 350 px). Opdracht gehaald | Feit | hoog | eerste-beeld.png |
| A3 | Maar de delen staan op hun plek zonder enige naad of tussenruimte, en geen pen te zien. Het oogt als een olifant die in vlakken is ingekleurd, niet als een gesneden model. Gemini vroeg "sliced into pieces with pins". In Part 3 (13,6 s) was wel een witte naad tussen de delen te zien | Feit (beeld), vermoeden (hoe kijkers het lezen) | hoog / midden | eerste-beeld.png naast fit-3 13,6 s |
| A4 | De eerste 1,5 s is één stilstaand beeld (gemiddeld verschil 0,01 tussen 0,0 en 1,4 s; eerste scènewissel op 1,5 s). Was bij Part 3 al een kan-punt (C2) | Feit | hoog | ffmpeg scene, beeldvergelijking |
| A5 | Ondertitels tegen de tool: 1,5 tot 3,0 "A 39 cm elephant. One file." met "385.7 x 203.1 x 340 mm" in de tool: klopt (38,6 cm). 3,0 tot 5,15 "Not one of 9 printers fits it.": de lijst toont eerst "Too big, counting parts..." en daarna parts bij elke zichtbare rij; rijen.json: 0 van 9 past: klopt (Ender en K1 komen niet in beeld). 5,15 tot 6,85 "Bambu H2D: too big." met label "Bambu Lab H2D: too big": klopt. 6,85 tot 8,2 "Bambu A1: too big." met label "Bambu Lab A1: too big": klopt. 11,7 tot 15,2 "4 parts, 12 pins. Each fits the A1." met daarboven vrij in beeld "4 numbered parts, all fit the bed" en "12 pins, 0.20 mm clearance, bed 256 x 256 x 256 mm." (som.txt): klopt en de tool dekt de bewering | Feit | hoog | beelden, rijen.json, som.txt |
| A6 | H2D (5,15 tot 6,85 s): in beeld staat de olifant schijnbaar helemaal binnen de rode doos. Ook in de ruwe opname zonder ondertitel (rond 72 s) steekt hooguit de kop een paar pixels boven de achterrand uit. De tool heeft gelijk (340 mm hoog tegen 325, 386 lang tegen 350), maar een kijker ziet "past" terwijl de ondertitel "too big" zegt. Dat is het moment waar de haak "Not one of 9" op leunt, en het lokt reacties als "it fits" | Feit (beeld), vermoeden (reacties) | hoog / midden | g5.3, g5.6, ruwe opname 72 s |
| A7 | De ondertitel op y 820 (3,0 tot 8,2 s) ligt over de onderkant van de kijker: de poten, de voet van de doos en de hoek waar je "steekt eruit" zou zien. Bij de A1 blijft de kop boven de doos zichtbaar, bij de H2D valt het laatste bewijs weg | Feit | hoog | 3,1 / 4,0 / 6,6 / 7,4 s |
| A8 | De tik is zichtbaar: op 8,4 en 9,0 s staat de muis op "Split it for this printer (12 pins)" in de rij van de A1, de ondertitel ligt over de rij van de H2D. Knipper opent met "Bambu Lab A1 (256 x 256 x 256 mm)" al gekozen, tik op "Split to fit", "Splitting...", "Done." | Feit | hoog | 8,4 / 9,0 / 9,6 / 10,4 / 11,4 s |
| A9 | "Tap "Split it for this printer"" blijft staan tot 11,7 s, terwijl het scherm al de knipper, "Split to fit" en "Done." met de eerste delen toont (11,4 s). Klein verschil, zelfde als Part 3 kan-punt A9 | Feit | hoog | 9,6 tot 11,4 s |
| A10 | 11,7 tot 15,2 s: de kijker zoomt en draait. Op 11,9, 12,6 en 15,0 s zijn alle 4 delen goed te zien. Op 13,4 s (vooraanzicht) is deel 2 bijna weg en raken de poten van deel 1 de onderrand van de kijker | Feit | hoog | beelden |
| A11 | LEESMIJ: "Onderin is de echte schets van het snijvlak met de pengaten te zien". Die schets staat op y ±1640 tot 1920 in de film, dus precies in de onderste 350 px waar TikTok de beschrijving zet. Op TikTok zie je hem niet. Bovendien is het de voorbeeldschets van Split Pro (gravure "1-2"), niet van de gratis knipper | Feit | hoog | 11,9 tot 15,0 s |
| A12 | Van 11,7 tot 15,2 s ligt de band over de tekst van het vak "Split Pro for these 4 parts": de regel "Engrave 1-2, 1-3, 2-4 and 3-4 on both cut faces so you know which" loopt de band in, eronder steken halve regels uit. Oogt rommelig | Feit | hoog | 11,9 s |
| A13 | Eindbeeld 15,2 tot 18,2 s: "dortus.com/tools" groot, geel, over te typen. Goed | Feit | hoog | 15,4 s |
| A14 | Lokale tools gelijk aan live (md5, curl 9 dec 01:05 volgens BRON.md): niet zelf nagerekend | Vermoeden | midden | curl en md5 van knip.js op dortus.com |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Licentie: curl api.polyhaven.com/info/carved_wooden_elephant geeft "Carved Wooden Elephant", auteur "Greg Zaal": "All". polyhaven.com/license: "CC0 means absolute freedom." BRON.md en de posttekst noemen dat goed | Feit | hoog | vrij model met bron |
| B2 | **fit-4 heeft geen .gitignore.** fit-3 heeft er een (rauw/, tekst/, bron/, *.stl); in fit-4 ontbreekt hij, en `git check-ignore` vangt niets af. Bij de commit gaan olifant-340mm.stl (31 MB), rauw/ (6,4 MB, met opname.webm), bron/ (2,4 MB, ook paard, stierenkop, leeuwenkop) en tekst/ mee de openbare repo in. LEESMIJ zegt "STL niet in de repo" en "rauw/rijen.json, niet in de repo": klopt dan niet | Feit | hoog | repo netjes, belofte in LEESMIJ |
| B3 | Geen "printed", geen "clicks", geen "not print tested", nergens AI in beeld of tekst. "Each fits the A1" staat letterlijk gedekt door de tool | Feit | hoog | regel 5 |
| B4 | Geen merk of bekend figuur in het model. Printernamen staan alleen als lijst van de tool en in hashtags | Feit | hoog | geen merken |
| B5 | Cijfers in LEESMIJ en BRON.md hebben GEZIEN met bron | Feit | hoog | GEZIEN/GOK |
| B6 | geluid_check: FOUT "geen geluidsspoor". Verwacht bij de stille film; na de stem opnieuw draaien | Feit | hoog | geluid_check |
| B7 | Kopregels van maak_model.py noemen nog het paard ("Horse Statue 01 van Rico Cilliers", "paard-<HOOGTE>mm.stl") terwijl het om de olifant gaat | Feit | hoog | netheid |
| B8 | Posttekst: "cuts it into numbered parts with pin holes": de tool meldt "4 numbered parts" en "12 pins". Gedekt | Feit | hoog | regel 5 |

## Deel C: zou een kijker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Beeld 1 is echt anders dan Part 1 tot 3 (delen in plaats van lijst): goed voor de reeks. Maar het leest als ingekleurd, niet als gesneden (A3), en staat stil (A4) | Een beeld met zichtbare naden of de delen iets uit elkaar; een kleine draai of inzoom in de eerste 1,5 s | midden |
| C2 | Het model zelf oogt week en gesmolten: door voxels plus glad maken lijkt de kop (deel 4) op een laken, het houtsnijwerk is weg. Bij 2,6 keer vergroting in beeld 1 ook wat zacht | Minder gladmaken of fijnere voxels, en de uitsnede voor beeld 1 uit een hogere viewport halen | midden |
| C3 | H2D "too big" terwijl het in beeld past (A6) | De A1 mini kiezen (7 delen, dan steekt hij overal uit), of de H2D overslaan en meteen naar de A1; of in de ondertitel zeggen waar het knelt ("15 mm too tall") als de tool dat toont | klein |
| C4 | Band op y 820 over de onderkant van de kijker (A7) | Band in dit stuk over de lijst zetten (zoals bij de tik op y 1450), dan blijft de hele doos zichtbaar | klein |
| C5 | Grijs formulier van de knipper staat 9,4 tot 11,4 s; korter dan bij Part 3, nog steeds het saaiste stuk | Iets inkorten | klein |
| C6 | Het pengatenbewijs onderin valt onder de beschrijving (A11); de band over het Split Pro-vak (A12) | Band iets hoger of lager zodat hij precies tussen twee blokken valt; pengaten niet als bewijs rekenen | klein |
| C7 | Eindbeeld helder | | |

## Deel C: is het goed genoeg?
Blinde test: blindtest.yml is volgens de opdracht bij Part 3 stuk; geen uitslag. Daan keurt beeld 1 daarna.
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 7 | Strak en echt, tik goed zichtbaar, tooltekst vrij. Maar het model oogt gesmolten, beeld 1 staat stil en leest als ingekleurd, en de H2D-scène laat het tegendeel zien van wat er staat. Naast Part 3 versie 2 (cijfer 8, delen met naad, draaiend) een stapje terug in het beloningsbeeld |
| Zou ik het zelf kopen of bekijken op basis van dit? | 7 | De haak met delen is een goed idee, maar zonder naad of pen snap je in 1,5 s niet dat het gesneden is. "Not one of 9" verliest kracht als de grootste printer in beeld past |
| Zou Thijs er trots op zijn? | 7 | Eerlijk en nagemeten, maar een film waar commentaar "it fits though" in het oog ligt, en 40 MB ruw materiaal dat de openbare repo in zou gaan, niet |

## Moet (blokkeert akkoord)
1. **B2:** .gitignore in fit-4 zoals in fit-3 (rauw/, tekst/, bron/, *.stl) voor de commit, anders gaan 31 MB STL, 6,4 MB opname en de andere bronmodellen de openbare repo in.
2. **A6/C3, 5,15 tot 6,85 s:** de H2D-scène toont de olifant binnen de doos terwijl de ondertitel "too big" zegt. Laat zichtbaar zien dat hij niet past (andere printer zoals de A1 mini, of de H2D overslaan), of zeg in de ondertitel precies waar het knelt als de tool dat laat zien.
3. **A7/C4, 3,0 tot 8,2 s:** de band op y 820 niet over de onderkant van de kijker (poten en voet van de doos); zet hem over de lijst.
4. **A3/C1, 0,0 tot 1,5 s:** beeld 1 moet als gesneden lezen, niet als ingekleurd: zichtbare naden of delen iets uit elkaar (of pennen), en liefst beweging in de eerste 1,5 s.

## Kan (mag later)
- A9: "Tap ..." laten eindigen bij het openen van de knipper.
- A10: het vooraanzicht rond 13,4 s overslaan of korter.
- A11/A12: band zo leggen dat hij niet door het Split Pro-vak snijdt; de pengatenschets in LEESMIJ niet als zichtbaar bewijs noemen (valt onder de beschrijving en is de Pro-voorbeeldschets).
- C2: model minder glad maken zodat het houtsnijwerk blijft.
- C5: grijs formulier inkorten.
- B7: kopregels van maak_model.py naar de olifant zetten.
- B6: geluid_check opnieuw zodra de stem eronder staat.

Nakeuring alleen op de moet-punten en beeld 1; daarna Daan op beeld 1.

Webpagina's lees je met curl in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## Nakeuring versie 2, 9 dec 2026, dezelfde aparte keurder
Wat ik keurde: film-stil.mp4 versie 2 (nieuwe opname), .gitignore, maak_film.py, maak_model.py, rauw/tijden.json, rauw/rijen.json, rauw/som.txt
Akkoord: ja

ffprobe: 1080x1920, 30/1 bps, 545 beelden, 18,17 s, alleen een beeldspoor. Scènewissels op 1,5 en 15,17 s. rijen.json ongewijzigd (0 van 9 past, A1 mini 7 parts), som.txt nog "4 numbered parts, all fit the bed". Ik heb 14 beelden bekeken met Read: 0,1 / 0,8 / 1,4 / 2,2 / 3,5 / 5,5 / 6,5 / 7,5 / 9,0 / 10,5 / 11,8 / 12,5 / 14,0 / 16,0 s.

| # | Moet-punt | Uitslag | Bewijs |
|---|---|---|---|
| 1 | .gitignore | Opgelost. fit-4/.gitignore heeft rauw/, tekst/, bron/, *.stl. `git status --short --untracked-files=all` toont alleen .gitignore, BRON.md, LEESMIJ.md, delen.mjs, eerste-beeld.png, film-stil.mp4, keuring.md, maak_film.py, maak_model.py, opname.mjs. Geen STL, opname of bronmodellen | git status |
| 2 | H2D-scène die "past" toont | Opgelost. Van 5,15 tot 6,85 s staat "Bambu A1 mini: way too big." met kijkerlabel "Bambu Lab A1 mini: too big": kop, slurf, rug en achterpoten steken ver buiten de kleine rode doos. Niemand kan hier "it fits" zeggen. De rij van de A1 mini toont "7 parts", gelijk aan rijen.json | 5,5 / 6,5 s |
| 3 | Band over de kijker | Opgelost. Alle ondertitels staan op y 1450, over de lijst (rij van de H2D, die er niet toe doet). Bij 3,5 / 5,5 / 6,5 / 7,5 s staat de hele kijker met doos en poten vrij. Bij 9,0 s staan de rij van de A1 en de muis op "Split it for this printer (12 pins)" vrij. Op 11,8 en 12,5 s staan "4 numbered parts, all fit the bed" en "12 pins, 0.20 mm clearance, bed 256 x 256 x 256 mm." vrij | beelden |
| 4 | Beeld 1 leest als ingekleurd | Opgelost binnen wat de tool kan. De opening draait nu echt (0,1 / 0,8 / 1,4 s zijn drie verschillende hoeken), met de 4 genummerde delen in vier kleuren. Door de draai zie je dat de kleurvlakken met rechte snijvlakken door het lijf lopen (vooral de grens tussen 3 en 1 en tussen 4 en 2), dus het leest als delen, niet als verf. Naden met tussenruimte of losse pennen kan de gratis knipper niet tonen; die faken zou tegen "alleen wat de tool echt laat zien" ingaan. Met beweging en nummers vind ik het genoeg | 0,1 / 0,8 / 1,4 s |

Ook gedaan uit Kan, gezien: "Tap ..." staat bij 9,0 s en is weg op 10,5 s als de knipper open is; kopregels van maak_model.py noemen nu de olifant van Greg Zaal.

Niets nieuws stuk. Eerlijk-regels ongewijzigd goed (geen printed, geen clicks, nergens AI). Eindbeeld (16,0 s) ongewijzigd en goed.

| Vraag | Cijfer | Waarom |
|---|---|---|
| Ziet het er top uit? | 8 | Beeld 1 beweegt en laat meteen de delen zien, de "te groot"-scène is nu onmiskenbaar, en de kijker blijft overal vrij. Op het niveau van Part 3 versie 2, met een sterkere opening |
| Zou ik het bekijken? | 8 | Draaiende genummerde olifant in de eerste 1,5 s plus "way too big" bij de A1 mini maakt de vraag concreet; de beloning (draaiende delen, tooltekst erboven) klopt met de belofte |
| Zou Thijs er trots op zijn? | 8 | Echt, eerlijk, nagemeten, en de film laat nu zelf zien wat hij zegt |

Blijft kan (niet blokkerend): de muispijl staat in beeld 1 op deel 3 (0,1 tot 1,4 s); de band van 11,7 tot 15,2 s snijdt nog door de tekst van het Split Pro-vak; het vooraanzicht rond 14,0 s verbergt deel 2; het model oogt wat week door het gladmaken. geluid_check opnieuw zodra de stem eronder staat. Blinde test volgt als blindtest.yml weer werkt; daarna keurt Daan beeld 1.

Webpagina's lees je met curl in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.
