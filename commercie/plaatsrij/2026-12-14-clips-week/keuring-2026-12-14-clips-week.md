# Keuring clips-week (7 staande clips, 15 tot 21 dec), 14 dec 2026, aparte keurder
Wat ik keurde: `commercie/plaatsrij/2026-12-14-clips-week/clip-1` t/m `clip-7` (.mp4), gemaakt met `commercie/filmpjes/clips-week/maak_clips.py`, en de bijschriften uit `commercie/plaatsrij/2026-12-14-clips-week.md` en de opdracht.
Hoe: ffprobe (alle 1080x1920, 30 fps, geen geluid; duur 11,57 / 10,40 / 10,10 / 10,30 / 10,20 / 12,07 / 14,77 s). Per clip een contactblad op 2 beelden per seconde, het eerste beeld op ware grootte, en waar nodig stroken per 0,1 s of losse beelden (clip-1 3 tot 11,5 s; clip-2 einde; clip-3 begin per beeld en einde; clip-4 4,0 tot 5,0 s, 9,0 s en het einde; clip-5 3 tot 4,5 s). Alles met Read bekeken. Naast de Shorts-thumbnails 83chURmnMLU en DRkoNLDzLhc gelegd (curl, i.ytimg.com). `dortus.com/tt` en `dortus.com/yt/?utm_source=shorts-clip-1216` geven 200 (curl). Geen Blender gestart, niets gebouwd.

Akkoord per clip (een nee blokkeert de andere niet):
| Clip | Dag | Akkoord | Cijfers (top / zelf kijken / Thijs trots) |
|---|---|---|---|
| clip-1 avatar one click | 15 dec | **nee** | 6 / 6 / 6 |
| clip-2 knee stop | 16 dec | **ja** | 8 / 8 / 8 |
| clip-3 red past limit | 17 dec | **nee** (alleen het eerste 0,3 s) | 7 / 8 / 7 (na Moet 3: 8 / 8 / 8) |
| clip-4 STL per part | 18 dec | **nee** | 7 / 7 / 7 |
| clip-5 joints from skeleton | 19 dec | **ja** | 8 / 8 / 8 |
| clip-6 free vs pro | 20 dec | **ja** | 8 / 8 / 8 |
| clip-7 avatar to STL | 21 dec | **nee** (alleen de plek van "processing time cut") | 7 / 8 / 8 (na Moet 2: 8 / 8 / 8) |

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | **clip-1: Exploded view gaat aan, uit en weer aan.** Onder "One click: a posable figure" (3,25 tot 11,57 s) staat de figuur eerst uit elkaar (knop blauw), rond 6,5 s klikt de muis hem uit (figuur gaat dicht), rond 9,5 s weer aan. Ruim 8 s dezelfde T-pose met alleen een knop die aan en uit gaat. Dit is precies punt A4/Moet 1 van de keuring van de demo (14 dec), die daar met knippen is opgelost; de clip is gemaakt uit de ongeknipte film van 37 s (`maak_clips.py`: delen 0,3 tot 3,55 en 3,7 tot 12,0). | feit | hoog | strook clip-1 3 tot 11,5 s per 0,5 s |
| A2 | clip-1 goed: de muis staat op 3,0 s op de knop "Figure from rig" vlak voor de knip; de klik is nu wel te zien (in de demo niet). Eerste beeld: de gekleurde VRoid-avatar, groot, met titel "Your VRoid avatar in Blender". | feit | hoog | |
| A3 | clip-2: ingezoomd op het been, "Left knee 0–135°" met de groene boog, Bend van 0 naar 134,67 (paneel leesbaar op 7 s), de schenkel zwaait mee. Klopt met "The knee stops at 135°" en met GEZIEN knie_stop 135,04 (film.json). Het hoofd valt buiten beeld tot ±8,5 s: bedoeld (inzoomen op de knie), geen fout. Laatste ±1,5 s: uitgezoomd naar de hele figuur, paneel schuift en springt op het laatste beeld. | feit | hoog | |
| A4 | **clip-3: het eerste 0,3 s (9 beelden) is een ander shot**: de blauwe figuur van voren met een gele cirkel om de nek en gekleurde schouders, uit het deel ervoor in de Reddit-film. Daarna pas de knie van opzij. Op TikTok is het eerste beeld standaard de omslag; dit beeld zegt niets over "Push the knee past its stop" en de gele cirkel zonder uitleg leest als een fout. | feit | hoog | strook per beeld 0 tot 0,7 s |
| A5 | clip-3 verder sterk: knie gebogen, vanaf ±2 s de schenkel rood met "+15° past limit" naast "Left knee 0–135°", 4,5 s lang in beeld. Klopt met de geplande tekst. Laatste 3,5 s: dezelfde avatar met textuur draait rond met gebogen been, onder "Check it in Blender, before you print". | feit | hoog | |
| A6 | clip-3 "Red shows where parts hit": rood betekent in de add-on "voorbij de ingestelde grens" (`scharnier_boog.py`: "+N° past limit" als pose > grens), geen botsingstoets van de meshes. De gekeurde Reddit-tekst (5 dec) zei "it turns red where the parts would hit", dus binnen wat eerder akkoord was, maar het randje. | feit (wat rood is); vermoeden (hoe een kijker het leest) | midden | |
| A7 | **clip-4: het laatste ±0,4 s (±12 beelden) is een leeg 3D-venster** ("User Perspective", de figuur afgesneden aan de rechterrand). Dit is punt A8/Moet 2 van de demo-keuring: de clip neemt 26,6 tot 36,9 s uit de ongeknipte 37 s-film. Op TikTok loopt de clip rond, dus dit lege beeld komt elke ronde terug. | feit | hoog | strook clip-4 9,5 s tot eind |
| A8 | clip-4: de lijst toont precies 10 STL's (Body_head, Body_torso, 2x upper_arm, 2x forearm, 2x thigh, 2x shin) in `/home/maker/Documents/VRoid/click_joints/`, leesbaar op ware grootte (9,0 s). Klopt met "10 parts, 10 STL files" en GEZIEN 10 in export_nieuw. De knop "Import STL" valt buiten de uitsnede, goed. Rond 4,5 s staat een fractie het File-menu met submenu open (op het contactblad), te snel om te lezen. Eerste 4,5 s: stilstaande T-pose, de klik op Export STL is klein (±1,5 s). | feit | hoog (lijst), midden (menu) | |
| A9 | clip-5: gekleurde delen (hoofd en romp één blauw deel, armen en benen per deel), "Right hip 0–60°", dan ingezoomd op de lijst "8 joints": Left/Right elbow Hinge 0–135°, Left/Right knee Hinge 0–135°, Left/Right shoulder Ball ±20°, Left/Right hip Hinge 0–60°. Klopt met "9 parts, 8 joints (shoulders, elbows, hips, knees)". Lijst leesbaar op een telefoon (zelfs op het contactblad). "one click" zelf is niet te zien (de clip toont het gevolg), net als in de gekeurde Reddit-film. | feit | hoog | |
| A10 | clip-6: ongewijzigd de gekeurde film van 10 dec (bestand 918,5 KB, zelfde grootte als `gratis-vs-pro-staand.mp4`). Boven houten ledenpop met één ring, onder de robot met skelet, dan alle gewrichten met graden. Begint met de robot zonder gewrichten en een close-up van een arm: de versie voor `2026-12-10-social-film.md` begon na die keuring op 4,0 s (resultaat eerst); deze clip doet dat niet. | feit | hoog | |
| A11 | clip-7: avatar (muis op Figure from rig op ±3 s), gesneden figuur met "processing time cut", knie van 0 naar ±135, lijst met 10 STL's tot het eind. Geen Exploded-heen-en-weer, geen leeg eindbeeld. Eerste ±1,5 s van "One STL per part" is de map nog leeg (er wordt naar `click_joints` geklikt). | feit | hoog | |
| A12 | **"processing time cut" (clip-1 en clip-7) staat in de onderste 350 px en rechts**: `maak_clips.py` zet hem rechts uitgelijnd op x 1050, y 1696, korps 30. Op TikTok ligt daar het bijschrift en rechts de knoppenkolom en het muziekschijfje; op Shorts de titel en de knoppen. Op de telefoon is hij dan (deels) weg, terwijl het juist de eerlijkheidsregel over de knip is. In de demo (gekeurd) stond hij onder de titel. Het bijschrift noemt "processing time cut" wel, maar op TikTok is dat na twee regels ingeklapt ("meer"). | feit (plek), vermoeden (hoeveel bedekt) | hoog (plek), midden (bedekking) | telefoon-screenshot van een concept in TikTok |
| A13 | Veilige zone verder: titels staan op y 250 tot ±490, boven het venster, vrij van de TikTok-kop ("Following / For You") en de knoppen. Figuur staat links in het venster (x 0 tot ±730), vrij van de knoppenkolom rechts; het paneel rechts valt deels onder de knoppen, dat is geen hoofdzaak. "Real screen recording in Blender" (y 1780) valt onder het bijschrift; het bijschrift zegt het zelf ook. clip-6: de onderkant van de robot (benen, "120°") valt in de onderste 350 px. | feit (plek), vermoeden (bedekking) | midden | |
| A14 | Bijschriften kloppen met het beeld: clip-2 "end stop at 135°" (GEZIEN 135,04), clip-4 "10 parts, 10 files" (GEZIEN), clip-5 "9 parts, 8 joints (shoulders, elbows, hips, knees)" (lijst in beeld). Kleine afwijking: het plan-bestand heeft bij clip-7 "VRoid avatar in, one STL per part out", de opdracht "VRoid avatar to one STL per part"; allebei goed. Links: `/tt` zet zelf utm_source=tiktok, `/yt/` geeft utm_source door; beide 200. | feit | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen bewering dat wij printten of dat het klikt: geen "snap", "clicks together", "print tested", geen foto die op een print lijkt. "before you print" (clip-3) is een aanwijzing voor de koper. | feit | hoog | 5 |
| B2 | Niets uit v1.3: in beeld alleen 1.2.25-knoppen (Ball, Pin, 90/115/135°, Flip bend, Fit test, Exploded view, Show bend range, STL/3MF, Figure joints). Geen dubbele knie, geen voorbeeld van de snede, geen elastiekkanalen, geen wisselgezichten, geen vrije gradeninvoer. | feit | hoog | 5, masterplan |
| B3 | Geen AI-beeld, -stem of -muziek: alle beelden zijn schermopnames uit Blender (VRoid AvatarSample_D CC0, de Reddit-avatar, de robot en ledenpop uit de gekeurde film). Tekstlagen zijn Poppins (OFL). AI-markering "nee" past bij een echte schermopname; vraagt een platform letterlijk of AI bij het maken is gebruikt, dan eerlijk ja (regel 5). | feit | hoog | 5 |
| B4 | "processing time cut" staat wel in clip-1 en clip-7, waar het rekenwerk is weggeknipt, maar op een plek die het platform bedekt (A12). In clip-2 tot 6 is geen rekenwerk weggeknipt: clip-4 en clip-2 zijn één doorlopend stuk; clip-5 en clip-3 komen uit de gekeurde Reddit-film. | feit | hoog | 5 (eerlijk over de knip) |
| B5 | Geen persoonsgegevens: `/home/maker/...` en `/tmp/r67b/export` zijn CI-paden; "Happy with it? Superhive / Gumroad" in het paneel is openbaar. | feit | hoog | 2 |
| B6 | clip-1 "a posable figure": de clip laat alleen snijden zien, niet poseren. Zelfde woord als het gekeurde TikTok-bijschrift van de demo ("for a posable figure"), dus binnen de lijn, maar clip-7 zegt het preciezer ("figure with joints"). | feit | midden | 5 (beloof niet meer dan getest) |
| B7 | Cijfers in beeld: 135° (GEZIEN 135,04), 10 STL's (GEZIEN, lijst), 9 delen en 8 gewrichten (lijst in beeld), "+15° past limit" (uit de gekeurde film). Allemaal na te wijzen. | feit | hoog | 5 |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | clip-1 is na de titelwissel 8 s bijna stil (A1). Daar swipet een kijker weg. | Alleen 3,7 tot ±6,8 s (de figuur staat net uit elkaar) en eventueel het stuk "dicht, klik, open" (in de 37 s-film ±9,0 tot 11,5 s) houden; clip wordt ±7 tot 8 s. | klein (getallen in `maak_clips.py`) |
| C2 | De figuur is klein: in de 1080x1080-uitsnede staat ze links op ±1/3 van de breedte, de rest is paneel. Op een telefoon is de VRoid-figuur in clip-1, -4 en -7 ±5 cm hoog. clip-2, -3 en -5 zoomen in en zijn daardoor veel sterker. | Bij de volgende opname inzoomen, of in de clips met de hele figuur een uitsnede van ±800 px rond de figuur opschalen naar 1080. | midden |
| C3 | clip-4 begint met 4,5 s stilstaande T-pose; het eigenlijke moment (de lijst) komt pas daarna. Het patroon dat jullie zelf afkeken: resultaat in de eerste seconde. | Begin op de lijst met STL's, of knip de eerste 3 s eruit. | klein |
| C4 | clip-2 begint met een recht been; de buiging komt na ±1,5 s. Mag, de titel draagt het. | Eventueel beginnen bij ±90° zodat de beweging meteen loopt. | klein |
| C5 | clip-3 is de sterkste: rood en "+15° past limit" zijn op een telefoon in één oogopslag te lezen. | | |
| C6 | clip-6 opent met een armclose-up en een robot zonder gewrichten; de versie uit het social-film-pakket opent op het resultaat (4,0 s). | De lus vanaf 4,0 s gebruiken, zoals in `2026-12-10-social-film.md`. | klein |
| C7 | clip-4 zegt "10 parts", clip-5 een dag later "9 parts": verschillende avatars (de tweede zonder nekgewricht). Een volger kan het opvallen. | In het bijschrift van clip-5 "on this avatar" of "neck skipped" erbij, zoals de Reddit-tekst eerlijk deed. | klein |
| C8 | Zeven keer dezelfde opmaak en dezelfde grijze T-pose; vier van de zeven komen uit dezelfde 37 s. Na drie dagen herkent een volger het als dezelfde film. | Prima voor een eerste week; voor een tweede week nieuwe opnames (andere avatar, kleur op de delen). | groot |

## Deel C: is het goed genoeg?
Naast elkaar gelegd met Read: thumbnail 83chURmnMLU (3D Printed T13 Action Figure, 1.512.207 weergaven volgens de kaart, DERDEN) en DRkoNLDzLhc (Astra, Blender voor/na, 3.640.879, DERDEN), naast het eerste beeld van clip-1 en clip-3. Bij de beste vult het onderwerp het hele beeld (de print in de hand, de figuur over de hele hoogte); bij ons staat de figuur klein in een Blender-venster met paneel. Wij kunnen geen print laten zien (geen printer), dus de vergelijking is vooral Astra: daar is de figuur 2 tot 3 keer groter in beeld. Blinde test: niet van toepassing (geen hoofdbeeld van een winkelpagina).

| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | clip-1 6, clip-2 8, clip-3 7 (8 na Moet), clip-4 7, clip-5 8, clip-6 8, clip-7 7 (8 na Moet) | Schone, eerlijke schermopnames met grote leesbare titels; clip-2, -3 en -5 zoomen in en houden het niveau van de gekeurde demo. clip-1 en -4 hebben de twee fouten die bij de demo al zijn afgekeurd (heen-en-weer, leeg eindbeeld). Onder Astra op grootte van het onderwerp (C2). |
| Zou ik het zelf kopen of bekijken op basis van dit? | clip-1 6, clip-2 8, clip-3 8, clip-4 7, clip-5 8, clip-6 8, clip-7 8 | Knie met graden, rood voorbij de grens en de lijst met gewrichten zijn de momenten die overtuigen. |
| Zou Thijs er trots op zijn? | clip-1 6, clip-2 8, clip-3 7 (8 na Moet), clip-4 7, clip-5 8, clip-6 8, clip-7 8 | Echt en eerlijk; maar een fout shot als omslag (clip-3) of een leeg eindbeeld (clip-4) ziet er onaf uit. |

Elk cijfer onder 8 = akkoord nee voor die clip. Akkoord ja: clip-2, clip-5, clip-6.

## Moet (blokkeert akkoord)
1. **clip-1 (15 dec):** Exploded view-heen-en-weer eruit (A1, C1). Neem uit de 37 s-film alleen het stuk waar de figuur net uit elkaar staat (3,7 tot ±6,8 s) en eventueel ±9,0 tot 11,5 s (dicht, klik, open); geen klik uit, geen 8 s stilstand. Plus Moet 2.
2. **clip-1 en clip-7:** "processing time cut" uit de onderste 350 px en weg van de rechterrand, groter dan korps 30, bijvoorbeeld direct onder de titel (y ±530 tot 600) of linksboven in het venster, over de knip heen (A12, B4). Eén regel in `laag()` van `maak_clips.py`.
3. **clip-3 (17 dec):** het eerste 0,3 s eruit (A4): begin op ±25,0 s van de Reddit-film in plaats van 24,7, zodat het eerste beeld (de omslag) de knie is en niet de blauwe figuur met de gele nekcirkel.
4. **clip-4 (18 dec):** het lege 3D-venster aan het eind eruit (A7): eindig op ±36,3 s van de 37 s-film (op de lijst met STL's), zoals bij de demo.

Daarna nakeuring alleen op deze punten (clip-1, -3, -4, -7). clip-2, clip-5 en clip-6 mogen zo gepland worden.

## Kan (mag later)
1. clip-4: beginnen op de lijst of de eerste ±3 s stilstand eruit (C3).
2. clip-1: "a posable figure" in beeld vervangen door "a figure with joints", zoals clip-7 (B6).
3. clip-3: "Red shows where parts hit" preciezer maken, bijvoorbeeld "Red: past the stop" of "Red = parts would hit" (A6); het bijschrift zegt al "would hit".
4. clip-6: de lus vanaf 4,0 s gebruiken, met het resultaat eerst (A10, C6); de robotbenen vallen nu in de bijschriftzone.
5. clip-5: in het bijschrift "on this avatar" of "neck skipped" (C7).
6. clip-2: het laatste beeld (paneel springt) een paar beelden eerder afknippen; eventueel beginnen bij een al gebogen knie (C4).
7. Volgende opname: inzoomen op de figuur, kleur op de delen (C2, C8).

## Nakeuring (14 dec, zelfde keurder, alleen Moet 1 tot 4)
Wat ik keurde: de vervangen `clip-1` (10,27 s), `clip-3` (10,10 s), `clip-4` (10,00 s), `clip-7` (14,77 s) en `maak_clips.py` (delen en `laag()`). Hoe: contactblad per 0,5 s, clip-1 per 0,25 s van 3 tot 10,3 s, clip-3 het begin per beeld (0 tot 0,7 s), het laatste 0,7 s per 0,1 s van alle vier, clip-7 op 5,0 s op halve grootte. Alles met Read bekeken.

| Punt | Uitslag | Feit of vermoeden | Zekerheid |
|---|---|---|---|
| Moet 1, clip-1 heen-en-weer | Opgelost. Delen 0,0-3,55 + 3,7-6,8 + 9,0-12,6. Van 3,5 tot ±6,7 s staat de figuur uit elkaar (knop blauw); na de knip staat hij dicht (knop grijs, muis erop), op ±7,75 s klik en de delen gaan uit elkaar, blauw tot het eind. Geen klik uit meer. Na de klik ±2,5 s rust, dat is acceptabel. De sprong bij de knip (uit elkaar naar dicht) is dezelfde als in de gekeurde demo. Laatste beeld: figuur uit elkaar; de lus springt terug naar de gekleurde avatar, leest als opnieuw. Tekst nu "One click: a figure with joints" (Kan 2 ook weg). | feit | hoog |
| Moet 2, "processing time cut" (clip-1, clip-7) | Opgelost. Korps 38, wit, gecentreerd op y ±598 direct onder de titel en boven het beeldvenster, buiten de onderste 350 px en buiten de knoppenkolom. Staat in clip-1 van 3,25 s tot het eind, in clip-7 onder "One click: figure with joints" (3,05 tot 5,95 s), precies over de knip. Op halve grootte nog goed leesbaar. | feit | hoog |
| Moet 3, clip-3 begin | Opgelost. Het eerste beeld is de knie van opzij met "Left knee 0–135°" en het paneel; geen blauwe figuur met nekcirkel meer, ook niet in de eerste 9 beelden. Middentekst nu "Too far? / it turns red" boven "+15° past limit": precies wat de add-on doet, geen botsingsbewering meer (Kan 3 ook weg). | feit | hoog |
| Moet 4, clip-4 einde | Opgelost. Loopt 26,3-36,3 s; het laatste 0,7 s is de lijst met 10 STL's, geen leeg 3D-venster. | feit | hoog |
| Bijschriften | Het planbestand `2026-12-14-clips-week.md` heeft bij clip-3 nog "so you see where parts would hit before you print" en bij clip-5 nog geen "on this avatar". De bouwer meldt dat die worden aangepast; de hoofdchat moet de nieuwe tekst gebruiken. Blokkeert niet (was een Kan). | feit | hoog |

| Clip | Akkoord | Top | Zelf kijken | Thijs trots |
|---|---|---|---|---|
| clip-1 | ja | 8 | 8 | 8 |
| clip-3 | ja | 8 | 8 | 8 |
| clip-4 | ja | 8 | 8 | 8 |
| clip-7 | ja | 8 | 8 | 8 |

Waarom 8: dezelfde lat als de nakeuring van de demo (strak, elke titel heeft een zichtbare handeling, geen dode of verkeerde beelden). Blijft onder de beste Shorts op grootte van de figuur (C2) en de stilstand aan het begin van clip-4 (Kan 1, staat nog open).

Akkoord na nakeuring: **alle zeven clips ja.** Resterende moet-punten: geen. Open Kan-punten: 1 (clip-4 begin), 4 (clip-6 vanaf 4,0 s), 5 (bijschrift clip-5, in uitvoering), 6 (clip-2 laatste beeld), 7 (volgende opname).
