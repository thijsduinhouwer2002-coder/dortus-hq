# Keuring Shorts reeks B versie 2 (B1, B2, B3, B4, B5, B6), do 17 dec 2026 ±16:45 NL, aparte keurder (keurder-shorts-b)
Wat ik keurde: `commercie/filmpjes/week-1218/B1/B1.mp4`, `B2/B2.mp4`, `B3/B3.mp4`, `B4/B4.mp4`, `B6/B6.mp4` (alle vijf
16:41), met yt.txt, tiktok.txt, bron.md; zinnen uit `B-werk/zinnen.py`, tijden uit
`C:/Users/thijs/dortus-lokaal/week-1218/b/<Bn>/tijdlijn.json`. Vergeleken met keuring v1 (`keuring-b1-b3-b4-b5.md`).
Hoe: per Short een storyboard van 4 beelden per seconde (ffmpeg, 180 x 320 per beeld, 8 s per blad) zelf bekeken met
Read; volle beelden op 1 s naast twee Cleave-Shorts (i.ytimg.com/vi/Gd28NJgyklg/oar2.jpg en
i.ytimg.com/vi/JpFpqWGrtcA/oar2.jpg, met curl opgehaald); uitsnede van het menu in B4 (6,3 tot 9,7 s, 5 bps); volle
beelden B3 0,3 s en 4 s, B4 3,2 / 7,5 / 10,5 / 11,5 s, B6 0,5 s en 12,8 s; B6 4,6 tot 7,2 s op 4 bps; freezedetect op
de bovenste 60% van het beeld. Link met curl: HTTP 200. Niet geluisterd; stem gelezen uit zinnen en tijdlijn.

| Short | Lengte | Akkoord | Hook | Top-niveau | Zelf kijken | Trots Thijs | Gelijk aan of beter dan Cleave |
|---|---|---|---|---|---|---|---|
| B1 (units) | 24,7 s | **nee** | 4 | 4 | 4 | 4 | nee |
| B2 (schalen) | 26,3 s | **nee** | 3 | 3 | 3 | 3 | nee |
| B3 (By Loose Parts) | 20,0 s | **nee** | 6 | 6 | 6 | 6 | nee |
| B4 (origins) | 17,6 s | **nee** | 7 | 6 | 6 | 6 | nee |
| B5 (batch export) | 18,4 s | **nee** | 4 | 5 | 5 | 5 | nee |
| B6 (te dun) | 20,2 s | **nee** | 6 | 5 | 5 | 5 | nee |

## Wat voor alle vijf geldt (GEZIEN)
- **Teksten in orde:** geen `<` of `>` in alle tien yt.txt en tiktok.txt (grep leeg). utm_source yt-short-bN en
  tiktok-short-bN, utm_medium=short, utm_campaign=week1218; link geeft 200. "Digital files only; we did not print this
  ourselves." en "Voice: AI text to speech (Kokoro)." staan in alle tien. Modelbron met licentie (CC0). Geen claim dat
  wij printten of dat iets klikt. Titels in Cleave-vorm (figuur plus maat plus probleem), geen "How to".
- **Geen pad met gebruikersnaam in beeld:** geen van de vijf toont een bestandsbrowser of padveld (volle beelden en
  storyboards nagelopen). `bron.md` regel 12 noemt wel `C:/Users/thijs/...` (intern, niet in beeld; zie Kan).
- **Huisstijl deels:** donkere gradiënt en geen raster: ja, bij alle vijf. Grote gele kop vanaf beeld 1, één groot wit
  woord, gele toetslabels: ja. Kleur per deel: alleen B3 (na het splitsen) en B4. B1 en B2 zijn één oranje pop, B6
  één cyaan draadmodel.
- **De Pro-slotzin (4,8 s) ligt bij alle vijf over het tip-figuur, nooit over een gesneden figuur.** De stem zegt "cut a
  rigged figure into jointed parts with one button" en het beeld toont een ongesneden pop (B1, B2, B6) of de losse
  delen van de tip (B3, B4). Het beeld beweegt nu wel (camera draait), dus de v1-stilstand onder de slotzin is weg.
- **Cleave-vergelijking (volle beelden naast elkaar):** Cleave toont een kamer (muur, plint, snijmat), een getextureerd
  personage met herkenbaar gezicht en kostuum, delen met pinnen in felle kleuren uit elkaar zwevend boven een sokkel,
  en een kort label op papier. Onze vijf tonen een Blender-viewport op een donkere gradiënt met een kaal of grijs
  model, de helft met Blender-UI. Cleave verkoopt het eindbeeld (een printbaar figuur in delen); wij tonen een
  tussenstap. Ook de beste van ons (B4) haalt dat niveau niet.

---

## B1: My Knight Came Out 5.6 mm Tall, So I Fixed Blender's Units
Akkoord: **nee**. Hookcijfer **4/10**: "Don't export your knight like this." met kop "5.6 MM KNIGHT?", maar het beeld
is een kale oranje pop met een klein N-paneel ("Z 5.6 m", op een telefoon onleesbaar). Er wordt niets geëxporteerd en
er is geen piepklein figuur te zien. De fout zit alleen in de tekst.

### Deel A
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Camera draait nu langzaam om de pop (0 tot 9,9 s): de v1-stilstand van 10 s is weg. | feit (blad 1) | hoog | |
| A2 | **Units-paneel 9,9 tot 16,7 s stil**: freezedetect meldt 6,77 s bevroren beeld (bovenste 60%). Alleen Unit Scale wisselt op ±13,4 s en Length op ±15,6 s; daartussen 3,5 s en 2,2 s niets. Regel "nergens langer dan 1,5 s stil" gebroken. | feit | hoog | freezedetect-log, blad 2 |
| A3 | Label "Z 5.597 mm" (16,8 tot 19,2 s) staat er nog; v1-Moet 4 niet opgelost. zinnen.py zegt "Z  5.6 mm", de tijdlijn en de video "Z 5.597 mm". | feit | hoog | blad 3 |
| A4 | "Knight" is nog steeds een kaal low-poly poppetje zonder harnas (v1 A7): niemand ziet een ridder. | feit | hoog | volle beeld 1 s |
| A5 | Slot: geen uitkomst in beeld. Het figuur is aan het eind nog 5,6 mm en de laatste 5 s draait de kale pop. De echte uitkomst (Z in mm in het paneel) staat er 2,4 s, klein. | feit | hoog | blad 3 |
| A6 | Units-paneel komt in beeld precies als de stem "Open Scene properties, then Units" zegt: in orde. | feit | hoog | |

### Deel B
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Teksten, AI-stem, utm, geen pad: in orde. | feit | hoog | harde regels 2, 5 |
| B2 | Geen kleur per deel: één oranje object. | feit | hoog | huisstijl |

### Deel C
| Vraag | Cijfer | Waarom, waarmee vergeleken |
|---|---|---|
| Top, niveau van de beste? | 4 | Naast Cleave (Gd28NJgyklg): kaal poppetje plus Blender-paneel tegen een getextureerde nar in delen. |
| Zou ik kijken? | 4 | De fout is niet te zien, alleen te horen; daarna 7 s een instellingenlijst. |
| Trots Thijs? | 4 | Nog dezelfde zwakke punten als v1 (label, ridder, paneel stil). |

Gelijk aan of beter dan Cleave: **nee**. Geen herkenbaar personage, geen delen, geen kleur per deel, de helft van de
tijd een instellingenlijst.

### Moet
1. **Hook:** de fout in de eerste 2 s laten zien, niet alleen zeggen (bijv. een piepklein figuurtje van 5,6 mm op een
   printplaat van 256 mm, of inzoomen op "5.6 m" groot in beeld).
2. **Units-paneel 9,9 tot 16,7 s:** geen 6,8 s stilstand; inzoomen op het veld dat verandert, of het paneel korter.
3. **Label "Z 5.597 mm" gelijk aan het paneel ("5.6 mm").**
4. **Slot:** eindigen op een uitkomst (Z groot in mm, of de pop naast een maatlat), niet 5 s een kale pop.
5. Een figuur dat op een ridder lijkt, of "Knight" uit titel en kop.

---

## B2: My 5.6 mm Knight Had to Be 30 cm, So I Scaled It in Blender
Akkoord: **nee**. Hookcijfer **3/10**: "My knight prints 5.6 millimeters tall." met kop "300 MM, NOT 5.6" over dezelfde
kale pop als B1. Niets in beeld zegt klein of fout.

### Deel A
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | **Het schalen is niet te zien.** Bij "press S, type 53.6, Enter" (10,9 tot 14,6 s) blijft de pop even groot: de camera rekent zich mee, er is geen raster of maatlat. De hele tip valt daarmee weg; de kijker ziet een draaiende pop met een geel label. | feit (blad 2 rij 2 tot 4) | hoog | blad 2 |
| A2 | 2,7 tot 14,6 s: 12 s alleen een draaiende pop met wisselende labels ("30 cm = 300 mm", "300 / 5.6 = 53.6", "S 53.6 Enter"). Beweging is er (camera), dus geen stilstand volgens de regel, maar er gebeurt niets nieuws. | feit | hoog | blad 1 en 2 |
| A3 | Ctrl A-menu staat open precies bij "Then Ctrl A, Scale" (17,8 tot 18,8 s), en Scale springt daarna in het paneel naar 1.000: in orde. | feit | hoog | blad 3 rij 1 en 2 |
| A4 | Rekensom klopt: 300 / 5,6 = 53,57, afgerond 53,6; paneel toont daarna Z 300 mm. | feit | hoog | blad 2 rij 4 |
| A5 | Slot: kale pop draait 5,5 s onder de Pro-zin; geen uitkomst (geen 30 cm-figuur naast iets ter vergelijking). | feit | hoog | blad 3 en 4 |

### Deel B
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Teksten, AI-stem, utm, geen pad: in orde. Titel spreekt B1 niet tegen (5,6 mm naar 30 cm). | feit | hoog | harde regels 2, 5 |
| B2 | Geen kleur per deel. | feit | hoog | huisstijl |

### Deel C
| Vraag | Cijfer | Waarom, waarmee vergeleken |
|---|---|---|
| Top, niveau van de beste? | 3 | Naast Cleave: zelfde kale pop als B1, en het hoofdmoment (groeien) is onzichtbaar. |
| Zou ik kijken? | 3 | Wegswipen na 3 s; de groei die de titel belooft gebeurt nooit in beeld. |
| Trots Thijs? | 3 | "statisch en sloom". |

Gelijk aan of beter dan Cleave: **nee**. Cleave toont het figuur als product; B2 toont niet eens de verandering
waar de video over gaat.

### Moet
1. **Het figuur zichtbaar laten groeien:** vaste camera met een raster, printplaat of maatlat, zodat 5,6 mm naar 300 mm
   te zien is (dat is de hele video).
2. **Hook:** het piepkleine figuur in de eerste 2 s laten zien (zie B1 Moet 1; B1 en B2 kunnen hetzelfde beeld delen).
3. **2,7 tot 10,8 s:** niet 8 s een draaiende pop onder rekenlabels; laat de som groot in beeld of het paneel met de maat.
4. **Slot:** eindigen op het figuur van 30 cm naast een maat, niet op de kale draaiende pop.

---

## B3: My 30 cm VRoid Figure Was One Stuck STL, So I Split It in Blender
Akkoord: **nee**. Hookcijfer **6/10**: "One STL. Ten parts. All stuck." met kop "10 PARTS, 1 OBJECT?" over een grijs
VRoid-figuur, groot en in het midden (v1-punt "figuur klein" opgelost). Maar "stuck" is niet te zien tot 3 s.

### Deel A
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | 0 tot 3 s: grijs figuur met dunne oranje rand, langzaam draaiend. De rand is er al vanaf beeld 1 (geselecteerd), dus "click the head, and the whole figure lights up" (3,0 tot 5,4 s) laat geen verschil zien: geen klik, geen oplichten. v1-Moet 1 (de klik op 0 s) niet opgelost. | feit (volle beelden 0,3 s en 4 s naast elkaar: zelfde rand) | hoog | b3_0 en b3_4 |
| A2 | Edit Mode (5,6 tot 7,4 s) is een plat wit, daarna plat oranje silhouet zonder vorm. Korter dan in v1 (zwart silhouet), maar oogt als een fout. | feit | hoog | blad 1 rij 3 en 4 |
| A3 | P-menu (Separate) staat 0,5 s open bij "Now P, By Loose Parts": in orde, maar klein (±1/4 van de breedte). | feit | hoog | blad 1 rij 4, blad 2 rij 1 |
| A4 | Rond 8,5 tot 9,3 s een tussenbeeld met wit hoofd op oranje lijf. Kort, rommelig. | feit | midden | blad 2 rij 1 |
| A5 | Na het splitsen elk deel een eigen felle kleur, hoofd gaat omhoog bij "only the head moves" (12,4 s): sterk, dit is het beste moment van de reeks. | feit | hoog | blad 2 rij 3 en 4 |
| A6 | Slot eindigt op het figuur van voren met het hoofd los erboven en tien gekleurde delen: een uitkomst. | feit | hoog | blad 3 rij 2 |

### Deel B
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Teksten, AI-stem, utm, geen pad: in orde. | feit | hoog | harde regels 2, 5 |

### Deel C
| Vraag | Cijfer | Waarom, waarmee vergeleken |
|---|---|---|
| Top, niveau van de beste? | 6 | Kleur per deel en een zwevend hoofd komen in de buurt van Cleave, maar zonder textuur, sokkel of omgeving; de eerste 7 s zijn grijs of een plat silhouet. |
| Zou ik kijken? | 6 | De uitkomst (gekleurde delen) komt pas op 9,5 s. |
| Trots Thijs? | 6 | Goede richting, begin nog zwak. |

Gelijk aan of beter dan Cleave: **nee**. Het eindbeeld (gekleurde delen, hoofd los) is het dichtst bij Cleave, maar het
begin is een grijs figuur en een plat silhouet; Cleave toont het eindbeeld vanaf de eerste seconde.

### Moet
1. **Hook:** de fout zichtbaar in de eerste 2 s: eerst niets geselecteerd, dan een klik op het hoofd en het hele figuur
   licht op (dikke rand of felle kleur), nu is er geen verschil.
2. **Edit Mode-silhouet (5,6 tot 7,4 s):** geen plat wit/oranje vlak; draadmodel of schaduw zodat het figuur te zien is.
### Kan
- Het eindbeeld (gekleurde delen) als eerste beeld laten flitsen (0,5 s) en dan "zo kom je hier".
- P-menu groter (inzoomen).

---

## B4: My 30 cm VRoid Figure's Arm Swung Away, So I Fixed the Origins
Akkoord: **nee**. Hookcijfer **7/10**: vanaf beeld 2 zwaait de cyaan onderarm om een punt bij de heup naar beneden,
groot en in kleur, met "Why does her arm swing away?" en kop "WRONG PIVOT". v1-punt "figuur te klein" opgelost.

### Deel A
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | **Set Origin-menu toont het verkeerde item.** Het rechtsklikmenu staat open (6,6 tot 9,0 s, v1-Moet 1 deels opgelost), maar in het Object-menu blijft "Shade Smooth" gemarkeerd met zijn uitleg, en in het Set Origin-submenu is **"Geometry to Origin"** gemarkeerd, met een tooltip die precies over "Origin to Geometry" valt. Wie het beeld volgt, klikt het verkeerde item (dat verplaatst de delen). | feit (uitsnede 6,3 tot 9,7 s, 5 bps, en volle beeld 7,5 s) | hoog | b4_menu.png |
| A2 | 1,7 tot 4,8 s "Every part still has its origin on the floor": geen origin-stippen in beeld (volle beeld 3,2 s: geen stippen bij de voeten). v1-Moet 2 niet opgelost. Na de fix (10,5 s) zijn witte stippen per deel wel te zien. | feit | hoog | b4_3.png, b4_10.5.png |
| A3 | "Now every part turns around its own middle" (9,6 tot 12 s): van opzij gefilmd, de onderarm kantelt een beetje; op een telefoon nauwelijks te zien. Geen voor-en-na naast elkaar. | feit | midden | b4_10.5 en b4_11.5 |
| A4 | Slot (12 tot 17,6 s): zijaanzicht draait langzaam, delen met stippen; uitkomst zwak (geen draai die nu goed gaat). | feit | hoog | blad 2 |

### Deel B
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Teksten, AI-stem, utm, geen pad: in orde. | feit | hoog | harde regels 2, 5 |
| B2 | Menu alleen open als de stem het noemt: ja. Maar het toont het verkeerde item (A1): "beloof niet meer dan getest is" en de kijker leert iets fouts. | feit | hoog | harde regel 5 |

### Deel C
| Vraag | Cijfer | Waarom, waarmee vergeleken |
|---|---|---|
| Top, niveau van de beste? | 6 | Felle kleur per deel en de zwaai vanaf 0 s; naast Cleave nog steeds een kaal viewport-model op gradiënt. |
| Zou ik kijken? | 6 | De hook werkt, de oplossing is van opzij nauwelijks te zien. |
| Trots Thijs? | 6 | Het verkeerde menu-item zou een opmerking onder de video opleveren. |

Gelijk aan of beter dan Cleave: **nee**. Beste hook van de reeks en kleur per deel, maar geen omgeving of sokkel, en
het slot laat de uitkomst niet zien.

### Moet
1. **In het Set Origin-submenu "Origin to Geometry" markeren**, zonder tooltip eroverheen (ook in het Object-menu
   "Set Origin" markeren in plaats van "Shade Smooth").
2. **1,7 tot 4,8 s:** de origins op de vloer laten zien (stippen bij de voeten groot, of inzoomen).
3. **Uitkomst:** dezelfde draai als in de hook nog eens, nu goed (onderarm draait om zijn eigen midden), van voren en
   even groot als op 0 s.

---

## B5: My 30 cm VRoid Figure Had 10 Parts to Export, So I Batched It
(Later toegevoegd: B5.mp4 van 16:43, gekeurd op dezelfde manier: storyboard 4 bps, freezedetect, volle uitsneden op
6,0 / 9,2 / 11,0 s, 30 bps rond de overgang 9,4 tot 10,2 s. Link yt-short-b5 met curl: 200.)

Akkoord: **nee**. Hookcijfer **4/10**: "Stop exporting parts one by one." met kop "10 PARTS = 10 EXPORTS?" over het
gekleurde figuur (groot, kleur per deel, langzaam draaiend). Maar de fout (tien keer exporteren) is nergens te zien.

### Deel A
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | **Pad in orde:** het padveld toont `C:\stl-export\`, Recent toont "stl-export"; geen gebruikersnaam in beeld (volle uitsneden 6,0 / 9,2 / 11,0 s). v1-Moet 2 opgelost. Bookmark-lijst toont alleen standaardmappen plus een map "d". | feit | hoog | b5_69.png, b5_11.png |
| A2 | Exportvenster nu wel in beeld (6,0 tot 9,7 s), en Batch en Selection Only gaan van uit naar aan (6,0 s uit, 9,2 s aan). v1-Moet 1 opgelost. | feit | hoog | b5_69.png |
| A3 | **Stem en beeld noemen andere namen.** De stem, het gele label en yt.txt zeggen "Batch Export" en "Export Selected Objects"; het venster van Blender 5.3 toont **"Batch"** en **"Selection Only"**. Wie meeleest zoekt een vinkje dat zo niet heet. | feit (volle uitsnede 9,2 s) | hoog | b5_69.png |
| A4 | **Stilstand:** freezedetect meldt 5,3 tot 9,57 s (4,27 s) en 9,83 tot 12,93 s (3,1 s) bevroren in de bovenste 60%. Het exportvenster en de bestandslijst staan langer dan 1,5 s stil; alleen de vinkjes en de ondertitel veranderen. | feit | hoog | freezedetect-log |
| A5 | Tien bestanden in de lijst (head, torso, 2x upper_arm, forearm, thigh, shin), klopt met "ten parts". Datum 17 Dec 2026. | feit | hoog | b5_11.png |
| A6 | Overgang 9,6 tot 9,9 s: ±0,27 s een zijaanzicht van het figuur tussen het exportvenster en de bestandslijst; schokt licht, geen witte flits meer (v1-Moet 3). | feit | hoog | b5_flits.png |
| A7 | Slot: na de bestandslijst draait het figuur 5,5 s onder de Pro-zin; de uitkomst (10 bestanden) staat ervoor. | feit | hoog | blad 2 en 3 |
| A8 | Export-, Bestand-menu staat open bij "File, Export, STL" (±5,0 s): in orde, maar klein. | feit | hoog | blad 1 rij 3 |

### Deel B
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen `<` of `>` in yt.txt en tiktok.txt; utm yt-short-b5 en tiktok-short-b5 klopt; "did not print", AI-stem en modelbron staan erin. Teksten verder gelijk. | feit | hoog | harde regels 2, 5 |
| B2 | yt.txt en tiktok.txt noemen ook "Batch Export and Export Selected Objects" (zie A3). | feit | hoog | eerlijk, beloof wat je toont |

### Deel C
| Vraag | Cijfer | Waarom, waarmee vergeleken |
|---|---|---|
| Top, niveau van de beste? | 5 | Kleur per deel in het begin, daarna 8 s Blender-vensters op een telefoon. Naast Cleave: geen eindbeeld, geen omgeving. |
| Zou ik kijken? | 5 | Nuttige tip, maar de hook laat het probleem niet zien en het middenstuk staat stil. |
| Trots Thijs? | 5 | De namen van de vinkjes kloppen niet met wat Blender toont. |

Gelijk aan of beter dan Cleave: **nee**. Het eerste beeld (gekleurd figuur) komt in de buurt van de huisstijl, maar het
grootste deel van de video is een dialoogvenster; Cleave toont het product in delen.

### Moet
1. **Namen gelijk aan Blender:** stem, label en teksten "Batch" en "Selection Only" (of het venster toont die namen en de
   stem zegt "tick Batch and Selection Only").
2. **Hook:** de fout in de eerste 2 s laten zien (bijv. tien exportvensters snel na elkaar, of tien delen die één voor
   één wegvliegen naar een bestand), niet een stilstaand figuur met een vraag.
3. **Stilstand 5,3 tot 12,9 s:** inzoomen op de twee vinkjes als ze aangaan, en de bestanden één voor één laten
   verschijnen of inzoomen op de lijst.
### Kan
- De overgang van 0,27 s (figuur tussen venster en lijst) weglaten.
- Eindigen op de tien delen uit elkaar met hun bestandsnaam (net als Cleave het figuur in delen toont).

---

## B6: My 30 cm Barbarian Had Faces Too Thin to Print, So I Checked in Blender
Akkoord: **nee**. Hookcijfer **6/10**: vanaf beeld 1 een draadmodel met oranje gemarkeerde vlakken en kop "TOO THIN TO
PRINT", zin van 7 woorden. De fout is in beeld, maar een cyaan draadmodel met dunne oranje driehoekjes leest op een
telefoon slecht en het figuur is als barbaar niet te herkennen.

### Deel A
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | **"Turn on the free 3D Print Toolbox" (4,7 tot 7,1 s): de extensie is nergens in beeld.** Alleen het cyaan figuur met het label "Get Extensions > 3D Print Toolbox". Wie hem niet heeft, ziet niet waar hij hem vindt. | feit (4 bps, 4,6 tot 7,2 s) | hoog | b6_ext.png |
| A2 | 3D Print-paneel komt bij "open the 3D Print tab" (7,1 s); Thickness 1 mm staat er al, Thin Faces 573 in het resultaat: klopt met de stem, maar het paneel staat er al vóór "click it" (resultaat 573 al zichtbaar op 7,3 s). | feit | hoog | blad 1 rij 4, blad 2 rij 1 |
| A3 | Oranje vlakken worden duidelijker na "click it" (±11,8 s), maar blijven dunne lijnen in een draadmodel. | feit | hoog | b6_12.8.png |
| A4 | Figuur soms half buiten beeld links (7 tot 14 s, paneel rechts). | feit | hoog | blad 2 |
| A5 | Slot: draadmodel draait 5,5 s; uitkomst is "je weet nu waar het te dun is", geen oplossing (geen dikker gemaakt deel). Mag voor een check-tip, maar zwak einde. | feit | midden | blad 3 |
| A6 | Techniek klopt: 3D Print Toolbox, Checks, Thickness, Result "Thin Faces" selecteert vlakken dunner dan de grens. | feit (beeld) | midden | |

### Deel B
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Teksten, AI-stem, utm, geen pad, modelbron (KayKit, CC0): in orde. | feit | hoog | harde regels 2, 5 |
| B2 | Eén kleur (cyaan) voor het hele figuur; geen kleur per deel. | feit | hoog | huisstijl |

### Deel C
| Vraag | Cijfer | Waarom, waarmee vergeleken |
|---|---|---|
| Top, niveau van de beste? | 5 | Naast Cleave: cyaan draadmodel zonder textuur of omgeving; de fout is technisch in beeld maar niet mooi. |
| Zou ik kijken? | 5 | De vraag "is mijn model te dun?" is sterk voor printers, het beeld helpt niet mee. |
| Trots Thijs? | 5 | |

Gelijk aan of beter dan Cleave: **nee**. Geen herkenbaar personage, één kleur, draadmodel en UI.

### Moet
1. **Hook leesbaar:** effen figuur (niet draad) met de te dunne vlakken fel rood of oranje, groot, zodat je op een
   telefoon in 1 s ziet waar het te dun is.
2. **Extensie in beeld bij "Turn on the free 3D Print Toolbox"** (Get Extensions, zoeken, Install), anders de zin weg.
3. **Figuur heel in beeld** als het paneel open staat (7 tot 14 s).
### Kan
- Eindigen met één deel dat dikker is gemaakt en opnieuw gecontroleerd (0 dunne vlakken): een echte uitkomst.

---

## Moet (blokkeert akkoord), samengevat
- B1: hook toont de fout; Units-paneel niet 6,8 s stil; label 5.6 mm; slot met uitkomst; ridder of geen "Knight".
- B2: het groeien zichtbaar (vaste camera, maatlat of printplaat); hook; slot met 30 cm-uitkomst.
- B3: klik-en-oplichten echt in beeld op 0 tot 2 s; geen plat silhouet in Edit Mode.
- B4: "Origin to Geometry" markeren (nu is "Geometry to Origin" gemarkeerd); origins op de vloer tonen; uitkomst-draai.
- B5: namen "Batch" en "Selection Only" zoals Blender ze toont; hook toont de fout; geen 4,3 s en 3,1 s stilstand.
- B6: hook leesbaar (effen figuur, felle dunne vlakken); extensie in beeld; figuur heel in beeld.
- Alle zes: elk cijfer onder 8 en niet gelijk aan Cleave. Grootste kloof: wij tonen een tussenstap in de viewport,
  Cleave het eindbeeld (personage in felle delen, sokkel, kamer).

## Kan (mag later)
- `bron.md` regel 12 (B1 tot B7) noemt `C:/Users/thijs/...`; de repo is openbaar. Liever "staat lokaal bij Thijs".
- De Pro-slotzin over een beeld van een gesneden figuur (Figure from rig-uitkomst) in plaats van het tip-figuur; nu
  zegt de stem "cut into jointed parts" terwijl het beeld een ongesneden pop toont.
- B1 en B2 samen als één Short (5,6 mm naar 300 mm) met het groeien als uitkomst.
