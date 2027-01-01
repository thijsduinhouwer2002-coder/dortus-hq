# Keuring Click Joints Pro 1.2.36 (aparte testversie), 1 jan 2027, onafhankelijke keurder
Wat ik keurde: commit 2353a691 tegenover 2bde8906 (1.2.35), met `/tmp/f/p59.zip`. Alle 74 bestanden in de zip zijn gelijk aan de commit, op het vaste stuk na dat `maak_zip.sh` achter `__init__.py` zet en het manifest (niet apart nagekeken, versie klopt).
Akkoord: nee

Zelf gedraaid in Blender 5.3.0 op Linux. "Bestand van de bouwer" is zijn opgeslagen resultaat, door mij nagemeten. Eigen proeven staan in `/tmp/k36`. Niets is geprint.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | **AvatarSample_D wordt slechter met de import die op onze site staat (Temperance).** 1.2.35: knieën tot 135 graden, heupen een scharnier tot 56 en 60. Nu: knieën tot 90, en precies dezelfde heupscharnieren. De koper verliest 45 graden per knie en krijgt er niets voor terug. De melding zegt toch "Knees bend up to 90°, so the hips fit next to them". Tijd 315 s in 1.2.35, nu 515 s (mijn meting) en 768 s (bouwer). Het aantal blijft 9, dus in de tabellen zie je dit niet. | feit | hoog | Zelf gedraaid met p59; 1.2.35 uit het bestand van de bouwer |
| A2 | Oorzaak van A1: de terugval naar gewone knieën kijkt of er geen enkele naam op "hip" in `gelukt` staat (`rig.py` 1833). Een heupscharnier (regel 1856) komt daar ook in. Ook wordt dat scharnier pas geprobeerd na de extra ronde. | feit | hoog | |
| A3 | **Zelfde fout met een half resultaat.** Lukt de linkerheup al naast een knie van 135 en de rechter nooit, dan eindigen beide knieën op 90 terwijl er geen heup bij komt. Nagespeeld op de toetspop met een rechterheup die altijd "too close" geeft: linkerheup gelijk (24 graden), knieën van 135 naar 90. | feit, op een nagebootste weigering | hoog | |
| A4 | **Verkeerd gewricht bij Maya-namen.** Een skelet met `L_leg0001_jnt`, `L_leg0002_jnt`, `L_leg0003_jnt` gaf 0 gewrichten en geeft nu "Left knee" op `L_leg0001_jnt`, dat is het dijbot. Er komt dus een kniescharnier bij de heup. Voor de volgnummers van Sketchfab bestaat hier al een rem en een toets ("nummer dat iets zegt blijft"), voor `STAART` niet. Bij `arm0001` tot `arm0003` klopt de schouder, de elleboog ontbreekt. | feit voor de naamkeuze; op een echt figuur niet gezien | hoog | `python3 /tmp/k36/namen2.py` |
| A5 | De rest van `STAART` is voorzichtig. Draaistukken (0003), vingers, mouwen, rokken, IK-botten, staart en hondenpoten met `_jnt` werden niet gekozen. Gewone Unreal-, Blender- en Mixamo-skeletten veranderen niet. | feit | hoog | |
| A6 | `_ketens` kan zich vergissen. Het telt ook `table_leg_L_1`, `wing_arm_L_1`, `cloth_leg_L_1` en `ik_leg_L_1` als been of arm. Heet het sleutelbeen ook "arm", dan wordt dat de schouder en de bovenarm de elleboog. Bij 7 stukken per arm is de elleboog het tweede stuk. Het gebeurt alleen als geen enkele gewone naam herkend is, dus een rig die al werkte merkt er niets van. Dieren met voor- en achterpoten met dezelfde soort naam worden geweigerd. | feit voor de naamkeuze; of zulke rigs voorkomen is een vermoeden | hoog / laag | |
| A7 | `LANG_BOT` is een verhouding, dus de eenheid maakt niet uit. De functie neemt het verste kindbot, zodat een hulpbotje ernaast geen kwaad doet. Heeft een bot alleen een hulpbotje vlak bij de kop, dan wordt de lengte te kort. | vermoeden (code) | midden | een rig met losse onderarm en een twist-bot |
| A8 | De extra rondes stoppen altijd: één keer krappe ellebogen, één keer krappe knieën, één keer terug. Hooguit vier rondes in één doorgang, en dat kan nog eens op een dichte kopie. | feit (code), drie van de vier gezien | hoog | |
| A9 | De rig van de koper staat na afloop in dezelfde stand: gelijk in alle proeven op de pop, ook na heen en terug met de knieën. De originele meshes bleven gelijk op alle echte figuren (telling van punten, UV-lagen en gewichtsgroepen). | feit | hoog | |
| A10 | `wig_weg` werkt met schaal. Mesh met objectschaal 100: zelfde uitkomst, 1 kogel verlies. Een grove mesh met Subdivision gaf geen valse weigering, omdat de kniesnede de modifier al vastlegt. | feit | hoog | |
| A11 | `wig_weg` meet de bron zonder modifiers, de delen met. Alleen als er nog geen snede was (geen knie of elleboog gelukt) kan dat schelen bij een gebogen figuur, Mirror of Subdivision. `verloren_stuk` meet wel met modifiers. | vermoeden (code) | midden | figuur zonder scharnieren met Mirror |
| A12 | De grenzen zijn redelijk: bij 52 opgeslagen uitslagen zitten de gewone kogels op hooguit 13 keer hun inhoud, de wiggen op 84 en meer. Maar de zin in de code, "90 andere kogels in 24 figuren hooguit 15 keer", klopt niet: de nek van VRoid A zat op 98 keer en 3,2% (p44, p47 en p58, bestanden van de bouwer). Met p59 wordt die nek terecht geweigerd. Drie andere uitschieters (Michelle p44, HairSample_Male p47, Mech Suit p44) tel ik niet mee: daar kan een latere snede het deel hebben veranderd. | feit; die drie vermoeden | hoog | `/tmp/k36/per.txt` |
| A13 | **De laatste wijziging kost gewrichten en dat staat nergens.** Xbot van 9 (voor `wig_weg`) naar 7, Big Vegas van 7 naar 6. Dat is goed zo: bij beide is de wig weg en het lijf heel (beeld bekeken). Big Vegas haalt daarmee de 7 niet meer; met alleen dat figuur opnieuw gemeten zou de proef op 4 van de 10 komen, gelijk aan het oog. | feit | hoog | |
| A14 | **Soldier gaat van 4 naar 2**, zelf gedraaid met p47 en p59. De 4 van 1.2.35 was kapot: een vlakke snede nam de voorkant van borst, buik en een been weg (60 van 590 kubieke cm). De 2 van nu is heel. Op het oog dus beter, op aantal minder. Het staat in geen uitslag. | feit | hoog | |
| A15 | Winst tegenover 1.2.35: Cesium Man 0 naar 9, Bitmoji 0 naar 9, Michelle 5 naar 9, HairSample_Male 7 naar 9, Draconic Sorceress 7 naar 8, Overlord 5 naar 6, UE4 2 naar 3 (uitslagen van de bouwer met p56 en p58). De drie oorzaken zijn dus echt aangepakt. Sommige nieuwe heupen bewegen weinig: Michelle links 7 graden, HairSample_Male links 6. | feit | hoog | |
| A16 | AvatarSample_D met de standaardimport krijgt nu heupkogels met knieën tot 135. Die kogels bewegen 10 en 17 graden. Met Temperance is het een scharnier dat 56 tot 60 graden naar voren zwaait. Voor zitten is dat laatste beter. Of dit met de standaardimport in 1.2.35 anders was, heb ik niet gemeten. | feit | hoog | 1.2.35 met de standaardimport |
| A17 | Tijd: elke extra ronde telt helemaal mee. HairSample_Male 514 naar 940 s. Big Vegas 278 s live, 1103 s met p58, 1755 s (29 minuten) met p59. Knight 177 naar 809 s. De metingen draaiden naast elkaar, dus de getallen zijn ruw. De reden "lost part" van `wig_weg` zet bij een mesh die al dicht was ook de tweede doorgang op een dichte kopie aan. | feit; het laatste uit de code | hoog | |
| A18 | De cijfers in UITSLAG.md van proef twee kloppen met `proef2.txt`: 5 van de 10 tegen 1 van de 10. Eén fout: Big Vegas duurde 1103 s, dat is ruim 18 minuten en niet "bijna 18". De zip van de proef is dezelfde als p58. De afspraak is opgeslagen voor de eerste uitslag er was. | feit | hoog | |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Geen bestaande toets versoepeld: in `e2e` en `kern/tests` is geen regel weggehaald. | feit | hoog | tests niet aanpassen |
| B2 | Blok 11 is ruim. De nek mag ontbreken, en in 4.2 telt alleen het aantal plus de schouders. In 4.2 kan een heup dus een weggevallen elleboog verbergen. De uitleg staat erbij en het is een nieuwe toets, dus ik keur het goed. De graden van de knie worden niet getoetst; daardoor bleef A1 onzichtbaar. | feit | hoog | |
| B3 | Blok 12 toetst `wig_weg` met blokken: klein verlies, wig, en een grote kogel. Zonder schaal en zonder hele knop. | feit | hoog | |
| B4 | Kern-toetsen: 18 geslaagd, 3 overgeslagen. `test_botnamen.py`: 7 geslaagd. | feit | hoog | |
| B5 | `toetsen_meer_figuren.py` heb ik niet helemaal gedraaid, en de GitHub-run van deze commit heb ik niet bekeken. | feit | hoog | |
| B6 | `rig.py` is 1971 regels, `botten.py` 492. Was al te lang, groeit door. | feit | hoog | ongeveer 400 regels |
| B7 | `architectuur.md` is bijgewerkt. Daar staat "Helpt dat niet, dan terug naar 135": dat klopt niet bij A1 en A3. | feit | hoog | |
| B8 | `check.py`: OK. | feit | hoog | geen persoonsgegevens |

## Deel C: zou een koper het fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | Big Vegas, Xbot, Soldier, AvatarSample_D en VRoid A bekeken van voor en achter: heel, geen gat of wig. | niets | |
| C2 | Een half uur wachten op een moeilijk figuur voelt als vastgelopen. | zeggen dat er een extra ronde loopt, en alleen de benen overdoen | groot |
| C3 | Een heup van 6 of 7 graden telt als gewricht, maar een koper merkt er bijna niets van. | in eigen tabellen apart tellen | klein |

Geen winkelbeeld of winkeltekst gekeurd, dus geen cijfers gegeven.

## Moet (blokkeert akkoord)
1. **A1 tot A3**, `click_joints/betaald/rig.py` 1833 (en 1856, 1936): krappe knieën alleen houden als er daardoor een heupkogel bij komt. Anders terug naar 135. Een heupscharnier telt niet als heupkogel. AvatarSample_D met Temperance moet weer 135 graden geven, met een toets op de graden van de knie.
2. **A4**, `kern/botten.py` 133 en 140: `0001` niet weghalen als hetzelfde lid ook `0002` heeft en de naam alleen "leg" of "arm" zegt. Met een toets, zoals bij de volgnummers.
3. **A12 tot A14**, `rig.py` 850, `architectuur.md` en UITSLAG.md: de zin over 15 keer verbeteren, en opschrijven dat Xbot 7, Big Vegas 6 en Soldier 2 (was 4, maar kapot) geven met deze versie.

## Kan (mag later)
1. A11: `wig_weg` de bron met modifiers laten meten, net als `verloren_stuk`.
2. A6: woorden als table, wing, cloth en ik overslaan, en een keten van meer dan vier stukken weigeren.
3. A17: een tijdgrens, of alleen de benen opnieuw.
4. A18: "bijna 18 minuten" wordt "ruim 18 minuten".
5. B2 en B3: in blok 11 ook de graden toetsen, en `wig_weg` een keer met schaal.

## Niet kunnen controleren
- Blender 4.2 en 5.2, Windows en Mac, en een echte print.
- De figuren van p56 en p58 die ik niet zelf opnieuw sneed. Alleen Soldier, VRoid A en AvatarSample_D deed ik zelf met p59.


# Nakeuring Click Joints Pro 1.2.36 (aparte testversie), 1 jan 2027, zelfde keurder
Wat ik keurde: commit fef2eb92 tegenover 2353a691, met `/tmp/f/p62.zip` (code in de zip gelijk aan de commit). Alleen de moet-punten en wat daarvoor veranderde. Blender 5.3.0. Niets is geprint.
Akkoord: ja, als testversie. Uitbrengen mag pas als de punten onder "Moet voor het uitbrengen" klaar zijn.

## De moet-punten
| Punt | Akkoord | Wat ik zelf heb gezien |
|---|---|---|
| 1. Krappe knieën | ja | AvatarSample_D met Temperance zelf gesneden: 9 gewrichten, knieën 135, 189 s, geen extra ronde. Op de toetspop nagespeeld: lukt de linkerheup nooit en de rechter wel naast 135, dan blijven de knieën 135. Lukt de rechter alleen naast 90, dan eindigt hij na drie extra rondes goed op 90. De rig staat daarna gelijk. Het kan niet eindeloos doorgaan. |
| 2. Maya-nummers | ja | `L_leg0001` tot `0003` geeft geen verkeerde knie meer, Bitmoji-namen geven nog 9. Kern-toetsen: 20 geslaagd, 3 overgeslagen. |
| 3. Cijfers en tekst | ja | De nek van VRoid A, Xbot 7, Big Vegas 6, Soldier 2 (en waarom) en "ruim 18 minuten" staan er nu goed. De uitslag van de proef zelf is niet aangepast. |
| 4. `wig_weg` en `driekwart_lid` | ja | `wig_weg` meet nu met modifiers. Nieuwe uitslagen zijn gelijk aan die van p61 bij HairSample_Male en Michelle. AvatarSample_D komt drie keer hetzelfde uit: twee keer bij de bouwer, een keer bij mij. |

## De veranderde toets in toetsen_rig_armen.py
Terechte wijziging van gedrag, geen versoepeling (feit, zekerheid hoog). Zelf helemaal gedraaid: 0 FOUT.
- De oude eis was: geen heup, met een eerlijke reden. Nu passen er twee heupen (9 en 30 graden) en gaan de knieën van 135 naar 90. Dat is precies wat deze versie moest doen.
- De nieuwe eis is strenger: twee heupen, precies 90 graden en alle delen dicht.
- De oude eis is niet weg. De figuur van 42 toetst hem nog, nu ook met knieën op 135. In 4.2 geldt hij nog op de figuur van 70.
- Kanttekening: de linkerheup in die toets beweegt 9 graden. De toets vraagt niet hoeveel een heup minstens moet bewegen.

## Heupkogels in plaats van heupscharnieren bij AvatarSample_D
Gemengd. Voor het uiterlijk beter, voor het poseren een stap terug (feit, hoog).
- **Beter:** het oude scharnier hapte aan de voorkant twee stukken uit de rok. Nu is de rok heel (beelden naast elkaar bekeken). Een kogel kan ook opzij en draaien.
- **Slechter:** het been zwaaide 56 en 60 graden naar voren. Nu is het in elke richting hooguit 20 graden, met 10 en 17 in de slechtste richting. Een grote stap kan niet meer.
- Onze winkelteksten van eerdere versies beloven voor VRoid "a hinge at each hip that swings the leg forward (0 to 60 degrees)", en er is beeld met "Right hip 0-60°". Dat klopt met deze versie niet meer voor dit figuur.
- Voor een testversie mag het. Voor het uitbrengen is het een keuze die iemand bewust moet maken.

## Nieuw gevonden
| # | Bevinding | Feit of vermoeden | Zekerheid |
|---|---|---|---|
| N1 | Ligt de laatste heup buiten het model ("joint outside the mesh"), dan slaat de knop hem over voor de controle op krappe knieën. De knieën blijven dan op 90 zonder heup, en de melding zegt toch "so the hips fit next to them". Nagespeeld op de toetspop: 0 heupen, rechterknie op 90. De eerste heup moet dan ook op "too close" stranden, dus het is zeldzaam. Plek: `rig.py`, de `continue` na "joint outside the mesh". | feit, nagebootst | hoog |
| N2 | `NUMMER_ZEGT` geldt voor het hele skelet. Is `L_arm0002` een draaistuk en bestaat `L_forearm0001` ook, dan vallen alle nummers weg en blijft alleen de nek over. Bij p59 zouden dat er 9 zijn geweest, bij 1.2.35 waren het er 0. | feit voor de naamkeuze; of zulke rigs bestaan is een vermoeden | hoog / laag |
| N3 | De uitleg bovenin `toetsen_rig_armen.py` zegt nog dat de heupen bij de korte figuur worden overgeslagen. | feit | hoog |
| N4 | In `alles.txt`, `alles36.txt` en `proef2.txt` staan zeven uitslagen met naam p62 of p62b die midden in de knop stopten (`rig_dicht.py`, regel 75). Dezelfde figuren daarna en mijn eigen runs lukken wel. Ik neem aan dat dit een eerdere bouw met dezelfde naam was; de logs zijn overschreven. | uitslagen feit, oorzaak vermoeden | midden |

## Moet voor het uitbrengen (blokkeert de testversie niet)
1. GitHub-run 53080830890 groen in 4.2.23, 5.2.3 en 5.3.0. Bij mijn controle liep hij nog, zonder fout.
2. Kiezen: heupkogels of het oude heupscharnier bij VRoid. Daarna winkeltekst en beeld laten kloppen.

## Kan
1. N1: ook bij een heup buiten het model de knieën terugzetten.
2. N2: `NUMMER_ZEGT` alleen laten gelden als er voor dat lid geen gewone naam zoals forearm of thigh is.
3. N3: de uitleg bijwerken.
4. N4: opschrijven wat de fout in de eerste p62 was, en elke bouw een eigen naam geven.
5. In de toetsen ook vragen hoeveel graden een nieuwe heup minstens beweegt.

## Niet gecontroleerd
- Blender 4.2 en 5.2, Windows, Mac en een echte print.
- `toetsen_meer_figuren.py` helemaal; ik draaide wel eigen proeven op dezelfde pop.
- Xbot, Big Vegas, Soldier, Bitmoji, Whiteclown en Knight met precies p62. Die zijn met p59, p60 of p61 gemeten.


## Antwoord van de bouwer (1 jan)
- De zeven uitslagen p62 en p62b die midden in de knop stopten: een eerdere bouw met dezelfde naam. Een nieuwe functie heette net als een bestaande (`lid_punt`), dus de knop gaf meteen een fout. Hernoemd naar `driekwart_lid`, opnieuw gebouwd voor de commit en alles opnieuw gesneden.


# Tweede nakeuring Click Joints Pro 1.2.36 (aparte testversie), 1 jan 2027, zelfde keurder
Wat ik keurde: alleen het verschil fef2eb92 naar 1be74753, met `/tmp/f/p64.zip` (code in de zip gelijk aan de commit). Code en uitslagen gelezen, plus twee kleine proeven op de toetspop in 5.3.0. Niets is geprint.
Akkoord: ja, als testversie.

## Je vragen
| Vraag | Antwoord | Feit of vermoeden | Zekerheid |
|---|---|---|---|
| Kan de stap terug blijven hangen? | Nee. De naam van de heup gaat eerst in `kogel_blijft`, dus elke heup gaat hooguit een keer per ronde terug. Het aantal rondes heeft zelf ook een einde. Op de toetspop gingen beide heupen elk een keer terug en daarna door. | feit | hoog |
| Geeft de tweede poging een andere uitkomst? | In mijn drie proeven met een mislukt scharnier niet: zelfde kogelmaat, zelfde graden, zelfde aantal. Het kan wel. `heup_scharnier` snijdt eerst een spleet tussen de dijen (`benen_los`), in het deel zelf, en `draai_terug` haalt die niet weg. De kogel wordt dus opnieuw gezet op een iets ander model. Ook blijft de spleet zichtbaar terwijl er een kogel zit. | proeven feit, verschil op een echt figuur vermoeden | midden |
| Worden `heup_sch` en `kogel_blijft` op tijd leeggemaakt? | Ja. Aan het begin van `_uit_rig`, bij elke nieuwe ronde met knieën en bij de nieuwe ronde met ellebogen. Dat zijn alle plekken waar de rij opnieuw begint. | feit | hoog |
| Kan een figuur een gewricht verliezen? | Tegenover p62 in een zeldzaam geval. Werd de eerste heup een scharnier en is de tweede "too close", dan komt er geen ronde met krappe knieën meer (`and not heup_sch`). Lukt bij de tweede ook het scharnier niet, dan wordt het een lijmnaad. In 1.2.35 bestond die ronde niet, dus slechter dan 1.2.35 wordt het hierdoor niet. Op geen gemeten figuur gezien. | vermoeden (code) | midden |

## Wat ik verder zag
- De twee VRoid-toetsen zijn niet aangepast sinds 28 dec en geven nu 0 FOUT: heupen 56 en 60 graden, knieën en de rest blijven, niets overgeslagen (`v641.log`, `v642.log`). De winkeltekst over het heupscharnier klopt daarmee weer voor dit figuur. Mijn bezwaar uit de vorige nakeuring is weg.
- Aantallen met p64: Michelle, HairSample_Male, Whiteclown, fem_vroid, Bitmoji, Cesium Man en Dark Astronaut 9, Mannequiny 8. Geen verlies tegenover eerdere bouwen. De heupen van fem_vroid zijn gelijk aan p62 (twee kogels van 20 graden).
- De rig stond op de toetspop na afloop gelijk.
- "De andere heup dan ook" klopt maar een kant op. Is de eerste heup een kogel van 12 graden of meer en de tweede minder, dan wordt alleen de tweede een scharnier. Het figuur heeft dan links en rechts een ander soort heup (feit uit de code, hoog; niet gezien op een figuur).
- In de ronde met krappe knieën blijven heupen van 6 en 7 graden gewoon kogels (HairSample_Male, Michelle). Dat is zo bedoeld en staat in de code.
- De wijziging in `toetsen_rig_armen.py` is alleen uitleg, geen eis.

## Moet (voor de testversie)
Niets.

## Moet voor het uitbrengen
1. GitHub-run 53099587983 (op deze commit) groen in 4.2.23, 5.2.3 en 5.3.0. Bij mijn controle liep hij nog.
2. De automatische keurder (run 53099589645) staat op rood voor deze commit. Ik heb zijn oordeel niet gelezen. Lees het en los op wat klopt.
3. Xbot met p64 meten. Met p59 had hij links een heupkogel van 10 graden, dus dit figuur kan door de nieuwe regel veranderen.

## Kan
1. Is het scharnier niet goed genoeg, zet dan ook het deel van voor de spleet terug en wis `cj_benen_los` en `cj_kruis_z`. Dan is de tweede kogel zeker gelijk aan de eerste.
2. Wordt de tweede heup een scharnier, dan de eerste ook nog proberen.
3. Een toets voor het terugzetten: kogel te krap, scharnier lukt niet, kogel blijft.

## Niet gecontroleerd
- Blender 4.2 en 5.2, Windows, Mac en een echte print.
- Zelf geen grote figuren gesneden. Xbot, Big Vegas, Soldier, Knight en VRoid A en B zag ik niet met p64.


## Antwoord van de bouwer (1 jan, tweede nakeuring)
- Automatische keurder, run 53099589645: het oordeel zelf is "akkoord ja". Hij staat rood omdat `berichten/bram.md` boven 60.000 tekens uitkomt als hij zijn regel toevoegt. Dat heeft niets met deze code te maken; gemeld bij Dortus.
- Xbot, Soldier en Big Vegas opnieuw gesneden met 1be74753 (Blender 5.3.0, GEZIEN): 7, 2 en 6 gewrichten, gelijk aan de vorige versie. Xbot heeft nu twee heupscharnieren van 60 graden. `toetsen_meer_figuren.py` volledig: 0 FOUT.
- De rode keurder-runs 53083385958, 53099589645 en 53103038952 hadden alle drie oordeel "akkoord ja"; rood kwam alleen door de lengte van `berichten/bram.md` (op main ingekort).
- Grote toets op GitHub (run 53099587983, code van 1be74753): groen in 4.2.23, 5.2.3 en 5.3.0. Daarna is de code niet meer veranderd.
