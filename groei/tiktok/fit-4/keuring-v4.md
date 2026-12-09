# Keuring TikTok 'Will it fit your printer? Part 4' versie 4, nakeuring eerste beeld (0 tot 1,5 s), 9 dec 2026, aparte keurder
Wat ik keurde: groei/tiktok/fit-4/film-stil.mp4 en eerste-beeld.png (commit 4027885), LEESMIJ.md kop "Versie 4", export_delen.mjs, toon_delen.mjs, maak_opening.py, rauw/delen/gaten.json. Aanleiding: blinde test v3 NIET GESLAAGD ("lacks visible connectors", organisatie/blindtest/uitslag/groei-tiktok-fit-4-2026-12-09-0358.md).
Akkoord: nee. **Akkoord beeld: nee.**

Gekeken: ffprobe: 1080x1920, 30/1 bps, 18,17 s, alleen beeld, geen geluidsspoor (GEZIEN). Beelden met Read op 0,0 / 0,5 / 1,0 / 1,4 / 1,5 / 1,6 s, een uitsnede van 480x420 op ware grootte rond de pennen, en beeld 0 verkleind naar 360x640 (ongeveer zoals op een telefoon in de feed). eerste-beeld.png is precies beeld 0 (md5 van de pixels gelijk). Helderheid 189 tot 190 in de opening, 214 daarna: nergens zwart. Geen dubbele beelden in 0 tot 1,5 s (framemd5), één harde knip op 1,5 s (scene score 0,31). gaten.json: 12 gaten, pinCount 12, pins_5mm_x12.stl, pen 5 x 5 x 12 mm (GEZIEN). In tools/split/app.js en index.html staat geen uit-elkaar-weergave (grep "explod", GEZIEN): de tool zelf toont dit beeld niet.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Herkenbare olifant in 4 delen: de kop met opgekrulde slurf en slagtand (deel 4) is meteen een olifant; de poten (1 en 2) ook. Door het uit elkaar trekken valt het dier wel meer uiteen dan in v3: het groene lijf leest los als een lap, het gele deel als een blok | Feit (beeld), vermoeden (hoe kijkers het lezen) | hoog / midden | blinde test |
| A2 | Pennen op een telefoon: op ware grootte (5 x 12 mm op een olifant van 39 cm) zijn ze in beeld ±25 px lang op 1080 breed. Verkleind tot telefoonmaat zijn het losse zwarte streepjes; je leest ze niet als pennen. De gaten zijn stipjes van een paar pixels. Juist wat de blinde test miste ("visible connectors") komt zo nauwelijks over | Feit | hoog | telefoon.png, zoom0.png |
| A3 | Scherp: echt gerenderd op 1080x874 zonder vergroting (maak_opening.py snijdt bij BRON=rauw/open4 niet meer bij). Randen strak, geen korrel | Feit | hoog | zoom0.png |
| A4 | Aansluiting op 1,5 s: geen zwart, geen haper, geen dubbele beelden; harde knip naar de lege bedpasser zoals in v1 en v3 | Feit | hoog | 1,4 / 1,5 s |
| A5 | De cijferrondjes zijn kleiner dan in v3 (op telefoonmaat ±8 px); de 4 is nog net leesbaar | Feit | hoog | telefoon.png |
| A6 | Veel leeg grijs: het beeld met de delen loopt van y ±480 tot 1190, daaronder tot de band en onder de band is leeg. Thijs: "Eerste beeld groot en mooi, geen lege grijze ruimte" (organisatie/lat/wat-thijs-wil.md, kop Filmpjes) | Feit | hoog | beeld 0 |

## Deel B: houdt het zich aan onze regels? (vooral eerlijkheid)
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | De vormen zijn echt: de 4 delen en de pen komen uit splitModel van knip.js (de code van de live tool), de pennen staan op de echte plek van de 12 gaten en hebben de echte maat. Er wordt niets beloofd dat de tool niet maakt: je krijgt 4 delen, gaten en 12 pennen in de zip | Feit | hoog | regel 5 |
| B2 | Uit elkaar trekken met de pennen tussen de gaten is een gewone tekenwijze (zoals een bouwtekening). Dat is op zich niet misleidend | Vermoeden | midden | regel 5 |
| B3 | Wat wel scheef zit: (a) het beeld heeft dezelfde kleuren en cijferrondjes als de kijker van de knipper en staat onder de band "Free, in your browser", dus een kijker denkt dat de tool dit laat zien. De tool heeft geen uit-elkaar-weergave. Wie de link volgt, ziet de delen dicht op elkaar en geen pennen in de kijker. (b) De opdracht van Groei zegt "echte schermopnames van de live tools"; deze 1,5 s is dat niet. LEESMIJ zegt het eerlijk, maar de kijker ziet LEESMIJ niet. Kort: niet gelogen over het product, wel een beeld dat de kijker voor een opname van de tool aanziet | Feit (a, b), vermoeden (hoe kijkers het lezen) | hoog / midden | regel 5 "beloof niet meer dan getest is", opdracht Groei |
| B4 | Geen "printed", geen "clicks", geen AI, geen geluid, CC0 met maker | Feit | hoog | regel 5 |
| B5 | three.js komt van jsdelivr met vaste versie 0.170.0; alleen voor de opname, niet voor de klant | Feit | hoog | |

## Deel C: zou een kijker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Het idee "zo gaat hij in elkaar" is sterk en precies wat de blinde test vroeg, maar op telefoonmaat zie je het niet | Camera dichterbij op één naad (bijv. kop en lijf, deel 4 en 3) zodat de pennen en gaten groot in beeld staan; pennen in een kleur die afsteekt (wit of geel met donkere rand). Niet groter maken dan ware maat | klein |
| C2 | Het dier valt uiteen in losse lappen; v3 was als olifant sterker | Minder ver uit elkaar (bijv. F 0,2 in plaats van 0,38), of eerst dicht en dan uit elkaar schuiven binnen de 1,5 s | klein |
| C3 | Leeg grijs boven en onder | Groter in beeld, het vlak vullen | klein |

## Deel C: is het goed genoeg?
Naast elkaar met Read: fit-4 v4 eerste-beeld.png, fit-4 v3 en fit-3 eerste-beeld.png (fit-3 slaagde op plek 1).
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 6 | Scherp en schoon, maar de pennen zijn streepjes, de cijfers klein, veel leeg vlak, en het dier valt uiteen. Cleave en SnapSplit (set fit-3) tonen hun verbindingen groot en duidelijk; fit-3 toont een herkenbaar dier dat boven een doos uitsteekt |
| Zou ik stoppen met scrollen? | 7 | De kop met slurf en de kleuren trekken, maar wat er nieuw is (de pennen) zie je niet |
| Zou Thijs er trots op zijn? | 6 | Eerlijke vormen, maar een beeld dat de tool niet laat zien onder "Free, in your browser", en lege grijze ruimte die hij zelf afwees |

Het akkoord voor plaatsen geldt pas met blinde test GESLAAGD. Mijn eigen oordeel over het beeld: **Akkoord beeld: nee.**

## Moet (blokkeert akkoord)
1. **Pennen zichtbaar op telefoonmaat** (360x640 verkleind nog als pen te lezen): camera dichterbij op een naad en/of pennen in een kleur die afsteekt. Pennen en gaten op ware maat houden.
2. **Eerlijk in beeld:** dit is geen opname van de tool, zet dat er dus op. Bijvoorbeeld een klein label bij het beeld als "The 4 parts + 12 pins it makes" (of "Exploded view of the files you get"). Dan zit de band "Free, in your browser" niet meer onder een beeld dat de tool niet toont. Zet in LEESMIJ en in de regel voor de hoofdchat dat de eerste 1,5 s een weergave van de echte bestanden is, geen schermopname, zodat de hoofdchat weet dat dit afwijkt van "echte schermopnames".
3. **Geen lege grijze ruimte:** olifant en pennen groter, het vlak vullen.
4. **Blinde test GESLAAGD** op het nieuwe eerste-beeld.png (set groei-tiktok-fit-4.json; titel staat nog op "versie 2").

## Kan (mag later)
- C2: minder ver uit elkaar, of dicht beginnen en uit elkaar schuiven.
- Cijferrondjes even groot als in v3.
- Overweeg een andere weg: in v3 (echte kijker, Akkoord beeld ja) een tweede beeld rond 1,0 s met een close-up van een snijvlak met gaten uit de echte kijker. Dat toont de verbindingen zonder af te wijken van "echte opname".
- Lotte A5 blijft staan: band "A 39 cm elephant" pas als de tool de maat toont.

Webpagina's lees je met curl in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.
