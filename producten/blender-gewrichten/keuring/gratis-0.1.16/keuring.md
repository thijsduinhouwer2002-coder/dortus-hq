# Keuring gratis Click Joints 0.1.16, 31 december 2026, aparte keurder
Wat ik keurde: `click_joints-0.1.16.zip` (sha256 0624c689) en `click_joints_direct-0.1.16.zip` (dad7fe09), de sectie 0.1.16 in CHANGELOG.md, de plakkaart en `wissel_0116.py`. Naast 0.1.15 (daca3e72). Alles op de computer, Linux, Blender 5.3.0 en 4.2.23. Er is niets geprint.

**Eindstand na de nakeuring: Akkoord: ja** (31 december 2026, zie onderaan). Hieronder staat de eerste keuring zoals die was.

Eerste keuring, akkoord: nee

De twee zips zijn goed en hoeven niet opnieuw gebouwd te worden. Het nee gaat over een zin in de release notes en over het perskit. Zijn M1 en M2 opgelost, dan hoeft alleen de tekst nagekeken te worden.

## Deel A: doet het wat beloofd is?
| # | Bevinding | Feit of vermoeden | Zekerheid | Bewijs, en wat het zou weerleggen |
|---|---|---|---|---|
| A1 | Alles van 0.1.15 zit er nog in. `paneel.py` verschilt alleen op twee plekken: "Not a mesh: click your model" en "N parts run through each other". Hulp en tips zijn gelijk. In `gewricht.py` heet het plaatsen op een verschoven deel nu `in_echt`. | feit | hoog | zips bestand voor bestand vergeleken |
| A2 | De hulp werkt met een echte muis op 5.3.0, ook de tweede knie terwijl de delen uit elkaar staan. Beide zips: drie STL's, 0 FOUT. | feit | hoog | `toets_hulp_gratis.py`, beeld bekeken |
| A3 | Testset: `test_achtergrond` 0 FOUT in 4.2.23 en 5.3.0. Een eerdere run op 5.3.0 gaf 3 FOUT op tijd (5,3 tot 5,7 s, grens 5 s) terwijl er meer draaide. Rustig: ongeveer 3 s, 0.1.15 deed er 2,2 s over. `toetsen_zwaar` en `test_direct` 0 FOUT in beide. | feit | hoog | zelf gedraaid |
| A4 | Bijwerken in dezelfde Blender, en daarna in een nieuwe sessie, met een bestand waarin al delen staan: instellingen blijven, tweede gewricht op het verschoven deel lukt, export geeft drie bestanden. | feit | hoog | 5.3.0 en 4.2.23 |
| A5 | De maten van geplaatste gewrichten zijn gelijk aan 0.1.15: kogel, pen, wand en buitenmaat. Alleen de romp verliest soms iets meer materiaal rond kom of gat, bij de pen ongeveer 0,2 cm3. | feit | hoog | ongeveer 290 plekken op tien vormen |
| A6 | Nieuwe weigering boven aan het been van het voorbeeldfiguur ("loose piece"). Die is terecht: 0.1.15 sneed daar beide benen af en gaf Good fit. | feit | hoog | losse stukken in deel A geteld |
| A7 | De route uit First steps op 5.3.0 (van voren, knie, elleboog, nek): 84 van 84 plekken goed, in beide versies. | feit | hoog | hoogte 20 tot 33,5 mm, drie plekken naast elkaar |
| A8 | Dezelfde route op 4.2.23, 79 plekken: 0.1.15 gaf 6 keer Good fit terwijl kogel en kom in elkaar zaten (6 tot 13 mm3). 0.1.16 geeft dat 0 keer. Hij weigert wel 9 plekken tegen 2, waarvan 4 die in 0.1.15 goed waren. Het model blijft dan heel. | feit | hoog | overlap per plek gemeten. De proef stopte op tijd voor de laatste plekken |
| A9 | Soms sneed 0.1.15 goed en snijdt 0.1.16 zelf de kom niet uit, waarna hij weigert ("ball would be stuck"). Voorbeeldfiguur, van onder gekeken, hoogte 31,5 en 28,9 mm. Op 31,0 en 32,0 gaat het goed. | feit | hoog | overlap 0 mm3 in 0.1.15, 175 mm3 in 0.1.16 met de controle uit |
| A10 | "Part of the model would disappear" kan onwaar zijn. Bij grove modellen met sterk kromme vierhoeken weigert hij, terwijl 0.1.15 alles heel hield. Op 294 plekken op gewone grove ledematen met een draai erin gebeurde het niet. | feit | hoog | volumes van de delen tegen het model |
| A11 | Op 4.2.23 geeft een pen of kogel soms "no watertight parts". Dat is wisselvallig en even vaak in 0.1.15 (3 tegen 3 op 104 plekken). | feit | midden | zelfde plek meer keren gedraaid |
| A12 | Snelheid is vergelijkbaar. Voorbeeldfiguur van 225.058 vlakken: 10,9 tegen 9,8 s, piek 1,7 GB in beide. | feit | midden | een meting |

### De zinnen
| Zin | Oordeel |
|---|---|
| Place joint no longer says "Good fit" when a piece broke loose, the ball or pin is stuck, or part went missing. Cuts cleaner, or tells you why | klopt voor wat ik mat (A6, A8) |
| **Make watertight keeps more of figures built from separate or flipped pieces** | **te veel, zie M1** |
| Export: parts with the same name | klopt: "Arm:L" en "Arm_L" gaven 2 bestanden, nu 4, in STL en 3MF |
| Convert to mm, single stray point | klopt: een cilinder van 80 mm werd 0,8 mm (3040 mm gemeten), nu blijft hij 80 mm |
| Heavy models: no longer runs out of memory; stops with a message, model unchanged | rust op `toetsen_zwaar` (melding, model heel) en keuring 1.2.34 (trein en robot, gratis kern piek 1,9 GB). "No longer" is wel stellig: de schatting kan te laag zijn (daar A6). Zie K1 |
| Winkeltekst: could run Blender out of memory; now need far less memory | klopt, zelfde bron |
| Winkeltekst: Make watertight keeps more of figures built from separate pieces | te breed, zie M1 |
| Winkeltekst: nine steps, three STL files, sample character | klopt (A2) |
| Winkeltekst: Skip this zip if you have Pro | blijft nodig |
Nergens staat dat wij printten of dat het klikt.

## Deel B: houdt het zich aan onze regels?
| # | Bevinding | Feit of vermoeden | Zekerheid | Regel |
|---|---|---|---|---|
| B1 | De sha's kloppen in plakkaart, workflow en wisselscript. Opnieuw bouwen geeft dezelfde bytes. Beide Blenders keuren het manifest goed. | feit | hoog | sha |
| B2 | De gewone zip heeft geen Pro-knop, link of prijs. In Nederlands commentaar staat wel "verkochte 1.2.30" (`gesloten.py`) en "Figure from rig" (`maat.py`, ook al in 0.1.15). | feit | hoog | Extensions noemt Pro niet |
| B3 | `wissel_0116.py` site1, site2 en repo werken op kopieen. Zonder datum in de CHANGELOG stopt `repo` netjes. De openbare code is daarna gelijk aan de zip. De kopie van dortus.com was gelijk aan de live site op de drie pagina's die ik vergeleek. | feit | hoog | scripts |
| B4 | `site1` zet "checked on" op vandaag, maar het perskit noemt nog Click Joints Pro 1.2.33. Zie M2. | feit | hoog | eerlijk |
| B5 | De tag 0.1.16 bestaat nog niet. De workflow controleert tag, sha, versie en direct-zip voor de upload. De release notes passen (606 van 1024 tekens). | feit | hoog | volgorde |
| B6 | Er ligt een andere `click_joints-0.1.16.zip` in `concept-0116-gratis/`, met andere inhoud. | feit | hoog | verwarring |

## Deel C: tekst en gebruik (geen nieuwe beelden, geen blinde test)
Niet naast een concurrent gelegd: er is alleen tekst.
| Vraag | Cijfer | Waarom |
|---|---|---|
| Ziet het er top uit? | 8 | Paneel en hulp ongewijzigd en leesbaar. Weigeringen zeggen wat er is en wat je kunt doen. |
| Zou ik het zelf bijwerken op basis van dit? | 8 | De crash en de valse Good fit zijn goede redenen. |
| Zou Thijs er trots op zijn? | 7 | Een zin belooft iets dat de add-on niet doet. Met M1 en M2 opgelost een 8. |

## Moet (blokkeert akkoord)
**M1. De zin over Make watertight klopt niet.** Acht soorten figuren uit losse delen (gewoon, omgekeerd, open, gesplitst) kwamen er in 0.1.15 en 0.1.16 precies gelijk uit. De code voor omgekeerde delen staat uit (`SCHIL_VOXELS = 0.0`). Wat ik wel zag verbeteren: een open beker met een gesplitste rand werd dichtgemaakt (28,1 cm3, hoort 12,4) en blijft nu open (12,4), en een gedraaid deel onder een uitgerekte ouder houdt zijn vorm (was 58 mm breed, hoort 36, nu 35,5).
Voorstel voor CHANGELOG: "Make watertight no longer closes an open shape, such as a cup, where its rim is split, and keeps the shape of tilted parts under a stretched parent." Pas ook de winkeltekst aan, of haal het daar weg.

**M2. Perskit: eerst Pro 1.2.33 naar 1.2.34, dan pas `site1`.** Anders staat er "checked on" met de datum van vandaag bij een oud nummer. De plakkaart noemt alleen de prijzen. Draai `site1` ook pas als Extensions en de winkels 0.1.16 tonen, of laat de controledatum tot dan staan: het perskit zegt dat de versies daar zijn nagekeken.

## Kan (mag later)
1. K1: "Heavy models: Place joint now needs far less memory on a dense mesh" is veiliger dan "no longer runs Blender out of memory".
2. K2 (A8, A9): `snij_heel` stopt na de eerste poging als er niets verdween, ook als die poging niet dicht is of de kom niet uitsneed. Probeer dan ook de volgende methode. De kern is gedeeld met Pro, dus daar speelt het waarschijnlijk ook (vermoeden).
3. K3 (A10): de grens in `los_stuk.kwijt` ruimer bij kromme vierhoeken.
4. K4: "verkochte 1.2.30" uit het commentaar, en de oude concept-zip een andere naam.

## Niet gecontroleerd
- Windows, Mac en een computer met 8 GB.
- De crash van 0.1.15 zelf: daarvoor steun ik op keuring 1.2.34.
- De hulp met de muis op 4.2.23; daar draaide ik alles zonder venster.
- De upload naar Extensions, hoe lang de controle daar duurt, en of de oude sleeplink dan stopt.
- De winkelpagina's achter een login.
- Printen, passing en sterkte.

## Nakeuring, 31 december 2026, zelfde keurder
Alleen M1 en M2, zonder nieuwe Blender-proeven. De sha's van beide zips zijn gelijk aan die van de eerste keuring.

Akkoord: ja

| Punt | Opgelost | Feit of vermoeden | Zekerheid | Bewijs |
|---|---|---|---|---|
| M1 CHANGELOG | ja | feit | hoog | De zin over Make watertight noemt nu alleen de open vorm met gesplitste rand en het schuine deel onder een uitgerekte ouder. Beide gemeten op 5.3.0. "Flipped" is weg. |
| M1 winkeltekst | ja | feit | hoog | De bewering over Make watertight is weg. De rest rust op wat al gemeten is. |
| K1 zware modellen | ja | feit | hoog | Nu "needs far less memory on a dense mesh, where it could crash Blender before". |
| M2 script | ja | feit | hoog | Op een verse kopie van repo dortus: `site1` en `site2` raken het perskit niet. `pers` wijzigt daar alleen gratis 0.1.16, Pro 1.2.34 en twee controledatums, plus de datum in de sitemap. Nog een keer `pers` stopt met een fout en schrijft niets. |
| M2 volgorde | ja | feit | hoog | Het perskit is stap 6, na Extensions en de winkels, met eerst prijzen en downloadtellingen nakijken. |

Cijfers deel C: 8, 8 en 8.

Moet: geen.

Kan: `wissel_0116.py kijk` controleert het perskit niet; kijk dat na stap 6 zelf na. `pers` controleert ook niet of de winkels al bij zijn, dus de volgorde van de plakkaart telt. De telling "1,545 downloads on 29 December 2026" blijft staan tot iemand hem met de hand bijwerkt.

Niet opnieuw bekeken: kan-punten K2 tot K4, en alles onder "Niet gecontroleerd".
