# Keuring Shorts C3 en C5, do 17 dec 2026, keurder-shorts-c35
Wat ik keurde: `week-1218/C3/` en `week-1218/C5/` (mp4, yt.txt, tiktok.txt, bron.md), `c-bron/plan-C3.json`, `plan-C5.json`.
Hoe: contactbladen 4 beelden/s (0 tot 3 s) en 1,5 beelden/s (geheel), volle beelden (C3: 0,5 / 9 / 13,5 / 15,5 / 18,3 s; C5: 1 / 5,5 / 8 / 10 / 18,5 s);
ffmpeg freezedetect (n=0,003, d=1,0 s) op het beeld boven de ondertitel; code nagelezen (`betaald/testkaart.py`, `eigenschappen.py`).
Whisper liep niet (faster-whisper botst met de geinstalleerde PyAV: `metadata_errors`); de woordondertitels in beeld volgen bron.md woord voor woord.
Lat: `formule-informatief.md` en `codex-vroid-af/vroid-neck-1080.mp4` (die opent op de figuur waarvan het hoofd los omhoog gaat: beweging en onderwerp in beeld 1).

**Akkoord: nee voor beide.** C3 hook 5, C5 hook 4.

## Deel A en B: wat voor beide geldt
| # | Bevinding | Feit of vermoeden | Zekerheid |
|---|---|---|---|
| A1 | Stem vanaf 0,0 s, grote gele kop vanaf beeld 1, eerste zin 5 woorden (C3 "Don't trust one clearance number.", C5 "Zero gap means a fused joint."). Goed. | feit | hoog |
| A2 | Getallen kloppen met de code: SPELINGEN 0.10 tot 0.30 (`testkaart.py` r13), UITLEG "Use the clearance of the one that turns without wobble" (r25), Fit test: hinge maakt vijf scharnieren (r142, r229), Clearance standaard 0.2 (`eigenschappen.py` r29). | feit | hoog |
| A3 | Getallen bovenop de proefstrip zijn goed leesbaar in de close-ups (0.10, 0.15, 0.20, 0.25, 0.30). In de brede shots (C3 1,9 tot 5,7 s en 14,8 tot 16,4 s) niet. | feit | hoog |
| A4 | Geen beeld laat de uitkomst zien: beide eindigen op een draaiende camera om stilstaande cilinders bij "Use the one that turns without wobble". Er draait niets (formuleregel 6). | feit | hoog |
| A5 | C3 en C5 delen de tweede helft: zelfde fit.mp4-stukken (4 tot 8 s, 15 tot 18 s), zelfde getal 0.10 tot 0.30 groot, zelfde slotzin. C5 vanaf 11,0 s (43 %) is een herhaling van C3. | feit | hoog |
| B1 | Beschrijvingen: "Digital files only; we did not print this ourselves." en "Voice: AI text to speech" in alle vier teksten; utm_source yt-short-c3 / tiktok-short-c3 / yt-short-c5 / tiktok-short-c5, medium short, campaign week1218. Goed. | feit | hoog |
| B2 | Geen bewering dat wij printten of dat het klikt. "Every printer prints a bit different", "too tight won't turn, too loose flops" zijn algemene uitleg zonder getal. Eerlijk. | feit | hoog |
| B3 | Geen AI-beeld, geen persoonsgegevens gezien. | feit | hoog |

---

## C3: Fit test strip
**Akkoord: nee. Hookcijfer: 5.**
Hook: kop "DON'T GUESS YOUR CLEARANCE" en 5 woorden stem zijn goed, maar het beeld van 0 tot 1,9 s is een close-up van grijze cilinders die rustig draaien. Geen fout, geen resultaat, geen figuur: wie de lat (vroid-neck) of WiseFrog kent ziet niets wat prikt. De stelling "Don't trust one clearance number" is braaf, geen "Don't ever ... like this" met de foute versie erbij.

| # | Bevinding (deel A, beeld bij zin) | Feit of vermoeden | Zekerheid |
|---|---|---|---|
| 1 | 1,86 tot 5,76 s ("Every printer...", "So print a fit test first"): de strip staat klein in het midden, ±60 % van het beeld is lege grijze vlakte (crop met pad). Getallen onleesbaar. | feit | hoog |
| 2 | Stilstand 8,9 tot 10,33 s (freezedetect, 1,43 s): de zin "Five ball joints, from 0.10 to 0.30 millimeters" duurt 4,5 s op 2 s beeld. | feit | hoog |
| 3 | 12,47 s "Same ball inside, a different gap": röntgenbeeld van één gewricht (Fit 0.20 A). Je ziet geen verschil in spleet, want er staat maar één. Het rode getal bovenop is gespiegeld en onleesbaar. | feit | hoog |
| 4 | 14,80 s "There's a hinge strip too": breed shot van beide rijen, de scharnieren zijn groene vlekjes achter de kogels. Een kijker herkent geen scharnier. | feit | hoog |
| 5 | Ondertitel "DON'T" staat op 0 tot 0,5 s half over het getal 0.15 (klein). | feit | midden |

| Vraag | Cijfer | Waarom |
|---|---|---|
| Top, op niveau van de beste? | 6 | Rustig, schoon, getallen in close-up goed, maar 4 s lege grijze ruimte, 1,4 s stilstand en drie zinnen waarbij het beeld niet laat zien wat gezegd wordt. vroid-neck heeft in elk shot het onderwerp groot. |
| Zou ik het bekijken? | 6 | Het onderwerp (eerst een proefstrip) is nuttig, maar alles is grijze cilinders zonder figuur; na 5 s weet je het en er komt niets meer bij. |
| Zou Thijs er trots op zijn? | 6 | Netjes, niet sterk; de hook is net zo braaf als de vorige waar Thijs "niet super sterk" over zei. |

Titel: "Before You Print Your VRoid Figure: Print These 5 Test Joints First": figuur en probleem ja, geen maat (cm), geen printclaim. Kan beter.

### Moet (C3)
1. **Hook 0 tot 2 s**: laat een verschil zien in plaats van draaiende cilinders. Bijvoorbeeld twee röntgen-close-ups naast elkaar, 0.10 en 0.30, waar de spleet zichtbaar anders is, met de getallen groot erbij; stem prikkender, hooguit 6 woorden ("Don't print a joint like this." over de 0.10 of "Never guess this gap.").
2. **1,86 tot 5,76 s**: de strip moet de breedte vullen (geen pad, inzoomen of andere crop) zodat de getallen leesbaar zijn.
3. **Stilstand 8,9 tot 10,33 s** weg: meer beeld onder de zin, bv. langzaam langs alle vijf getallen.
4. **12,47 s "Same ball inside, a different gap"**: toon twee of meer röntgensnedes naast elkaar (zelfde kogel, andere spleet), of verander de zin naar wat het beeld laat zien. Het gespiegelde rode getal niet in beeld.
5. **14,80 s hinge strip**: close-up van de scharnierrij, zodat je een scharnier herkent.
6. **Einde**: eindig op een uitkomst. Bv. het Clearance-veld dat op de gekozen waarde wordt gezet (paneel, echte knop), of de bovenkant die in Blender op de kogel draait. Geen claim over printen erbij.

### Kan (C3)
- Titel met maat: bv. "...Your 30 cm VRoid Figure..." (alleen als dat de maat in bron-controle is: AvatarSample_D 300 mm).
- Eén keer de figuur in beeld (waar gaat dit gewricht straks in) maakt het minder abstract.

---

## C5: speling tussen kogel en kom
**Akkoord: nee. Hookcijfer: 4.**
Hook: kop "ZERO GAP = FUSED JOINT" en stem zijn de sterkste stelling van de twee, maar het beeld spreekt het tegen: 0 tot 2 s staat een röntgengewricht met in de hoek leesbaar "Fit 0.20 A", dus een gewricht mét spleet. Er is geen vastgesmolten versie te zien. Wie goed kijkt ziet het tegendeel van wat er gezegd wordt.

| # | Bevinding (deel A, beeld bij zin) | Feit of vermoeden | Zekerheid |
|---|---|---|---|
| 1 | 0,00 s "Zero gap means a fused joint" over Fit 0.20 A (zie hook). Let op: Clearance kan in de add-on niet op 0 (`eigenschappen.py` min 0.05); een "nul"-versie moet dus iets anders zijn dan een Click Joints-snede. | feit | hoog |
| 2 | 7,21 s "Too tight, and it won't turn" gebruikt `d-5a-kogel.mp4` 0 tot 2 s: precies hetzelfde shot als 2,07 s ("A ball and socket need space"). Herhaling, en je ziet niets wat te strak is. | feit | hoog |
| 3 | 9,04 s "Too loose, and the arm flops" over de figuur in T-pose die haar arm netjes optilt (`d-4-pose`). Dat is gecontroleerd bewegen, geen flappen: beeld en zin lopen uit elkaar. | feit | hoog |
| 4 | 4,68 tot 7,21 s paneel: stilstand 5,77 tot 7,2 s (freezedetect, 1,43 s); "0.20 mm" groot ligt over de knop "Check mesh"; ondertitel "DEFAULT/MILLIMETERS" ligt over "Good fit / Hinge placed"; op ±4,7 s staat bovenaan "Click Joints" als paneelkop (klein, wel leesbaar). | feit | hoog |
| 5 | Vanaf 11,0 s zelfde beeld, getal en slotzin als C3 (zie A5). | feit | hoog |
| 6 | TikTok-kop "The 0.2 mm rule" maakt van een standaardwaarde een regel; yt.txt zegt terecht "default". | feit | hoog |

| Vraag | Cijfer | Waarom |
|---|---|---|
| Top, op niveau van de beste? | 5 | Drie van de acht zinnen hebben beeld dat niet past of herhaald is, plus stilstand en overlappende tekst. vroid-neck laat bij elke zin zien wat er gezegd wordt. |
| Zou ik het bekijken? | 5 | De vraag "too tight?" is goed, maar je krijgt het antwoord nooit te zien. |
| Zou Thijs er trots op zijn? | 5 | Hook belooft "fused" en laat het niet zien; einde is C3 opnieuw. |

Titel: "Ball Joint Too Tight? The 0.2 mm Gap on This VRoid Figure, in Blender": figuur, maat en probleem, geen printclaim. Goed.

### Moet (C5)
1. **Hook 0 tot 2 s**: laat een echte "nul spleet" zien, eerlijk: bv. de massieve staaf of het lid vóór de snede (kogel en kom één stuk, röntgen) naast de gesneden versie met 0.20, of verander de stelling naar wat te tonen is ("0.10 is too tight to turn" over de 0.10-close-up). Het label "Fit 0.20 A" niet in beeld onder "ZERO GAP".
2. **7,21 s "Too tight"**: ander beeld dan 2,07 s, bv. close-up van de 0.10 op de proefstrip.
3. **9,04 s "Too loose, the arm flops"**: beeld dat losheid toont (0.30-close-up met de grotere spleet), of de zin aanpassen; geen gecontroleerde armbeweging.
4. **4,68 tot 7,21 s paneel**: stilstand weg (cursor laten bewegen of korter); "0.20 mm" op een lege plek; ondertitel niet over paneeltekst (woord_y omhoog of crop korter); crop zonder de kop "Click Joints".
5. **Tweede helft**: niet hetzelfde als C3. Eindig op een eigen uitkomst, bv. het Clearance-veld dat van 0.20 naar de gekozen waarde gaat ("set that number here").
6. **TikTok-tekst**: "The 0.2 mm rule" vervangen door "The 0.2 mm default" (of gelijk).

### Kan (C5)
- "Fit test: ball" en "Fit test: hinge" staan al in het paneel in beeld (4,7 s): een korte klik daarop sluit mooi aan op "Print the fit test strip first".

---
Eindoordeel: beide niet plaatsen. Het onderwerp en de feiten kloppen, de teksten zijn eerlijk en compleet; wat ontbreekt is beeld dat laat zien wat gezegd wordt (een spleet die verschilt, iets wat vastzit of flapt, een uitkomst) en een hook met de fout in beeld. Na de fixes alleen de Moet-punten nakeuren.

---

## Nakeuring, do 17 dec 2026, keurder-shorts-c35
Wat ik keurde: nieuwe `C3/c3.mp4` (18,43 s) en `C5/c5.mp4` (16,23 s, nieuw onderwerp: nek als kogel), yt.txt, tiktok.txt, bron.md, plan-C3/C5.json.
Hoe: contactbladen 4/s (0 tot 3 s) en 1,5/s (geheel), volle beelden (C3 0,05 / 1,0 / 10,8 / 13,0 / 17,6 s; C5 0,05 / 9,0 / 11,0 / 12,8 / 15,8 s), extra 4/s op C3 12,4 tot 14,1 s en 3/s op 16,3 tot 18,4 s; freezedetect (n=0,003, d=1,0 s) boven de ondertitel: geen stilstand in beide.

### C3: Akkoord: nee. Hookcijfer: 4.
| Moet-punt eerste keuring | Nu | Opgelost? |
|---|---|---|
| 1 Hook | Close-up van echte kogels in kom met leesbare 0.10 en 0.15, stem "Which gap does your printer need?" (6 woorden). **Maar de grote kop "0.10 OR 0.30 MM?" staat wel in plan-C3.json en niet in de video**: op 0,05 s en 1,0 s en in alle 12 beelden van 0 tot 3 s staat alleen het ondertitelwoord. Geen grote tekst vanaf beeld 1, geen fout of verschil te zien. | nee |
| 2 Strip vult beeld | 1,83 s en verder close-ups, getallen leesbaar. | ja |
| 3 Stilstand 8,9 tot 10,3 s | freezedetect vindt niets meer; fitpan loopt langs alle vijf getallen. | ja |
| 4 "a different gap on each" | Close-ups van 0.25 en 0.30 van boven; de spleet is niet te zien, dus ook geen verschil. | nee |
| 5 Scharnier herkenbaar | 12,4 tot 14,0 s: voorgrond is de kogel 0.10/0.15, de scharnierclips staan klein en half verstopt erachter. Bij het woord "HINGE" zie je een kogel. | nee |
| 6 Uitkomst aan het eind | 16,4 tot 18,4 s paneel met Clearance 0.20; er wordt niets ingetypt, de waarde blijft 0.20. Ondertitels "WOBBLE", "THEN", "THAT", "IN" liggen over "Place joint", "Exploded view", "Good fit / Hinge placed"; kop "Click Joints" leesbaar op 16,4 tot 17 s. | half |

Deel C: 6 / 6 / 6 (beter tempo en geen stilstand, maar het belangrijkste, het verschil tussen spleten, is nergens te zien).

Moet (C3):
1. De hook-kop "0.10 OR 0.30 MM?" moet echt in beeld vanaf beeld 1 (ligt het aan maak_c.py of aan de bron zonder Blender-bovenbalk? ±3 s nakijken).
2. "Same ball, a different gap on each": toon twee röntgensnedes naast elkaar (0.10 en 0.30) waar de spleet zichtbaar verschilt, of schrap de zin.
3. "There's a hinge strip too": de scharnierrij in de voorgrond, herkenbaar als scharnier bij het woord "hinge".
4. Slot: laat het Clearance-veld echt veranderen (bv. 0.20 naar 0.25 typen) en zet ondertitels niet over paneeltekst; crop de kop "Click Joints" weg.

### C5: Akkoord: nee. Hookcijfer: 7.
Nieuw onderwerp, veel beter. Figuur groot vanaf beeld 1, kop "HER NECK CAN'T BE A HINGE" vanaf beeld 1, stem "A neck can't be a hinge." (6 woorden), hoofd beweegt met het Pro-label "Neck ±20°" in beeld. Het resultaat (een hoofd dat kantelt) zie je in de eerste 2 s; de fout (een nek als scharnier die alleen knikt) niet, daarom 7 en geen 8+.
Feiten kloppen: Neck ±20° staat in beeld en in bron-controle; kogel op de nek en kom in het hoofd zijn te zien (9,0 en 11,0 s). Titel heeft figuur, maat (30 cm) en probleem; "0.2 mm rule" is weg; beide teksten hebben de verplichte regels, avatarbron en de juiste utm (yt-short-c5, tiktok-short-c5). Geen printclaim. Geen overlap meer met C3.

| # | Bevinding | Feit of vermoeden | Zekerheid |
|---|---|---|---|
| 1 | 8,23 tot 14,1 s (kit-opname, ±36 % van de video): boven ±14 % en onder ±14 % lege grijze banden (waar de bronondertitels zijn weggesneden); het beeld is kleiner dan de rest en springt bij elke overgang. | feit | hoog |
| 2 | 8,23 s "The ball sits on top of the neck": de kogel staat onderaan tegen de rand van die grijze band, half afgesneden; het hoofd vult de bovenkant. | feit | hoog |
| 3 | 14,1 s "Ball for the neck, hinge for the knee": geen knie in beeld, weer het nekshot van het begin. Beeld en zin lopen uit elkaar op de slotzin. | feit | hoog |
| 4 | Kit-beelden komen uit `codex-vroid-af/vroid-neck-nieuw-kit.mp4`; als die Short ook live gaat, zien kijkers twee keer dezelfde onthulling van kogel en kom. | vermoeden | midden |

Deel C: 7 / 7 / 7 (op het niveau van de lat vroid-neck qua onderwerp en tempo, maar de grijze banden en het afgesneden balletje maken het middenstuk zichtbaar goedkoper; de slotzin klopt niet met het beeld).

Moet (C5):
1. Kit-shots 8,23 tot 14,1 s vullen het hele beeld (inzoomen of andere crop, geen grijze banden), met de kogel op de nek helemaal in beeld.
2. Slotzin: toon bij "hinge for the knee" een knie-scharnier (bv. `clip-2-knee-stop` met de waaier), of verander de zin naar wat in beeld is.

Kan (C5): hook naar 8+ door in de eerste 1,5 s de foute versie te tonen (een scharnier op de nek dat alleen knikt, gemaakt met de hinge-knop van Pro) en dan de kogel die kantelt.

Eindoordeel nakeuring: beide nee. C5 zit er dichtbij: twee kleine beeldfixes, geen nieuwe opname nodig. C3 mist nog de kop in de hook en laat de kern van de les (verschillende spleten, scharnierrij) niet zien.

---

## Controle moet-punten, do 17 dec 2026, keurder-shorts-c35
Wat ik keurde: `C3/c3.mp4` (14,67 s) en `C5/c5.mp4` (16,17 s). Contactblad 1,5/s per Short, volle beelden C3 0,03 en 13,8 s, C5 8,5 en 15,0 s, freezedetect (n=0,003, d=1,0 s) boven de ondertitel.

### C5: Akkoord: ja. Hookcijfer: 7.
| Moet | Nu | Opgelost? |
|---|---|---|
| 1 Kit-shots vullen het beeld, kogel heel | 8,15 tot 14,0 s vol beeld zonder banden; de kogel op de nek staat heel in beeld (8,5 s), net als de kom in het hoofd. | ja |
| 2 Slotzin bij de knie | 14,02 s staat op het knieshot met het label "Left knee 0–135°" (klopt met KNEE 135 in `figuur.py`) en de waaier. | ja |
Deel C: 8 / 8 / 8. Figuur groot, beweging vanaf beeld 1, elk shot past nu bij zijn zin.
Kan: het knieshot staat 1,7 s stil (14,03 tot 15,73 s, freezedetect), en rechts staat een halve paneelstrook ("Mesh:", "Dia", "Cle"). Smaller croppen of de knie laten buigen maakt het slot levendiger. Hook naar 8+: eerst een nek als scharnier laten zien die alleen knikt.

### C3: Akkoord: nee. Hookcijfer: 6.
| Moet | Nu | Opgelost? |
|---|---|---|
| 1 Kop vanaf beeld 1 | "0.10 OR 0.30 MM?" staat vanaf 0,03 s in beeld boven echte kogels met leesbare 0.10. | ja |
| 2 "different gap" | Zin geschrapt. | ja (vervallen) |
| 3 "hinge strip" | Zin geschrapt. | ja (vervallen) |
| 4 Uitkomst: Clearance-veld verandert | 12,6 tot 14,7 s: paneel zonder de kop "Click Joints", ondertitels in de grijze band eronder, Clearance 0.20 leesbaar. **Er verandert niets**: de waarde blijft 0.20, de cursor beweegt nauwelijks, en vanaf 13,3 s staat het beeld stil (freezedetect, 1,37 s tot het eind). De stem zegt "type that number in Clearance", maar het beeld laat dat niet zien. | nee |
Deel C: 7 / 7 / 7. De Short is nu strak en eerlijk. Alleen het slot, de enige plek waar de kijker de uitkomst ziet, is een stilstaand paneel.
Hook 6: kop en vraag vanaf beeld 1 zijn er nu, maar er is geen fout of verschil in beeld (twee kogels die er hetzelfde uitzien).

Moet (C3), één punt:
1. Slot 12,6 s tot eind: laat in het paneel de Clearance-waarde echt veranderen (bv. van 0.20 naar 0.25 typen of slepen, opnieuw opnemen met `rec_fit.py`/clip in dezelfde scene), zodat de stilstand van 13,3 s tot het eind verdwijnt en de stem klopt met het beeld.

Eindoordeel: C5 vrij om te plaatsen. C3 niet, tot het slot de waarde laat veranderen.
