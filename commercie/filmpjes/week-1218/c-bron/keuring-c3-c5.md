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

## Keuring C5 huisstijl (kit), 17 dec, keurder-c5-kit
Wat ik keurde: `C5/c5.mp4` (GEZIEN 11,53 s, 1080x1920), `C5/yt.txt`, `C5/tiktok.txt`, `C5/bron.md`, `c-bron/plan-C5-kit.json` (niet gecommit, werkmap 17 dec)
Akkoord: **nee**

Werkwijze: storyboard fps=4 + tile (46 beelden, bekeken met Read), losse beelden op 0,5 / 4,6 / 6,5 / 8,5 / 11,3 s, freezedetect n=0.003 d=1.0 op crop 1080x1300 (boven de ondertitels), daarnaast gemiddeld pixelverschil per 0,2 s, en de twee Cleave-beelden (Gd28NJgyklg, JpFpqWGrtcA, oar2.jpg via curl) naast een C5-beeld.

### Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Alleen kitdelen in beeld (eigen kleur per deel: hoofd goud, romp teal, armen oranje), donkere paarse gradiënt, geen Blender-UI, geen gebruikersnaam. Geen oude nek.mp4 meer te zien. | feit | hoog | storyboard |
| A2 | Stem en beeld lopen gelijk: "tilts, nods and turns" met kantelend hoofd, "ball joint" met hoofd dat omhoog gaat, "ball sits on top" met kogel close-up, "socket inside the head" met de kom, "look around" met hoofd terug. | feit | hoog | storyboard 0 tot 11,5 s |
| A3 | freezedetect (n=0.003, d=1.0) meldt niets. Maar de kogel-close-up (5,8 tot 7,4 s) en de kom (7,6 tot 9,4 s) bewegen nauwelijks: gemiddeld pixelverschil 0,1 tot 0,45 per beeld, tegen 2 tot 4 in de rest. Voor het oog staan die twee shots samen ruim 3 s bijna stil. | feit (meting), oordeel "voelt stil" vermoeden | midden | kijken op telefoon |
| A4 | De kom (7,5 tot 9,4 s) is een sterk ingezoomde uitsnede: een vlakke goudkleurige schaal met zichtbare facetten. Niets laat zien dat dit onder in het hoofd zit; een kijker leest het niet als "socket inside the head". | feit (beeld f85) | hoog | beeld 8,5 s |
| A5 | Op 4,6 s staat de grote gele tekst BALL JOINT precies over de kogel heen: het woord bedekt het ding dat het noemt. | feit | hoog | beeld 4,6 s |
| A6 | Gerafelde randen nog zichtbaar: de goudkleurige kraag onder de kin (vast aan het hoofd) is rafelig in het openingsbeeld en weer in het slotbeeld (10 tot 11,5 s); losse haarslierten rechts rafelig. Kleiner dan de vorige versie, maar wel in het eerste en laatste beeld. | feit | hoog | beelden 0,5 en 11,3 s |
| A7 | Armen: T-pose, onderarmen en handen buiten beeld afgesneden in elk beeld met de hele figuur; je ziet oranje stompen tegen de rand. Geen sokkel in beeld (de opdracht noemt sokkel als huisstijl); de figuur is afgesneden halverwege de rok, onderaan steekt een roze stukje (been) in beeld. | feit | hoog | storyboard |
| A8 | Eindigt op een uitkomst ("Back on, and she can look around"), maar het rondkijken is klein; het laatste beeld is een T-pose met dichte ogen. Geen rustpunt of pose als slot. | feit, oordeel vermoeden | midden | slotbeeld |

### Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen graden in stem (zinnen in plan), beeld (storyboard) of tekst (grep op °, degree: niets). | feit | hoog | opdracht |
| B2 | Geen < of > in yt.txt en tiktok.txt (grep: niets). | feit | hoog | opdracht |
| B3 | utm per kanaal klopt: `utm_source=yt-short-c5` in yt.txt, `utm_source=tiktok-short-c5` in tiktok.txt, medium short, campaign week1218. | feit | hoog | meten |
| B4 | Eerlijk: "Digital files only; we did not print this ourselves", "Voice: AI text to speech", geen claim dat het klikt, geen "not print tested". Avatar CC0 met bron. | feit | hoog | regel 5 |
| B5 | Tekst zegt "These are the real parts of the free 30 cm print kit", maar de enige link gaat naar Click Joints Pro, niet naar de gratis kit. Niet onwaar, wel een gemiste link en mogelijk verwarrend. | feit | hoog | trechter (kan) |

### Deel C: zou een kijker het leuk vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | De eerste 2 s: statische T-pose, hoofd kantelt nauwelijks, gezicht met dichte, ingesneden ogen. Er gebeurt niets dat je laat blijven. | Open op het moment dat het hoofd van de kogel komt (nu 3,8 s), of een draaiende camera met delen uit elkaar | midden |
| C2 | Bijna 3,5 s van de 11,5 s zijn twee bijna stilstaande close-ups. | Camera laten draaien om kogel en kom, of het hoofd over de kogel laten zakken als één shot | midden |
| C3 | De kom is abstract. | Hoofd half doorzichtig of doorgesneden met kogel erin, zodat je ziet dat de kogel in het hoofd valt | midden |

### Deel C: is het goed genoeg?
| Vraag | Cijfer | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste? | 4 | Cleave (https://i.ytimg.com/vi/Gd28NJgyklg/oar2.jpg, https://i.ytimg.com/vi/JpFpqWGrtcA/oar2.jpg): hele figuur met sokkel en alle delen zwevend in een ingerichte ruimte met schaduw, zachte filamentkleuren, gedetailleerd model, rustige kaartjestekst. C5: figuur afgesneden aan alle kanten (armen, onderkant, geen sokkel), facetten zichtbaar in de close-ups, rafelige kraag, vlakke matcap zonder schaduw. Duidelijk onder Cleave. |
| Zou ik het bekijken op basis van dit? | 4 | Hook is een stilstaande T-pose; de uitleg is helder maar het midden staat stil. |
| Zou Thijs er trots op zijn? | 4 | Beter dan de vorige C5 (één kit, geen graden), maar niet gelijk aan Cleave. |

**Hookcijfer (eerste 2 s): 4/10.** Goede zin ("Her neck can't be a hinge"), maar het beeld eronder staat vrijwel stil.

### Moet (blokkeert akkoord)
1. Niet gelijk aan of beter dan Cleave (regel Thijs): hele figuur met sokkel in beeld, armen en handen binnen beeld (of een pose zonder T-armen tegen de rand).
2. Geen rafelige kraag onder de kin in het eerste en laatste beeld (A6).
3. Hook: in de eerste 2 s moet er iets gebeuren (hoofd los van de kogel, of draaiende camera met delen uit elkaar) (C1).
4. Kom laten lezen als "in het hoofd" (doorzicht of doorsnede, geen vlakke uitsnede met facetten) (A4).
5. Kogel- en kom-shot niet bijna stil laten staan; samen ruim 3 s nu (A3).
6. BALL JOINT-tekst niet over de kogel heen (A5).

### Kan (mag later)
- Link naar de gratis kit naast de Pro-link, nu de tekst de gratis kit noemt (B5).
- Ogen: dichte, ingesneden ogen ogen wat eng in close-up; een hoek iets van boven of opzij helpt.

## Keuring C3 huisstijl, 17 dec, keurder-c3-stijl
Wat ik keurde: `C3/c3.mp4` (GEZIEN 14,60 s, 1080x1920, 30 bps), `C3/yt.txt`, `C3/tiktok.txt`, `C3/bron.md`, `c-bron/plan-C3-stijl.json` (werkmap 17 dec, niet gecommit)
Akkoord: **nee**

Werkwijze: storyboard fps=4 + tile (59 beelden, bekeken met Read); freezedetect n=0.003 d=1.0 en ook d=0.6 op crop 1080x1500 (boven de ondertitels); losse beelden op 9,0 en 14,3 s naast de twee Cleave-beelden (Gd28NJgyklg en JpFpqWGrtcA, oar2.jpg via curl); feiten tegen `betaald/testkaart.py` en `eigenschappen.py`.

### Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Het oude moet-punt is opgelost: van 12,6 s tot eind gaat het echte veld "Clearance (mm)" van Pro in beeld van 0.20 via 0.21, 0.22, 0.23, 0.24 naar 0.25, precies onder "Then type that number in Clearance", boven de kop met 0.25. | feit | hoog | storyboard 12,75 tot 14,5 s |
| A2 | Stem en beeld lopen gelijk: "Which gap" op kop 0.10 dichtbij, "Every printer prints a bit different" en "print a fit test" op de hele strip, "from 0.10 to 0.30" met de camera langs 0.10, 0.15, 0.20, 0.25, 0.30 (het getal in beeld valt samen met het woord), "turns without wobble" met de kop 0.25 die echt op zijn kogel draait. | feit | hoog | storyboard |
| A3 | freezedetect meldt niets, ook niet met d=0.6. Na 0.25 staat het paneel nog ongeveer 1 s, met een langzame zoom. | feit | hoog | meting |
| A4 | Huisstijl klopt: eigen kleur per kop (roze, oranje, goud, blauw, teal), donkere paarse gradiënt, geen Blender-menubalk of gereedschap, alleen het uitgesneden N-paneel van Pro als bewijs. Geen gebruikersnaam in beeld. | feit | hoog | storyboard |
| A5 | Getallen op de koppen zijn leesbaar in de close-ups (0.10 tot 0.30); op de hele strip (2 tot 4,2 s) zijn ze te klein om te lezen. De paneelgetallen zijn scherp. | feit | hoog | storyboard |
| A6 | Op ongeveer 13,0 s (overgang) staat het woord WOBBLE over de regel "Collar gap" van het paneel. | feit | hoog | storyboard beeld 53 |
| A7 | Eindigt op een uitkomst: Clearance 0.25 onder kop 0.25. | feit | hoog | slotbeeld |

### Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Feiten kloppen met de code: SPELINGEN = (0.10, 0.15, 0.20, 0.25, 0.30) en UITLEG "Use the clearance of the one that turns without wobble" (`testkaart.py` r13 en r25); er is een knop "Fit test: hinge" (r229); speling_mm heet "Clearance (mm)", standaard 0.2 (`eigenschappen.py` r27 tot 29), zoals het paneel begint. | feit | hoog | regel 5 |
| B2 | Geen < of > in yt.txt en tiktok.txt (grep: niets). | feit | hoog | opdracht |
| B3 | utm per kanaal: `yt-short-c3` en `tiktok-short-c3`, medium short, campaign week1218. | feit | hoog | meten |
| B4 | Eerlijk: "Digital files only; we did not print this ourselves", "Voice: AI text to speech"; geen claim dat het klikt of dat wij printten; geen "not print tested". bron.md zegt zelf dat het draaien een Blender-beweging is. | feit | hoog | regel 5 |
| B5 | Titel noemt "Before Your VRoid Figure", maar in de video komt geen figuur voor. Niet onwaar, wel een belofte die het beeld niet waarmaakt. | feit | hoog | kan |

### Deel C: zou een kijker het leuk vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Hook is helder: vraag "0.10 OR 0.30 MM?" boven een bewegende close-up van de kop 0.10. Maar wie geen printer heeft, snapt in 2 s niet waarom dit over een figuur gaat. | Eerste beeld: een VRoid-figuur in delen die overgaat in de strip, of de kop die op de kogel valt | midden |
| C2 | Het is een rij grijze cilinders met gekleurde doppen op een kale grijze plaat met harde rand; de kogels en sokkels tonen facetten, geen schaduw. Het ziet eruit als een testobject, niet als iets wat je wilt hebben. | Zachte schaduw, gladde (subdiv) kogels, sokkel of mat in plaats van de kale plaat, eventueel de figuur op de achtergrond | midden |
| C3 | Het slot is sterk: je ziet het getal tikken van 0.20 naar 0.25. Dat is het beste moment van de video. | laten zo | klein |

### Deel C: is het goed genoeg?
| Vraag | Cijfer | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste? | 5 | Cleave (https://i.ytimg.com/vi/Gd28NJgyklg/oar2.jpg, https://i.ytimg.com/vi/JpFpqWGrtcA/oar2.jpg): gedetailleerde figuren in delen, in een ingerichte ruimte met muur, snijmat, zachte schaduw en sokkel, rustig kaartje als tekst. C3 (9,0 en 14,3 s ernaast gelegd): strak en netjes in onze huisstijl, maar platte Workbench-render zonder schaduw, facetten op de kogels, een kale grijze plaat, en geen figuur. Duidelijk onder Cleave. |
| Zou ik het bekijken op basis van dit? | 6 | Wie al print en een figuur wil maken, blijft hangen bij de getallen en het tikkende veld. Een gewone kijker niet. |
| Zou Thijs er trots op zijn? | 6 | Het oude moet-punt is netjes opgelost en de uitleg klopt, maar het beeld haalt Cleave niet. |

**Hookcijfer (eerste 2 s): 6/10.** Goede vraag in beeld en beweging, maar alleen een dop op een cilinder; geen figuur, geen droom.

### Moet (blokkeert akkoord)
1. Niet gelijk aan of beter dan Cleave (regel Thijs): de strip moet er als een mooi ding uitzien, met zachte schaduw, gladde kogels zonder facetten en geen kale grijze plaat met harde rand (C2). Alle cijfers in deel C zijn onder 8.
2. Hook: laat in de eerste 2 s zien waarvoor het is (de figuur, of de kop die op de kogel valt), niet alleen een dop (C1).
3. WOBBLE niet over de paneelregel "Collar gap" laten vallen bij de overgang op 13,0 s (A6).

### Kan (mag later)
- Een kort beeld van een VRoid-figuur, nu de titel "Before Your VRoid Figure" belooft (B5).
- Op de hele strip (2 tot 4,2 s) zijn de getallen te klein; even naar één getal inzoomen of het getal groot erbij.

Eindoordeel: het oude moet-punt (veld verandert echt) is opgelost en de feiten kloppen, maar C3 is niet vrij om te plaatsen tot het beeld naast Cleave standhoudt.

## Keuring C5 studio, 17 dec, keurder-c35-studio
Wat ik keurde: `C5/c5.mp4` (GEZIEN 13,50 s, 1080x1920, 30 bps), `C5/yt.txt`, `C5/tiktok.txt`, `C5/bron.md`, `c-bron/plan-C5-studio.json` (werkmap 17 dec, niet gecommit)
Akkoord: **nee**

Werkwijze: storyboard fps=4 + tile (54 beelden, bekeken met Read); losse beelden op 0,3 / 6,8 / 8,0 / 8,4 / 9,0 / 10,0 / 13,3 s; freezedetect n=0.003 d=1.0 op crop 1080x1300; gemiddeld pixelverschil per 0,27 s (tblend + signalstats, zelfde crop); beide Cleave-beelden (Gd28NJgyklg, JpFpqWGrtcA, oar2.jpg via curl) en C7 (4,0 s) ernaast; beide links met curl.

### Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Studioscène als C7: hele figuur op de sokkel, groene snijmat, donkere wand, lichtbundel. Alleen kitdelen. Geen graden in stem, beeld of tekst (grep op °, degree: niets). | feit | hoog | storyboard, grep |
| A2 | Kom in het hoofd is nu leesbaar: doorsnede met de voorste helft van het hoofd weg, de klokvormige holte zakt over de kogel (7,7 tot 9,4 s). Opgelost t.o.v. de vorige keuring. | feit | hoog | beelden 8,0 / 8,4 / 9,0 s |
| A3 | Rafelige kraag weer in beeld: op 9,6 tot 11 s (close-up "Back on, and she can look around") zit onder de kin een getrapte, gerafelde kraag met gaatjes, plus getrapte haarpunten rechts. De opdracht zegt: geen rafelige kraag in beeld. | feit | hoog | beeld 10,0 s |
| A4 | Bijna stilstand in het kogelshot: pixelverschil 0,19 tot 0,36 van 6,1 tot 7,5 s (en 0,7 tot 1,4 van 5,1 tot 6,1 s), tegen 2 tot 13 in de rest. freezedetect meldt niets, maar voor het oog staat de kogel ruim 1,4 s stil. Zelfde orde als wat de vorige keuring "bijna stil" noemde. | feit (meting) | hoog | meting, storyboard rij 3 |
| A5 | Hook: 0 tot 1,3 s een kleine hele figuur in T-pose, camera draait heel langzaam (pixelverschil 0,5 tot 1,0); het kantelen van het hoofd is op die grootte niet te zien. Er gebeurt pas echt iets vanaf 1,6 s. Opdracht: begin met beweging. | feit (meting), oordeel vermoeden | midden | kijken op telefoon |
| A6 | Ondertitels raken de kogel: "IS" (8,2 tot 8,5 s) staat op de steel direct onder de kogel, "THE" (9,0 s) idem, en in het storyboard (8,25 s) half over de kogel. Opdracht: geen tekst over de kogel. | feit | hoog | beelden 8,4 en 9,0 s |
| A7 | Eindigt op de losse delen (tien delen uit elkaar op de sokkel, camera draait). Linker onderarm valt in het slotbeeld deels buiten de rand. | feit | hoog | beeld 13,3 s |
| A8 | Doorsnede: het snijvlak is één grote vlakke gele vorm met gerafelde haarslierten aan de rand; leest technisch, niet mooi. | feit, oordeel vermoeden | midden | beeld 9,0 s |

### Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen < of > in yt.txt en tiktok.txt (grep: niets). | feit | hoog | opdracht |
| B2 | yt.txt heeft de gratis kit (`utm_source=yt-short-c5-kit`) naast Pro (`utm_source=yt-short-c5`); curl: beide 200. Kitpagina "Free poseable VRoid anime figure to 3D print", prijs 0.0, noemt 10 STL; Pro-pagina laadt. tiktok.txt eigen bron `tiktok-short-c5`. | feit | hoog | meten |
| B3 | Eerlijk: "Digital files only; we did not print this ourselves", "Voice: AI text to speech", geen claim dat het klikt of dat wij printten, geen "not print tested", avatar CC0 met bron. | feit | hoog | regel 5 |
| B4 | "the real parts of the free 30 cm print kit" klopt met de kitpagina (10 STL). | feit | hoog | regel 5 |

### Deel C: zou een kijker het leuk vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | De doorsnede is het sterkste moment: je ziet de kom over de kogel zakken. | open hiermee, of met het hoofd dat van de kogel opstijgt (nu 3,8 s) | midden |
| C2 | Het kogelshot (5 tot 7,5 s) is een groene kogel op een steel die stilstaat. | camera om de kogel laten draaien of meteen doorsnijden naar de kom | klein |
| C3 | Slot met tien delen in de studio is mooi en in lijn met C7. | laten zo | klein |

### Deel C: is het goed genoeg?
| Vraag | Cijfer | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste? | 6 | Naast Cleave (https://i.ytimg.com/vi/Gd28NJgyklg/oar2.jpg, https://i.ytimg.com/vi/JpFpqWGrtcA/oar2.jpg) en C7: de wijde shots en het slot halen het niveau van C7. Maar de close-ups tonen wat Cleave nooit laat zien: een gerafelde kraag, getrapte haarpunten, een vlak geel snijvlak met rafelranden. |
| Zou ik het bekijken op basis van dit? | 6 | Hook staat 1,3 s nagenoeg stil, midden staat 1,4 s stil; de doorsnede maakt veel goed. |
| Zou Thijs er trots op zijn? | 6 | Kom, kit en links zijn opgelost, maar drie eisen van de opdracht (kraag, stilstand, tekst bij de kogel) niet. |

**Hookcijfer (eerste 2 s): 5/10.** Sterke zin, maar een kleine T-pose die langzaam draait; het kantelen zie je niet.

### Moet (blokkeert akkoord)
1. Geen rafelige kraag in beeld: de close-up 9,6 tot 11 s toont een gerafelde kraag met gaatjes onder de kin (A3).
2. Geen bijna stilstand: het kogelshot staat van 6,1 tot 7,5 s nagenoeg stil (pixelverschil 0,19 tot 0,36) (A4).
3. Hook moet met zichtbare beweging beginnen: nu 1,3 s een kleine T-pose met trage camera (A5).
4. Geen tekst over de kogel: de ondertitels "IS" en "THE" staan op 8,2 tot 9,0 s op of tegen de kogel en zijn steel (A6).
5. Elk cijfer in deel C is onder 8 (regel Thijs).

### Kan (mag later)
- Snijvlak van de doorsnede minder vlak of met een lijn langs de rand, en de haarslierten aan de rand wegwerken (A8).
- Linker onderarm binnen beeld in het slotbeeld (A7).

## Keuring C3 studio, 17 dec, keurder-c35-studio
Wat ik keurde: `C3/c3.mp4` (GEZIEN 14,70 s, 1080x1920, 30 bps), `C3/yt.txt`, `C3/tiktok.txt`, `C3/bron.md`, `c-bron/plan-C3-studio.json` (werkmap 17 dec, niet gecommit)
Akkoord: **nee**

Werkwijze: storyboard fps=4 + tile (59 beelden, bekeken met Read); losse beelden op 0,6 / 1,3 / 3,0 / 7,0 / 11,5 / 12,9 / 13,1 / 14,5 s; freezedetect n=0.003 d=1.0 op crop 1080x1300; pixelverschil per 0,27 s; Cleave-beelden en C7 ernaast; feiten tegen `betaald/testkaart.py` en `eigenschappen.py` (vorige keuring B1, ongewijzigd); link met curl.

### Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | VRoid-figuur op de sokkel in de hook, strip ervoor op de snijmat; de vijf koppen vallen op hun kogel (1,3 tot 1,9 s). De titel "Before Your VRoid Figure" wordt nu waargemaakt. | feit | hoog | beeld 1,3 s, storyboard |
| A2 | Strip in de studio (snijmat, sokkel, benen van de figuur erachter). Schaduw is zwak: de koppen hebben vorm door licht, maar slagschaduw op de mat is nauwelijks te zien. | feit, oordeel vermoeden | midden | beeld 3,0 s |
| A3 | Getallen 0.10 tot 0.30 leesbaar in de close-ups (reliëf in dezelfde kleur, laag contrast; 0.15 valt op 7,0 s deels buiten beeld). Op de wijde shots niet leesbaar. | feit | hoog | storyboard rij 3 en 4, beeld 7,0 s |
| A4 | Ondertitels en getallen lopen uit de pas: "0.10" staat in beeld terwijl de camera op de kop 0.20 staat (8,0 tot 8,5 s), en "0.30" terwijl de kop 0.25 in beeld is (9,0 tot 9,5 s); daarna "MILLIMETERS" over 0.25 en 0.30. De kijker leest dus 0.30 onder een kop met 0.25. | feit | hoog | storyboard rij 4 |
| A5 | Het echte veld "Clearance (mm)" van Pro gaat van 0.20 via 0.21, 0.23, 0.24 naar 0.25 (12,9 tot 14,5 s), onder kop 0.25. | feit | hoog | beelden 12,9 / 13,1 / 14,5 s |
| A6 | WOBBLE staat niet meer over de paneelregel: de overgang op 12,8 s is een harde snede, WOBBLE eindigt op de kop. Opgelost. | feit | hoog | beeld 12,9 s, storyboard |
| A7 | freezedetect meldt niets. Eerste 1,2 s: kleine T-pose met strip, pixelverschil 0,5 tot 1,5: de val zelf zit pas op 1,3 tot 1,9 s en is klein in beeld. | feit (meting) | hoog | meting |
| A8 | Rok met gerafelde zoom en gaatjes zichtbaar in 2 tot 4 s (benen achter de strip). | feit | hoog | beeld 3,0 s |

### Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Feiten kloppen: vijf spelingen 0.10 tot 0.30, "turns without wobble", Clearance standaard 0.2 (testkaart.py, eigenschappen.py; zie vorige keuring B1, tekst ongewijzigd). | feit | hoog | regel 5 |
| B2 | Geen < of > in yt.txt en tiktok.txt (grep: niets). | feit | hoog | opdracht |
| B3 | utm `yt-short-c3` en `tiktok-short-c3`; curl op de Pro-link: 200. | feit | hoog | meten |
| B4 | Eerlijk: "Digital files only; we did not print this ourselves", "Voice: AI text to speech"; bron.md zegt dat vallen en draaien Blender-beweging is; geen klikclaim. | feit | hoog | regel 5 |

### Deel C: zou een kijker het leuk vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | De val van de koppen is het beste haakje, maar zit laat en klein. | open met een close-up van een kop die op zijn kogel valt, figuur erachter | midden |
| C2 | Van 5,8 tot 12,8 s alleen grote gekleurde cilinders; de figuur komt pas als voeten terug. | tussendoor één keer de figuur, of de strip met figuur scherper achter | midden |
| C3 | Het tikkende veld 0.20 naar 0.25 blijft het sterkste slot. | laten zo | klein |

### Deel C: is het goed genoeg?
| Vraag | Cijfer | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste? | 7 | Naast Cleave (https://i.ytimg.com/vi/Gd28NJgyklg/oar2.jpg, https://i.ytimg.com/vi/JpFpqWGrtcA/oar2.jpg) en C7: ruimte, mat en sokkel zijn er nu, veel beter dan de vorige C3. Maar zwakke slagschaduw, reliëfgetallen met laag contrast en een gerafelde rok; Cleave heeft zachte schaduw onder elk deel. |
| Zou ik het bekijken op basis van dit? | 7 | Voor wie print duidelijk en nuttig; het uit-de-pas lopen van de getallen in het midden haalt je eruit. |
| Zou Thijs er trots op zijn? | 7 | Drie van de vier oude punten zijn opgelost; de getallen-sync is een nieuwe, zichtbare fout. |

**Hookcijfer (eerste 2 s): 6/10.** Figuur en vraag staan er meteen, maar de eerste 1,2 s staat bijna stil en de val is klein.

### Moet (blokkeert akkoord)
1. Ondertitel en getal in de pas: "0.10" en "0.30" mogen niet onder de koppen 0.20 en 0.25 staan (8,0 tot 9,5 s) (A4).
2. Hook: de val van de koppen eerder en groter, niet 1,2 s een kleine stilstaande T-pose (A7).
3. Elk cijfer in deel C is onder 8 (regel Thijs): duidelijker slagschaduw onder strip en koppen (A2).

### Kan (mag later)
- Getallen op de koppen met meer contrast (donkerder reliëf of iets van opzij belicht) (A3).
- Gerafelde rokzoom buiten beeld houden (A8).

## Nakeuring C5 studio, 17 dec
Keurder: keurder-c35-studio. Wat ik keurde: nieuwe `C5/c5.mp4` (GEZIEN 13,50 s), `c-bron/plan-C5-studio.json`. Alleen de 5 moet-punten van "Keuring C5 studio".
Akkoord: **nee**

Werkwijze: storyboard fps=4 + tile (54 beelden, Read); freezedetect n=0.003 d=1.0 op crop 1080x1300: niets; pixelverschil per 0,27 s op dezelfde crop; losse beelden 0,9 / 2,8 / 8,4 / 10,0 / 13,3 s, plus uitsneden op volle resolutie van de hals op 2,8 en 10,0 s; Cleave (Gd28NJgyklg, JpFpqWGrtcA) en C7 ernaast.

| Moet | Opgelost? | Bewijs |
|---|---|---|
| 1. Geen rafelige kraag in beeld | **nee, deels** | "Back on" (9,6 tot 11 s) is nu bovenlijf naar hele figuur: de kraag is kleiner in beeld en minder storend. Maar op volle resolutie zitten er op 10,0 s nog donkere gaatjes en korrel in de kraag onder de kin. In de close-up "nods and turns" (1,6 tot 3,7 s, beeld 2,8 s) is dezelfde kraag groot in beeld: donkere stipjes, korrelige vlekken en getrapte haarpunten ernaast. Die close-up stond er de vorige keer ook; ik heb hem toen gemist, maar de eis van de opdracht ("geen rafelige kraag in beeld") geldt voor het hele filmpje. |
| 2. Geen bijna stilstand | ja | Kogelshot 5,1 tot 7,5 s: pixelverschil 0,84 tot 2,28 (was 0,19 tot 0,36); in het storyboard draait de camera zichtbaar door tot de snede. Laagste stuk in de hele video 0,84. |
| 3. Hook met zichtbare beweging | ja | 0 tot 1,5 s pixelverschil 1,6 tot 2,0 (was 0,5 tot 1,0); in het storyboard draait de camera vanaf beeld 1 om de hele figuur op de sokkel. |
| 4. Geen tekst over de kogel | ja | Ondertitels bij de doorsnede staan nu op y 1780, ruim onder kogel en steel ("IS" op 8,4 s, "THE"/"HEAD" in het storyboard). |
| 5. Deel C onder 8 | nee | zie cijfers |

### Deel C: is het goed genoeg?
| Vraag | Cijfer | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste? | 7 | Wijde shots, kogelshot en slot nu op het niveau van C7 en in de buurt van Cleave (https://i.ytimg.com/vi/Gd28NJgyklg/oar2.jpg, https://i.ytimg.com/vi/JpFpqWGrtcA/oar2.jpg). De close-up op 1,6 tot 3,7 s toont kraag en haarpunten die Cleave nooit zo dichtbij laat zien. |
| Zou ik het bekijken op basis van dit? | 7 | Het loopt nu door van begin tot eind; de doorsnede blijft het sterkste moment. |
| Zou Thijs er trots op zijn? | 7 | Vier van de vijf punten zijn opgelost; de gerafelde hals in de close-up valt op een telefoon nog op. |

**Hookcijfer (eerste 2 s): 6/10** (was 5). Er beweegt nu meteen iets, maar het blijft een kleine T-pose op afstand.

### Moet (blokkeert akkoord)
1. Geen rafelige kraag in beeld, ook niet in de close-up "nods and turns" (1,6 tot 3,7 s): daar zijn gaatjes, korrel en getrapte haarpunten onder de kin goed te zien. Opties: die close-up wijder maken zoals "Back on", of een hoek waarbij de kin de kraag afdekt. Op 10,0 s zijn ook nog kleine gaatjes te zien.
2. Elk cijfer in deel C onder 8 (regel Thijs); dit volgt grotendeels uit punt 1.

### Kan
- Snijvlak van de doorsnede en de haarslierten aan de rand (blijft van de vorige keuring).
