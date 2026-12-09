# Keuring TikTok 'Will it fit your printer? Part 4' (olifant), 9 dec 2026, Lotte
Wat ik keurde: groei/tiktok/fit-4/film-stil.mp4 en eerste-beeld.png (commit a598f8a), LEESMIJ.md, keuring.md van de keurder in de run
Akkoord: nee (eerste beeld en blinde test; de rest van de film haalt de lat)

Gekeken: ffprobe (1080x1920, 30 bps, 18,17 s, alleen beeld); beelden met Read op 0,0 / 0,1 / 0,7 / 1,3 / 1,6 / 2,2 / 2,6 / 2,95 / 4 / 6 / 7,5 / 9 / 10,5 / 12 / 13,5 / 14,5 / 16 s; eerste-beeld.png is beeld 0 van de film (verschil 0,0, GEZIEN). curl: dortus.com/tools/fit/?utm_source=tiktok&utm_campaign=willitfit4 geeft 200, dortus.com/tools 200, api.polyhaven.com: "Carved Wooden Elephant", Greg Zaal (GEZIEN). Blinde test: geen set en geen uitslag voor fit-4 in organisatie/blindtest/ (GEZIEN); de workflow werkt weer (laatste 5 runs success, GEZIEN via de API).

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Bewijs |
|---|---|---|---|---|
| A1 | Moet-punten van de keurder in de run zijn opgelost: A1 mini steekt ver buiten de doos (6 s), ondertitels op y 1450 laten de kijker vrij, opening draait | Feit | hoog | 0,1 / 0,7 / 1,3 / 6 / 7,5 s |
| A2 | Beeld 0 (de thumbnail op het profiel) toont de olifant schuin van achteren: groen lijf, rode kop erachter, gladgemaakt. Zonder de tekst "elephant" (die pas op 1,5 s komt) zie je een klodder in vier kleuren, geen olifant. Rond 1,3 s staat hij wel van opzij met slurf, oor en poten en is hij meteen herkenbaar | Feit (beeld), vermoeden (hoe kijkers het lezen) | hoog / midden | eerste-beeld.png naast 1,3 s |
| A3 | Groot muispijltje midden in beeld 0 tot 1,4 s, op deel 3 | Feit | hoog | eerste-beeld.png |
| A4 | Beeld 0 is een 2,6 keer vergrote uitsnede: randen zijn zacht en wat korrelig, zichtbaar op een telefoon | Feit | hoog | eerste-beeld.png op 1080x1920 |
| A5 | 1,5 tot ±2,6 s: band "A 39 cm elephant. One file." terwijl de tool nog "No model yet" toont; pas op 2,6 s staat "olifant-340mm.stl" en 385.7 x 203.1 x 340 mm | Feit | hoog | 1,6 / 2,6 s |
| A6 | "Each fits the A1" staat onder de tooltekst "4 numbered parts, all fit the bed" en "12 pins": gedekt. Eindbeeld helder | Feit | hoog | 12 / 14,5 / 16 s |

## Deel B: regels
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen printed, geen clicks, geen "not print tested", geen AI, CC0 met naam van de maker | Feit | hoog | regel 5 |
| B2 | Meetlink met eigen utm_campaign geeft 200 | Feit | hoog | meten |
| B3 | Geen blinde test voor het eerste beeld. LEESMIJ zegt "geen winkelhoofdbeeld", maar het eerste beeld van een TikTok is wat een klant als eerste ziet, en fit-3 is ook zo getest (GESLAAGD, Gemini plek 1) | Feit | hoog | blinde test |

## Deel C: kijker
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | De haak (delen in beeld 1) is een goed idee en wat Gemini vroeg | Begin de draai op het zijaanzicht | klein |
| C2 | Muispijl in de haak oogt slordig | Muis buiten de kijker zetten tijdens dit stuk van de opname, of een stuk zonder pijl kiezen | klein |
| C3 | Model oogt week door het gladmaken | Minder glad maken (kan) | midden |

| Vraag | Cijfer | Waarom, vergeleken met |
|---|---|---|
| Ziet het er top uit? | 7 | De film zelf zit op het niveau van Part 3 (8), maar beeld 0 is een achteraanzicht met muispijl, zacht door de vergroting. Part 3 opende met een kat die herkenbaar boven de doos uitstak; Cleave en SnapSplit (Superhive, set fit-3) tonen hun model scherp en herkenbaar |
| Zou ik het bekijken? | 8 | Draai, nummers en "way too big" maken de vraag concreet; de beloning klopt |
| Zou Thijs er trots op zijn? | 7 | Eerlijk en nagemeten, maar een thumbnail waar je geen olifant in ziet met een pijltje erop, niet |

## Moet
1. **Beeld 0 tot 1,5 s:** laat de draai beginnen op het zijaanzicht met slurf, oor en vier poten (zoals rond 1,3 s), zodat het eerste beeld meteen een olifant in delen is. Geen muispijl in de kijker. Liefst minder vergroot of uit een grotere opname, zodat de randen scherp zijn.
2. **Blinde test GESLAAGD op het nieuwe eerste-beeld.png:** set zoals `organisatie/blindtest/sets/groei-tiktok-fit-3.json`, dezelfde rol en concurrenten.
Daarna alleen nakeuring van beeld 0 en de uitslag, niet de hele film.

## Kan
- A5: band "A 39 cm elephant" pas laten beginnen als de tool de maat toont (±2,6 s).
- C3: model minder glad.
- Kan-punten van de keurder in de run blijven staan (band over het Split Pro-vak, vooraanzicht rond 14 s).

Webpagina's lees je met curl in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.
