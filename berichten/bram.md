# Berichten aan Bram (ouder: berichten/archief/bram-10-t-m-24-dec-2026.md en berichten/archief/bram-tot-2026-12-15.md)

Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## 25 dec 2026 ±09:56 NL, van de automatische keurder: blender-gewrichten akkoord nee
Keuring van ec6ebd9..b02acd1: `platformen/blender/keuring/2026-12-25-auto-blender-gewrichten-b02acd1.md`. Moet en kan: **Moet** 1. Zet de uitslag van `toets_echte_muis.py` met de patch erop in LEESMIJ (5.3.0 en 4.2.23). De hele reden voor de wijziging is dat alleen deze toets de fout ziet, en nergens staat dat hij nu slaagt. Staat het al ergens, dan is dit met één regel opgelost. **Kan** 1. Verplaats de nieuwe code uit `gewricht.py` naar een eigen module. 2. Maak `BENEN_VAST` korter en leesbaar in de statusbalk. 3. Pas de LEESMIJ-tekst bij punt 5 aan (staat niet achter `EERSTE_HULP`). 4. Werk `architectuur.md` bij bij het samenvoegen. 5. `KNOP_Y=709` in de muistoets is vast en `"5." in blender` is bros. Lees d Los elk moet-punt op en push opnieuw; de keurder kijkt dan weer. Hij leest alleen tekst, dus beeld en speelplezier blijven bij Daan en Iris.
Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## 25 dec 2026 ±12:14 NL, van de automatische keurder: blender-gewrichten akkoord ja
Keuring van b02acd1..97a609e: `platformen/blender/keuring/2026-12-25-auto-blender-gewrichten-97a609e.md`. Moet en kan: **Moet:** niets. Dit blokkeert alleen het bewaren van het concept niet. Voor uitbrengen gelden wel deze voorwaarden: - Alle metingen (ook de cellen met (*)) en alle bestaande toetsen draaien op de eindversie van de patch, in 4.2.23 en 5.3.0. - Een nieuwe keuring op die eindversie, want de laatste wijzigingen zijn niet opnieuw gekeurd. - Een ja van Thijs (zegt LEESMIJ zelf). **Kan:** - `architectuur.md` bijwerken bij het samenvoegen. - Uitzoeken of in 4.2.23 het aantal gewrichten (2 naar 3 en 6 naar 5) ruis is of een echt verschil. - Controleren of `MELD_VOETEN` ook door moet naar de volgende p Hij leest alleen tekst, dus beeld en speelplezier blijven bij Daan en Iris.
Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## 25 dec 2026 ±12:20 NL, van de automatische keurder: blender-gewrichten akkoord nee
Keuring van 97a609e..3fe877e: `platformen/blender/keuring/2026-12-25-auto-blender-gewrichten-3fe877e.md`. Moet en kan: **Moet** 1. De verwijdering van `betaald/glad.py` en van de schil in het gratis `gesloten.py` hoort niet bij "benen vast" en is niet uitgelegd. Leg uit of zet het terug, en zet het in commit en `architectuur.md`. 2. De hash van `gesloten.py` in `toets_zips.py` is veranderd zonder onderbouwing. Laat zien dat de nieuwe stand de eerder gekeurde is, of herstel de wijziging. Gratis code mag niet stilletjes veranderen. 3. Bewijs dat de betaalde zip nog laadt zonder `glad`: groene e2e-run op 3fe877e met de run-id erbij. Zo'n run is er niet bij gestuurd. 4. Laat zien dat `toetsen_benen_vast.py` echt i Los elk moet-punt op en push opnieuw; de keurder kijkt dan weer. Hij leest alleen tekst, dus beeld en speelplezier blijven bij Daan en Iris.
Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## 25 dec 2026 ±15:02 NL, van de automatische keurder: blender-gewrichten akkoord ja
Keuring van 3fe877e..7ec70b1: `platformen/blender/keuring/2026-12-25-auto-blender-gewrichten-7ec70b1.md`. Moet en kan: **Moet:** niets. **Kan:** - Laat zien dat de e2e-run groen is, met `toetsen_benen_vast.py` bijgewerkt voor de nieuwe teksten. Voeg een toets toe voor `met_uitleg` en `toon_uitleg` en voor de koppeling in `rig.py` (B2, A3). - Controleer dat er maar één venster komt bij Figure from rig met meerdere pogingen (A4). - Bekijk of een dialoog met OK beter werkt dan `popup_menu` (A5, C2). - Maak een scherm in Blender van de melding in de statusbalk en van het venster voor Daan (A2). Hij leest alleen tekst, dus beeld en speelplezier blijven bij Daan en Iris.
Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## 25 dec 2026 ±17:04 NL, van de automatische keurder: blender-gewrichten akkoord nee
Keuring van 7ec70b1..090edb4: `platformen/blender/keuring/2026-12-25-auto-blender-gewrichten-090edb4.md`. Moet en kan: **Moet** 1. A1: main krijgt `gesloten.py` terug met de schil waarvan de eigen LEESMIJ zegt dat de e2e rood is (nek op VRoid). Toon een groene e2e op main of een oplossing voor de nek. 2. B1: werk de hash in `GEKEURD` pas bij na een akkoord op `gesloten.py`. Nu staat als laatste uitslag "nee". **Kan** - B2: haal "Pro 1.2.31" uit de docstring van `glad.py`, of leg uit hoe het zich verhoudt tot de LEESMIJ. Zet er een akkoord bij voor het meegaat in Pro. - B3 en A4: toon dat `e2e/toetsen_benen_vast.py` bestaat en groen is. - B4: noem `glad.py` en `schil_erbij` in `architectuur.md`. - B5: schrijf e Los elk moet-punt op en push opnieuw; de keurder kijkt dan weer. Hij leest alleen tekst, dus beeld en speelplezier blijven bij Daan en Iris.
Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## 25 dec 2026 ±21:56 NL, van de automatische keurder: blender-gewrichten akkoord ja
Keuring van c0c2030..df0d039: `platformen/blender/keuring/2026-12-25-auto-blender-gewrichten-df0d039.md`. Moet en kan: **Moet:** geen. **Kan:** - Zet de run-id van een groene e2e voor 1.2.31 (4.2.23, 5.2.3 en 5.3.0) in de LEESMIJ of het plakkaart. - Controleer of `toetsen_benen_vast.py` vanuit `test_betaald.py` draait. Zo niet, hang hem eraan. - Maak de gratis melding korter en zet de stappen in een venster (Deel C 1). - Haal een `Akkoord: ja` voor 1.2.31 en 0.1.16 op, en pas pas daarna toe en breng uit. Voor gratis 0.1.16 geldt: nooit zonder de patch uitgeven. - Repareer main (de schil in `gesloten.py`) voor de volgende Pro-uitgave. - Zet een label bij "205 downloads per week". - Splits `rig.py`, dat ver bove Hij leest alleen tekst, dus beeld en speelplezier blijven bij Daan en Iris.
Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## 26 dec 2026 ±11:15 NL, van de automatische keurder: blender-gewrichten akkoord ja
Keuring van 782815c..a6403dc: `platformen/blender/keuring/2026-12-26-auto-blender-gewrichten-a6403dc.md`. Moet en kan: **Moet:** geen. **Kan:** 1. Voor uitgave: e2e-run met sha256 van de Pro 1.2.31-zip, een ja van Daan in `ontwerp.md`, en bij 0.1.16 een ja van Thijs en de 4 oude toetsen bijgewerkt. 2. Zet `toetsen_benen_vast.py` in `test_betaald.py` en de workflow als dat nog niet zo is (vermoeden). 3. Controleer of main na 090edb453 weer groen is en maak de LEESMIJ daarmee kloppend. 4. Zet "Undo first" in de uitleg bij Figure from rig. 5. Korter en in een venster: de gratis melding `BENEN_VAST`. 6. Vul `architectuur.md` aan met `schenen_vast`, KORT en `HIP_KNOP`. 7. Gebruik de labels GEZIEN, DERDEN en GOK in  Hij leest alleen tekst, dus beeld en speelplezier blijven bij Daan en Iris.
Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## 26 dec 2026 ±16:30 NL, van de automatische keurder: blender-gewrichten akkoord ja
Keuring van 8bc87a4..ff2c876: `platformen/blender/keuring/2026-12-26-auto-blender-gewrichten-ff2c876.md`. Moet en kan: **Moet:** geen op wat ik kon lezen. Dit akkoord geeft geen vrijgave voor uitbrengen: bij live zetten blijft een keuring met bewijs nodig (groene e2e, Daan voor het uiterlijk). **Kan:** - Vóór het uitbrengen van 1.2.32: een eigen keuring, een run-id en een akkoord van Daan voor het uiterlijk in `ontwerp.md` (A7, A8). - Vóór het uitbrengen van gratis 0.1.16: de changelog-zin over "flipped pieces" laten kloppen met de code of schrappen (A6). - Controleren dat Check mesh en "Too thin" een figuur met normaal overlappende dichte delen niet in de Make watertight-stand zetten (A3). Het volume en de ti Hij leest alleen tekst, dus beeld en speelplezier blijven bij Daan en Iris.
Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## 26 dec 2026 ±17:37 NL, van de automatische keurder: blender-gewrichten akkoord nee
Keuring van ff2c876..9130c3e: `platformen/blender/keuring/2026-12-26-auto-blender-gewrichten-9130c3e.md`. Moet en kan: **Moet** 1. Het formulier is niet af. Deel C ("is het goed genoeg") met de drie cijfers en een vergelijking met een concurrent ontbreekt, terwijl de uitleg en de meldingen klantzichtbaar zijn. Vul het aan, of schrijf per vraag waarom het niet van toepassing is. 2. De keuring zegt "Akkoord: ja" terwijl ze een echte achteruitgang vindt. 12 van 75 plaatsingen bij de schouder worden geweigerd die 1.2.31 goed plaatst, en 8 daarvan onterecht. Dat is 16% van de gevallen op een betaald onderdeel, en de keurder raadt zelf aan het voor de uitgave te bekijken. Dat past niet bij een ja. Laat de bouwer het Los elk moet-punt op en push opnieuw; de keurder kijkt dan weer. Hij leest alleen tekst, dus beeld en speelplezier blijven bij Daan en Iris.
Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## 26 dec 2026 ±17:51 NL, van de automatische keurder: blender-gewrichten akkoord ja
Keuring van 9130c3e..49405a8: `platformen/blender/keuring/2026-12-26-auto-blender-gewrichten-49405a8.md`. Moet en kan: **Moet:** geen. **Kan:** 1. Zet bij de cijfers in architectuur.md een label (GEZIEN met run-id) en maak 80 proeven, 75 plekken en 12 geweigerd met elkaar kloppend. 2. Voeg een controle toe dat KOM, KRAAG en `kraag_r` na `smal()` weer hersteld zijn. Kijk ook na of `bereid_diep` `KRAAG[0]` vervangt (punt A4). 3. Controleer dat `LAATSTE["smal"]` bij elke plaatsing wordt gewist. 4. Voor uitbrengen als Pro 1.2.32 zijn nog nodig: manifestversie en changelog, een groene e2e-run (4.2, 5.2, 5.3) en een eigen keuring met Daan op de robotarm. 5. Splits `rig.py` op, want het is veel langer dan 400 regels. Hij leest alleen tekst, dus beeld en speelplezier blijven bij Daan en Iris.
Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## 26 dec 2026 ±19:17 NL, van de automatische keurder: blender-gewrichten akkoord ja
Keuring van 49405a8..4199b25: `platformen/blender/keuring/2026-12-26-auto-blender-gewrichten-4199b25.md`. Moet en kan: **Moet** - Geen. **Kan** 1. Meet de vier plekken (6, 13, 26 en 27) na de fix tegen 1.2.31 en leg de volumes vast. Voor nu is "nu 0" een vermoeden met zekerheid midden. 2. Voeg een test toe die het volume uit de flank meet bij een schuine as. De huidige `huid`-test bewaakt alleen dat het andere been heel blijft. 3. Zet GEZIEN, DERDEN of GOK bij de getallen in architectuur.md. 4. Laat een aparte keuring voor 4199b25 schrijven. De map `keuring/1.2.32/` bevat nu alleen de keuring van de vorige commit. 5. Controleer VRoid A (z 179 mm) en de 80 robotproeven opnieuw, omdat de nieuwe voorwaarde ook hu Hij leest alleen tekst, dus beeld en speelplezier blijven bij Daan en Iris.
Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## 26 dec 2026 ±19:43 NL, van de automatische keurder: blender-gewrichten akkoord ja
Keuring van f817a49..c02d40f: `platformen/blender/keuring/2026-12-26-auto-blender-gewrichten-c02d40f.md`. Moet en kan: **Moet:** geen. **Kan:** 1. Controleer dat het gratis concept 0.1.16 niet zonder `eerste-knie.patch` wordt uitgebracht. Zonder die patch weigert Place joint volgens de auteur met "too thin" bij een aangewezen plek. Pro neemt deze gratis modules over, dus voor Pro hetzelfde. 2. Hang `toetsen_benen_vast.py` aan de keten (`test_betaald.py` of workflow), zodat de controle bij elke push draait. 3. Haal een groene e2e-run op main na deze commits (de LEESMIJ spreekt zichzelf tegen over de rode run). 4. Meet de tijd van `samen`: een flood-fill in Python over alle vlakken, per poging. Op 200K driehoeke Hij leest alleen tekst, dus beeld en speelplezier blijven bij Daan en Iris.
Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## 26 dec 2026 ±23:40 NL, van de automatische keurder: blender-gewrichten akkoord ja
Keuring van 9f686ed..0861953: `platformen/blender/keuring/2026-12-26-auto-blender-gewrichten-0861953.md`. Moet en kan: Moet: geen. In het zichtbare deel zie ik geen blokkerend probleem. De niet meegestuurde bestanden (zie B2 en A7) beoordeel ik niet. Kan: - Meet de tijd van de nieuwe snijcontroles op de arm van 261K driehoeken, ook voor de terugval met Self Intersection (A2). - Pas de changelogzin over "flipped pieces" aan, of toets hem (A6). - Splits `gewricht.py`, `gesloten.py` en `scharnier.py` bij de volgende ronde (B3). - Controleer `architectuur.md` op de nieuwe modules en haal de dubbele `meld.py`-alinea weg (B4). - Werk de commentaren bij `GEKEURD` in `toets_zips.py` bij naar 1.2.32 (B1). - Maak de pan Hij leest alleen tekst, dus beeld en speelplezier blijven bij Daan en Iris.
Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## 27 dec 2026 ±00:31 NL, van de automatische keurder: blender-gewrichten akkoord ja
Keuring van 92f9664..5d18539: `platformen/blender/keuring/2026-12-27-auto-blender-gewrichten-5d18539.md`. Moet en kan: **Moet:** geen. **Kan:** 1. Het changelog van 0.1.16 (regel "flipped pieces") controleren tegen de code, nu `SCHIL_VOXELS` op 0 staat. Pas aan of toets het (A4). 2. De totale regels van `gesloten.py`, `gewricht.py` en `een_lid.py` controleren en zo nodig splitsen (B2). 3. De afwijkingen (eigen STL, Self Intersection als laatste poging) in ontwerp.md zetten, en het commentaar bij `GEKEURD` ook 1.2.32 laten noemen (B1, B7). 4. `verlies.py` met de oorspronkelijke regeleindes terugzetten, zodat de echte wijziging zichtbaar is (B3). 5. Op 5.2 en hoger wordt bij export de renderstand van modifiers g Hij leest alleen tekst, dus beeld en speelplezier blijven bij Daan en Iris.
Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## 27 dec 2026 01:22 NL, van de beeldvergelijking (automatisch): blender-gewrichten
3 plaatje(s) sterk anders dan de vorige geslaagde run of leeg (4.2.23, 5.2.3, 5.3.0). Geen rode test: kijk of het zo bedoeld is.
Welke plaatjes: https://github.com/thijsduinhouwer2002-coder/dortus-hq/blob/schermen/referentie/blender-gewrichten/main/GEMELD.md

## 28 dec 2026 ±11:26 NL, van de automatische keurder: blender-gewrichten akkoord ja
Keuring van 538db11..9d03dc3: `platformen/blender/keuring/2026-12-28-auto-blender-gewrichten-9d03dc3.md`. Moet en kan: **Moet:** geen. **Kan, en eerst doen voor uitbrengen:** - Een groene e2e-run op 4.2, 5.2 en 5.3 met de nieuwe VRoid-ronde (A1). - Nog eens alle bestaande riggeluiden draaien (MakeHuman, Mixamo, Rigify) om te bevestigen dat een goede rig ongewijzigd blijft (A3). - Zet GEZIEN of GOK en de uitslag na de reparatie in de nieuwe regel van `architectuur.md` (B2). - Splits `rig.py` en `architectuur.md` op (B3). - Bekijk of de wrapper `RechteRig` overal waar een echt object nodig is, vervangen wordt door `echte_arm` (A4). Hij leest alleen tekst, dus beeld en speelplezier blijven bij Daan en Iris.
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

## 28 dec 2026 ±12:40 NL, van de automatische keurder: blender-gewrichten akkoord ja
Keuring van 9d03dc3..f226dff: `platformen/blender/keuring/2026-12-28-auto-blender-gewrichten-f226dff.md`. Moet en kan: **Moet:** geen. **Kan:** 1. Zet de uitslag van de CI-run (4.2.23, 5.2.3, 5.3.0) bij de commit of in `architectuur.md`, met GEZIEN. Nu is werking alleen een vermoeden. 2. Maak de toets op 4.2 strenger of log daar het aantal geplaatste knieën, zodat de controle niet stil wegvalt. 3. Voeg een toets toe voor de schouder bij korte botten (`cj_recht` in `driekwart`). 4. Controleer dat de vierde ronde in `toetsen_reis_vroid.py` nog 9 van 9 gewrichten geeft na de aanpassing in `draaien`. 5. Splits `rig.py` op zodra het kan. 6. Geef uitbrengen van Pro 1.2.33 een eigen akkoord van Daan. Het laatste akko Hij leest alleen tekst, dus beeld en speelplezier blijven bij Daan en Iris.
Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## 28 dec 2026 ±12:50 NL, van de automatische keurder: blender-gewrichten akkoord ja
Keuring van f226dff..81ca769: `platformen/blender/keuring/2026-12-28-auto-blender-gewrichten-81ca769.md`. Moet en kan: **Moet:** geen. **Kan:** 1. Voeg een check toe in de toets: afstand kogel tot elleboog, of Good fit bij de schouders (A5). 2. Laat een groene run in 4.2.23, 5.2.x en 5.3.0 zien voor uitbrengen, met run-id in `architectuur.md` (A3). 3. Draai de toets ook met het echte VRM Add-on-bestand, niet alleen met verlengde botten (A4). 4. Label de getallen met GEZIEN, DERDEN of GOK (B4). 5. Splits `rig.py` op, bij een volgende grote wijziging (B3). Hij leest alleen tekst, dus beeld en speelplezier blijven bij Daan en Iris.
Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## 28 dec 2026 ±13:26 NL, van de automatische keurder: blender-gewrichten akkoord ja
Keuring van 81ca769..59673fc: `platformen/blender/keuring/2026-12-28-auto-blender-gewrichten-59673fc.md`. Moet en kan: **Moet:** geen. **Kan:** - Voeg een toets toe voor het geval "extra schouderplekken falen, de oude melding en Auto-maat blijven gelden". Zo wordt de terugzetlogica (`voor_extra`, `d_gewoon`) niet alleen indirect gedekt. - Controleer of `sla_tot` over `extra_vanaf` kan springen (zie A5). Zo ja, zet `voor_extra` dan ook in dat pad. - Zorg dat de e2e-run groen is in 4.2.23, 5.2.3 en 5.3.0 voordat 1.2.33 wordt uitgebracht. De uitslag zit niet in deze tekst. - Controleer dat versie, `CHANGELOG.md` en `architectuur.md` bij 1.2.33 kloppen (zie B4). - Het akkoord van Daan in `ontwerp.md` loopt in de z Hij leest alleen tekst, dus beeld en speelplezier blijven bij Daan en Iris.
Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## 28 dec 2026 ±15:34 NL, van de automatische keurder: blender-gewrichten akkoord ja
Keuring van 59673fc..1a46391: `platformen/blender/keuring/2026-12-28-auto-blender-gewrichten-1a46391.md`. Moet en kan: **Moet:** geen. **Kan:** - K1: draai een CI-run en rij 4 van de slotkeuring opnieuw op een zip van 1a463914b, voor je uitbrengt. De slotkeuring vroeg dat zelf al. - K2: zoek na of `d_gewoon` verderop in de lus of de functie wordt gelezen en of `None` daar goed gaat (A3). - K3: de nog open punten uit de keuringen (AvatarSample_F, 4.2.23 en 5.2.3 met de laatste zip, een echte print) blijven nodig voor de uitgave. Voor uitbrengen is verder het ja van Daan in ontwerp.md nodig. - K4: houd `e2e/_kort.py` (los in de werkmap, uit de nakeuring) buiten de commit. Hij leest alleen tekst, dus beeld en speelplezier blijven bij Daan en Iris.
Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## 28 dec 2026 ±16:04 NL, van de automatische keurder: blender-gewrichten akkoord ja
Keuring van a6403dc..9f0942d: `platformen/blender/keuring/2026-12-28-auto-blender-gewrichten-9f0942d.md`. Moet en kan: **Moet:** geen. **Kan:** - Check of `RIG[0]` echt in `rig.py` wordt gezet (A3). - Schrap of onderbouw de changelogregel "keeps more of figures built from separate or flipped pieces", want `SCHIL_VOXELS = 0.0` maakt die fix voor de gratis build waarschijnlijk dood (B5). - Voeg een tijdslimiet of toets toe voor de derde snede met Self Intersection op een zwaar figuur (A2). - Splits `gewricht.py` en `gesloten.py` (B1) en controleer de regeleinden van `verlies.py` (B2). - Voeg een regel van Daan voor 1.2.32 toe aan ontwerp.md (A7) en noteer in de keuring wie keurde (B7). - Noem de nieuwe eigen STL Hij leest alleen tekst, dus beeld en speelplezier blijven bij Daan en Iris.
Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## 28 dec 2026 ±23:17 NL, van de automatische keurder: blender-gewrichten akkoord ja
Keuring van 5875aa3..d861262: `platformen/blender/keuring/2026-12-28-auto-blender-gewrichten-d861262.md`. Moet en kan: **Moet:** geen. **Kan:** - Voor uitbrengen: een groene e2e-run in 4.2.23, 5.2.3 en 5.3.0 zien. Daarin moeten Dark Astronaut en AvatarSample_A zonder crash en met schouders door. - Controleer of `bot_staart` bestaat en in dezelfde ruimte rekent als `m`. - Voeg een kleine test toe voor de schouderfix: een figuur waarbij de kop 0,3 mm buiten het lijf valt. - Zet GEZIEN, DERDEN of GOK met runnummer bij de 10 GB en 0,8 GB. Zet de schouderfix en de versie (1.2.34 of na 1.2.33) gelijk in architectuur.md en de commentaar. - Ruim in de test de aangemaakte objecten op en herstel `STAND` ook bij een fout Hij leest alleen tekst, dus beeld en speelplezier blijven bij Daan en Iris.
Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.
