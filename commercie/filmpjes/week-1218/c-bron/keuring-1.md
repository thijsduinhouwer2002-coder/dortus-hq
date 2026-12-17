# Keuring Shorts reeks C (C1, C2, C4, C6, C7), do 17 dec 2026, keurder-shorts-c
Wat ik keurde: `week-1218/C1,C2,C4,C6,C7/` (mp4, yt.txt, tiktok.txt, bron.md), montage `c-bron/maak_c.py` en `plan-C*.json`.
Hoe: contactbladen 4 beelden/s (0 tot 3 s) en 1,5 beelden/s (geheel), volle beelden op 7 s (C1), 5 s (C4), 11,5 s (C6);
faster-whisper small.en op de audio van de mp4 zelf (woordtijden); ffmpeg freezedetect (n=0,003, d=1,5 s) op het beeld boven de ondertitel;
code nagelezen in `producten/blender-gewrichten/click_joints/betaald/figuur.py`. Lat: `formule-informatief.md` en `codex-vroid-af/vroid-neck-1080.mp4` (15,3 s).

**Akkoord: nee voor alle vijf.** C2 zit er het dichtst bij (hook 8); C6 het verst.

## Wat voor alle vijf geldt
| # | Bevinding | Feit of vermoeden | Zekerheid |
|---|---|---|---|
| A1 | Stem begint op 0,0 s in alle vijf, de stem volgt de tekst in bron.md woord voor woord (whisper), 2,4 tot 2,7 woorden/s. Hook-zin: C1 6, C2 5, C4 6, C6 5, C7 6 woorden. Goed. | feit | hoog |
| A2 | Grote gele kop vanaf beeld 1 in alle vijf, staat ±2 s. Goed. | feit | hoog |
| A3 | Beschrijvingen: "Digital files only; we did not print this ourselves." en "Voice: AI text to speech" staan in alle 10 teksten; utm_source klopt per nummer (yt-short-cN, tiktok-short-cN), medium short, campaign week1218. | feit | hoog |
| A4 | Geen "elbow 135" in stem of tekst. Panelen tonen de knoppen "90° 115° 135°" onder "Or a hinge that bends up to" (C1 6 tot 8 s, d-2-beelden): dat is een keuze in de UI, geen bewering over ellebogen. Geen risico. | feit | hoog |
| A5 | Vier van de vijf eindigen op hetzelfde shot (figuur in T-pose die een arm optilt, `d-4-pose` of het einde van clip-3) terwijl de stem iets anders zegt ("fix the pose", "the pose fits the joints", "legs swing forward", "no guessing"). Het einde laat dus nergens de uitkomst van de les zien (regel 6 van de formule). | feit | hoog |
| A6 | Alle vijf gebruiken dezelfde 6 bronshots (d-5b knie-waaier, clip-3 rood been, d-3 exploded, d-5a schouder, d-2 paneel, d-4 pose). Wie er twee in een week ziet, ziet dezelfde beelden. | feit | hoog |
| B1 | Merknaam: "Click Joints" staat klein als paneelkop en als verticale tab in de d-2-shots (C4 ±4 tot 6 s, C6 ±6,5 tot 8 s, C7 ±6,7 tot 8,3 s), en "click_joi..." in het pad van de bestandslijst (C6 ±10,5 tot 13 s). Niet groot, wel leesbaar op een telefoon. | feit | hoog |
| B2 | Labels in beeld afgesneden aan de linkerrand: "ight shoulder ±20°", "Left shoulder ±" (d-2-shots in C4, C6, C7), "135°" (C1 6 tot 8 s). Oogt slordig. | feit | hoog |
| B3 | Geen persoonsgegevens gezien (pad is `/home/maker/...`). | feit | hoog |

---

## C1: "This 30 cm VRoid Girl's Knee Needs an End Stop"
**Akkoord: nee. Hookcijfer: 6.**
Hook: kop "KNEE WITHOUT A STOP?" en "Never print a knee without this." zijn goed, maar het beeld van 0 tot 2 s is een gewone knie met een groene waaier: geen fout, geen resultaat. Je ziet niet wat er misgaat.

| Vraag | Cijfer | Waarom |
|---|---|---|
| Top, op niveau van de beste? | 6 | Tempo is goed (elke ±2 s een ander shot, vaker dan de neck-Short), maar beeld en zin lopen drie keer uit elkaar en 11,8 tot 15,2 s staat stil. WiseFrog laat de foute versie zien terwijl hij "like this" zegt. |
| Zelf kijken? | 6 | Het rode "+15° past limit" is het sterkste beeld, maar komt pas op 11 s. |
| Thijs trots? | 6 | Het einde zegt "fix the pose" en toont een armbeweging. |

**Moet**
1. Hook (0 tot 2 s): open met het rode been en "+15° past limit" (clip-3 vanaf ±2,7 s, zoals C2), niet met de groene waaier. Dan is "Never print a knee without this" ook meteen te volgen.
2. 3,8 tot 6,1 s "Without a stop, it folds too far": nu een knie die maar half gebogen is (clip-2). Zet hier een been dat echt te ver doorbuigt (rood shot of de waaier voorbij 135°).
3. 11,8 tot 15,2 s: 3,4 s stilstaand beeld (freezedetect), met twee zinnen eroverheen. Knip er een ander shot of een inzoom tussen, zodat er elke 1 tot 3 s iets verandert.
4. 15,1 s tot eind "So you fix the pose in Blender": laat zien dat het been terugdraait en het rood groen wordt (het eind van de les). Nu draait de camera naar een andere weergave en tilt de figuur een arm op.
5. 6 tot 8 s: de kop "END STOP" valt over de paneelregel "2 Joint / Ball", de ondertitel "HAS/END" over "3 Fit and export"; het label "135°" is links afgesneden. Kop hoger of lager zetten, of het shot zo snijden dat het paneel buiten beeld valt.

**Kan**
- Titel is goed (figuur, maat, probleem). "Checked in Blender" mag blijven.

---

## C2: "Her Knee Bent 15° Too Far, and Blender Turned It Red"
**Akkoord: nee. Hookcijfer: 8.**
Hook: beste van de reeks. Vanaf beeld 1 het rode scheenbeen met "+15° past limit", kop "THIS KNEE BENDS TOO FAR", stem "This knee bends too far." (5 woorden). Enige zwakte: 0 tot 1,7 s is een stilstaand beeld (freezedetect).

| Vraag | Cijfer | Waarom |
|---|---|---|
| Top, op niveau van de beste? | 7 | Sterk begin, maar het rode shot staat er in totaal ±9 van de 18 s, waarvan 9,7 tot 14,4 s stil (alleen het gele "+15°" komt erbij). |
| Zelf kijken? | 7 | Eén duidelijke les (rood = voorbij de grens), maar de oplossing zie je niet. |
| Thijs trots? | 7 | Het einde toont armen die bewegen, niet de knie die weer past. |

**Moet**
1. 9,7 tot 14,4 s: 4,7 s hetzelfde stilstaande rode shot. Wissel minstens één keer: inzoomen op het label, of het moment waarop het been over 135° gaat en rood wordt (dat moment staat in clip-3 rond 2,2 tot 2,7 s).
2. 14,4 tot 16,5 s "Bring it back until the red is gone": nu draait de camera naar de gekleurde figuur in T-pose; het rood verdwijnt niet in beeld. Toon het been dat terugdraait en weer groen wordt.
3. 16,5 s tot eind "Now the pose fits the joints": nu een figuur die een arm opheft. Eindig op de knie binnen het bereik (groen, label zonder "past limit"), dat is de uitkomst.
4. 7,8 tot 9,8 s "Past that, the two parts collide": beeld is een gewone groene waaier zonder botsing. Laat de knie op de eindstop zien, of schrap de zin (er staat ook geen bron voor "collide" in bron.md).

**Kan**
- Titel heeft geen maat (formule figuur plus maat plus probleem): bijv. "Her 30 cm VRoid Figure's Knee Bent 15° Too Far".

---

## C4: "Ball or Hinge? Every Joint on This 30 cm VRoid Girl"
**Akkoord: nee. Hookcijfer: 6.**
Hook: "Don't make every joint a ball." is goede WiseFrog-vorm (6 woorden) en de kop staat vanaf beeld 1, maar het beeld is dezelfde knie-waaier als C1 en toont geen fout: geen kogel op een plek waar een scharnier hoort.

| Vraag | Cijfer | Waarom |
|---|---|---|
| Top, op niveau van de beste? | 6 | Onderwerp is goed (echte ontwerpregel), maar drie zinnen passen niet bij het beeld. |
| Zelf kijken? | 6 | De uitleg over de heupen is de enige nieuwe kennis, en daar is niets van te zien. |
| Thijs trots? | 6 | Tegenspraak in beeld en stem bij de schouder (zie moet 2). |

**Moet**
1. Hook: laat in de eerste 2 s de foute versie zien (een knie die met een kogel alle kanten op zwabbert, of ten minste kogel en scharnier naast elkaar), of open op het sterkste beeld dat je hebt.
2. 1,9 tot 4,2 s: de stem zegt "A shoulder turns in every direction" terwijl in beeld "Left shoulder ±20°" staat. Een kijker ziet 20 graden. Zeg iets dat klopt met het label (bijv. "A shoulder tilts and twists") of kies een shot zonder het label.
3. 12,5 tot 14,7 s "The thighs sit too close for a ball": nu een verre exploded view waar de dijen klein zijn. Toon de twee dijen dicht op elkaar van voren (inzoom).
4. 14,7 s tot eind "So the legs swing forward instead": nu tilt de figuur een arm op. Toon een been dat naar voren zwaait (de heup-waaier "Right hip 0–60°" uit clip-5 beweegt al).
5. 4,2 tot 6 s: labels "ight shoulder ±20°" en "Left shoulder ±" links afgesneden; paneelkop "Click Joints" leesbaar. Snijd het shot anders of kies een ander.

**Kan**
- "On this figure" (10,1 s) gaat over een andere weergave (gekleurde delen, clip-5) dan het shot ervoor; een kijker kan denken dat het een andere figuur is.

---

## C6: "One 30 cm VRoid Avatar, 10 Printable Parts, 9 Joints"
**Akkoord: nee. Hookcijfer: 4.**
Hook: verre totaalshot van een kleine exploded figuur (figuur ±1/4 van de hoogte, veel leeg grijs), "This avatar is ten parts." Geen fout, geen vraag, geen spanning. Kop "ONE AVATAR, 10 PARTS" is een feit, geen prikkel.

| Vraag | Cijfer | Waarom |
|---|---|---|
| Top, op niveau van de beste? | 5 | Het is een opsomming, geen les; regel 4 van de formule ("één ding leren, met getallen en stappen") haalt het maar half. |
| Zelf kijken? | 5 | Na 3 s weet je alles. |
| Thijs trots? | 5 | Bij "Head, body, upper arms, forearms" staat een gewone T-pose zonder aanwijzing welk deel wat is. |

**Moet**
1. Hook: geef een reden om te blijven kijken. Bijv. open op de figuur die uit elkaar schuift (exploded in beweging, ingezoomd zodat de figuur het beeld vult) met een vraag of fout ("Where do you cut a figure to print it?" of "Don't print a figure in one piece.").
2. 2,0 tot 6,5 s: bij het opnoemen van de delen moet het genoemde deel in beeld oplichten of los bewegen. Nu staat er een dichte T-pose.
3. Figuur groter in beeld: in de d-3-shots vult de figuur maar een klein deel van het staande beeld (formule regel 8: onderwerp groot).
4. 6,5 tot 8,3 s: paneelkop "Click Joints" en tab leesbaar, labels links afgesneden. Ander shot of andere snede.

**Kan**
- 10,5 tot 13,4 s bestandslijst: pad toont "click_joi...". Snijd de padregel weg.
- "Ten files, ready for your slicer" belooft net iets meer dan getest is; "Ten STL files, one per part" is veiliger.
- Titel heeft geen probleem, alleen getallen.

---

## C7: "Her Skeleton Decided Where to Cut This 30 cm Figure"
**Akkoord: nee. Hookcijfer: 5.**
Hook: "The bones decide where to cut." is een prikkelende stelling (6 woorden) en de kop staat vanaf beeld 1, maar het beeld is een draaiende figuur met oranje botten: geen snede, geen resultaat te zien.

| Vraag | Cijfer | Waarom |
|---|---|---|
| Top, op niveau van de beste? | 6 | Tempo goed (elke ±1,5 tot 2,5 s nieuw shot, geen stilstand), maar het is meer pitch dan les. |
| Zelf kijken? | 5 | "One click places them all" en "No measuring, no guessing" klinken als een advertentie (Thijs 15 dec: "ziet eruit als een ad"). |
| Thijs trots? | 6 | Twee zinnen beloven meer dan klopt (zie moet 1 en 2). |

**Moet**
1. 4,3 s "Every bend in the rig becomes a joint": klopt niet. Een VRoid-rig heeft ook botten in rug, vingers, tenen en haar; de figuur krijgt er 9 (bron.md). Bijv. "Each big bend in the rig becomes a joint."
2. 13,3 s "No measuring, no guessing.": het paneel zelf zegt "Not sure? Print a fit test first", dus over passing moet je wel testen. Vervang door de uitkomst van de les, bijv. "Ten parts, cut right at the bones." op een ingezoomde exploded view.
3. Hook: laat in de eerste 2 s zien waar de botten de sneden leggen (botten en sneden over elkaar, of de figuur die op de botten uit elkaar gaat), niet alleen een draaiende figuur.
4. 13,3 s tot eind: nu de figuur die een arm opheft (zelfde einde als C1, C2, C4). Eindig op de sneden bij de botten.
5. 6,6 tot 8,3 s: paneelkop "Click Joints" leesbaar en labels links afgesneden (zie B1, B2).

**Kan**
- "One click places them all" (6,7 s): klopt met de knop Figure from rig, maar verkoopt het product in de stem (formule regel 5). Liever "The joints go where the bones are."

---

## Samengevat
| Short | Akkoord | Hook | Top | Kijken | Trots |
|---|---|---|---|---|---|
| C1 | nee | 6 | 6 | 6 | 6 |
| C2 | nee | 8 | 7 | 7 | 7 |
| C4 | nee | 6 | 6 | 6 | 6 |
| C6 | nee | 4 | 5 | 5 | 5 |
| C7 | nee | 5 | 6 | 5 | 6 |

Voor de maker, de grootste winst in één keer: (1) elk filmpje opent met het rode "past limit"-beeld of een andere foute versie in plaats van de groene knie-waaier; (2) elk filmpje eindigt op de eigen uitkomst in plaats van het gedeelde armbeweging-shot; (3) elk beeld onder een zin laat zien wat de zin zegt. Nakeuring daarna alleen op de moet-punten.

## Nakeuring deel 1 (C6, C7), do 17 dec 2026, keurder-shorts-c
Hoe: nieuwe contactbladen (4 beelden/s 0 tot 3 s, 1,5 beelden/s geheel), volle beelden op 7,6 s en 13,5 s (C7) en 13,8 s (C6),
whisper small.en op de audio van de mp4, freezedetect (n=0,003, d=1,5 s). Alleen de moet-punten van hierboven getoetst.

### C6 (14,87 s): Akkoord: nee. Hookcijfer: 6.
Stem (whisper): "Don't print her in one piece, cut her at the joints instead. The head, the body, upper arms, forearms, thighs, and shins, 10 parts joined by 9 joints. Each part saves as its own STL file." Eerste woord 0,0 s, hook-zin 6 woorden.
| Moet uit keuring 1 | Nu | Opgelost? |
|---|---|---|
| 1. Hook met reden om te kijken | Stelling "Don't print her in one piece." en het beeld wisselt in de eerste 2 s tussen dichte figuur en uit elkaar: goed. **Maar er staat geen grote kop in beeld van 0 tot 3 s**, alleen het ondertitelwoord (de oude kop "ONE AVATAR, 10 PARTS" is weg en niet vervangen). | nee |
| 2. Genoemd deel licht op | head, body, upper arms, thighs, shins lichten oranje op met hun gewrichtlabel; forearms alleen zwak (groen aan de uiteinden), maar wel te volgen. | ja |
| 3. Figuur groter | Armen in T-pose vullen de breedte, figuur ±halve hoogte. Niet groot, wel leesbaar op een telefoon. | genoeg |
| 4. Merknaam en afgesneden labels | Geen paneel meer in beeld; bestandslijst zonder padregel; labels "Neck ±20°", "Left/Right shoulder ±20°" heel. | ja |
| Einde | Bestandslijst met 10 STL's, "10 STL" groot: de uitkomst. 12,8 s tot eind stil (±2 s, cursor beweegt), aanvaardbaar. | ja |

Cijfers: top 7, kijken 7, trots 7 (de kop ontbreekt precies waar Thijs op stuurt: "grote tekst vanaf beeld 1").
**Moet**
1. Zet een grote gele kop vanaf beeld 1 tot ±2 s, zoals in C1, C2, C4, C7, bijv. "DON'T PRINT HER IN ONE PIECE" of "WHERE DO YOU CUT HER?".
**Kan**
- "10 STL" onderin valt deels over het veld "avatar.blend" (13 tot 14,9 s); een paar pixels hoger zetten.
- Titel is nu goed (figuur, maat, probleem: "Don't Print This 30 cm VRoid Girl in One Piece").

### C7 (13,97 s): Akkoord: ja. Hookcijfer: 8.
Stem (whisper): "...Each big bend in the rig becomes a joint. The joints go where the bones bend. A ball at the shoulder. A hinge at the knee. 10 parts cut right at the bones." "Every bend" en "No measuring, no guessing" zijn weg, ook uit yt.txt en tiktok.txt. Geen stilstand (freezedetect leeg).
| Moet uit keuring 1 | Nu | Opgelost? |
|---|---|---|
| 1. "Every bend" klopt niet | "Each big bend in the rig becomes a joint." | ja |
| 2. "No measuring, no guessing" | weg; einde is "Ten parts, cut right at the bones." | ja |
| 3. Hook toont sneden | 0 tot 2 s: de figuur schuift uit elkaar (hoofd, armen, benen los) onder de kop "THE BONES DECIDE THE CUTS", stem 6 woorden. Resultaat in beeld, stelling, kop vanaf beeld 1. | ja |
| 4. Einde op de sneden | 11,7 s tot eind: exploded figuur, het einde van de les. | ja |
| 5. Merknaam en afgesneden labels | geen paneel meer; labels heel. | ja |

Cijfers: top 8, kijken 8, trots 8. Strakker dan de neck-Short: elke 1,5 tot 2,5 s nieuw beeld en een eerlijke les.
**Kan**
- 7,0 tot 8,9 s "The joints go where the bones bend": de botten zijn alleen als dunne stippellijn in de dichte figuur te zien, er staan nog geen gewrichten. Een inzoom op schouder of knie met botten zichtbaar maakt de zin sterker.
- Einde (13,5 s): de schenen vallen onderaan net uit beeld; iets uitzoomen.
- "A ball at the shoulder" toont "Left shoulder ±20°": klopt met de stem (geen bewering over alle richtingen meer).
