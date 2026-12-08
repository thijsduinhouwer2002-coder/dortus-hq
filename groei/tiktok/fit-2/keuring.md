# Keuring TikTok "Will it fit your printer? Part 2", 8 dec 2026, aparte keurder (Claude, niet de bouwer)
Wat ik keurde: groei/tiktok/fit-2/film-stil.mp4 (nog niet gecommit, op schijf), met LEESMIJ.md, BRON.md, rauw/rijen.json, rauw/tijden.json, maak_film.py
Akkoord: nee (versie 1; zie Nakeuring versie 2 onderaan: ja)

Gekeken (GEZIEN): ffprobe 1080x1920, 30/1 bps, 15,0 s, alleen een beeldspoor (stil, zo bedoeld; geluid_check geeft FOUT "geen geluidsspoor", zoals verwacht).
Beelden bekeken met Read: 0,5 / 2 / 3,2 / 4 / 4,6 / 5,0 / 6 / 7,0 / 7,4 / 8,5 / 9,6 / 10,0 / 10,4 / 10,8 / 11,6 / 13,5 s, plus beeld 0,5 s van Part 1.
Meetlink https://dortus.com/tools/fit/?utm_source=tiktok&utm_campaign=willitfit2 en https://dortus.com/tools/ geven allebei 200 (curl).

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | Elke ondertitel klopt met het labeltje linksboven in de kijker op dat moment: 0,5 s "A1 mini: too big" bij de vraag; 3,2 tot 5,0 s "Every printer, one list" bij "Bambu Lab A1: fits"; 6 tot 7,4 s "Prusa Core One: fits" bij label "Prusa Core One: fits"; 8,5 tot 10,0 s "Prusa MK4: fits when turned" bij label "fits when turned (shown turned)" en een liggende kabouter; 10,4 tot 11,6 s "A1 mini: too big. 3 parts." bij label "A1 mini: too big" en rode doos. Geen enkel beeld waar tekst en kijker elkaar tegenspreken. | feit | hoog | |
| 2 | Lijst in beeld is gelijk aan rauw/rijen.json (9 printers, zelfde uitslagen, ook "(2 pins)" bij A1 mini en MINI). | feit | hoog | |
| 3 | Uitslagen kloppen met de live code. Live knip.js en fit.js zijn gelijk aan /home/claude/dortus main 6a8c9a8 (diff leeg). fitStatus met de maat van de STL (103,2 x 84,0 x 240 mm) in node: A1 mini split, A1 fits, X1/P1 fits, H2D fits, MK4 turned, Core One fits, MINI split, Ender 3 fits, K1 fits. Precies wat de film toont. | feit | hoog | |
| 4 | Aantal delen nagerekend met splitModel uit knip.js en manifold-3d 3.5.4 (dezelfde versie als de site): A1 mini 3 delen, 2 pennen. Klopt met de film. **Maar** de delen zijn 103 x 84 x 120 mm, 73 x 61 x 120 mm en **20 x 28 x 11 mm** (2,9 cm3). Dat derde deel is het bovenste stukje van de lantaarn, dat los boven de snede op 120 mm zweeft en geen pen krijgt. Zelfde soort snippertje als in Too big Part 7 (Daan, #1212: "voelt als 3 plus afval"). Ik probeerde ook 230, 250, 260 en 280 mm: steeds een deel van 11 tot 13 mm dik, want de snede valt steeds door de lantaarn. | feit | hoog | |
| 5 | Pop: kabouter-240mm.stl is 103,2 x 84,0 x 240,0 mm, dicht (watertight), windingen kloppen, volume positief, staat op 0,0,0 (trimesh). | feit | hoog | |
| 6 | Licentie: polyhaven.com/a/garden_gnome noemt CC0 en maker Bhargav Kubal; api.polyhaven.com/info/garden_gnome geeft auteur Bhargav Kubal (curl). Credit staat in de posttekst. | feit | hoog | |
| 7 | De maten van MK4, Core One, MINI, Ender 3 en K1 in de lijst zijn de bekende maten. De X1 / P1 staat er nog als 256 x 256 x 250 (#1239 nog open; live knip.js heeft nog 250). De uitslag "Fits" is bij 240 mm wel goed. | feit (maat in code), vermoeden dat kijkers het zien | midden | Fix van #1239 live |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Geen "printed", geen "clicks", geen "not print tested", nergens AI in beeld of posttekst. AI-stem (ElevenLabs) eerlijk benoemd in LEESMIJ. | feit | hoog | eerlijk |
| 2 | Vrij model (CC0) met bron, geen merk of bekend figuur. Printernamen in de lijst zijn de tool zelf, geen reclame. | feit | hoog | licentie |
| 3 | Cijfers in LEESMIJ zijn GEZIEN met tijd en bron; meetlink heeft eigen utm_campaign. | feit | hoog | meten |
| 4 | STL staat niet in de repo zoals LEESMIJ belooft? Hij staat wel op schijf in fit-2/ (kabouter-240mm.stl, ongetrackt). Let bij committen op dat hij niet mee gaat als dat zo bedoeld is. | feit | midden | repo |

## Deel C: zou een kijker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | **Te veel hetzelfde als Part 1.** Zelfde vraag, zelfde Part-label, zelfde band "Free, in your browser", zelfde hoogte (24 cm), zelfde lijst met bijna dezelfde uitslagen, zelfde volgorde (A1 fits, MK4 turned, A1 mini too big), zelfde ondertitels op een paar woorden na, zelfde paarse kleur, zelfde eindbeeld. Wie Part 1 zag, ziet na 2 seconden dezelfde film met een andere pop. Ook de kabouter zelf zat al in Too big Part 7. | Geef elk deel één nieuwe vraag: een andere maat (bijv. 30 of 40 cm, dan worden meer printers rood en verandert de lijst echt), een andere soort model (lang en plat zoals een zwaard of een helm), of laat een printer winnen die verrast. | midden |
| 2 | **Na 5 seconden saai:** van 3 tot 12 s beweegt alleen het muispijltje en verandert het labeltje; de lijst staat stil. De enige verrassing is de liggende kabouter bij de MK4. De ontknoping "3 parts" wordt verteld, niet getoond. | Toon de delen: één tik op "Split it for this printer" en laat de knipper de stukken zien (dat is het echte product). Of zoom in op de rij die verandert. | midden |
| 3 | **"A1 mini: too big. 3 parts." met "(2 pins)".** Het getal klopt met de tool, maar een van de drie is een lantaarntopje van 2 cm zonder pen. De film toont het niet, maar de film stuurt kijkers juist naar de tool: wie het met deze kabouter of een vergelijkbaar figuur probeert, krijgt dat snippertje en denkt "de snede is dom". Een oplettende kijker ziet in de lijst ook al "3 parts" naast "2 pins" en vraagt zich af hoe het derde deel vastzit. Daan keurde dit in Part 7 af; voor Part 2 geldt hetzelfde. | Noem geen aantal ("A1 mini: too big. Split it free.", voorleestekst ook zonder "three parts"), of kies een model of maat waarbij geen deel dunner is dan ongeveer 30 mm en controleer de delen. Mooiste oplossing hoort bij Webtool: de knipper zou zo'n los snippertje aan een buurdeel moeten laten (geen werk voor deze film). | klein |
| 4 | Op 0,5 s en 10,8 tot 12 s staat het muispijltje precies op "Lab A1 mini" in de bovenste rij; juist de printer waar het om draait is half bedekt. | Pijltje rechts naast de naam of op het rode "3 parts". | klein |
| 5 | In elk lijstbeeld staat "256 x 256 x 250" bij X1 / P1. Elke X1- of P1S-bezitter weet dat het 256 hoog is (zie Daan #1218). De uitslag is goed, maar het kleine getal kost vertrouwen. | Na de fix van #1239 opnieuw opnemen (LEESMIJ noemt het commando al). | klein |
| 6 | Sterk: beeld 1 is meteen te lezen (rode doos, kabouter steekt erbuiten, lijst eronder), ondertitels liggen nu op de vloer van de kijker en bedekken geen rij meer (Kan-punt 3 van Part 1 opgelost), en de kabouter met baard en lantaarn is rijker dan de pop van Part 1. | | |

Beeld 1 tegenover Part 1 (blinde test kon niet draaien, blindtest.yml stuk): de opbouw is gelijk aan Part 1, dat de blinde test haalde (Gemini plek 1,0). De kabouter is gedetailleerder dan de gladde pop, dus beeld 1 zelf is minstens even sterk. Maar naast elkaar in een profiel zien Part 1 en Part 2 er bijna hetzelfde uit: dezelfde gele vraag, paarse figuur, rode doos, zelfde lijst.

## Deel C: is het goed genoeg?
| Vraag | Cijfer 1 tot 10 | Waarom, en waarmee vergeleken |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 7 | Net en strak, tekst en kijker kloppen overal. Maar naast Nikko (STLBuddy, "how to cut your models", 12,9K likes) en Snappy (helm in Blender, 137K weergaven) gebeurt er te weinig: het product (knippen) wordt niet getoond, alleen een getal. |
| Zou ik het zelf kijken op basis van dit? | 6 | Part 1 los: ja. Part 2 na Part 1: nee, het is dezelfde film met een andere pop. Een reeks leeft van een nieuwe vraag per deel. |
| Zou Thijs er trots op zijn? | 6 | Niet met een "3 parts" waarvan één een flintertje is, terwijl Daan precies dat bij Part 7 afkeurde, en met de foute X1-maat nog in beeld. |

Elk cijfer onder 8, dus Akkoord: nee.

## Moet (blokkeert akkoord)
1. **C3:** geen "3 parts" in ondertitel en voorleestekst zolang het derde deel een snippertje van 20 x 28 x 11 mm is. Of zonder aantal ("Split it free"), of een model of maat zonder dun deel, en dan de delen nameten.
2. **C1 en C2:** Part 2 moet iets nieuws laten zien tegenover Part 1. Minstens één van: een andere maat waardoor de lijst echt anders kleurt, of de knipper in actie (tik op "Split it for this printer", delen in beeld). Nu is het dezelfde film.

## Kan (mag later)
- C4: muispijltje niet op de naam van de A1 mini.
- C5: na fix #1239 opnieuw opnemen, zodat X1 / P1 256 hoog in beeld staat.
- B4: STL niet meecommitten als dat de bedoeling is.

Nakeuring door Daan of Lotte, alleen op de moet-punten en beeld 1.

Webpagina's lees je met curl in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

# Nakeuring versie 2, 8 dec 2026, zelfde aparte keurder (alleen Moet 1 en 2)
Wat ik keurde: groei/tiktok/fit-2/film-stil.mp4 versie 2 (op schijf, niet gecommit), kabouter-260mm.stl, rauw/rijen.json, rauw/tijden.json, maak_film.py, LEESMIJ.md
Akkoord: ja

Gekeken (GEZIEN): ffprobe 1080x1920, 30/1 bps, 15,0 s, stil zoals bedoeld. Beelden met Read: 0,5 / 2 / 3,5 / 4,5 / 5,5 / 6,8 / 8,0 / 9,2 / 10,2 / 11,2 / 12,0 / 13,5 s.
Pop: 111,8 x 91,0 x 260,0 mm, dicht (trimesh). Live knip.js gelijk aan dortus main (diff leeg, curl).

| # | Controle | Uitslag | Zekerheid |
|---|---|---|---|
| 1 | fitStatus in node op de echte maat (111,8 x 91,0 x 260) | Alleen H2D en Core One "fits", de andere 7 "split". Gelijk aan rijen.json en aan de lijst in beeld. | hoog |
| 2 | "Only 2 of 9 printers fit it." | Klopt: 9 rijen, 2 groen. Blijft kloppen na de fix van #1239: X1 / P1 met 256 hoog geeft ook "split" (node). | hoog |
| 3 | Ondertitel tegen labeltje in de kijker | 0,5 s "A1: too big" met rode doos; 2 s formulier bij "A 26 cm garden gnome"; 3,5 tot 5,5 s "Only 2 of 9" bij "A1: too big" (geen tegenspraak); 6,8 en 8,0 s "Prusa Core One: fits." bij label "Prusa Core One: fits", groene doos; 9,2 en 10,2 s "Bambu H2D: fits." bij label "Bambu Lab H2D: fits"; 11,2 s "Bambu A1: too big." bij label "Bambu Lab A1: too big", rode doos; 12 en 13,5 s eindbeeld. De 0,15 s later gezette overgangen werken: in geen enkel beeld loopt de tekst voor op de kijker. | hoog |
| 4 | Moet 1 (geen aantal delen) | Weg uit ondertitels, voorleestekst en posttekst ("how many parts the splitter makes" is algemeen). Alleen de tool zelf toont klein "3 parts" in de lijst; dat beweert de film niet. **Opgelost.** | hoog |
| 5 | Moet 2 (iets nieuws tegenover Part 1) | De lijst kleurt nu echt anders: 7 rood, 2 groen, en de vraag is nieuw ("Only 2 of 9"). Andere winnaars (Core One, H2D) en de A1 is nu de verliezer in plaats van de winnaar uit Part 1. Dit is de oplossing die ik zelf voorstelde. **Opgelost.** | hoog |

Wat nog kan (blokkeert niet):
- Beeld 1: de kabouter is maar 4 mm te hoog voor de A1 (260 tegen 256). In de rode doos zie je alleen het puntje van de muts er net boven; zonder het labeltje lijkt het bijna te passen. Dat is eerlijk, maar minder schokkend dan de A1 mini in versie 1. Idee: maak er de grap van ("4 mm too tall for an A1."), in tekst of stem.
- Bij 3,5 s staat bij de MK4 nog kort "Too big, counting parts...": echt gedrag van de tool, geen probleem.
- Het muispijltje staat weer op de naam "Bambu Lab A1" in beeld 1 en op 11,2 s.
- Bij 260 mm is een van de 3 delen nog steeds maar ongeveer 12 mm dik (eerder nagerekend met splitModel). De film noemt het niet; voor de knipper zelf blijft het een punt voor Webtool.
- X1 / P1 staat nog met 250 in de lijst (#1239). Na de fix opnieuw opnemen.
- Nog steeds wordt de knipper zelf niet getoond; voor een volgend deel de sterkste stap.

| Vraag | Cijfer 1 tot 10 | Waarom |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste? | 8 | Strak, alles klopt, en "Only 2 of 9" geeft de lijst een echte spanning die Part 1 niet had. Beeld 1 is iets zwakker dan in versie 1 (het puntje van de muts). |
| Zou ik het zelf kijken op basis van dit? | 8 | Ja: "only 2 of 9" laat elke kijker meteen zijn eigen printer zoeken, en de uitkomst verrast (de A1 valt af). |
| Zou Thijs er trots op zijn? | 8 | Ja: geen flintertje meer genoemd, geen foute uitslag, eerlijke tekst. |

Moet: geen. Akkoord: ja. Beeld 1 is veranderd; de blinde test kan nu niet draaien (blindtest.yml stuk). Draai hem zodra hij weer werkt.

Webpagina's lees je met curl in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.
