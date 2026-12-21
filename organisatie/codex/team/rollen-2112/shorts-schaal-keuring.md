# Keuring drie Shorts van Codex (schaal, knie, arm), ma 21 dec 2026, 23:45 NL, onafhankelijke keurder

Wat ik keurde: `scale-beoordeling.mp4`, `knee-beoordeling.mp4`, `arm-beoordeling.mp4` in `organisatie/codex/shorts/schaal-2112/` (commit 713302aea9, 540 x 960, 25 fps). De masters zijn niet gezien.
Hoe: beelden met ffmpeg (4 per seconde in de eerste 3 s, daarna 1,5 per seconde, plus losse uitvergrotingen) zelf bekeken; stem uitgeschreven met faster-whisper small.en, die al op de pc stond.

| Plek | Film | Akkoord | Snapt en blijft (eerste 2 s) | Leesbaar | Klopt het | Beeld naast Cleave | Slot |
|---|---|---|---|---|---|---|---|
| 1 | Knie | **nee**, het dichtst bij | 7 | 8 | 9 | 6 | 8 |
| 2 | Schaal | **nee** | 6 | 9 | 9 | 6 | 8 |
| 3 | Arm | **nee** | 5 | 8 | 7 | 6 | 8 |

Cijfers zijn mijn oordeel. Onder 8 is akkoord nee (skill keuren). Geen film hoeft opnieuw bedacht te worden. Alle drie eindigen goed: Click Joints Pro for Blender plus dortus.com/yt, in beeld en in de stem. Daar is geen moet-punt.

## 1. Knie: akkoord nee, na drie kleine punten als eerste plaatsen
Sterk: een echte vraag, een heel poppetje in beeld, de stem zegt binnen 2,8 s "print", en het advies past bij onze pagina ("print one joint from your model").

**Moet**
1. **Het antwoord staat al onder de vraag.** Vanaf beeld 0 staat "Test one knee." onder "Which two first?". Haal die regel weg tot 2,8 s, en maak de kop "Print ten parts. / Which two first?", zodat ook wie zonder geluid kijkt weet dat het om printen gaat.
2. **Het figuur is te klein en verliest haar hoofd.** In beeld 0 is ze ongeveer een derde van de beeldhoogte; vanaf ongeveer 0,8 s schuift haar hoofd achter de kop en tegen 1,5 s is het weg. Begin ongeveer 1,5 keer zo groot, laat het beeldvlak onder de tekst doorlopen en zoom op de knie in, zodat het hoofd niet onder de kop schuift.
3. **"Look inside the hinge." klopt niet met het beeld.** Je ziet het scharnier van buiten, er is geen doorsnede. Maak er "See the hinge / between them." van (dat zegt de stem ook), of toon een echte doorsnede.

## 2. Schaal: akkoord nee
Sterk: het nuttigste idee van de drie, en de som klopt: 0,20 x 0,50 = 0,10 mm; tussenstand 71% geeft 0,142, getoond als 0,14. De getekende spleet wordt ook echt ongeveer half zo breed.

**Moet**
1. **Nergens staat of klinkt "print".** Niet in de kop, de stem of het slot. Kop: "Print it half size. / Same gap?" Stem, eerste zin: "Print this shoulder at half size."
2. **Het gevolg ontbreekt.** De kijker hoort dat 0,20 naar 0,10 gaat, niet waarom dat telt. Zet bij 50% onder het getal in plaats van "Cross-section": "Can your printer keep that open?" Dat is een vraag, geen printclaim.
3. **Beeld 0 is niet te herkennen.** Twee afgesneden blokken, geen figuur. Begin 0,6 tot 0,8 s met de hele VRoid D die naar 50% krimpt en ga dan naar de schouder.

## 3. Arm: akkoord nee, als laatste
Sterk: vanaf beeld 0 beweging en een herkenbare hand.

**Moet**
1. **Geen vraag en geen "print".** "One arm. Two motions." is een mededeling. Kop: "Print a moving arm. / Ball or hinge?" Stem, eerste zin: "Printing an arm that moves? Ball or hinge?"
2. **"Up and down" en "Forward and back" zien er hetzelfde uit.** Van voren gaat de arm in beide stukken op en neer (ongeveer 4,0 tot 6,4 s). Toon "Forward and back" schuin van boven. Zonder dat beeld bewijst de film zijn eigen punt niet.
3. **Schouderhoek opgeven.** Pro 1.2.30 gaf op deze avatar 20 graden per kant (GEZIEN in `commercie/filmpjes/week-1218/A1/bron.md`). In het begin en het slot hangt de bovenarm op het scherm duidelijk verder omlaag. Dat kan door de camera komen (vermoeden, zekerheid laag). Codex zet de gebruikte hoeken erbij; boven 20 graden opnieuw renderen.

## Voor alle drie nagekeken
| Punt | Uitkomst |
|---|---|
| Knoppen van YouTube | Tekst stopt op ongeveer 75% van de hoogte en 82% van de breedte. Dat lijkt vrij te blijven; de precieze randen van de app zijn een GOK, dus één keer op een telefoon bekijken. |
| "3D render" | GEZIEN: in elk bekeken beeld linksboven, leesbaar. |
| Claims | GEZIEN: `claimscan.py --alle --alleen-zinnen` op stem plus schermtekst (door mij overgetypt): 0 alarm. Geen "we printed", "it clicks" of testclaim. "Test the pair" is een advies aan de kijker. |
| Volume | GEZIEN: gemiddeld -20 dB, piek -4,0 tot -4,5 dB, ongeveer -17 LUFS. Normaal, geen gat langer dan 0,4 s. Klank en uitspraak zijn niet met het oor beoordeeld; whisper schreef "dortist", "Dortus" en "dordus", dus luister één keer naar het webadres. |
| dortus.com/yt | GEZIEN: 200, Pro voor $19 met knop. De pagina zegt ook dat wij op ongeveer 30 cm testen en kleiner nog niet. |
| Stilstand | GEZIEN: geen stilstaand stuk van 0,8 s of langer. |

## Stem (whisper)
- **Schaal:** "Shrink this shoulder by half. What happens to the gap? Here, the ball has 0.2 millimeters of clearance. At half size, that drops to 0.1. Set the size first, then add your joints. See the Blender add-on at dortus.com slash YT."
- **Knie:** "Ten parts, which two would you print first? For this knee, take the thigh and the shin. See how the hinge sits between them. Test that pair at full size with your final print settings. Find Click Joints Pro at dortus.com slash YT."
- **Arm:** "One arm, two ways to move. The shoulder has a ball and socket. It can swing in more than one direction. The elbow has a hinge. Watch it fold in one plane. See Click Joints Pro at dortus.com slash YT."

## Naast onze beste Shorts en Cleave
Weergaven uit de openbare RSS, 21 dec 23:35 NL, alles GEZIEN. De films zijn verschillend oud.

| Kanaal | Short | Weergaven |
|---|---|---|
| Dortus | Too big for your bed? Split it to fit | 1.226 |
| Dortus | Will this elbow bend far enough? Check it before you print | 1.119 |
| Dortus | Want to 3D print a poseable mannequin? | 1.033 |
| Dortus | Her Skeleton Decided Where to Cut This 30 cm Figure (18 dec) | 853 |
| Dortus | Give your 3D printed ball joint room to turn (16 dec) | 737 |
| Dortus | Where will a 3D printed knee stop? | 100 |
| Cleave | Even the Spear Has a Peg (17 dec) | 1.394 |
| Cleave | The Lid Won't Close (18 dec) | 1.372 |

- Onze drie beste in deze feed noemen een vraag en het printen of het printbed. Een vraag alleen is geen garantie: de knie-stop haalde 100. Eerder haalden tips over knie en spleet gemiddeld 274 over 4 Shorts (GEZIEN, `organisatie/meten/wat-werkt.md`), een risico voor Schaal.
- Cleave (twee bewaarde beelden bekeken) toont een heel, kleurig personage dat het scherm vult, met een vloer en schaduw. Bij ons vult het 3D-beeld maar ongeveer 38% van de hoogte, met een zichtbare afgesneden rand. Daarom krijgt beeld overal een 6.
- Dat de voorgestelde koppen meer kijkers geven is een GOK.

## Volgorde
1. **Knie**, 2. **Schaal**, 3. **Arm**. Eén per dag, na Neck Pro. Arm alleen als moet-punt 2 is opgelost.

## Kan (blokkeert niet)
- Haal "01", "02" en "03" rechtsboven weg: de kijker leest het als deel zoveel van een reeks.
- Arm: goud is eerst de onderarm en daarna de romp. Houd één kleur per onderdeel.
- Schaal: zet in de beschrijving "We test figures at about 30 cm and have not tested smaller ones yet.", want de film nodigt uit tot half formaat.
- Geef elke film een eigen meetlink naar dortus.com/yt met eigen utm_campaign. Synthetische stem: het AI-vinkje van YouTube aanzetten.

## Nog open
Blinde test van de drie openingen, de masters op 1080 x 1920, en één nakeuring van alleen de moet-punten.
