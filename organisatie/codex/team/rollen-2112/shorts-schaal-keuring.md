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

## Nakeuring R2

Di 22 dec 2026, 00:15 NL, dezelfde keurder. Gekeurd: `knie-r2.mp4` (7a5c161a1f), `schaal-r2.mp4` en `arm-r2.mp4` (b13542e024). Zelfde werkwijze: 4 beelden per seconde in de eerste 3 s, daarna 1,5 per seconde, stem met faster-whisper.

**Alle 9 moet-punten zijn opgelost. Toch staat akkoord nog op nee**, om twee redenen: de blinde test van de openingen is nog niet gedaan (skill keuren: zonder GESLAAGD geen akkoord) en het beeld na de opening is een 7, onder de lat van 8.

| Plek | Film | Akkoord | Opening | Leesbaar | Klopt het | Beeld hele film | Slot | Moet-punten |
|---|---|---|---|---|---|---|---|---|
| 1 | Knie | **nee** | 8 (was 7) | 8 | 9 | 7 (was 6) | 8 | 3 van 3 opgelost |
| 2 | Schaal | **nee** | 8 (was 6) | 8 | 9 | 7 (was 6) | 8 | 3 van 3 opgelost |
| 3 | Arm | **nee** | 7 (was 5) | 8 | 9 (was 7) | 7 (was 6) | 8 | 3 van 3 opgelost |

### De moet-punten
| Film | Punt | Uitkomst (GEZIEN) |
|---|---|---|
| Knie | Antwoord weg, "print" in de kop | Opgelost. "Print ten parts. Which two first?" staat er alleen, tot 2,8 s. |
| Knie | Figuur te klein, hoofd achter de kop | Opgelost. Hele figuur op een voetstuk, ongeveer de helft van de beeldhoogte, hoofd blijft vrij. |
| Knie | "Look inside the hinge." | Opgelost. Nu "See the hinge between them." |
| Schaal | Nergens "print" | Opgelost. Kop "Print it half size. Same gap?", stem "Print this shoulder at half size." |
| Schaal | Gevolg ontbreekt | Opgelost. "Can your printer keep that open?" staat onder 0.10 mm. |
| Schaal | Beeld 0 niet te herkennen | Opgelost. Het hele figuur krimpt eerst, daarna de schouder. |
| Arm | Geen vraag, geen "print" | Opgelost. "Print a moving arm. Ball or hinge?", ook in de stem. |
| Arm | Twee bewegingen zien er gelijk uit | Opgelost. "Up and down" recht van voren, "Forward and back" van boven; het verschil is direct te zien. |
| Arm | Schouderhoek opgeven | Opgelost op papier. Codex geeft 0 graden in de opening, hooguit 18 in de beweging en 12 in het slot, binnen de 20 van A1. De beelden van voren passen daarbij; zelf nameten kon niet zonder Blender. |

### Iets nieuws stuk?
Nee. De tellers "01" tot "03" zijn weg en de kleuren in Arm blijven nu gelijk. Tussenstanden in Schaal kloppen (95% is 0,19; 62% is 0,12). "3D render" en "Results vary by model." staan er nog. Geen nieuwe claims, geen stilstand van 0,8 s of langer, volume -17 tot -20 dB gemiddeld zonder oversturing. Knie is ongeveer 3 dB zachter dan de andere twee; geen bezwaar.

### Wat het beeld nog op 7 houdt
Dit stond in de eerste ronde wel in de tabel en bij Cleave, maar **niet als moet-punt. Dat is mijn omissie**, niet die van Codex. Na de opening zit het 3D-beeld nog in een smalle strook met een vervaagde rand. Het duidelijkst:
- Knie, ongeveer 8,5 tot 10,5 s: de voet valt weg aan de onderkant, terwijl daaronder een derde van het scherm leeg is.
- Schaal, stukken met schouder en doorsnede: hard afgesneden band.
- Arm, vanaf beeld 0: hals en romp zijn afgesneden, daarom is de opening een 7.

**Eén oplossing voor alle drie:** gebruik het volle beeldvlak van de opening van Knie ook in de andere stukken, met de tekst erbovenop. Is er maar tijd voor één ding, dan de voet in Knie.

### Volle maat (1080 x 1920)
**Niet gevonden, dus plaatsen kan nog niet.**
- In de repo staan alleen keurversies: Knie 450 x 800 (30 fps), Schaal en Arm 540 x 960 (25 fps). Alleen de drie openingsbeelden (.jpg) zijn 1080 x 1920. GEZIEN met ffprobe.
- Niet in de repo op main en niet bij de releases die ik nakeek (de laatste 15). In Downloads, Desktop en Video's op de pc staat bovenin de map niets nieuws.
- `samenwerking/shorts.md` zegt alleen "Masters staan buiten git". Voor R1 noemde Codex `Click-Joints-Pro-Shorts.zip` in de Codex-chat; voor R2 staat er geen bestandsnaam of controlegetal.
- Nodig van Codex: de drie R2-masters op een vindbare plek, met bestandsnaam en SHA256. Vergroot de keurversies niet.

### Blinde test
Klaar om te pushen: `organisatie/blindtest/sets/short-knie-r2-eerste.json`, `short-schaal-r2-eerste.json` en `short-arm-r2-eerste.json`. Zelfde drie concurrenten als `vroid-d3-short-eerste` (daar plek 1,0), zodat de uitslagen te vergelijken zijn. Alle beeldlinks gaven 200 (GEZIEN).

### Wat er nu moet gebeuren
1. Sets pushen en de uitslag lezen.
2. Codex levert de masters, met de strook uit het beeld.
3. Daarna is alleen een blik op de master nodig. Volgorde blijft Knie, Schaal, Arm. Zet bij Schaal in de beschrijving dat het figuur ongeveer 30 cm is en de halvering een berekening.

## Nakeuring R3

Di 22 dec 2026, 00:40 NL, dezelfde keurder. Gekeurd: de masters `knie-r3.mp4`, `schaal-r3.mp4` en `arm-r3.mp4`. Alle drie 1080 x 1920, 30 fps, SHA256 gelijk aan `SHA256SUMS-r3.txt` (GEZIEN).

| Plek | Film | Akkoord | Opening | Leesbaar | Klopt het | Beeld hele film | Slot | Blinde test opening |
|---|---|---|---|---|---|---|---|---|
| 1 | Knie | **ja** | 8 | 8 | 9 | 8 (was 7) | 8 | GESLAAGD, plek 1,0 (R2-beeld, blijft gelijk) |
| 2 | Schaal | **ja** | 8 | 8 | 9 | 8 (was 7) | 8 | GESLAAGD, plek 1,0 (R2-beeld, blijft gelijk) |
| 3 | Arm | **nee** | 7 | 8 | 9 | 7 | 8 | nieuwe opening nog niet getest |

| Vraag | Uitkomst (GEZIEN) |
|---|---|
| Vol beeldvlak overal? | Ja, in alle drie. De afgesneden strook is weg. |
| Voet in beeld, Knie 8,5 tot 10,5 s? | Ja, helemaal, bekeken van 8,3 tot 10,9 s. |
| Tekst over het beeld leesbaar? | Ja, bekeken op 390 px breed. Achter de tekst is het beeld donkerder gemaakt. Zwakste plekken, wel leesbaar: "between them." (goud op goud, Knie) en "Can your printer keep that open?" (groen op groen, Schaal). |
| Iets nieuws stuk? | Knie en Schaal: nee. Arm: ja, de nieuwe opening, zie hieronder. |
| Geluid | Zelfde stem en timing als R2 (vergelijking van het volumeverloop 0,999 of hoger). Gemiddeld -20 dB, piek onder -4,6 dB. Geen stilstand van 0,8 s of langer. |

### Arm: één moet-punt
**De nieuwe opening staat scheef.** Het hele figuur helt ongeveer 20 graden opzij en zweeft zonder voetstuk, alsof ze omvalt. Dat blijft de volle 3 s zo. Romp en benen zijn donker en de arm waar het om gaat is klein. Naast de openingen van Knie en Schaal is dit duidelijk zwakker, daarom een 7.
**Oplossing:** hetzelfde rechte camerastandpunt en voetstuk als in Knie en Schaal, met alleen de arm in groen en goud en de elleboog die buigt. De rest van Arm is goed, een 8: "Up and down" en "Forward and back" zijn duidelijk verschillend en de kleuren blijven gelijk. Alleen de eerste 3 s hoeven opnieuw.

De set `organisatie/blindtest/sets/short-arm-r3-eerste.json` staat klaar en de beeldlink gaf 200. Advies: wacht met pushen tot de opening recht staat, want deze set test het scheve beeld.

### Bij plaatsen
- Volgorde Knie, Schaal, Arm. AI-vinkje voor de synthetische stem aan, eigen meetlink per film.
- Schaal: in de beschrijving "This figure is about 30 cm; the half-size gap is a calculation. We have not tested smaller figures yet."
- Bekijk Knie na plaatsing één keer op een telefoon voor de knoppen van YouTube; die randen heb ik niet kunnen zien.

## Teksten Knie en Schaal

Di 22 dec 2026, dezelfde keurder. Gekeurd: `short-knie-invulblad.md` en `short-schaal-invulblad.md` (titel, beschrijving, tags, link). Beide: ja, met de vervangzinnen letterlijk overgenomen.

### Knie
**Akkoord: ja, met de drie vervangzinnen hieronder letterlijk overgenomen.** Zonder die zinnen nee. Geen nieuwe keuring nodig als er verder niets verandert.

| # | Nu | Oordeel | Letterlijk vervangen door |
|---|---|---|---|
| 1 | "Ten parts on the print bed. Start with two." | Mag niet. Het leest alsof er bij ons tien delen op een printbed liggen; wij printten deze set niet. | "Ten parts to print. Start with two." |
| 2 | "If that hinge fits, you know more about the other joints too." | Te veel belofte. Nek en schouders zijn kogels, geen scharnieren, en ook een ander scharnier heeft een andere maat. Eén knie zegt daar weinig over. | "That shows how this hinge fits with your printer and settings. The ball joints have a different shape, so test one of those too." |
| 3 | "If it does not, you have lost two small parts instead of a whole figure." | "Two parts" klopt: dij en scheen. "Small" klopt niet: bij een figuur van 30 cm is de scheen met schoen ongeveer 9 tot 10 cm en de dij ongeveer 5 cm (GOK, afgeleid uit het filmbeeld). | "If it does not fit, you have printed two parts, not ten." |

De tweede alinea wordt dan (neem deze volgorde over):
```
Print one knee first: the thigh and the shin, at full size, with the same settings as your final print. That shows how this hinge fits with your printer and settings. If it does not fit, you have printed two parts, not ten. The ball joints have a different shape, so test one of those too.
```

| Rest | Uitkomst |
|---|---|
| Titel | Mag. Eerlijk en zelfde vraag als de film, maar zonder de film is niet duidelijk waarvan het tien delen zijn. Beter (niet verplicht): "A figure in ten parts. Which two do you print first?" |
| Alinea over Pro | Goed. "Tries to place" en de zin over overgeslagen gewrichten passen bij claimlijst A1 en A2. |
| Korting | Goed. Superhive $13.30 en Gumroad 30% vanzelf staan als GEZIEN in `commercie/geplaatst.md` (00:05 NL); Gumroad geeft nu ook met curl 30%. Kijk op 23 dec voor 16:00 nog één keer of beide er staan. |
| Link | Goed. Geen "click the link" (claimlijst F1). Het adres is onder een Short niet klikbaar, dus de meetcode telt vooral wie het adres kopieert. In de film staat dortus.com/yt zonder meetcode; dat verkeer is niet aan Knie toe te wijzen. |
| Model en "3D render" | Goed. CC0-model en render eerlijk genoemd. |
| Tags en AI-vinkje | Goed. |
| Media | GEZIEN: `knie-r3.mp4` op dortus.com geeft 200, video/mp4, 9.744.551 bytes, even groot als de gekeurde master. |

### Schaal
**Akkoord: ja, met de twee vervangingen hieronder letterlijk overgenomen.** Zonder die twee nee.

| # | Nu | Oordeel | Letterlijk vervangen door |
|---|---|---|---|
| 1 | "That way the gap is made for the size you print." | Klopt niet helemaal. Het leest alsof Pro de speling aan de maat aanpast. Pro gebruikt de speling die je zelf in millimeters instelt, standaard 0,20, bij elke maat (GEZIEN: `eigenschappen.py` r27 tot 29, `scharnier.py` r223, `maat.py` r98, en de docs bij Clearance). | "Then the gap is the clearance you set in millimeters, 0.20 mm by default, and not a scaled-down one." |
| 2 | Titel "Print it half size and the gap halves too" | Zonder de film onduidelijk: wat is "it" en welke "gap"? | "Print a jointed figure half size? The gap halves too" |

| Rest | Uitkomst |
|---|---|
| "0.20 mm becomes 0.10 mm" en "in every joint" | Klopt. Schalen halveert elke maat, dus ook de speling in elk gewricht. |
| "Can your printer keep that open?" | Goed. Een vraag, geen printclaim. |
| "This figure is about 30 cm; the half-size gap is a calculation. We have not tested smaller figures yet." | Goed en nodig. Zelfde boodschap als dortus.com/yt. Laten staan. |
| Alinea over Pro | Goed, past bij claimlijst A1 en A2. |
| Korting, link, model, tags, AI-vinkje | Goed, zelfde oordeel als bij Knie. Kijk op 24 dec voor 16:00 of de 30% in beide winkels nog zichtbaar is. |
| Media | GEZIEN: `schaal-r3.mp4` op dortus.com geeft 200, video/mp4, 11.272.698 bytes, even groot als de gekeurde master. |

## Nakeuring R4

Di 22 dec 2026, 00:55 NL, dezelfde keurder. Gekeurd: alleen de opening van `arm-r4.mp4` (SHA256 `53664fe1...37f540d`, gelijk aan de opgave van Codex), de overgang en of de rest gelijk bleef.

**Arm: akkoord nee, nog één moet-punt.** Ook als de blinde test van het eerste beeld slaagt: die ziet één stilstaand beeld, en het probleem zit in de beweging.

| Wat | Uitkomst (GEZIEN) |
|---|---|
| Recht en op een voetstuk | Opgelost. Het figuur staat recht, het hoofd blijft vrij van de kop, de voeten en het voetstuk zijn helemaal in beeld. |
| Tekst | Leesbaar. "Shoulder and elbow" staat nu links naast de benen, in de kleuren van de arm. |
| Overgang op 3,0 s | Schoon. Zelfde soort harde wissel als in Knie en Schaal. |
| Rest gelijk aan R3 | Ja. Alleen beeld 1 tot en met 90 verschilt; de 371 beelden daarna zijn gelijk (SSIM 1,0). De stem is gelijk (samenhang 1,0). |
| **Beweegt de arm?** | **Nee.** De kop zegt "Print a moving arm." en de stem "Printing an arm that moves", maar 3 s lang draait alleen de camera. In R2 en R3 boog de elleboog hier wel. De gekleurde arm is ook klein, en wordt door het draaien nog korter in beeld. |

| Opening | Leesbaar | Klopt het | Beeld hele film | Slot |
|---|---|---|---|---|
| 7 | 8 | 9 | 8 (was 7) | 8 |

**Moet:** laat in dit rechte standpunt de onderarm buigen, vanaf ongeveer 0,3 s en binnen de 95 graden die de film al gebruikt. Laat de onderarm omhoog komen (bovenarm om zijn eigen as gedraaid), want naar voren buigen zie je van voren nauwelijks. Houd de camera stil op het standpunt van beeld 0; daar is de arm het langst. Voetstuk, kop en tekst blijven zo.
**Mag:** het figuur iets naar rechts en iets groter, zodat de gekleurde arm meer ruimte krijgt.

Daarna alleen deze 3 s nog bekijken. Verandert het eerste beeld niet, dan blijft de uitslag van de blinde test van R4 geldig.

### Tekst Arm
`short-arm-invulblad.md` is door mij geschreven en daarom door een aparte keurder nagekeken. **Tekst: akkoord ja, geen verplichte punten.** De drie verbeteringen die de keurder voorstelde zijn letterlijk overgenomen: "3D print" in de titel, "at full size and with the same settings as your final print" bij de testzin, en "tilt" in plaats van "swing" bij de schouder. De korting klopt op 26 dec om 16:00 NL; het blad heeft een vervangzin voor als die niet meer zichtbaar is of de Short later verschijnt.

## Nakeuring R5

Di 22 dec 2026, 01:15 NL, dezelfde keurder. Gekeurd: `arm-r5.mp4` (commit d06c3b91e7, SHA256 `4b76c18c...80dff1`, gelijk aan de opgave van Codex), alleen het open punt uit R4.

**Arm: akkoord ja.** Opening 8 (was 7), leesbaar 8, klopt het 9, beeld hele film 8, slot 8. De blinde test van het eerste beeld is GESLAAGD (Gemini 1,0) en blijft geldig.

| Vraag | Uitkomst (GEZIEN, tenzij anders vermeld) |
|---|---|
| Beweegt de onderarm? | Ja, duidelijk en 3 s lang. Tot ongeveer 0,3 s draait de arm om zijn eigen as, daarna buigt de onderarm omhoog, terug en weer omhoog. |
| Schok? | Nee. De verandering per beeld loopt overal geleidelijk op en af, zonder uitschieter. |
| Doorsteken? | Niet te zien. Op het hoogste punt blijft de duim net naast het haar, en mouw en romp lopen niet in elkaar. Bekeken in beeld, niet nagemeten in het 3D-model. |
| Camera stil? | Ja. Romp, benen en voetstuk blijven van beeld 1 tot en met 90 op hun plek. |
| Eerste beeld gelijk aan R4? | Ja (SSIM 1,0). |
| Binnen 95 graden? | Codex geeft 95 graden als hoogste stand. Het beeld past daarbij; zelf nameten kon niet zonder Blender. Pro gaf op dit model 0 tot ongeveer 130 graden, dus er is ruimte. |
| Overgang op 3,0 s | Schone harde wissel naar de schouder. De arm beweegt nog op het moment van de wissel; dat stoort niet en houdt het tempo erin. |
| Stem, tekst, tempo, rest | Gelijk aan R4. Het geluidsspoor is identiek, beeld 91 tot en met 461 ook, en kop en bijschrift staan op dezelfde plek. |

Geen moet-punten. Voor plaatsing nog nodig: `arm-r5.mp4` op dortus.com zetten, en op 26 dec om 15:45 de korting bekijken zoals op het invulblad staat.
