# Keuring TikTok "Joints you can print? Part 2" (haai), 9 dec 2026, aparte keurder
Wat ik keurde: groei/tiktok/joints-2/film-stil.mp4 (plus LEESMIJ.md, BRON.md, maak_film.py, toon.mjs, rauw/web.json)
Akkoord: nee

Hoe ik keek: ffprobe, beeld 1 op volle grootte, elke 0,5 s een beeld (30 beelden), losse beelden op 5,6 s en 10,6 s, en naast joints-1b gelegd. Licentie met curl op api.polyhaven.com/info/bronze_shark_statue.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Wat het zou bevestigen of weerleggen |
|---|---|---|---|---|
| 1 | 1080x1920, 30/1 bps, 452 beelden, 15,07 s, alleen een videospoor (stil). Binnen 15 tot 30 s, maar op het randje. | Feit (ffprobe) | hoog | |
| 2 | Hook "Want a tail that swings?" met PART 2 staat vanaf beeld 1 tot 1,5 s, groot en geel bovenin. De staart zwaait al vanaf beeld 1. | Feit (beelden 0 tot 1,5 s) | hoog | |
| 3 | Schermopname is de echte gewricht-maker: "Across X, ball on the -X part", "Cut at 145.6 mm of 200.0 mm. Width here 14.0 mm, ball 8.0 mm.", Ball 8.0, Clearance 0.20, "30° each way", daarna "Ball joint: 8.0 mm ball, 0.20 mm clearance" en de twee bestanden haai_ball.stl 971 KB en haai_socket.stl 3079 KB. Alles gelijk aan rauw/web.json. | Feit (beelden 4,5 tot 6,8 s) | hoog | |
| 4 | De stukken in beeld zijn rauw/haai_ball.stl en rauw/haai_socket.stl, alleen camera, licht, kleur en een draaipunt om het balmidden (toon.mjs regels 32 tot 54). | Feit (code) | hoog | |
| 5 | Film zwaait hooguit 25 graden, tekst zegt 30: belooft niet meer dan de tool geeft. | Feit (toon.mjs regel 48 en 54, rauw/web.json) | hoog | |
| 6 | "Hit Make joint.": de muis staat op dat moment onder de knop, niet erop (5,6 s en 6,0 s). Kijker ziet geen klik op de knop. | Feit (beelden) | hoog | |
| 7 | Eindbeeld "dortus.com/tools/joint" groot in geel, 2,8 s, goed over te typen. Opdracht noemde dortus.com/tools; /tools/joint is de juiste pagina voor deze film. | Feit | hoog | |
| 8 | Voorleestekst past zin voor zin bij de beelden (hook, ball joint, klik, twee delen, opengesneden, 0,2 mm en 30 graden, link). Zin 6 is lang voor 2,9 s beeld; de stem kan daar uitlopen in het eindbeeld. | Vermoeden | midden | Stem eronder leggen en timen |

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| 1 | Model "Bronze Shark Statue", auteur Tina ("authors":{"Tina":"All"}), Poly Haven, alles daar is CC0. Bron en credit in BRON.md en posttekst. Geen merk, geen bekend figuur. | Feit (curl) | hoog | vrije licentie |
| 2 | Nergens "wij printten", "it clicks", "fits" of "not print tested". Posttekst zegt juist "Print one joint first and check the fit." | Feit | hoog | eerlijk |
| 3 | "No Blender. Nothing uploaded." klopt met de eigen tekst van de tool ("Runs in your browser, nothing is uploaded"). | Feit (index.html) | hoog | niet meer beloven dan getest |
| 4 | Geen AI in titel of beeld; beeld is een render van een echt scanmodel en echte schermafdrukken. AI-vinkje voor de stem staat eerlijk in LEESMIJ. | Feit | hoog | geen AI |
| 5 | Cijfers 8,0 mm, 0,20 mm, 30 graden, 145,6 mm: allemaal GEZIEN in rauw/web.json. | Feit | hoog | cijfers |
| 6 | Vinpuntje dat plat wordt afgesneden: film zegt er niets over, belooft niets. Goed. | Feit | hoog | eerlijk |
| 7 | Scripts klein (onder 200 regels), geen persoonsgegevens gezien. | Feit | hoog | regels |

## Deel C: zou een gebruiker het leuk en fijn vinden?
| # | Bevinding | Wat het beter maakt | Moeite |
|---|---|---|---|
| 1 | Beeld 1 werkt: herkenbare haai, gele vraag, paarse staart die beweegt. Sterker dan de pop van Part 1. | Zo laten | |
| 2 | Ondertitel "Room to swing 30° each way." loopt van rand tot rand (x ongeveer 0 tot 1080). Rechts vallen "each way." onder de TikTok-knoppen, en het hele blok staat op y 1700 tot 1810, onder in de beschrijvingszone. Het belangrijkste cijfer van de film is dan slecht leesbaar. Bij joints-1b was deze regel smaller. | Lettergrootte omlaag of in drie regels, binnen x 60 tot 900, en de onderste balken (y 1700 en 1760 in maak_film.py) omhoog naar ongeveer y 1350 tot 1450 | klein |
| 3 | Opengesneden stuk (6,8 tot 12,3 s, een derde van de film) is zo ver ingezoomd dat je geen haai meer ziet: bruine vlek bovenin, paarse vorm onderin. Wie hier pas kijkt snapt niet wat het is. Bij joints-1b zag je hoofd en schouders. | Camera verder weg, zodat lijf en staartvin in beeld blijven, of de eerste 0,5 s nog de hele haai tonen en dan inzoomen | klein |
| 4 | Schermafdrukken van de tool: veel kleine tekst, de kijker leest alleen de ondertitel. Mag, het is kort (2,3 s). | Inzoomen op de muis en de knop bij de klik | midden |
| 5 | Muis staat niet op "Make joint" bij "Hit Make joint." | Muis op de knop zetten op het klikmoment (opname_web.mjs) | klein |
| 6 | Zelfde opbouw en kleuren als Part 1: goed voor een reeks, maar de vierde en vijfde zullen voorspelbaar worden. | Bij Part 3 een andere opening (bijvoorbeeld meteen de doorsnede of een vergelijking stijf tegen bewegend) | midden |

## Deel C: is het goed genoeg?
Vergeleken met joints-1b en fit-3 (eerder goedgekeurd), naast elkaar bekeken.
| Vraag | Cijfer 1 tot 10 | Waarom |
|---|---|---|
| Ziet het er top uit, op het niveau van de beste in de winkel? | 8 | Opening met licht, schaduw en herkenbare haai is netjes en beter dan Part 1. Eindbeeld strak. |
| Zou ik het zelf kopen of bekijken op basis van dit? | 7 | Na 6,8 s wordt het abstract: ingezoomde vlakken zonder haai, en het hoofdcijfer staat half onder de knoppen. Daar haak je af. |
| Zou Thijs er trots op zijn? | 8 | Echt, eerlijk, met echte uitvoer; met de twee kleine punten hieronder wordt het af. |

Een cijfer onder 8, dus akkoord nee.

## Moet (blokkeert akkoord)
1. Ondertitel "0.20 mm clearance. / Room to swing 30° each way." binnen x 60 tot 900 houden (kleiner lettertype of drie regels) en de onderste ondertitels hoger zetten (nu y 1700 en 1760 in maak_film.py, liefst rond y 1350 tot 1450), zodat TikTok-knoppen en beschrijving ze niet bedekken.
2. Het opengesneden stuk minder ver inzoomen (toon.mjs, MODE=snede), zodat de haai herkenbaar blijft: minstens de achterkant van het lijf en de staartvin in beeld.

## Kan (mag later)
1. Muis op de knop "Make joint" zetten op het klikmoment.
2. Film iets langer (17 tot 18 s) zodat voorleeszin 6 niet in het eindbeeld loopt.
3. Part 3 een andere opening geven dan "Want a ... ?" plus zelfde kleuren.

## Nakeuring, 9 dec 2026, zelfde keurder
Wat ik keurde: nieuw gerenderde film-stil.mp4 (ffprobe: 1080x1920, 30/1 bps, 518 beelden, 17,27 s, alleen video). Beelden bekeken op 1, 5,5, 6, 7, 8, 9, 10, 11, 12 en 15 s.
Akkoord: ja

| Punt | Uitslag | Wat ik zag |
|---|---|---|
| Moet 1, ondertitels | opgelost | Tijdens de webopname staat de ondertitel in twee regels op ongeveer y 1300 tot 1520, tekst ruim binnen x 60 tot 900. Tijdens de snede staat hij bovenin (ongeveer y 180 tot 490), "0.20 mm clearance. / Room to swing / 30° each way." in drie regels, smal genoeg, vrij van de knoppen rechts en de beschrijving onderin. Bal in de kom blijft vrij. Niets onder y 1550. |
| Moet 2, snede-camera | opgelost | Op 8 s zie je eerst de hele haai van boven met vinnen, daarna schuift de camera naar achterlijf, rugvin, borstvinnen, bal in de kom en staart. Je ziet nu dat het dezelfde haai is. |
| Kan, lengte | opgelost | 17,27 s; het opengesneden stuk duurt 6,5 s, eindbeeld 3,5 s. Zin 6 van de voorleestekst past nu. |

Nog open (Kan, niet blokkerend): bij "Hit Make joint." staat de muis nog onder de knop; Part 3 een andere opening.

| Vraag | Cijfer | Waarom |
|---|---|---|
| Ziet het er top uit? | 8 | Opening en eindbeeld zoals eerst, ondertitels nu rustig en leesbaar op een telefoon. |
| Zou ik het bekijken? | 8 | Het middenstuk is geen abstracte vlek meer: haai, bal en zwaaiende staart zijn te volgen. |
| Zou Thijs er trots op zijn? | 8 | Echt, eerlijk, cijfers kloppen met de tool, en netjes afgewerkt. |
