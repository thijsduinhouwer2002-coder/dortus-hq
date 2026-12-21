# Keuring film VRoid-Short in de volgorde van d3 (moet 4), 21 dec 2026 22:04 NL, aparte keurder (Claude)
Wat ik keurde: `commercie/filmpjes/vroid-d3/vroid-d3.mp4` (werkboom 21 dec, niet gecommit), `eerste-beeld.jpg` en `monteer_d3.py` in dezelfde map. Plan: `v3-v4-2112.md` (Montageplan, herzien), plankeuring `montageplan-vroid-keuring.md`. Afwijkingen op opdracht van de hoofdchat (start bij b0030, "Her rig picks the cuts" weg, eerste stuk 1,6 s) zijn als opdracht aangenomen.
Akkoord: nee

Zelf bekeken met Read (scratchmap): frames op 0; 0,5; 1,0; 1,5; 1,6; 2,0; 2,5; 3,0; 3,5; 3,9; 4,0; 4,5; 5,0; 5,3; 5,5; 6,0; 6,3; 6,5; 7,0; 7,5; 8,0; 8,5 en 8,83 s, plus 3,0 en 5,5 s groot. d3 (`regisseur-44/tiktok-rig-hook-d3.mp4`) op 0 tot 5 s. Cleave-ridder: storyboard L3 M0 (9 beelden, 1 per s) via curl met SOCS=CAI, en oardefault.jpg. Blinde-testset: de drie oardefault.jpg's naast `eerste-beeld.jpg`.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | ffprobe: 8,867 s, 1080x1920, 30 bps, h264; audio aac 48 kHz stereo, 8,853 s, volumedetect mean en max -91,0 dB (stil). Klopt met de opdracht. | feit | hoog | |
| 2 | 0 tot 1,63 s: VRoid in gekleurde losse delen (b0030 tot b0078), kogels bij schouders en hals zichtbaar, gele tekst "STOP CUTTING / HER JOINTS / BY HAND". Geen merknaam in de hook. Klopt. | feit (frames) | hoog | |
| 3 | 1,63 s harde knip naar heel figuur met zwaai (b0480 tot b0546), "THEN POSE HER / THE WAY YOU LIKE". Pose vanaf ±1,6 s klopt. | feit | hoog | |
| 4 | 3,87 tot 6,37 s: close-up benen, knie buigt naar achteren tot de stop. Freezedetect: beeld staat volledig stil van 5,00 tot 6,37 s (bron b0420 en b0454 zijn identiek). Tekst "KNEES STOP AT 135° / ON THIS MODEL" komt op 5,2 s (`monteer_d3.py`: (420-380)/30 = 1,33 s in het stuk), dus pas als de knie bij de stop is. Klopt met het plan. | feit | hoog | |
| 5 | 6,37 tot 8,87 s: slotkaart over de zwaai, "YOUR CHARACTER NEXT?" (96 px), "Click Joints Pro, Blender" en "Results vary by model" (beide 66 px, wit met zwarte rand, y 1042 tot 1217). Goed leesbaar in elk frame, zelfde grootte als de productregel. Klopt. | feit | hoog | |
| 6 | Beweging 0 tot 1,6 s is klein: gemiddeld beeldverschil per 0,27 s zakt van 2,2 naar 0,55 (grijswaarden, bovenste 1300 px). Op telefoongrootte lijkt het eerste stuk een stilstaand beeld; het "verder uit elkaar gaan" uit het plan is nauwelijks te zien. | feit (meting), oordeel | hoog | |
| 7 | Laatste 0,43 s (8,43 tot 8,87) staat stil; bij een slotkaart is dat aanvaardbaar. | feit | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | "STOP CUTTING HER JOINTS BY HAND": de gekeurde A2-vorm, niet verboden. | feit | hoog | claimlijst A1, A5 |
| 2 | "THEN POSE HER THE WAY YOU LIKE": toegestane vorm van C5, geen "any pose". | feit | hoog | C5 |
| 3 | "KNEES STOP AT 135° ON THIS MODEL": onderbouwd in A1/bron.md (knieën 135,0 in bouw.json, 1.2.30, AvatarSample_D 300 mm); tijdlijn.json knieshot 134°, dus binnen het bereik. "on this model" houdt het binnen A3. | feit | hoog | A3, regel 5 |
| 4 | "YOUR CHARACTER NEXT?" wordt afgedekt door "Results vary by model" op dezelfde kaart, even groot als de productregel. Geen "whole figure", "one click", "all 9", "every joint". | feit | hoog | A1, A3, A5 |
| 5 | Geen "printed", "clicks", "snap", "holds a pose", "not print tested"; niets suggereert een print (Blender-viewport). Geen AI in tekst, geen AI-beeld; model CC0 met bron. | feit | hoog | C3, regel 5 |
| 6 | Bewegingen in beeld blijven binnen de gewrichten: knie 134° van 135 (tijdlijn.json); zwaai volgens `opname_a.py` pose_doel (rechterschouder 20, rechterelleboog 95, linkerschouder -16, linkerelleboog 85), binnen ±20 en 0 tot 135 (bron.md: ellebogen gemeten 129,8). | feit | hoog | regel 5 (beloof niet meer dan getest) |
| 7 | Alleen opnames met de verkochte Pro 1.2.30 (A1). Geen C7 of d3-materiaal. | feit | hoog | plankeuring moet 1 |

## Deel C: zou een kijker het leuk en fijn vinden? (zonder geluid)
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | **Tekst buiten de veilige zone van Shorts.** Gemeten met dezelfde letter en maat als `monteer_d3.py`: hook-regels op y 1346-1434, 1456-1544 en 1566-1653: "BY HAND" valt helemaal, "HER JOINTS" half onder ±1500, waar titel, kanaalnaam en muziekregel van Shorts staan. Ook "THE WAY YOU LIKE" en "ON THIS MODEL" (y 1511-1599). "KNEES STOP AT 135°" loopt tot x 1024 en "THE WAY YOU LIKE" tot x 992, in de kolom met knoppen rechts (±x 960 en verder, y ±1000 tot 1700). | Tekstblok hoger (onderste regel eindigt boven ±1450, bijvoorbeeld midden op ±1150 tot 1250) en smaller (hooguit x 90 tot 940, dus kleiner of op twee regels anders afgebroken). Alleen `monteer_d3.py`. | klein |
| 2 | **1,37 s volledig stilstaand beeld** (5,00 tot 6,37 s) midden in een film van 8,9 s; alleen de tekst verschijnt. Samen met het bijna stille begin (0 tot 1,6 s) en de zwaai die vanaf 2,5 s nauwelijks nog beweegt, staat ruim de helft van de film vrijwel stil. d3 verandert elke seconde (camera draait, delen gaan uit elkaar, verf, looppas, render); Cleave ook (kast, ridder kleurt deel voor deel 9/16, 11/16, 16, delen vliegen uit elkaar, vallen op tafel). | Langzame inzoom of pan in de montage over het stilstaande kniestuk en over het begin (zoals de A1-nakeuring de elleboog oploste), of de knie-hold inkorten tot ±0,6 s. | klein |
| 3 | Na 3 s is het grootste deel herhaling: de zwaai staat er van 1,6 tot 3,9 s en daarna nog eens 2,5 s onder de slotkaart. | Slotkaart over een ander beeld (bijvoorbeeld kort de delen van 0 s of een draaiende heel figuur). | klein tot midden |
| 4 | Het kniestuk laat geen gewricht zien: de buigende knie zit achter het staande been, je ziet een been dat naar achteren schopt. De kijker ziet geen scharnier en geen stop; de "135°" moet hij op de tekst geloven. | Een uitsnede of opname vanaf de andere kant, zodat de buigende knie vooraan staat (nieuwe opname met opname_a.py, niet deze rol). | midden |
| 5 | De harde knip op 1,63 s van uit elkaar in T-pose naar heel met zwaai: wie niet oplet, ziet twee verschillende shots. Aanvaard in de plankeuring (d3 doet hetzelfde). | Eventueel 0,3 s delen die terugschuiven; niet nodig. | midden |
| 6 | Het figuur is klein en vooral grijs (blouse en rok); handen en onderarmen vallen op 0 s links en rechts buiten beeld. Cleave en CatPin vullen het beeld met grote, felgekleurde delen. | Zie eerste beeld hieronder. | midden |

### Eerste beeld naast de blinde-testset
Bekeken: `eerste-beeld.jpg` naast de oardefault.jpg's van Cleave (fyfB2cs_XXc), CatPin (EI-hga9EXH4) en flexi (x03aH3v056U).
- Sterk: de grootste en duidelijkste tekst van de vier, donkere achtergrond valt op; het onderwerp (figuur in losse delen) is direct te zien.
- Zwak: figuur klein en voor een groot deel grijs, delen dun en ver uit elkaar, handen afgesneden aan de randen. Cleave (grote verzadigde delen op snijmat, "pegs included") en CatPin (dik cartoonfiguur met rode muts, fel, vult het beeld) zien er rijker uit. Flexi (scherm met een laptop gefilmd) is zwakker dan ons.
- Oordeel (GOK tot de blinde test draait): kans op plaats 2 of 3 van 4, niet op 1. Wint waarschijnlijk van flexi, verliest waarschijnlijk van Cleave en CatPin. De tekst staat bovendien deels in de zone die de Shorts-feed afdekt (punt C1).

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 6 | Schoon, één look, echte Blender-beelden, goede volgorde. Maar naast Cleave (https://www.youtube.com/watch?v=fyfB2cs_XXc, elke seconde iets nieuws, grote felle delen) en d3 (groot figuur, verf, looppas) staat ruim de helft stil, is het figuur klein en grijs, en zit de hooktekst onder de Shorts-balk. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 6 | In 2 s snap je "figuur in delen, niet met de hand snijden" en op 2 s "je kunt haar poseren". Daarna komt er weinig nieuws: een schop met een tekst en dezelfde zwaai nog eens. |
| Zou Thijs er trots op zijn? | 7 | De regels kloppen, de plankeuring is netjes verwerkt, geen merknaam in de hook. Maar het voelt als een eerste montage, niet als een Short die naast Cleave staat. |

## Moet (blokkeert akkoord)
1. **Tekst in de veilige zone:** alle teksten met de onderste regel boven ±1450 px en binnen x ±90 tot 940 (nu hook tot y 1653, "KNEES STOP AT 135°" tot x 1024, "THE WAY YOU LIKE" tot x 992). Alleen `monteer_d3.py` (y_mid en grootte of afbreking).
2. **Geen volledig stilstaand beeld:** de 1,37 s stilstand van 5,00 tot 6,37 s weg (langzame inzoom of korter), en het begin 0 tot 1,6 s zichtbaar laten bewegen (bijvoorbeeld langzame inzoom op de delen). Meten met freezedetect op het beeld zonder tekst: niets langer dan ±0,5 s, behalve het einde van de slotkaart.
3. **Blinde test van het eerste beeld GESLAAGD** (`organisatie/blindtest/sets/vroid-d3-short-eerste.json`, na push door de hoofdchat). Zonder die uitslag is het akkoord altijd nee. Na moet 1 eerst `eerste-beeld.jpg` opnieuw uit de film halen, anders test je de oude tekstplaats.
4. Na moet 1 en 2 een nakeuring op deel C; de cijfers moeten naar 8. Mijn verwachting (GOK): met 1 en 2 alleen komt het op 7; voor 8 is ook kan 1 of kan 2 nodig.

## Kan (mag later)
1. Slotkaart over een ander beeld dan de zwaai, zodat er na 3 s niets herhaald wordt (C3).
2. Knieshot waarin de buigende knie vooraan staat (nieuwe opname, C4).
3. Eerste beeld rijker: dichter op de romp en benen zodat de delen groter en kleuriger in beeld staan, zonder afgesneden handen (C6).
4. Bij een latere versie met stem (Kokoro of ElevenLabs) dezelfde claimregels aanhouden.

## Nakeuring (moet 1, 2 en 4), 21 dec 2026, zelfde keurder
Wat ik keurde: de nieuwe `vroid-d3.mp4` (8,533 s, 1080x1920, 30 bps, 256 beelden), `monteer_d3.py` en `eerste-beeld.jpg` uit de werkboom. Frames elke 0,5 s van 0 tot 8,5 s zelf bekeken met Read; tekstvakken nagemeten met dezelfde letter en maat; freezedetect en beeldverschil zelf gedraaid.
Akkoord: nee

| Moet | Stand | Bewijs |
|---|---|---|
| 1 Veilige zone | Opgelost voor hook, pose en knie. Onderste regel eindigt op y 1365 (hook 1095 tot 1364, pose 1143 tot 1317, knie 1095 tot 1365); breedste regel "THE WAY YOU LIKE" x 142 tot 937. De knietekst staat nu op drie regels. In het beeld staat de tekst nu over romp en benen en blijft goed leesbaar. Restpunt (geen moet): op de slotkaart lopen "Click Joints Pro, Blender" tot x 962 en "YOUR CHARACTER" tot x 956 (alleen rand en laatste letter), op y 790 tot 1117, net aan de bovenkant van de knoppenkolom. | gemeten; frames 0 tot 8,5 s GEZIEN |
| 2 Geen stilstand | Opgelost. freezedetect op de bovenste 1000 px met n=0.0005 en met n=0.002, d=0.4: 0 stilstanden. Beeldverschil per 0,27 s overal 1,4 of meer (was 0,00 van 5,07 tot 6,13 s); geen twee opeenvolgende beelden bijna gelijk. Het begin beweegt nu zichtbaar door de inzoom (0 s naar 1,5 s, het figuur groeit). | gemeten, frames GEZIEN |
| 3 Blinde test | Staat open (na push door de hoofdchat). `eerste-beeld.jpg` is gelijk aan beeld 0 van de nieuwe film (gemiddeld verschil 1,3 van 255, alleen jpg). | gemeten |
| 4 Cijfers naar 8 | Niet gehaald, zie hieronder. | |

Nieuw punt door het inkorten: het kniestuk eindigt nu op 6,03 s en de knietekst komt op 5,2 s. "KNEES STOP AT 135° ON THIS MODEL" (6 woorden) staat daardoor maar 0,83 s in beeld; dat is te kort om te lezen, en juist "on this model" is de grens uit A3. Nu de inzoom de stilstand oplost, kan het stuk weer tot b0454 (of langer op b0444 tot b0454) lopen: tekst dan ±1,2 tot 1,5 s.

### Deel C, nieuwe cijfers
| Vraag | Cijfer | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 7 | Beweegt nu overal, tekst staat netjes in het midden. Naast Cleave (https://www.youtube.com/watch?v=fyfB2cs_XXc) en d3 blijft het een rustige viewportfilm: klein, grijs figuur, knie achter het staande been. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 7 | Hook en pose zijn in 2,5 s duidelijk. Na 3 s: een schop met een tekst die te kort staat, en dan dezelfde zwaai nog eens 2,5 s. |
| Zou Thijs er trots op zijn? | 7 | Netjes en eerlijk, maar nog geen Short die naast Cleave staat. |

## Moet na de nakeuring (blokkeert akkoord)
1. **Knietekst langer in beeld:** minstens ±1,2 s (kniestuk weer tot b0454 laten lopen, de inzoom houdt het in beweging). Daarna opnieuw freezedetect.
2. **Slotkaart niet over dezelfde zwaai** (was kan 1): na 3 s komt nu precies het beeld van 1,6 tot 3,9 s terug. Bijvoorbeeld over de delen van 0 s (die nu ook inzoomen), zodat de film eindigt met "jouw figuur in delen". Alleen montage, `monteer_d3.py`.
3. Blinde test GESLAAGD (oude moet 3, staat open).

## Kan
1. Slotregels "Click Joints Pro, Blender" en "YOUR CHARACTER" iets smaller (x tot ±940), bijvoorbeeld maat 62 en 84.
2. Knieshot met de buigende knie vooraan (nieuwe opname), en een rijker eerste beeld: blijven staan uit de eerste keuring.
