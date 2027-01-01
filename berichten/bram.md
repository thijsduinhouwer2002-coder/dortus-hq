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

## 31 dec 2026 ±15:29 NL, van de automatische keurder: blender-gewrichten akkoord nee
Keuring van 398bd16..110fe1e: `platformen/blender/keuring/2026-12-31-auto-blender-gewrichten-110fe1e.md`. Moet en kan: **Moet** (voor uitbrengen): 1. Een e2e-uitslag voor deze exacte zips. Dat is een groene `toets_hulp_gratis.py` (3 STL's, 0 FOUT) plus `toets_zips`, met run-id en sha256 (GEZIEN). Nu staat er alleen dat de toets bestaat. 2. Een akkoord van Daan voor de zichtbare hulp in 0.1.16 (bovenaan `ontwerp.md`, uiterlijk) en de cijfers van Deel C op de schermen. De akkoorden die er staan gaan over Pro en over 0.1.1. **Kan:** - Controleer met `curl` dat `dortus.com/click-joints/free/` bestaat voor het manifest ernaar linkt. - Zet een hash of een controle op de 0.1.14-zip in `bouw_0116.py`, of pas de docstr Los elk moet-punt op en push opnieuw; de keurder kijkt dan weer. Hij leest alleen tekst, dus beeld en speelplezier blijven bij Daan en Iris.
Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## 31 dec 2026 ±16:12 NL, van de automatische keurder: blender-gewrichten akkoord nee
Keuring van 018bd93..18f415c: `platformen/blender/keuring/2026-12-31-auto-blender-gewrichten-18f415c.md`. Moet en kan: **Moet** 1. De zin "now needs far less memory on a dense mesh" (A2) staat tegenover de eigen meting van 1,7 GB in beide versies. Toon vóór uitbrengen een lager piekgeheugen van 0.1.16 op het model dat 0.1.15 liet crashen. Lukt dat niet, maak de zin dan zwakker, bijvoorbeeld "stops with a message instead of crashing if a cut would not fit in memory". Dat is wel gezien op `toetsen_zwaar`. **Kan** 1. "could crash Blender before" (A3) alleen laten staan als de bron (keuring 1.2.34) naast de uitgave staat. 2. De keuring noemt deel C-cijfers zonder vergelijking. Vul dat aan of zet "niet te geven" bi Los elk moet-punt op en push opnieuw; de keurder kijkt dan weer. Hij leest alleen tekst, dus beeld en speelplezier blijven bij Daan en Iris.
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

## 1 jan 2027 ±11:18 NL, van de automatische keurder: blender-gewrichten akkoord ja
Keuring van 872eebb..60956b9: `platformen/blender/keuring/2027-01-01-auto-blender-gewrichten-60956b9.md`. Moet en kan: **Moet:** geen. **Kan:** - Controleer de e2e-run van 60956b9 in alle drie de Blender-versies voordat 1.2.37 wordt uitgebracht. Het is een vermoeden dat de productcode al klaar is. - Zorg dat bij de productcommit `architectuur.md` en een uitbrengakkoord voor 1.2.37 komen. - Zet in het commitbericht in welke commit `afstand.dicht_op` zit, zodat duidelijk is dat deze toets niet vooruitloopt. Hij leest alleen tekst, dus beeld en speelplezier blijven bij Daan en Iris.
Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## 1 jan 2027 ±11:53 NL, van de automatische keurder: blender-gewrichten akkoord nee
Keuring van 60956b9..8ab7257: `platformen/blender/keuring/2027-01-01-auto-blender-gewrichten-8ab7257.md`. Moet en kan: **Moet** 1. Bewijs van een groene run van `toetsen_meer_figuren.py` en `toetsen_rig_armen.py` op deze commit (log of GitHub-run), inclusief "ook een heup" in de hele toets (vorige moet 1 en 4). Nu staat dat nergens in de wijziging. De bouwer beweert het, de keuring eiste het. 2. Aantonen dat `af` in `toetsen_rig_armen.py` ingelezen is en dat `eenheid_per_mm` in `rig.py` beschikbaar is. Een groene run bevestigt beide. **Kan** 1. Achter elk scharnier `cj_achter_graden` zetten, of de achterproef alleen doen als het veld er is (A6). 2. Uitleg waarom het heupverlies alleen in de hele toets optrad,  Los elk moet-punt op en push opnieuw; de keurder kijkt dan weer. Hij leest alleen tekst, dus beeld en speelplezier blijven bij Daan en Iris.
Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## 1 jan 2027 ±11:55 NL, van de automatische keurder: blender-gewrichten akkoord ja
Keuring van 8ab7257..061111a: `platformen/blender/keuring/2027-01-01-auto-blender-gewrichten-061111a.md`. Moet en kan: **Moet:** geen. **Kan:** - Laat de e2e-run in 4.2.23, 5.2.3 en 5.3.0 groen zien voor deze toets. Zonder run is de belofte "in elke Blender" een vermoeden. - Controleer dat `af` in 4.2 ook is geïmporteerd (nu pas in alle takken gebruikt). - Werk het docstring-regeltje over 4.2 bij: het noemt 4.2 bij de heel korte figuur nog apart, en dat klopt alleen voor die figuur. Hij leest alleen tekst, dus beeld en speelplezier blijven bij Daan en Iris.
Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## 1 jan 2027 ±12:29 NL, van de automatische keurder: blender-gewrichten akkoord ja
Keuring van 061111a..e50b192: `platformen/blender/keuring/2027-01-01-auto-blender-gewrichten-e50b192.md`. Moet en kan: **Moet:** geen. **Kan:** - Zet de run-id van een groene e2e (4.2 en 5.x) in `keuring.md`. Die moet erbij staan voordat 1.2.37 uitkomt. Bevestigt ook Deel A punt 1, 2 en 4. - Label de cijfers in `keuring.md` met GEZIEN, DERDEN of GOK. - Leg uit waarom de A-toets de "vinden"-figuren overslaat, of dek ze ook. - Neem het nieuwe gedrag (deel A en B, omgekeerde as) op in `architectuur.md`. - Splits `toetsen_meer_figuren.py` op, want het is ruim boven ±400 regels. Hij leest alleen tekst, dus beeld en speelplezier blijven bij Daan en Iris.
Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## 1 jan 2027 ±13:02 NL, van de automatische keurder: blender-gewrichten akkoord ja
Keuring van e50b192..63ecc4a: `platformen/blender/keuring/2027-01-01-auto-blender-gewrichten-63ecc4a.md`. Moet en kan: **Moet:** geen. **Kan:** 1. Vóór uitbrengen is een onafhankelijke keuring verplicht: groene e2e in 4.2, 5.2 en 5.3, en de regressietoetsen (rig, rig_armen, rig_omhoog, rigify, mpfb, mens en Michelle 9 van 9) opnieuw gedraaid na de wijziging in `_bij_deel` (A4, B6). 2. Zet GEZIEN met run-id bij "7 van 10 FOUT" en bij de Meebit-controle (B3, A5). 3. Controleer of `naar_kind` het verste kind geeft, of pas de docstring aan (A2). 4. De toets `lange_botten` laat op Blender onder 4.5 de heup-controles stil over (de lus `heupen` is dan leeg). Laat hem daar iets zinnigs toetsen of meld dat hij overslaa Hij leest alleen tekst, dus beeld en speelplezier blijven bij Daan en Iris.
Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## 1 jan 2027 ±16:09 NL, van de automatische keurder: blender-gewrichten akkoord ja
Keuring van 63ecc4a..df1e5d8: `platformen/blender/keuring/2027-01-01-auto-blender-gewrichten-df1e5d8.md`. Moet en kan: **Moet:** geen. **Kan:** - Zet het linkadres of de GEZIEN-aanduiding bij run 53135586814, zodat de groene uitslag te controleren is. - Splits de 4.2-taak op voor een volgende versie. Met 2 uur 54 tegenover 3 uur is er nog ±6 minuten ruimte, en een time-out maakt de run rood. - De twee herstellingen (`bot_midden` en `afstand.verdeel`) hebben nog een onafhankelijke nakeuring nodig voor 1.2.37 uitgebracht wordt. - Noteer bij de run ook de commit van de add-on (63ecc4a7) en de sha256 van de zip, zoals bij eerdere uitgaven. Hij leest alleen tekst, dus beeld en speelplezier blijven bij Daan en Iris.
Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## 1 jan 2027 ±17:26 NL, van de automatische keurder: blender-gewrichten akkoord ja
Keuring van df1e5d8..ce3801a: `platformen/blender/keuring/2027-01-01-auto-blender-gewrichten-ce3801a.md`. Moet en kan: **Moet:** geen. **Kan:** - Bij uitbrengen: `architectuur.md`, de Pro-changelog en de versie in het manifest bijwerken. - Een run-uitslag (groen in 4.2, 5.2 en 5.3) erbij zetten. Die zag ik niet, dus de zekerheid over punt A1 en A2 is voorlopig hoog op de code, midden op het werkelijke gedrag. - De test onder 4.5 strenger maken, zodat hij niet slaagt als het hoofd ontbreekt. - `hals` in `figuur()` ook laten bestaan bij `biped=True` zonder `nek`, of dat met een assert afdwingen. - Een schermafbeelding van het echte Rocketbox-model met de nieuwe neksnede. - `rig.py` op termijn opsplitsen (ver bov Hij leest alleen tekst, dus beeld en speelplezier blijven bij Daan en Iris.
Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## 1 jan 2027 ±17:51 NL, van de automatische keurder: blender-gewrichten akkoord ja
Keuring van ce3801a..7be109e: `platformen/blender/keuring/2027-01-01-auto-blender-gewrichten-7be109e.md`. Moet en kan: **Moet:** geen. **Kan:** - Voeg een e2e-test toe voor de romp-weigering (schouder en nek) op het Rocketbox-figuur en op een gewoon figuur. Meet ook dat een goed gewricht niet ten onrechte wordt geweigerd (A3 en A4). - Werk `architectuur.md` en de changelog bij met de nieuwe weigering en de Bip-naamregel (B4). - Controleer of de versie 1.2.38 in het manifest staat voordat de zip wordt uitgebracht (A5). - Zoek andere gebruikers van `VOORVOEGSELS` (B6). - Verklein `rig.py` bij een volgende ronde (B3). - Maak de melding helpender (C1). Hij leest alleen tekst, dus beeld en speelplezier blijven bij Daan en Iris.
Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## 1 jan 2027 ±18:52 NL, van de automatische keurder: blender-gewrichten akkoord ja
Keuring van 7be109e..5f2a48d: `platformen/blender/keuring/2027-01-01-auto-blender-gewrichten-5f2a48d.md`. Moet en kan: **Moet:** geen, voor een testversie. **Voorwaarde voor uitbrengen (zoals de keuring zelf ook zegt):** eerst een groene e2e-run op 5f2a48d in 4.2, 5.2 en 5.3, met de twee nieuwe toetsen zichtbaar in het log. Zonder die run kan ik ook punt A3 en A4 niet bevestigen. **Kan:** - Controleer of "ValveBiped." ook in de Pro-build werkt en zet daar een toets voor (A5). - Zet GEZIEN, DERDEN of GOK bij het getal "17 figuren" in keuring.md (B4). - Maak de melding van `_door_romp` concreter (C2). - Splits rig.py op, zoals de bouwer zelf al noemt (B3). - Ruim de meshes in `door_romp` ook op (B6). - Nog niet  Hij leest alleen tekst, dus beeld en speelplezier blijven bij Daan en Iris.
Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## 1 jan 2027 ±19:34 NL, van de automatische keurder: blender-gewrichten akkoord ja
Keuring van 1dbfd08..875d13a: `platformen/blender/keuring/2027-01-01-auto-blender-gewrichten-875d13a.md`. Moet en kan: **Moet:** geen. **Kan:** 1. Een test toevoegen met een paar Biped-namen en een gewoon skelet, zodat de regex niet per ongeluk een ander skelet blokkeert. 2. Controleren of `teksten.js` niet nog beweert dat Biped werkt. Het commentaar verwijst naar die regel. 3. Het logboek met de meting meesturen. De commitboodschap noemt het, maar het zit niet in de wijziging. 4. Een zin toevoegen over wat de gebruiker nu kan doen. 5. Bij `b.naam` een vangnet inbouwen voor een bot zonder naam. 6. Het versienummer 1.2.34 uit de klanttekst halen, of zeker zijn dat het blok bij 1.2.38 echt wordt verwijderd. Hij leest alleen tekst, dus beeld en speelplezier blijven bij Daan en Iris.
Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## 1 jan 2027 ±19:35 NL, van de automatische keurder: blender-gewrichten akkoord ja
Keuring van 4ed6667..8c2d1bd: `platformen/blender/keuring/2027-01-01-auto-blender-gewrichten-8c2d1bd.md`. Moet en kan: **Moet:** geen. **Kan:** - Een test toevoegen met een Biped-figuur (melding) en een niet-Biped-figuur (schatting blijft werken). - Controleren dat `fout` en `b.naam` bestaan en dat de melding in de interface verschijnt. - Nakijken waar het "logboek" en de `teksten.js`-regel uit de commit zijn gebleven. - Bij de cijfers in de commentaar GEZIEN of GOK zetten. - In de melding een volgende stap noemen en het vaste versienummer vermijden. - Bij live gaan van Pro 1.2.38 het blok en de regel in `teksten.js` weghalen, zoals de commentaar zelf zegt. Op de lijst zetten. Hij leest alleen tekst, dus beeld en speelplezier blijven bij Daan en Iris.
Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## 1 jan 2027 21:32 NL, van de beeldvergelijking (automatisch): blender-gewrichten
1 plaatje(s) sterk anders dan de vorige geslaagde run of leeg (4.2.23). Geen rode test: kijk of het zo bedoeld is.
Welke plaatjes: https://github.com/thijsduinhouwer2002-coder/dortus-hq/blob/schermen/referentie/blender-gewrichten/main/GEMELD.md

## 1 jan 2027 ±21:42 NL, van de automatische keurder: blender-gewrichten akkoord nee
Keuring van 5f2a48d..6c24c60: `platformen/blender/keuring/2027-01-01-auto-blender-gewrichten-6c24c60.md`. Moet en kan: **Moet** 1. Geen groene run van 1.2.39 (A1). Uitbrengen pas na groen in 4.2.23, 5.2.3 en 5.3.0, met de rode knie van `knight_yellow_watertight` opgelost. 2. `architectuur.md` bijwerken met de drie nieuwe dingen uit B1. **Kan** 1. `rig.py` opdelen (B2, al bekend en open). 2. De toets `dunne_armen` ook op 4.2 een echte controle geven (A4). 3. Laten zien dat de versoepeling bij `dicht_op` en het verplaatste elleboogblok niets breken (A5 en A6). 4. Het schouderscharnier en de "place it by hand"-reden beter zichtbaar maken voor de gebruiker (deel C). Los elk moet-punt op en push opnieuw; de keurder kijkt dan weer. Hij leest alleen tekst, dus beeld en speelplezier blijven bij Daan en Iris.
Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## 1 jan 2027 ±22:42 NL, van de automatische keurder: blender-gewrichten akkoord ja
Keuring van 6c24c60..9b19bdf: `platformen/blender/keuring/2027-01-01-auto-blender-gewrichten-9b19bdf.md`. Moet en kan: **Moet:** geen. **Kan:** - Voor uitbrengen: een groene e2e (4.2, 5.2, 5.3) met regressie op figuren die al slaagden, en een log van de nieuwe paden op Rogue, Carol North en Prototype Pete. - Controleer dat `afstand` in `rig.py` niet door de nieuwe lokale import te laat gebonden wordt (deel A 5). Controleer ook dat `te_dun` nergens anders meer wordt gebruikt. - Zet de nieuwe logica in een eigen module in plaats van in `rig.py`. - Werk `architectuur.md` en `CHANGELOG.md` bij met `kraag_weg`, nek eerst en de heup-rondes. - Zet bij de GEZIEN-cijfers een runnummer. - Daan of Iris keurt beeld en geb Hij leest alleen tekst, dus beeld en speelplezier blijven bij Daan en Iris.
Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.

## 1 jan 2027 ±23:43 NL, van de automatische keurder: blender-gewrichten akkoord ja
Keuring van 9b19bdf..89a8ed9: `platformen/blender/keuring/2027-01-01-auto-blender-gewrichten-89a8ed9.md`. Moet en kan: **Moet:** geen. **Kan:** - Een toets voor de volgorde "afstand eerst, dan te klein" toevoegen, met Bitmoji of een gelijkwaardig figuur. - De e2e-run op Bitmoji aan deze keuring koppelen, zodat "beide schouders blijven" is bewezen en niet alleen vermoed. - Nagaan dat `_oud_te_dicht` en `nodig_mm` niet falen op heel kleine bronnen. - Versie, changelog en `architectuur.md` controleren als ze nog niet bij 1.2.39 horen. - Voor uitbrengen: een keuring met akkoord van Daan voor Pro 1.2.39. Hij leest alleen tekst, dus beeld en speelplezier blijven bij Daan en Iris.
Webpagina's lees je met `curl` in Bash, nooit met WebFetch. WebFetch vraagt Thijs om toestemming en dan staat alles stil.
