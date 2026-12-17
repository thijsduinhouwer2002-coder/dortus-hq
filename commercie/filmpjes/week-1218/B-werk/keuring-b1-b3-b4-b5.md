# Keuring Shorts reeks B (B1, B3, B4, B5), do 17 dec 2026 ±15:35 NL, aparte keurder (keurder-shorts-b)
Wat ik keurde: `commercie/filmpjes/week-1218/B1/B1.mp4`, `B3/B3.mp4`, `B4/B4.mp4`, `B5/B5.mp4` met yt.txt, tiktok.txt,
bron.md; zinnen uit `B-werk/zinnen.py`, tijden uit `C:/Users/thijs/dortus-lokaal/week-1218/b/<Bn>/tijdlijn.json`.
Hoe: per Short een storyboard van 4 beelden per seconde (ffmpeg, 225 x 400 per beeld) zelf bekeken met Read, plus
fijnere stroken van 10 en 30 beelden per seconde rond de menu's (B4 6,3 tot 9,6 s; B5 12,4 tot 13,4 s) en een
uitsnede op volle maat van het pad in de bestandsbrowser van B5 (12 s). `neem_b.py` nagelezen: Set Origin en de
STL-export worden als operator gedraaid (regel 367 en 390), niet als menu of venster in beeld. Link gecontroleerd met
curl (HTTP 200). Niet geluisterd; stem gelezen uit zinnen en tijdlijn.

| Short | Lengte | Akkoord | Hookcijfer |
|---|---|---|---|
| B1 (units) | 24,7 s | **nee** | 4 |
| B3 (By Loose Parts) | 20,0 s | **nee** | 5 |
| B4 (origins) | 17,6 s | **nee** | 7 |
| B5 (batch export) | 18,4 s | **nee** | 3 |

## Wat voor alle vier geldt (GEZIEN)
- Stem op 0,06 s, eerste zin 5 of 6 woorden, grote gele kop vanaf beeld 1, ondertitel één groot wit woord: in orde.
- Titelvorm figuur plus maat plus probleem (Cleave): alle vier in orde ("My Knight Came Out 5.6 mm Tall...",
  "My 30 cm VRoid Figure Was One Stuck STL..."). Geen "How to".
- Beschrijving yt en tiktok: "Digital files only; we did not print this ourselves." en "Voice: AI text to speech
  (Kokoro)." staan erin; modelbron CC0 genoemd; utm_source=yt-short-bN / tiktok-short-bN, utm_medium=short,
  utm_campaign=week1218 klopt bij alle acht; link geeft 200.
- Slotzin "Or let Click Joints Pro cut a rigged figure into jointed parts with one button." = Figure from rig, zit in
  Pro (KAART.md, 1.2.x). Geen claim dat wij printten of dat iets klikt. Geen AI-beeld (echte Blender 5.3.0-viewport).
- **Slot van 5 s stilstand (B1, B4):** de Pro-zin duurt 4,8 s en ligt over een beeld waarin niets gebeurt. B3 doet
  het goed (het hoofd gaat tijdens die zin op en neer), B5 deels (bestandslijst, zie daar).
- **Onderwerp klein:** het figuur staat in het linkerderde, ±35% van de hoogte, de onderste helft is lege grijze
  vloer. Formule regel 8 ("het onderwerp groot"). Op een telefoon is de arm in B4 een paar millimeter.
- UI-tekst van Blender is op een telefoon niet leesbaar (venster 586 px opgeschaald); de gele toetslabels vangen
  dat op, maar ze zijn klein (letters ±30 px op 1080 breed).

---

## B1: My Knight Came Out 5.6 mm Tall, So I Fixed Blender's Units
Akkoord: **nee**. Hookcijfer **4/10**: de zin prikt ("Don't export your knight like this.", 6 woorden) en de kop
"5.6 MM KNIGHT?" staat er vanaf beeld 1, maar het beeld toont geen fout: een grijs poppetje in de viewport, de 5,6 m
staat alleen in het kleine N-paneel, er wordt niets geëxporteerd en er is geen piepklein figuur te zien.

### Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | 0,0 tot 9,9 s hetzelfde viewportbeeld: geen beweging, geen camera, geen nieuwe stand; alleen de ondertitel en vanaf 5,5 s het label "5.6 m = 5.6 mm". Bijna 10 s stilstand. | feit (storyboard blad 1 en begin blad 2) | hoog | 4 bps-blad |
| A2 | 9,9 tot 16,5 s Units-paneel: Unit Scale wisselt op ±13,2 s, Length op ±16 s; daartussen ±3 s niets. | feit | hoog | blad 2 |
| A3 | 19,2 tot 24,7 s Pro-zin over een stilstaand figuur (5,5 s). | feit | hoog | blad 3 en 4 |
| A4 | Techniek klopt: STL heeft geen eenheid, Blender schrijft Blender-eenheden, slicers lezen mm; Unit Scale 0,001 plus Length Millimeters verandert alleen de weergave, dus "Now Blender shows what your slicer will see" is juist zolang "Scene Unit" in de STL-export uit staat (standaard uit). | feit (Blender-gedrag) | midden | proefexport met Scene Unit aan en uit |
| A5 | Uitkomst: het figuur is aan het eind nog steeds 5,6 mm; de video lost het maatprobleem niet op, alleen de weergave. Titel "So I Fixed Blender's Units" is wel eerlijk. | feit | hoog | |
| A6 | Label "Z 5.597 mm" terwijl het N-paneel "5.6 mm" toont. | feit | hoog | volle beeld 17 s |
| A7 | Het "knight" is een kaal grijs low-poly poppetje zonder harnas; niemand herkent er een ridder in (Cleave-les 3: herkenbaar personage). | feit (beeld) | hoog | |

### Deel B: regels
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Eerlijk-regels, AI-stem, utm en link in orde. Geen persoonsgegevens in beeld. | feit | hoog | harde regels 2, 5 |

### Deel C
| Vraag | Cijfer | Waarom |
|---|---|---|
| Top, niveau van de beste? | 4 | WiseFrog (#1) toont de foute ketchup in beeld en verandert elke ±2 s; hier 10 s hetzelfde beeld. |
| Zou ik kijken? | 4 | Na 3 s gebeurt er niets; wegswipen. |
| Trots Thijs? | 4 | "statisch en sloom" (Thijs 15 dec) geldt hier letterlijk. |

### Moet
1. **Hook:** in de eerste 2 s de fout zelf laten zien (bijv. N-paneel groot "Z 5.6 m" naast een slicerbeeld of een
   piepklein figuurtje op een printplaat-raster, of inzoomen op de maat), niet een stilstaand poppetje.
2. **Stilstand 0 tot 9,9 s weg:** elke 1 tot 3 s iets nieuws (N-paneel openen, inzoomen op Dimensions, meetlat,
   uitzoomen naar het figuur van 5,6 m naast het raster).
3. **Slot 19,2 tot 24,7 s:** niet 5,5 s stilstaand beeld onder de Pro-zin (beeld laten bewegen of de zin korter).
4. Label "Z 5.597 mm" gelijk aan wat het paneel toont ("5.6 mm"), of het paneel met meer decimalen.
### Kan
- Een figuur dat op een ridder lijkt (Quaternius Knight met harnas) of de titel aanpassen.
- In de beschrijving één regel: "Leave Scene Unit off in the STL export." (anders schaalt hij nog eens met 0,001).
- Eindigen met een blik op B2 ("next: scale it to 300 mm"), want het figuur is nog steeds 5,6 mm.

---

## B3: My 30 cm VRoid Figure Was One Stuck STL, So I Split It in Blender
Akkoord: **nee**. Hookcijfer **5/10**: "One STL. Ten parts. All stuck." (6 woorden) en kop "10 PARTS, 1 OBJECT?"
staan er vanaf beeld 1, maar de fout (klik op het hoofd, het hele figuur licht op) komt pas op ±3,5 s. De eerste
3,5 s is een stilstaand grijs figuur.

### Deel A
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | 0 tot 3,5 s stilstaand figuur, daarna elke 1 tot 2 s een nieuwe stand (selectie, Tab, A oranje, P, losse kleuren, hoofd omhoog). | feit | hoog | blad 1 en 2 |
| A2 | Uitkomst klopt in beeld: op ±12,4 s gaat alleen het hoofd omhoog (G Z), Location Z loopt op. Tijdens de Pro-zin blijft het hoofd bewegen: geen stilstand aan het eind. | feit | hoog | blad 2 en 3 |
| A3 | Toetsen kloppen in Blender 5.3: Tab, A, P > By Loose Parts, Tab, G Z. Het P-menu zelf is niet in beeld (alleen het label). | feit | hoog | neem_b.py |
| A4 | Bij Tab (5,4 tot 6,4 s) wordt het figuur een zwart silhouet; ziet eruit als een fout in het beeld. Na P wit met rode randen en zwart haar. | feit | hoog | blad 1 rij 3 en 4 |
| A5 | Figuur is 304 mm hoog in het paneel: "30 cm" in de titel klopt. | feit | midden | N-paneel 4 s |

### Deel B
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Eerlijk-regels, AI-stem, utm, link en modelbron in orde; geen persoonsgegevens. | feit | hoog | 2, 5 |

### Deel C
| Vraag | Cijfer | Waarom |
|---|---|---|
| Top? | 6 | Midden en slot hebben het tempo van BlenderVitals (#6); het begin niet. |
| Zou ik kijken? | 6 | Wie de eerste 3 s overleeft, krijgt een duidelijke tip en uitkomst. |
| Trots Thijs? | 6 | Het zwarte silhouet oogt kapot. |

### Moet
1. **Hook:** begin met de klik op het hoofd waarbij het hele figuur oplicht (nu ±3,5 s) op 0 s; dat is de fout.
2. Zwart silhouet bij Edit Mode verhelpen (shading of overlay), of dit stuk zo kort dat het niet opvalt.
### Kan
- Het P-menu even in beeld (0,5 s), zodat de kijker ziet waar "By Loose Parts" staat.
- Figuur groter in beeld (nu linkerderde).

---

## B4: My 30 cm VRoid Figure's Arm Swung Away, So I Fixed the Origins
Akkoord: **nee**. Hookcijfer **7/10**: de beste van de vier. Vanaf beeld 1 zwaait de onderarm om een punt op de
vloer naar de heup (de fout in beeld), vraag van 6 woorden, kop "WRONG PIVOT". Min: het figuur is klein en de arm op
een telefoon een paar millimeter; de zwaai duurt 1,5 s en staat in het linkerderde.

### Deel A
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | 1,7 tot 4,8 s stilstand (3 s): "Every part still has its origin on the floor" zonder dat de origins in beeld te zien zijn. | feit | hoog | blad 1 rij 2 |
| A2 | 6,3 tot 9,6 s "Right click, Set Origin, Origin to Geometry": geen contextmenu in beeld; 3,3 s hetzelfde geselecteerde figuur met alleen het label. De belangrijkste stap van de tip is niet te zien. | feit (10 bps-strook, neem_b.py r. 367 draait de operator direct) | hoog | strook B4 6,3 tot 9,6 s |
| A3 | Uitkomst in beeld: op 9,6 tot 12 s draait de onderarm om zijn eigen midden (Rotation X tot -35°). | feit | hoog | blad 2 rij 1 en 2 |
| A4 | 12,1 tot 17,6 s Pro-zin over een stilstaand figuur (5,5 s). | feit | hoog | blad 2 en 3 |
| A5 | Techniek klopt (na P blijft de origin van het oude object staan; Origin to Geometry zet hem in het midden). Maar een onderarm die om zijn midden draait, draait nog niet om de elleboog; voor een figuur is dat de echte draaipunt. | feit | hoog | |
| A6 | Origins hebben geen invloed op de print; voor een reeks "Blender-tips voor wie een figuur wil printen" is deze tip het minst printgericht. | vermoeden | midden | |

### Deel B
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Eerlijk-regels, AI-stem, utm, link, modelbron in orde; geen persoonsgegevens. | feit | hoog | 2, 5 |

### Deel C
| Vraag | Cijfer | Waarom |
|---|---|---|
| Top? | 6 | Goede opening, daarna twee stukken van 3 s zonder beeld en 5,5 s slot. |
| Zou ik kijken? | 6 | De fout trekt, de oplossing is niet te zien. |
| Trots Thijs? | 6 | |

### Moet
1. **Set Origin in beeld:** het rechtsklikmenu met Set Origin > Origin to Geometry echt tonen (of op zijn minst de
   origins zien verspringen van de vloer naar het midden, met overlay Origins (All) groot genoeg).
2. **1,7 tot 4,8 s:** de origins op de vloer laten zien (inzoomen op de oranje stippen bij de voeten).
3. **Slot 12,1 tot 17,6 s:** geen 5,5 s stilstaand beeld.
4. Arm en figuur groter in beeld in de eerste 2 s (inzoomen op de arm), anders ziet niemand de zwaai op een telefoon.
### Kan
- Eén zin of label dat je voor een gewricht de origin op de elleboog zet (3D cursor, Origin to 3D Cursor); nu leert de
  kijker een draaipunt dat voor poseren nog steeds niet klopt.

---

## B5: My 30 cm VRoid Figure Had 10 Parts to Export, So I Batched It
Akkoord: **nee**. Hookcijfer **3/10**: "Stop exporting parts one by one." (6 woorden) en kop "10 PARTS = 10 EXPORTS?"
zijn er, maar het beeld is 2,8 s een stilstaand figuur: geen export, geen tien vensters, geen fout te zien.

### Deel A
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | **Het exportvenster is nooit in beeld.** 4,7 tot 9,8 s ("File, Export, STL" en "Tick Batch Export and Export Selected Objects") staat alleen het geselecteerde figuur stil met een geel label. De hele tip (waar de vinkjes staan) is niet te zien. | feit (4 bps-blad; neem_b.py r. 390 draait stl_export direct) | hoog | blad 1 rij 3 en 4, blad 2 rij 1 |
| A2 | Labels kloppen met Blender 5.3: "Batch Export" en "Export Selected Objects" (neem.log: `LABELS Batch Export | Export Selected Objects`). Tien bestanden in de browser: head, torso, 2x upper_arm, forearm, thigh, shin. | feit | hoog | log, uitsnede 12 s |
| A3 | **Flits:** op ±12,7 tot 13,0 s springt het beeld ±0,3 s terug naar de viewport en dan weer naar de bestandsbrowser. | feit (30 bps-strook) | hoog | strook 12,4 tot 13,4 s |
| A4 | 9,8 tot 18,4 s dezelfde bestandslijst (8,6 s, op de flits na), inclusief de hele Pro-zin. | feit | hoog | blad 2 en 3 |
| A5 | 0 tot 2,8 s stilstaand figuur. | feit | hoog | blad 1 |

### Deel B
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | **Pad in beeld:** het padveld van de bestandsbrowser toont `C:\Users\<gebruikersnaam>\dort...` (de echte Windows-gebruikersnaam en mapindeling van de HP), van 9,8 s tot het eind. | feit (uitsnede volle maat, 12 s) | hoog | regel 2 en opdracht punt 6 |
| B2 | Eerlijk-regels, AI-stem, utm, link, modelbron in orde. | feit | hoog | 5 |

### Deel C
| Vraag | Cijfer | Waarom |
|---|---|---|
| Top? | 3 | De stap die je komt leren is niet te zien; 8,6 s dezelfde lijst. |
| Zou ik kijken? | 3 | |
| Trots Thijs? | 3 | |

### Moet
1. **Het STL-exportvenster in beeld** met de twee vinkjes die aangaan (zij zijn de tip); desnoods een echte
   schermopname van het venster in plaats van de operator.
2. **Pad weg:** exporteren naar een neutrale map (bijv. `C:\figure\`) of het padveld afdekken/bijsnijden.
3. **Flits op ±12,7 s weg.**
4. **Hook:** in de eerste 2 s de fout laten zien (bijv. het exportvenster tien keer achter elkaar, of tien losse
   exports in snel tempo), niet een stilstaand figuur.
5. **9,8 tot 18,4 s:** niet 8,6 s dezelfde lijst (bestanden één voor één laten verschijnen, inzoomen, of de
   Pro-zin over ander beeld).
### Kan
- Lijst groter in beeld (nu kleine letters rechtsboven); "10 STL files" telt dan zichtbaar mee.

---

## Samen
Geen van de vier is klaar om te plaatsen. B3 en B4 zijn dichtbij (één of twee beeldfixes in `neem_b.py`); B1 en B5
missen het beeld bij de kern van de tip. De terugkerende oorzaak: `neem_b.py` draait menu's en vensters als operator
(Set Origin, STL-export, P), dus de kijker ziet het label maar nooit de plek in Blender; en de Pro-zin van 4,8 s ligt
over een vast beeld. Na de fixes alleen de Moet-punten nakeuren (één nakeuring), met opnieuw een 4 bps-storyboard.
