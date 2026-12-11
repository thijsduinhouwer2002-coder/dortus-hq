# Keuring hoofdbeeld dortus.com (hero), do 11 dec 2026, Daan
Wat ik keurde: A `marketing/wachtrij/2026-12-11-hero-stap.jpg` (1144x880, stap-pose), B `marketing/wachtrij/2026-12-11-hero-delen.jpg` (1144x880, uit elkaar), en het huidige beeld `dortus-site/avatar/figuren.jpg` (1080x830). Alle drie bekeken met Read op vol formaat, verkleind tot 560 px (desktop) en 360 px (mobiel) naast elkaar op de donkere paginakleur (#1d1426), uitvergroot rond de figuur, en naast de drie concurrenten uit `organisatie/blindtest/sets/dortus-home-hero-droom.json` (JointLab, NB Figure Joints, Cut Flex; met curl gehaald, GEZIEN 11 dec). Hero-tekst gelezen met curl op https://dortus.com/ (GEZIEN 11 dec). Bron van de renders gelezen: `dortus-uitgaven/werk-droomvideo/scene_hero.py` en `hero/log_290.txt`.
Blinde test: alle drie GESLAAGD (`organisatie/blindtest/uitslag/dortus-home-hero-droom-2026-12-11-1651.md`, Gemini gem. plek 1,0; Mistral deed niet mee, HTTP 402). De test zette ze niet tegen elkaar.
Keuze: **houd huidig** (figuren.jpg), maar vervang het zo snel mogelijk door een nieuwe versie van hetzelfde ontwerp met de 1.2.21-figuur (zie Moet).
Akkoord (vervangen door A of B): **nee**

## Wat de hero belooft
Kop: "Turn any VRoid avatar or 3D character into a poseable, 3D-printed action figure. In 3 clicks." Daaronder: "Rig in. Joints out." Het beeld moet dus in twee seconden laten zien: (1) dit is jouw avatar, (2) dit wordt een figuur met gewrichten. Het staat rechts in een kader met paarse achtergrond (#4a3263) op een donkerpaarse pagina; verhouding 1080/830, A en B hebben dezelfde verhouding (1144/880 = 1,30), dus ze passen zonder bijsnijden.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| A1 | Huidig laat precies de belofte zien: links de avatar uit VRoid, rechts de figuur uit elkaar met gouden kogelgewrichten bij schouders en nek en scharnieren bij ellebogen en knieen. Zelfs op 360 px zie je "voor" en "na" en de goudkleurige gewrichten. | Feit | hoog | naast_360.png |
| A2 | Huidig heeft tekst in het beeld zelf: "8 parts, 7 joints, pulled apart". Pro 1.2.21 maakt op deze avatar 10 delen en 9 gewrichten (renderlog: head, torso, 2 upper arm, 2 forearm, 2 thigh, 2 shin). Het getal in het beeld is dus verouderd, niet alleen de alt-tekst. Een alt-fix lost dat niet op. | Feit | hoog | `hero/log_290.txt` regel "delen [...]"; figuren.jpg onderaan |
| A3 | A laat het tweede deel van de belofte zien (poseable): de figuur staat in een stap, linkerheup en linkerknie gebogen. Maar het eerste deel (dit is jouw avatar) en het "joints out" ontbreken: op 560 px en zeker op 360 px zie je een anime-meisje dat stijf staat; de gewrichten zijn alleen dunne oranje ringetjes bij knie, dij en schouder. Een bezoeker ziet niet dat het een figuur in delen is. | Feit (wat ik zie), vermoeden (wat een bezoeker denkt) | midden | A_560.png, A_360.png, A_zoom.png; een vijfsecondentest met 3 mensen |
| A4 | B laat "joints out" zien: 10 losse delen (ik telde ze, klopt met de log). Maar de gewrichtsvlakken lichten op als witte overbelichte randjes; je ziet geen kogel, pen of scharnier. Op 360 px lijken het losse ledematen, niet gewrichten. De avatar "voor" ontbreekt ook hier. | Feit | hoog | B_zoom.png, B_360.png |
| A5 | De poses blijven binnen de gemeten gewrichtsbereiken (scene_hero.py regel 3: ellebogen en knieen tot 135, heupen tot 60; STAP_P heup 50, knie 70) en de delen zijn de echte stijve delen uit figuur.blend, niet een vervormd rig. De pose in A kan de figuur dus echt aannemen in Blender. | Feit | hoog | scene_hero.py regels 1 tot 3 en 493 |
| A6 | De rok wordt in A en B een soort broekje met losse slierten aan de zijkant. Dat is wat Figure from rig van de rok maakt (zelfde vorm in huidig, rechts), dus eerlijk, maar in A valt het groter in beeld op als een rare plek. | Feit | midden | A_zoom.png |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | Alle drie zijn renders in Blender (Cycles, OPTIX in de log) van de CC0 VRoid-voorbeeldavatar. Geen AI-beeld, geen AI-persoon. | Feit | hoog | regel 5 |
| B2 | Geen van de drie beweert dat wij printten of dat het klikt: geen print, geen hand, geen foto-uitstraling; snijmat en bureau in A en B zijn duidelijk 3D. Het label "Render" in alt en onderschrift klopt voor alle drie. | Feit | hoog | regel 5 |
| B3 | Huidig noemt in het beeld een getal dat niet meer klopt voor de huidige versie (A2). Het is te laag, dus geen overbelofte, maar wel een onjuist cijfer op de belangrijkste pagina. | Feit | hoog | regel 5 (eerlijk, cijfers kloppen) |
| B4 | De kop zegt "3D-printed action figure" en het onderschrift "rendered in Blender with the add-on's own joints". Dat is eerlijk: het beeld wordt nergens een print genoemd. Buiten deze keuring: "In 3 clicks" heb ik niet nageteld. | Feit (onderschrift), niet getoetst (3 clicks) | midden | regel 5 |
| B5 | Geen persoonsgegevens in de beelden. | Feit | hoog | regel 2 |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| C1 | A en B zijn warm en echt (bureau, snijmat, lamp, de echte textuur): dat voelt als "op mijn bureau", mooier dan de lege paarse ruimte. Maar de figuur vult maar een derde van het beeld; links en rechts is vooral lege muur. Op 360 px is de figuur in A ongeveer 200 px hoog en zie je geen gewricht meer. | Inzoomen tot de figuur 70 tot 80 procent van de hoogte vult. | klein |
| C2 | A: de armen hangen stijf met de ellebogen naar buiten, handen open, als een pop aan touwtjes. Het oogt eerder als een tussenstand dan als een "kijk wat ik kan"-pose. Het hoofd kijkt de camera niet aan. | Een pose met meer karakter (hand in de zij, zwaai, of de hero-zwaai.png die er al ligt) en het hoofd naar de camera. | klein |
| C3 | B: compositie hangt naar links, rechts 45 procent leeg; dijen en schenen zweven, de onderbenen eindigen zonder zichtbare schoenen op de mat; het oplichten leest als overbelichting. Van de drie het minst af. | Figuur in het midden, gewrichtsvlakken in goud zoals in huidig, dichter op elkaar. | midden |
| C4 | Huidig: sterkste verhaal en past in kleur bij de site (paars en goud), maar de figuur rechts is grijs en doorschijnend; je ziet niet dat jouw avatar met kleuren terugkomt. De textuur uit v4 (A en B) is precies wat huidig mist. | Huidig opnieuw maken met de v4-figuur met textuur rechts (bij voorkeur in de stap- of zwaaipose, gewrichten in goud zichtbaar), links de avatar, onderschrift "10 parts, 9 joints". Dat combineert het beste van alle drie. | midden |
| C5 | Naast de concurrenten: JointLab (schermafdruk van een editor) en NB Figure Joints (grijze viewport) halen het bij geen van onze drie. Cut Flex is het netst: strakke blauwe renders, vier close-ups van gewrichten met naam, grote kop. Alleen huidig komt in helderheid in de buurt; A en B missen een zichtbaar gewricht, wat Cut Flex juist toont. | Zie C4; een kleine uitvergroting van een knie- of schoudergewricht in de hoek zou het gat met Cut Flex dichten (ook wat Gemini in elke ronde vroeg). | midden |

## Deel C: is het goed genoeg?
Blinde test: alle drie GESLAAGD (Gemini 1,0). Naast elkaar bekeken met de drie concurrenten; beste concurrent is [Cut Flex](https://assets.superhivemarket.com/store/productimage/1361086/image/xlarge-6a03fd998dafc569e4434b2e3a7636e4.png).

| Vraag | A stap | B delen | Huidig | Waarom, en waarmee vergeleken |
|---|---|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 7 | 6 | 8 | A is mooi gelicht maar de figuur is klein en de gewrichten onzichtbaar; Cut Flex laat juist gewrichten zien. B oogt onaf (zweven, overbelichte randen, scheef). Huidig is schoon, helder en laat goud zien, op het niveau van Cut Flex. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 7 | 6 | 8 | Bij A denk ik "leuk modelletje", niet "dit maakt van mijn avatar een figuur". Bij huidig zie ik meteen voor en na. |
| Zou Thijs er trots op zijn? | 7 | 6 | 8 | Huidig wel, op het getal na (A2). A en B zijn een stap vooruit in sfeer en textuur, maar vertellen het verhaal slechter dan wat er nu staat. |

A en B scoren onder 8: vervangen door A of B is **Akkoord: nee**. Huidig haalt de lat in beeld, maar draagt een verouderd getal (Moet 1).

## Moet (blokkeert akkoord)
1. **Het getal in figuren.jpg klopt niet meer** ("8 parts, 7 joints"; 1.2.21 maakt 10 delen, 9 gewrichten). Maak figuren.jpg opnieuw in hetzelfde ontwerp (avatar links, figuur rechts, paars, gouden onderschriften) met de 1.2.21-figuur uit `werk-droomvideo/figuur.blend`, bij voorkeur met de v4-textuur en de gewrichten in goud, onderschrift "10 parts, 9 joints, pulled apart" (of "posed" bij een pose). Daarna één nakeuring door mij, geen nieuwe blinde test nodig zolang ontwerp en compositie gelijk blijven.
2. **Tot dat nieuwe beeld er is**: de alt-tekst niet op 9 gewrichten zetten terwijl het beeld 7 laat zien. Gebruik tot dan de tussenversie hieronder (zonder getal).
3. Wil de hoofdchat toch A of B: eerst C1 en C2 (A) of C3 (B) oplossen en opnieuw laten keuren; zoals ze nu zijn niet plaatsen.

## Alt-teksten
- Tussenversie voor het huidige beeld (nu meteen, kleine wijziging): "Render: on the left a free VRoid sample avatar as it comes from VRoid, on the right the figure Click Joints Pro makes from it, pulled apart, with gold ball joints at the shoulders and neck and hinges at the elbows and knees."
- Voor het nieuwe beeld na Moet 1: "Render: on the left a free VRoid sample avatar as it comes from VRoid, on the right the figure Click Joints Pro 1.2 makes from it, 10 parts with 9 joints: ball joints at the neck and shoulders, hinges at the elbows, hips and knees."
- Mocht A toch geplaatst worden: "Render: the figure Click Joints Pro makes from a free VRoid sample avatar, 10 parts with 9 joints, posed mid-step with its own hip and knee joints, on a cutting mat on a desk."

(Gewrichtstypen: kogels bij nek en schouders, scharnieren bij ellebogen, heupen en knieen, volgens `werk-droomvideo/scene_hero.py` regels 3 en 4, GEZIEN 11 dec. Telt: 3 kogels plus 6 scharnieren is 9.)

## Kan (mag later)
1. Een kleine uitvergroting van één gewricht in de hoek van de hero (Gemini vroeg het in alle zes de antwoorden).
2. A en B passen beter als tweede of derde beeld op de winkelpagina's of op /avatar/ dan als hero: daar mag het beeld sfeer geven zonder het hele verhaal te vertellen.
3. hero-zwaai.png (ligt in `werk-droomvideo/hero/`) heb ik niet gekeurd; als die pose levendiger is, is hij de beste kandidaat voor de rechterhelft van het nieuwe figuren.jpg.

Opmerking: de map `scratchpad/keur-hero` bestond al met bestanden van een eerdere run; ik heb er alleen bij gezet (conc/, *_560.png, *_360.png, naast_*.png, met_conc.png, *_zoom.png) en home.html overschreven met een verse curl van dortus.com. Niets weggehaald.

## Nakeuring figuren-v2
Wat ik keurde: `marketing/wachtrij/2026-12-11-figuren-v2.jpg` (1080x830, gemaakt met `werk-droomvideo/figuren_v2.py` uit `hero/fig/hero0150.png`, scene_hero.py met TRANSPARANT=1). Bekeken met Read op vol formaat, op 560 en 360 px naast het huidige figuren.jpg op de paginakleur, uitvergroot rond bovenlijf en benen, naast de drie concurrenten, en de losse render hero0150.png (GEZIEN 11 dec).
Akkoord (figuren.jpg vervangen door figuren-v2.jpg): **ja**

| # | Bevinding | Feit of vermoeden | Zekerheid |
|---|---|---|---|
| N1 | Moet 1 is opgelost: zelfde ontwerp (paars, avatar links, figuur rechts, gouden koppen), onderschrift "10 parts, 9 joints, pulled apart". Ik telde 10 delen: hoofd, romp, 2 bovenarmen, 2 onderarmen, 2 dijen, 2 schenen. | Feit | hoog |
| N2 | Grote winst op het oude beeld: de figuur draagt nu dezelfde textuur als de avatar links (haar, vest, strik). Je ziet in een oogopslag "dit is dezelfde, maar in delen". Op 360 px nog steeds duidelijk; de onderschriften blijven leesbaar. | Feit | hoog |
| N3 | "Render" klein rechtsboven: eerlijk en stoort niet. Geen print, geen AI-beeld, geen bewering dat het klikt. | Feit | hoog |
| N4 | De gewrichten zijn minder opvallend dan de dikke gouden kogels in het oude beeld: oranje schijfjes bij schouders en nek, verder dunne oranje randen bij ellebogen, heupen en knieen. Op 560 px zie je ze nog, op 360 px vooral de schouders. Genoeg voor "joints out", maar minder sterk dan Cut Flex. | Feit | hoog |
| N5 | De schenen hebben geen voeten of schoenen: ze eindigen recht onder de sok, terwijl de avatar links schoenen draagt. In de losse render (hero0150.png) is het ook zo; vermoedelijk zakken de voeten bij het uit elkaar trekken onder het vloervlak (shadow catcher `blad` verbergt alles eronder). In A (stap-pose) heeft dezelfde figuur wel schoenen, dus de figuur heeft ze echt. Het beeld laat minder zien dan Pro maakt; geen overbelofte, wel een rare plek als je goed kijkt. | Feit (geen voeten in beeld), vermoeden (oorzaak) | hoog / midden |
| N6 | De sokken van de figuur zijn bruin, die van de avatar zwart. Vermoedelijk warm licht met AgX op de v4-textuur. Klein, maar het valt op naast elkaar. | Feit (kleur), vermoeden (oorzaak) | hoog / laag |

| Vraag | Cijfer | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 | Even schoon als het oude beeld en sterker door de echte textuur; naast [Cut Flex](https://assets.superhivemarket.com/store/productimage/1361086/image/xlarge-6a03fd998dafc569e4434b2e3a7636e4.png) vertelt het meer (jouw avatar, voor en na), al toont Cut Flex het gewricht zelf beter. JointLab en NB Figure Joints blijven ver achter. Voeten (N5) houden het van een 9 af. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 8 | Ja: "mijn VRoid-meisje, nu als figuur in tien delen" zie ik in twee seconden. |
| Zou Thijs er trots op zijn? | 8 | Ja, en het getal klopt nu. |

Moet: geen. Vervangen mag nu (zelfde maat 1080x830, `width`/`height` in index.html blijven gelijk). Het onderschrift onder het kader ("A free VRoid sample avatar (CC0), rendered in Blender with the add-on's own joints.") klopt nog.

Definitieve alt-tekst: "Render: on the left a free VRoid sample avatar as it comes from VRoid, on the right the figure Click Joints Pro makes from it, 10 parts with 9 joints, pulled apart: ball joints at the neck and shoulders, hinges at the elbows, hips and knees."

Kan (bij een volgende render, geen nieuwe keuring nodig behalve een blik van mij):
1. N5: vloervlak lager of de onderste delen minder ver naar beneden, zodat de schoenen in beeld komen.
2. N6: sokken weer zwart (licht of kleurbeheer gelijk aan de avatar links).
3. N4: gewrichtsvlakken iets feller goud, zodat ze op 360 px ook bij knie en elleboog te zien zijn.
