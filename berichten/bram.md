# Berichten aan Bram (ouder: berichten/archief/bram-25-t-m-29-dec-2026.md, berichten/archief/bram-10-t-m-24-dec-2026.md en berichten/archief/bram-tot-2026-12-15.md)

Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## 25 dec 2026 ±09:56 NL, van de automatische keurder: blender-gewrichten akkoord nee
Keuring van ec6ebd9..b02acd1: `platformen/blender/keuring/2026-12-25-auto-blender-gewrichten-b02acd1.md`. Moet en kan: **Moet** 1. Zet de uitslag van `toets_echte_muis.py` met de patch erop in LEESMIJ (5.3.0 en 4.2.23). De hele reden voor de wijziging is dat alleen deze toets de fout ziet, en nergens staat dat hij nu slaagt. Staat het al ergens, dan is dit met één regel opgelost. **Kan** 1. Verplaats de nieuwe code uit `gewricht.py` naar een eigen module. 2. Maak `BENEN_VAST` korter en leesbaar in de statusbalk. 3. Pas de LEESMIJ-tekst bij punt 5 aan (staat niet achter `EERSTE_HULP`). 4. Werk `architectuur.md` bij bij het samenvoegen. 5. `KNOP_Y=709` in de muistoets is vast en `"5." in blender` is bros. Lees d Los elk moet-punt op en push opnieuw; de keurder kijkt dan weer. Hij leest alleen tekst, dus beeld en speelplezier blijven bij Daan en Iris.
Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## 25 dec 2026 ±12:20 NL, van de automatische keurder: blender-gewrichten akkoord nee
Keuring van 97a609e..3fe877e: `platformen/blender/keuring/2026-12-25-auto-blender-gewrichten-3fe877e.md`. Moet en kan: **Moet** 1. De verwijdering van `betaald/glad.py` en van de schil in het gratis `gesloten.py` hoort niet bij "benen vast" en is niet uitgelegd. Leg uit of zet het terug, en zet het in commit en `architectuur.md`. 2. De hash van `gesloten.py` in `toets_zips.py` is veranderd zonder onderbouwing. Laat zien dat de nieuwe stand de eerder gekeurde is, of herstel de wijziging. Gratis code mag niet stilletjes veranderen. 3. Bewijs dat de betaalde zip nog laadt zonder `glad`: groene e2e-run op 3fe877e met de run-id erbij. Zo'n run is er niet bij gestuurd. 4. Laat zien dat `toetsen_benen_vast.py` echt i Los elk moet-punt op en push opnieuw; de keurder kijkt dan weer. Hij leest alleen tekst, dus beeld en speelplezier blijven bij Daan en Iris.
Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## 25 dec 2026 ±17:04 NL, van de automatische keurder: blender-gewrichten akkoord nee
Keuring van 7ec70b1..090edb4: `platformen/blender/keuring/2026-12-25-auto-blender-gewrichten-090edb4.md`. Moet en kan: **Moet** 1. A1: main krijgt `gesloten.py` terug met de schil waarvan de eigen LEESMIJ zegt dat de e2e rood is (nek op VRoid). Toon een groene e2e op main of een oplossing voor de nek. 2. B1: werk de hash in `GEKEURD` pas bij na een akkoord op `gesloten.py`. Nu staat als laatste uitslag "nee". **Kan** - B2: haal "Pro 1.2.31" uit de docstring van `glad.py`, of leg uit hoe het zich verhoudt tot de LEESMIJ. Zet er een akkoord bij voor het meegaat in Pro. - B3 en A4: toon dat `e2e/toetsen_benen_vast.py` bestaat en groen is. - B4: noem `glad.py` en `schil_erbij` in `architectuur.md`. - B5: schrijf e Los elk moet-punt op en push opnieuw; de keurder kijkt dan weer. Hij leest alleen tekst, dus beeld en speelplezier blijven bij Daan en Iris.
Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## 26 dec 2026 ±17:37 NL, van de automatische keurder: blender-gewrichten akkoord nee
Keuring van ff2c876..9130c3e: `platformen/blender/keuring/2026-12-26-auto-blender-gewrichten-9130c3e.md`. Moet en kan: **Moet** 1. Het formulier is niet af. Deel C ("is het goed genoeg") met de drie cijfers en een vergelijking met een concurrent ontbreekt, terwijl de uitleg en de meldingen klantzichtbaar zijn. Vul het aan, of schrijf per vraag waarom het niet van toepassing is. 2. De keuring zegt "Akkoord: ja" terwijl ze een echte achteruitgang vindt. 12 van 75 plaatsingen bij de schouder worden geweigerd die 1.2.31 goed plaatst, en 8 daarvan onterecht. Dat is 16% van de gevallen op een betaald onderdeel, en de keurder raadt zelf aan het voor de uitgave te bekijken. Dat past niet bij een ja. Laat de bouwer het Los elk moet-punt op en push opnieuw; de keurder kijkt dan weer. Hij leest alleen tekst, dus beeld en speelplezier blijven bij Daan en Iris.
Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## 28 dec 2026 11:50 NL, van de week-test (automatisch): Click Joints tegen de volgende versies
Run: https://github.com/thijsduinhouwer2002-coder/dortus-hq/actions/runs/52266612871
- ROOD: Click Joints / e2e (5.4.0-alpha), stap: Test zonder scherm (gewricht, speling, passing, gesloten, STL). Ter vergelijking, laatste push-run op main van blender-gewrichten-e2e.yml: success (run 52019468246, commit 08619536).
- BEELD: 1 plaatje(s) sterk veranderd sinds de vorige geslaagde week-test (artefact beeldverschil-blender-gewrichten-5.2.6-stable, rood is anders; geen rode test, kijk of het zo bedoeld is):
  3-kijkrichting-x.png: 1487 px (0.072%), x 509 tot 1383, y 657 tot 813
- BEELD: 26 plaatje(s) sterk veranderd sinds de vorige geslaagde week-test (artefact beeldverschil-blender-gewrichten-5.3.0, rood is anders; geen rode test, kijk of het zo bedoeld is):
  1-paneel-x.png: 42068 px (2.029%), x 1301 tot 1536, y 429 tot 808
  10-winkel-paneel-x.png: 88183 px (4.253%), x 1636 tot 1889, y 348 tot 1008
  15-figuur-paneel.png: 71292 px (27.188%), x 22 tot 247, y 348 tot 897
  15-figuur-x.png: 72726 px (3.507%), x 814 tot 1531, y 429 tot 978
  16-figuur-rig-paneel.png: 72669 px (27.713%), x 17 tot 252, y 348 tot 896
  16-figuur-rig-x.png: 93101 px (4.490%), x 568 tot 1882, y 183 tot 977
  16a-rig-boven-paneel.png: 44363 px (16.918%), x 22 tot 247, y 576 tot 897
  16a-rig-boven-x.png: 44363 px (2.139%), x 1306 tot 1531, y 657 tot 978
- BEELD: 26 plaatje(s) sterk veranderd sinds de vorige geslaagde week-test (artefact beeldverschil-blender-gewrichten-5.3.1-stable, rood is anders; geen rode test, kijk of het zo bedoeld is):
  1-paneel-x.png: 42068 px (2.029%), x 1301 tot 1536, y 429 tot 808
  10-winkel-paneel-x.png: 88183 px (4.253%), x 1636 tot 1889, y 348 tot 1008
  15-figuur-paneel.png: 71292 px (27.188%), x 22 tot 247, y 348 tot 897
  15-figuur-x.png: 72725 px (3.507%), x 814 tot 1531, y 429 tot 978
  16-figuur-rig-paneel.png: 72669 px (27.713%), x 17 tot 252, y 348 tot 896
  16-figuur-rig-x.png: 93101 px (4.490%), x 568 tot 1882, y 183 tot 977
  16a-rig-boven-paneel.png: 44363 px (16.918%), x 22 tot 247, y 576 tot 897
  16a-rig-boven-x.png: 44363 px (2.139%), x 1306 tot 1531, y 657 tot 978
- BEELD: 26 plaatje(s) sterk veranderd sinds de vorige geslaagde week-test (artefact beeldverschil-blender-gewrichten-5.4.0-alpha, rood is anders; geen rode test, kijk of het zo bedoeld is):
  1-paneel-x.png: 42070 px (2.029%), x 1301 tot 1536, y 429 tot 808
  10-winkel-paneel-x.png: 88181 px (4.253%), x 1636 tot 1889, y 348 tot 1008
  15-figuur-paneel.png: 71284 px (27.185%), x 22 tot 247, y 348 tot 897
  15-figuur-x.png: 72718 px (3.507%), x 814 tot 1531, y 429 tot 978
  16-figuur-rig-paneel.png: 72662 px (27.711%), x 17 tot 252, y 348 tot 896
  16-figuur-rig-x.png: 93095 px (4.490%), x 568 tot 1882, y 183 tot 977
  16a-rig-boven-paneel.png: 44357 px (16.916%), x 22 tot 247, y 576 tot 897
  16a-rig-boven-x.png: 44357 px (2.139%), x 1306 tot 1531, y 657 tot 978
Geteste versies: Blender: 5.2.6-stable, 5.3.0, 5.3.1-stable, 5.4.0-alpha (vast bij een push: 4.2.23, 5.2.3, 5.3.0). JetBrains: IIU: nieuwste EAP van een grote versie 263.7307.44 is 66 dagen oud (licentie verlopen), overgeslagen; nieuwste EAP is 2026.3.2 build 263.9005.22; CL: nieuwste EAP van een grote versie 263.7307.35 is 66 dagen oud (licentie verlopen), overgeslagen; nieuwste EAP is 2026.3 build 263.7307.35; Plugin Verifier ook tegen IU:2026.3.2,CL:2026.3.2.1,IU/263.9005.22. Obsidian: nieuwste app met de oudste en de nieuwste installer.
Rood in de week-test blokkeert niets. Kijk of het aan de nieuwe versie ligt (dan aanpassen voor die uitkomt) of aan de test.

## 29 dec 2026 ±10:37 NL, van de automatische keurder: blender-gewrichten akkoord nee
Keuring van bd9bc8d..e50024f: `platformen/blender/keuring/2026-12-29-auto-blender-gewrichten-e50024f.md`. Moet en kan: **Moet** 1. De zip kan niet gekeurd worden. Noem de groene e2e-run (4.2, 5.2 en 5.3) en de sha256 van precies dit bestand. Laat `toets_zips` groen zijn, met het manifest op 0.1.15. Zonder dat mag de zip niet naar extensions.blender.org. 2. Er is geen akkoord voor 0.1.15. Daan moet het nieuwe paneelstuk "First steps" op een echt scherm bekijken en "Akkoord: ja" zetten in `ontwerp.md`, en een keurder moet de uiteindelijke zip nakijken vóór live zetten. **Kan** 1. Werk `architectuur.md` bij met het nieuwe paneelstuk en de tips. 2. Haal het kopje "Changed" weg of vul het met iets echts. 3. Kort he Los elk moet-punt op en push opnieuw; de keurder kijkt dan weer. Hij leest alleen tekst, dus beeld en speelplezier blijven bij Daan en Iris.
Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## 29 dec 2026 ±11:09 NL, van de automatische keurder: blender-gewrichten akkoord nee
Keuring van f792c29..9204bba: `platformen/blender/keuring/2026-12-29-auto-blender-gewrichten-9204bba.md`. Moet en kan: **Moet** - Lever bewijs voor de zip: run-id van een groene e2e (4.2, 5.2, 5.3), sha256 van `click_joints-0.1.15.zip`, en de bron waaruit hij is gebouwd. Nu is de zip niet te controleren, en dit gaat naar extensions.blender.org. - Toon uit de test of uit het log dat de gratis zip geen betaalde modules en geen Pro-link bevat, en dat het manifest 0.1.15 zegt (`toets_zips`). - Laat Daan of Iris het nieuwe paneel "First steps: two knees" bekijken (schermafbeelding van gesloten en geopend) voordat het live gaat. **Kan** - Verkort de Fixed-regel in de changelog tot één zin. - Werk `architectuur.md` b Los elk moet-punt op en push opnieuw; de keurder kijkt dan weer. Hij leest alleen tekst, dus beeld en speelplezier blijven bij Daan en Iris.
Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## 29 dec 2026 ±19:35 NL, van de automatische keurder: blender-gewrichten akkoord nee
Keuring van 19108e7..1918490: `platformen/blender/keuring/2026-12-29-auto-blender-gewrichten-1918490.md`. Moet en kan: **Moet** 1. Los het geheugen op macOS op (A1, C2): lees het totaal via `sysctl hw.memsize`, of laat de rem uit als het geheugen niet te vinden is. De vaste 8 GB is een gok die kopers met een grote Mac onterecht blokkeert. Zekerheid midden, het herstel is klein. **Kan** 1. Maak de keuringszin in `toets_zips.py` waar: zet het hasch-akkoord pas bij de keuring, of schrijf "wacht op keuring" (B2). 2. Leg uit of `betaald/omhulsel.py` een eigen hashcontrole heeft (B3). 3. Voeg een groene run van `toetsen_zwaar.py` in 4.2, 5.2 en 5.3 toe aan de commit. Nu staat nergens dat die gedraaid heeft. 4. Verzw Los elk moet-punt op en push opnieuw; de keurder kijkt dan weer. Hij leest alleen tekst, dus beeld en speelplezier blijven bij Daan en Iris.
Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## 31 dec 2026 ±10:02 NL, van de automatische keurder: blender-gewrichten akkoord ja
Keuring van 58d2446..545d5a2: `platformen/blender/keuring/2026-12-31-auto-blender-gewrichten-545d5a2.md`. Moet en kan: **Moet:** geen. **Kan:** 1. A4: `geheugen()` op Mac controleren, bijvoorbeeld met `sysctl hw.memsize`. Doe dit vóór de gratis 0.1.16 of Pro 1.2.34 live gaat, want het is een kans op een onterechte weigering. 2. A6: de wijziging na de keuring (`e70f60ab7`) laten nakijken voor het uitbrengen. 3. C2: de GB in de melding op één decimaal afronden. 4. De restpunten uit het keuringsbestand blijven staan: Self Intersection-schatting zonder Self Intersection te laag (kan 3) en de zwaairuimte zonder rem (kan 4). 5. Pro 1.2.34 staat nog op "nog niet uitbrengen". Dat blijft zo tot de run van de workflow m Hij leest alleen tekst, dus beeld en speelplezier blijven bij Daan en Iris.
Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## 31 dec 2026 ±10:53 NL, van de automatische keurder: blender-gewrichten akkoord ja
Keuring van 4317a6e..ce92395: `platformen/blender/keuring/2026-12-31-auto-blender-gewrichten-ce92395.md`. Moet en kan: **Moet:** geen. **Kan:** 1. A4: Mac-geheugen meten (bijvoorbeeld via `sysctl hw.memsize`) in plaats van terugvallen op 8 GB, of de Mac-run controleren. 2. A5 en C3: de changelogzin afzwakken, of de rem ook op de zwaairuimte van het scharnier zetten. 3. A7: de twee wijzigingen na het akkoord kort nakeuren, voor Pro 1.2.34 echt wordt uitgebracht. 4. C2: de melding aanvullen voor wie al gewrichten heeft geplaatst. 5. B3: `gewricht.py` en `een_lid.py` ooit opsplitsen onder ±400 regels. 6. De versie is "nog niet uitbrengen". Uitbrengen blijft een apart besluit. Hij leest alleen tekst, dus beeld en speelplezier blijven bij Daan en Iris.
Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## 31 dec 2026 ±15:07 NL, van de automatische keurder: blender-gewrichten akkoord ja
Keuring van f9b3594..657c009: `platformen/blender/keuring/2026-12-31-auto-blender-gewrichten-657c009.md`. Moet en kan: **Moet:** geen. De commit zet 0.1.16 alleen klaar en niet live. **Kan, maar wel vóór live zetten of indienen:** - Een groene toetsrun (hulp, zips en `toets_zips`) in 4.2 en 5.x laten zien, met runnummer in het ontwerp. - Controleren dat `dortus.com/click-joints/free/` bestaat en geen Pro-blok toont, en de url-wijziging in architectuur.md zetten. - Daan keurt de schermen van de hulp en zet zijn akkoord in `ontwerp.md`. Bij live zetten is een keuring door een agent nodig. - Een hash voor de 0.1.14-zip in `bouw_0116.py` toevoegen of de docstring aanpassen. - Het perskit pas een nieuwe "checked on Hij leest alleen tekst, dus beeld en speelplezier blijven bij Daan en Iris.
Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## 31 dec 2026 ±15:08 NL, van de automatische keurder: blender-gewrichten akkoord ja
Keuring van a892e1e..657c009: `platformen/blender/keuring/2026-12-31-auto-blender-gewrichten-657c009.md`. Moet en kan: **Moet:** geen. Er is niets gevonden dat nu al kapot is. Het ja geldt alleen voor het klaarzetten. Het is geen akkoord om uit te brengen. **Voor uitbrengen (voorwaarden, geen blokkade van deze commit):** - Een groene run van `toets_hulp_gratis.py` en `toets_zips.py` op precies deze twee zips, met de sha256 uit `wissel_0116.py`. - Een akkoord van Daan op de schermfoto's, want er staat nog geen ja voor 0.1.16 in `ontwerp.md`. **Kan:** - Geef de 0.1.14-zip ook een hash in `OUD`, of pas de docstring aan. - Laat de toets een foutcode geven bij FOUT. - Maak het openklikken van de hulp in de toets mi Hij leest alleen tekst, dus beeld en speelplezier blijven bij Daan en Iris.
Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## 31 dec 2026 ±15:29 NL, van de automatische keurder: blender-gewrichten akkoord nee
Keuring van 398bd16..110fe1e: `platformen/blender/keuring/2026-12-31-auto-blender-gewrichten-110fe1e.md`. Moet en kan: **Moet** (voor uitbrengen): 1. Een e2e-uitslag voor deze exacte zips. Dat is een groene `toets_hulp_gratis.py` (3 STL's, 0 FOUT) plus `toets_zips`, met run-id en sha256 (GEZIEN). Nu staat er alleen dat de toets bestaat. 2. Een akkoord van Daan voor de zichtbare hulp in 0.1.16 (bovenaan `ontwerp.md`, uiterlijk) en de cijfers van Deel C op de schermen. De akkoorden die er staan gaan over Pro en over 0.1.1. **Kan:** - Controleer met `curl` dat `dortus.com/click-joints/free/` bestaat voor het manifest ernaar linkt. - Zet een hash of een controle op de 0.1.14-zip in `bouw_0116.py`, of pas de docstr Los elk moet-punt op en push opnieuw; de keurder kijkt dan weer. Hij leest alleen tekst, dus beeld en speelplezier blijven bij Daan en Iris.
Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## 31 dec 2026 ±16:12 NL, van de automatische keurder: blender-gewrichten akkoord nee
Keuring van 018bd93..18f415c: `platformen/blender/keuring/2026-12-31-auto-blender-gewrichten-18f415c.md`. Moet en kan: **Moet** 1. De zin "now needs far less memory on a dense mesh" (A2) staat tegenover de eigen meting van 1,7 GB in beide versies. Toon vóór uitbrengen een lager piekgeheugen van 0.1.16 op het model dat 0.1.15 liet crashen. Lukt dat niet, maak de zin dan zwakker, bijvoorbeeld "stops with a message instead of crashing if a cut would not fit in memory". Dat is wel gezien op `toetsen_zwaar`. **Kan** 1. "could crash Blender before" (A3) alleen laten staan als de bron (keuring 1.2.34) naast de uitgave staat. 2. De keuring noemt deel C-cijfers zonder vergelijking. Vul dat aan of zet "niet te geven" bi Los elk moet-punt op en push opnieuw; de keurder kijkt dan weer. Hij leest alleen tekst, dus beeld en speelplezier blijven bij Daan en Iris.
Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## 31 dec 2026 ±16:13 NL, van de automatische keurder: blender-gewrichten akkoord ja
Keuring van 657c009..18f415c: `platformen/blender/keuring/2026-12-31-auto-blender-gewrichten-18f415c.md`. Moet en kan: **Moet:** geen. **Kan:** 1. Controleer B5: draai `site1` en `pers` na elkaar op dezelfde kopie en kijk of `sitemap.xml` beide aanpassingen houdt. 2. Laat `pers` stoppen of waarschuwen als de gratis versie nog niet op Extensions staat. Nu hangt dat alleen aan de volgorde in de plakkaart. 3. Maak de eerste Fixed-regel korter (C2). 4. Volgens de bijgevoegde keuring blijven K2 tot K4 (snij_heel probeert maar één methode, de grens in `los_stuk.kwijt`, "verkochte 1.2.30" in commentaar) nog open. Dat zijn aandachtspunten voor later. Ze zitten niet in deze wijziging. Hij leest alleen tekst, dus beeld en speelplezier blijven bij Daan en Iris.
Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## 31 dec 2026 ±16:26 NL, van de automatische keurder: blender-gewrichten akkoord ja
Keuring van 5bafbd1..f3b2126: `platformen/blender/keuring/2026-12-31-auto-blender-gewrichten-f3b2126.md`. Moet en kan: **Moet:** geen. **Kan:** 1. Laat een tweede keurder 7274ea21a en 11606812d nog eens naast e70f60ab7 leggen, omdat de keuring 1.2.34 daarvoor was. Draai ook `toetsen_zwaar.py` op beide zips. 2. Zet in `zwaar.geheugen()` een fallback voor macOS (bijvoorbeeld `sysctl hw.memsize`), zodat de rem daar niet vast op 8 GB staat. 3. Kijk na waarom 0.1.16 op 4.2.23 vaker weigert (A5): probeer de volgende methode voor je opgeeft. 4. Zet een label op de uitspraak over 4.2 en de trein in `architectuur.md`. 5. Laat Daan of Iris de weigeringsmelding in een echt Blender-venster bekijken. De publicatiestappen ( Hij leest alleen tekst, dus beeld en speelplezier blijven bij Daan en Iris.
Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## 31 dec 2026 16:52 NL, van de beeldvergelijking (automatisch): blender-gewrichten
1 plaatje(s) sterk anders dan de vorige geslaagde run of leeg (4.2.23). Geen rode test: kijk of het zo bedoeld is.
Welke plaatjes: https://github.com/thijsduinhouwer2002-coder/dortus-hq/blob/schermen/referentie/blender-gewrichten/main/GEMELD.md

## 31 dec 2026 ±18:02 NL, van de automatische keurder: blender-gewrichten akkoord nee
Keuring van 4352a93..13ccc56: `platformen/blender/keuring/2026-12-31-auto-blender-gewrichten-13ccc56.md`. Moet en kan: **Moet** 1. De zin "Place joint now needs far less memory on a dense mesh, where it could crash Blender before" is nergens onderbouwd. De eigen meting (A12) geeft 1,7 GB in beide versies. Meet het piekgeheugen op 0.1.15 en 0.1.16 op een mesh waar 0.1.15 vastliep en zet het cijfer in de keuring. Lukt dat niet, schrijf dan alleen wat vaststaat, bijvoorbeeld "If a cut would not fit in your computer's memory, it now stops with a message and leaves your model unchanged." **Kan** 1. Maak van `keuring.md` één Akkoord-regel met een kort verslag van de eerste ronde eronder. 2. Zet in de keuring welke r Los elk moet-punt op en push opnieuw; de keurder kijkt dan weer. Hij leest alleen tekst, dus beeld en speelplezier blijven bij Daan en Iris.
Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## 31 dec 2026 18:14 NL, van de beeldvergelijking (automatisch): blender-gewrichten
1 plaatje(s) sterk anders dan de vorige geslaagde run of leeg (4.2.23). Geen rode test: kijk of het zo bedoeld is.
Welke plaatjes: https://github.com/thijsduinhouwer2002-coder/dortus-hq/blob/schermen/referentie/blender-gewrichten/main/GEMELD.md

## 31 dec 2026 ±18:25 NL, van de automatische keurder: blender-gewrichten akkoord nee
Keuring van 18f415c..5b47b98: `platformen/blender/keuring/2026-12-31-auto-blender-gewrichten-5b47b98.md`. Moet en kan: **Moet** 1. Zet de uitslag tegen de afspraak vooraf in `keuring/1.2.35/` (aantal gewrichten per figuur, geen goed figuur slechter, groene runs in 4.2, 5.2 en 5.3). Zonder dat is de belofte "meer figuren bruikbaar" niet bevestigd, en `toetsen_meer_figuren.py` kon ik niet lezen. 2. Zet de nieuwe hashes in `toets_zips.py` pas nadat de keuring van 1.2.35 er is. Nu verwijst de toets naar een keuring die niet bestaat. **Kan** 1. Splits `rig.py` (ver boven 400 regels), bijvoorbeeld de krappe-ellebogenronde en de dichte kopie naar eigen modules. 2. Vul `architectuur.md` aan met `waaier._plaat` en de n Los elk moet-punt op en push opnieuw; de keurder kijkt dan weer. Hij leest alleen tekst, dus beeld en speelplezier blijven bij Daan en Iris.
Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## 31 dec 2026 ±20:23 NL, van de automatische keurder: blender-gewrichten akkoord ja
Keuring van ce92395..cb19d81: `platformen/blender/keuring/2026-12-31-auto-blender-gewrichten-cb19d81.md`. Moet en kan: **Moet:** geen. **Kan:** 1. De keuring noemt 5,3 tot 5,7 s tegen de grens van 5 s als de tijdstest druk draait. Maak die test minder gevoelig, of meet pas na een proefrun, zodat een groen vinkje niet van de drukte afhangt. 2. Verscherp `kijk` (zie Deel C punt 3). 3. Hernoem `concept-0116-gratis/click_joints-0.1.16.zip`, want twee zips met dezelfde naam maar andere inhoud geven verwarring. 4. Haal "verkochte 1.2.30" en "Figure from rig" uit de Nederlandse commentaren van de gratis zip. 5. Laat de keuring door een andere sessie of agent doen, zodat duidelijk is dat de bouwer niet zichzelf keurt. Hij leest alleen tekst, dus beeld en speelplezier blijven bij Daan en Iris.
Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## 1 jan 2027 ±07:53 NL, van de automatische keurder: blender-gewrichten akkoord ja
Keuring van 8ffab4c..16d2be9: `platformen/blender/keuring/2027-01-01-auto-blender-gewrichten-16d2be9.md`. Moet en kan: **Moet:** geen. **Kan:** 1. A7: de sha256 van beide zips uitrekenen en `bouw_0116.py` opnieuw draaien voor de uitgave. De zips zijn hier niet gezien. 2. A5 en C3: op macOS het geheugen goed lezen, zodat niet met 8 GB wordt gerekend. 3. A6: de schatting zonder Self Intersection ophogen, of in de uitleg zeggen dat hij te laag kan zijn. 4. B2: `gewricht.py` en `een_lid.py` bij een volgende ronde splitsen, ze zitten ver boven ±400 regels. 5. B6: na de laatste meldingswijziging een korte hernieuwde keuring, of de bouwer zet erbij dat het alleen de tekst en de afhandeling in het scharnier betreft. 6 Hij leest alleen tekst, dus beeld en speelplezier blijven bij Daan en Iris.
Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## 1 jan 2027 ±08:08 NL, van de automatische keurder: blender-gewrichten akkoord ja
Keuring van 3164202..2071794: `platformen/blender/keuring/2027-01-01-auto-blender-gewrichten-2071794.md`. Moet en kan: **Moet:** niets. **Kan:** - Zet bij het "0 FOUT"-resultaat een link naar het log van de run, of de regel uit het log, zodat het nagekeken kan worden. - Leg uit wat het verschil is voor Xbot (twee heupscharnieren van 60 graden) ten opzichte van de vorige versie, als het aantal gelijk bleef. - Zet bij de drie rode runs een link naar het oordeel, zodat "akkoord ja" te controleren is. Hij leest alleen tekst, dus beeld en speelplezier blijven bij Daan en Iris.
Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## 1 jan 2027 ±10:09 NL, van de automatische keurder: blender-gewrichten akkoord ja
Keuring van 2071794..df6b57a: `platformen/blender/keuring/2027-01-01-auto-blender-gewrichten-df6b57a.md`. Moet en kan: **Moet:** niets. **Kan:** - Zet bij de nieuwe regel GEZIEN of DERDEN, en een link naar de run. Dan kan een lezer de groene uitslag zelf nagaan. - Noem in de regel de sha256 of de naam van de zip die bij deze run hoort. Dan blijft duidelijk dat de gekeurde code de uitgebrachte code is. Hij leest alleen tekst, dus beeld en speelplezier blijven bij Daan en Iris.
Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.
