# PRO-SCHOUDER-1812 vervolg: stand (18 dec 2026)

Volgorde A, C, B (opdracht Codex in `organisatie/codex/aan-claude.md`).

**Klaar zonder Blender**
- Tekst nu "No matching bone recognized; this part stays attached, place it by hand" (`schouder.patch` bijgewerkt, `git apply --check` schoon, pytest 12/12).
- Basis voor voor en na: `kits-eg-2026-12-17/pro.zip` (main be7d24276a). Dat is de zip van de nulmeting E 8/9 en G 7/8. Hij wijkt van 1.2.30 alleen af in `gesloten.py`, `glad.py` en het manifest; `rig.py` en `kern/botten.py` zijn gelijk (GEZIEN, md5 per bestand). Mijn patch past daar dus precies op.
- Proefzip "na" = pro.zip plus `schouder.patch` plus alleen logregels (`diag-log.patch`: per plek de kernmelding, bij "joint outside the mesh" per deel binnen/buiten en de delen op 10, 20, 30% van het bot). Die logregels veranderen niets aan de uitkomst; ze dienen voor C (E rechts, G links en nek) en B (ridder: welke poging geeft welke reden).

**Wacht op het Blender-slot** (bezet door een andere agent; niet gestopt). Daarna in deze volgorde: Cat Pilot met export, E na, G na, D voor en na, Mixamo en MMD als die lokaal staan. E en G voor bestaan al (`kits-eg-opnieuw/E-uitslag.json`, `G-uitslag.json`, logs `dortus-lokaal/kits-eg-2026-12-17/bouw-E.txt`, `bouw-G.txt`). Elke VRoid-run kost 36 tot 37 minuten.

**Keten gestart** (`keten.sh cat mixamo mmd E G Dvoor Dna`, elke stap apart via het slot). Uitvoer lokaal in `dortus-lokaal/pro-schouder/`, JSON en log komen per figuur in deze map zodra ze klaar zijn.
- Cat Pilot: 1.2.30 plus patch, met STL-export van elk deel (`export_delen.py`).
- Mixamo en MMD: MakeHuman base.obj (CC0) met dezelfde rig als `e2e/proef_mens.py`, Mixamo-namen en MMD-namen (`mens_namen.py`, zonder het e2e-bestand te wijzigen). Er staat geen echt MMD-model (.pmx) lokaal en MMD Tools is niet geïnstalleerd: dit toetst de botnamen zoals MMD Tools ze importeert, niet een MMD-mesh.
- VRoid: D voor (pro.zip) en na (patch plus logregels). D moet 9 gewrichten, 10 delen en geen nieuwe melding geven.
- E en G na: zelfde bouw.py, zelfde pro.zip-basis, 30 cm.

## Uitslagen tot nu toe (GEZIEN, bestanden in `uitslag/`)

| Figuur | Zip | Gewrichten | Delen | Melding "No matching bone recognized" |
|---|---|---|---|---|
| Cat Pilot 240 mm voor (`cat-voor.json`) | 1.2.30 | 5 | 6 | nee, schouders stil weg |
| Cat Pilot 240 mm na (`cat-na.json`, `cat-na-log.txt`) | 1.2.30 + patch | 5 | 6, elk 1 stuk, als STL geëxporteerd | ja: Left shoulder en Right shoulder |
| Mixamo-namen 300 mm (`mixamo-300-log.txt`) | pro.zip + patch | 9 | 10, elk 1 stuk | nee, niets overgeslagen |
| MMD-namen 300 mm (`mmd-300-log.txt`) | pro.zip + patch | 9 | 10, elk 1 stuk | nee, niets overgeslagen |
| Mixamo en MMD 150 mm (`*-150-log.txt`) | pro.zip + patch | 4 | 5 | nee; armen te dun op 150 mm (bestaande meldingen), dus 300 mm is de echte proef |

STL's van Cat Pilot staan lokaal in `dortus-lokaal/pro-schouder/cat/stl/` (38 MB, niet in de openbare repo).

## E na wijkt af van de nulmeting (GEZIEN, eerst verklaren)

E na (`uitslag/E-na.json`): 9 gewrichten, 10 delen, niets overgeslagen. De nulmeting (`E-voor.json`, 17 dec) gaf 8 gewrichten en 9 delen, met "Right shoulder (joint outside the mesh)".
- Zelfde invoer: dezelfde `bouw.py`, dezelfde pro.zip-basis (rig.py en kern verschillen alleen door de patch en de logregels), dezelfde watertight-mesh (571.908 vlakken, voxel 0,51 mm in beide logs).
- Alles tot de rechterschouder is regel voor regel gelijk: nek 7,0 mm, linkerschouder 10,0 mm, zelfde `cj-maat`-regels (vergelijk `E-voor-log.txt` en `E-na-log.txt`).
- De patch voegt bij E niets toe: `ontbrekend()` geeft een lege lijst voor VRoid-namen (toets), en de logregels lezen alleen.
- Verschil: in de nulmeting vond `deel_met` geen deel rond de kop van `J_Bip_R_UpperArm`, nu wel (`Body_gesloten_A_A_A_A_A_A`). Daarna lukte de schouder met dezelfde kogel als links (10,0 mm), dus symmetrisch.
- Verklaring (GOK, wordt nagemeten): `deel_met` beslist binnen of buiten met het teken van de normaal op het dichtstbijzijnde punt van de huid. Het commentaar in `rig.py` zegt zelf dat dat teken op een naad van een booleaanse snede "soms vals" is. De kop van de rechterbovenarm ligt 21 mm van de nekkogel in een rompdeel dat al door nek en linkerschouder gesneden is. Kleine verschillen in de driehoeken van een snede tussen twee runs kunnen het teken omdraaien. Een tweede run E met logregels staat in de rij: valt de schouder dan weg, dan staat per deel binnen/buiten en de straaltelling in het log.

## G na gelijk aan de nulmeting, en de oorzaak per gewricht (C, GEZIEN in `uitslag/G-na-log.txt`)

G na (`uitslag/G-na.json`): 7 gewrichten, 8 delen, 8 STL. Overgeslagen: nek en linkerschouder, met dezelfde tekst als `G-voor.json`. Dus gelijk aan de referentie 7/8.

**G linkerschouder.** Plek 1 (op het bot) geeft geen snede en geen reden (`melding=None`). Daarna springt de code naar de plekken met de lidas precies naar het kind (plek 3 en 4). Die stranden op "too close to another joint, keep 32 mm apart". Na de sprong telt weer de reden van plek 1 (`voor_sprong`), dus `melding=None`. De lus voor een kleinere kogel start alleen bij "too close" in de laatste melding, en komt dus nooit aan de beurt. Daarna maakt `kogel_reden` er "no clean spot for a shoulder ball on this upper arm (arm touches the body or is short)" van. Rechts op dezelfde avatar strandt elke plek op "too close", en daar lukt de kleinere kogel wel: 8,0 mm (`cj-maat Right shoulder`, G-voor-log en G-na-log).
Waarom plek 1 links geen snede geeft: niet uitgezocht (GOK: de verdikte kleding, 4 stukken van 0,76 mm volgens de melding).
Correctie C (`schouder-c.patch`, bovenop `schouder.patch`): strandde een plek van deze schouder op "too close", dan ook de kleinere kogels proberen. Raakt alleen een schouder die al mislukte, dus bestaande verbindingen veranderen niet. Proef G met deze correctie (plus logregels) staat in de rij.

**G nek.** Alle 6 plekken worden gesneden, maar de beweegproef geeft "±0° (blocked)". Pro meldt daarbij "Hair or clothing that touches the body here was cut at the same height". Elke plek wordt teruggedraaid (`geblokkeerd=True`), en de lijst zegt "no room for a ball joint that can move here (it would be blocked); place it by hand". De melding klopt dus met het log: haar of kleraag zit vast aan de hals. Geen codewijziging voorgesteld. Een duidelijkere zin ("blocked by hair or clothing that touches the neck") vraagt ook een wijziging in `redenen.leesbaar`; dat laat ik aan Codex.

**E rechterschouder.** Zie hierboven: in deze run gewoon geplaatst. Herhaling E2 met logregels staat in de rij.

## D voor en na, en toets_kit (GEZIEN)

| Figuur | voor (pro.zip) | na (pro.zip + patch + logregels) | referentie |
|---|---|---|---|
| D | 9 / 10, niets overgeslagen (`D-voor.json`) | 9 / 10, niets overgeslagen (`D-na.json`) | 9/10 |
| E | 8 / 9, Right shoulder (joint outside the mesh) (`E-voor.json`, 17 dec) | 9 / 10, niets overgeslagen (`E-na.json`) | 8/9 |
| G | 7 / 8, nek en linkerschouder (`G-voor.json`, 17 dec) | 7 / 8, zelfde meldingen (`G-na.json`) | 7/8 |

`groei/toets_kit.py` op de na-rapporten: D en G "aantallen, typen en uitval conform referentie". E wijkt af (9/10 in plaats van 8/9), zie de verklaring hierboven. Let op: `toets_kit.py` crasht op `"overgeslagen": null` (D en E na, niets overgeslagen) in `gewrichten.py` regel 45. Ik heb het bestand van Codex niet aangepast; voor de toets heb ik null als lege tekst meegegeven in een kopie in mijn kladmap.

VRoid zonder valse waarschuwing: D voor en na gelijk, en geen "No matching bone recognized" bij D, E en G.

## B: riddermelding (GEZIEN, `uitslag/ridder-diag-log.txt`, `ridder-B.json`)

Log per poging (1.2.30 plus logregels, `ridder-diag-log.txt`): bij elke schouder 30 pogingen (10 plekken, met de kogel van Auto, 3,5 mm en 3,0 mm). 28 stranden op "too close to another joint, keep 26 tot 28 mm apart". 2 worden wel gesneden (plek 9 met 3,5 en 3,0 mm), maar teruggedraaid met "only a tiny ball fits here". Op dat moment staan alleen de twee ellebogen (scharnieren); nek en knieën zijn er niet, de heupen komen later. "Too close" komt dus van het scharnier op hetzelfde deel, de elleboog (`afstand.te_dicht_kogel`). De bovenarm is 37 mm (kop 33,3/0,9/195,4 naar elleboog 65,1/1,5/176,5 mm).
De getoonde reden klopt dus met het log, maar noemt de elleboog niet. Correctie B (`schouder-b.patch`, bovenop A en C): alleen als er nog geen andere kogel staat, wordt het "too close to the elbow: on this 37 mm bone a ball joint needs 26 mm from the elbow, place it by hand or give the elbow a smaller range". In elk ander geval blijft de oude melding. `geen_ruimte` is niet aangeraakt, dus `e2e/toetsen_rig.py` blijft gelden.
Proef (`ridder-B.json`, 1.2.30 plus A, C en B): dezelfde 4 gewrichten en 5 delen, en de nieuwe zin bij beide schouders.

Knieën en nek van de ridder ("joint outside the mesh"): in het log staat de kop van het kniebot op z = -212 mm en die van het nekbot op z = 4509 mm, bij een figuur van 0 tot 240 mm (GEZIEN). De pose van de Rigify-rig klopt niet meer na het schalen door onze lader (`figuur_laden.py`, `transform_apply` op de rig; GOK over het mechanisme). Dat is de proefopstelling, niet wat een koper krijgt. Geen correctie in Pro.

## Correctie C getest op G: geen winst, ingetrokken (GEZIEN, `uitslag/G-c.json`, `G-c-log.txt`)

Met C probeert G links nu wel een kleinere kogel (8,0 mm). Plek 1 geeft dan "too thin here for a ball joint", plek 3 "nothing was cut". Daarna stopt de lus (geen "too close" meer), en de uitslag blijft 7 gewrichten, 8 delen en dezelfde meldingen. C brengt de linkerschouder dus niet terug en verandert niets aan de uitslag. Ik trek C in: het bestand staat als `uitslag/schouder-c-afgewezen.patch` alleen als bewijs. `schouder-b.patch` past ook zonder C op main plus A (`git apply --check` met A en B: schoon).
Wat de linkerschouder van G wel tegenhoudt: plek 1 op het bot geeft geen snede en geen reden (`melding=None`), en met een kleinere kogel "too thin". GOK: de 4 stukken verdikte kleding (0,76 mm) aan de schouder. Volgende proef (niet gedaan): G met Thin clothing op "Leave it out", zoals de melding zelf aanraadt.

## Samenvatting voor Codex

- A: tekst "No matching bone recognized; this part stays attached, place it by hand". Cat Pilot meldt beide schouders, verder gelijk (5/6, export 6 STL van 1 stuk). Geen valse melding bij Mixamo, MMD (300 mm, 9/10) en VRoid D, E, G. D 9/10 en G 7/8 gelijk aan de referentie. E 9/10 in twee nieuwe runs tegen 8/9 op 17 dec (niet te herhalen).
- C: E rechts is niet te herhalen (2 van 2 runs geplaatst). G links: oorzaak in het log gevonden (lege reden op plek 1 blokkeert de kleinere kogel), maar de kleinere kogel helpt niet; C ingetrokken. G nek: alle plekken geblokkeerd door haar of kleding, de melding klopt.
- B: `schouder-b.patch` noemt bij de ridder de elleboog en de botlengte. Getest: zelfde 4/5, nieuwe zin.
- Te keuren: zichtbare melding (`cat-na-log.txt`, `ridder-B-log.txt`), delen (STL lokaal in `dortus-lokaal/pro-schouder/cat/stl/`). Er staat geen slicer op deze machine, dus slicer zonder hints kan ik niet zelf laten doen.

## Vervolg Codex (avond 18 dec)

**E2 tegen E-na, vijf punten** (`uitslag/E2.json`, `E2-log.txt`; `toets_e2.py`: geen afwijkende velden of loggroepen, exit 0, `uitslag/toetsen-e2-gc.txt`)
1. ZIP: beide runs dezelfde `pro-eg-diag.zip` (sha256 begint met b32e994e205a327c, bestand van 13:14 lokaal, niet gewijzigd). GEZIEN.
2. Invoer: dezelfde `AvatarSample_E.vrm` (sha256 aea824cc43a95dd0), zelfde `bouw.py`, 30 cm. Watertight in beide 571.908 vlakken, voxel 0,51 mm. GEZIEN.
3. Punt: kop `J_Bip_R_UpperArm` (20.11, -0.88, 236.84) mm in beide. GEZIEN.
4. Kandidaat: `deel_met` gaf in beide `Body_gesloten_A_A_A_A_A_A`; de reeks pogingen (8 keer "too close", dan 10,0 mm geplaatst) is regel voor regel gelijk. GEZIEN.
5. Uitkomst: beide 9 gewrichten, 10 delen, niets overgeslagen. GEZIEN.
Ontbreekt: van E-voor (17 dec) zijn er geen logregels per poging, dus punt en kandidaat van de mislukte run zijn onbekend. Niet gelogd in E-na en E2: een vingerafdruk van de rompmesh op het moment van `deel_met`, het gevonden vlak, de normaal en de afstand (alleen gelogd bij "outside"). Eén gelijke herhaling sluit wisseling niet uit: twee gelijke runs zeggen niets over hoe vaak het misgaat.

**Gc** (`uitslag/G-c.json`, `G-c-log.txt`; Gc liep van 16:58 tot 17:38 UTC met mijn keten (ridderB van 16:43 tot 16:57 UTC, exit 0), vóór de regel dat alleen de hoofdchat Blender start): `toets_gc.py` faalt met "Verwacht acht gewrichten en alleen de nek gemeld" (exit 1). Gc gaf 7 gewrichten, 8 delen, 8 STL, nek en linkerschouder gemeld, gelijk aan G-na. De zeven bestaande verbindingen bleven, de nek wordt gemeld, geen los stuk volgens het rapport (`open`, `fouten`, `vast`, `verlies` leeg). Volgens de stopregel geen vervolg op Gc; keuren heeft geen zin zonder nieuw gewricht.

**Niet gedaan, wacht op de hoofdchat (alleen de hoofdchat start nog Blender voor Pro):** `toets_deel_met.py` op Blender 5.3, en de ridder (knie en nek) met de juiste schaal en pose. Mijn keten draait niet meer; geen wachtlussen.

## Codevergelijking E2 tegen main f487ca8de (19 dec, zonder Blender)

**1. Bestanden.** E2 draaide met `pro-eg-diag.zip` (= `pro.zip` van be7d24276a met alleen `betaald/rig.py` en `kern/botten.py` vervangen). Elk .py- en .toml-bestand van de zip vergeleken met `git archive f487ca8de` (GEZIEN):
- `gesloten.py`: gelijk, byte voor byte. `SCHIL_VOXELS = 2.0` op regel 171 in beide, gebruikt op regel 238 (`schil_erbij(..., SCHIL_VOXELS * voxel)`). `MAX_VOXELS = 600` en `MAX_VLAKKEN_EXACT = 120_000` dus ook gelijk.
- `__init__.py`: verschilt in 17 regels (zip regel 23 tot 39). Dat is precies de Pro-registratie die `e2e/maak_zip.sh` regel 26 achter `__init__.py` plakt (`cat e2e/betaald/init_betaald.py`); het stuk staat letterlijk in `e2e/betaald/init_betaald.py` op main. Verder gelijk.
- `blender_manifest.toml`: alleen `name = "Click Joints Pro"` tegen `"Click Joints"` (maak_zip.sh regel 29).
- `betaald/rig.py`: `pro.zip` is gelijk aan main; de zip heeft daarbovenop patch A (2 regels) en de logregels (`diag-log.patch`), 20 regels.
- `kern/botten.py`: alleen patch A. Alle andere bestanden (`betaald/__init__.py`, `glad.py`, `naden.py`, `dun.py`, de rest) gelijk.
Gevolg: het vlakaantal na Make watertight (E2 571.908, Codex 581.746) komt niet uit de add-on-code; Make watertight is `gesloten.py`, gelijk. Patch A en de logregels raken alleen de lijst en het log in "Figure from rig", na het sluiten. E2 liep op Blender 5.3.0 Windows (`blender_serie.sh` regel 20, `keten.sh` regel 4). Wat er dan wel verschilt (Blender- of OpenVDB-build, VRM-importer, invoer) weet ik niet: GOK. De versie van Blender en de importer stonden niet in het E2-log.

**2. Gevulde delen en holtes bij echte invoer.** Bij elke invoer met meer dan één mesh (E, G, D: lichaam plus kleren) en bij Make watertight gaat `deel_met` niet over de invoer zelf maar over de voxel-remesh daarvan (`rig.py` regel 1085, `dichte_kopie`; daarna `mesh = kopie`). Die remesh (`gesloten.py` `_remesh`, modifier REMESH, mode VOXEL) bepaalt binnen en buiten niet met de normalen. Blender `mesh_remesh_voxel.cc`, `remesh_voxel_level_set_create`, roept `openvdb::tools::meshToLevelSet` aan zonder binnentest. OpenVDB `MeshToVolume.h`: "is independent of mesh surface normals"; zonder `interiorTest` bepaalt `traceExteriorBoundaries` het teken door vanaf buiten te vullen. Gelezen met curl in de bronnen van projects.blender.org en de OpenVDB-repo, main, 19 dec. Een binnenschil die geheel ingesloten is, wordt dus binnen. Hij valt weg, wat de oriëntatie ook is. De oriëntatie van binnenvlakken uit de invoer blijft dus NIET behouden, en dat doet er ook niet toe: de uitvoer krijgt de vlakvolgorde van `volumeToMesh` (in `remesh_voxel_volume_to_mesh` omgedraaid: quad 0,3,2,1 en tri 2,1,0), één doorlopende oriëntatie. De holteproef (`toets_holte.py`) beschrijft dus een invoer die `deel_met` na het sluiten niet ziet: een echte holte bestaat na de remesh niet meer. Eén voorbehoud: met één open mesh zonder sluiten, of één al dichte mesh (`len(mee) == 1` en geen `cj_voxel`), gaat `deel_met` wel over de invoer zelf. Dan geldt de holteproef wel. Voor E en G niet van toepassing, die zijn samengevoegd (log: `Body_gesloten`). Of de remesh van E zelf overlappende schillen geeft die naast elkaar liggen (de prisma's uit `toets_randnormaal.py`), heb ik niet gezien: dat kan alleen in Blender.

**3. Negatieve determinant bij `deel_met`.** `binnen()` (`rig.py` regel 224 tot 237) zet de punten om met `mw @ v.co` en houdt de vlakvolgorde. Bij `matrix_world` met negatieve determinant draaien dan de normalen om, en het antwoord binnen of buiten ook. Kan het na het sluiten? Ja, onder één voorwaarde: `dichte_kopie` zet `kopie.matrix_world = naar = echte_matrix(delen[0])` (`gesloten.py`, slot van `dichte_kopie`). De remesh rekent in eigen coördinaten, dus heeft het eerste deel van de figuur een negatieve schaal, dan heeft de dichte kopie die ook. Dan geeft `deel_met` op regel 1159 het omgekeerde antwoord, tot de eerste snede. Na de snede niet meer: `gewricht.py` regel 329 tot 339 bakt `echte_matrix(bron)` in de mesh, keert bij `gespiegeld(bron)` de vlakken om (`bmesh.ops.reverse_faces`), en `bak()` (regel 103) maakt nieuwe objecten zonder matrix. Elk gesneden deel heeft dus determinant +1 (GOK: een latere `matrix_world` van Exploded view; volgens `uit_elkaar.echte_matrix` gebruikt die alleen delta's). Voor E en G heb ik niet gezien dat het eerste deel een negatieve schaal heeft: dat staat niet in de logs. Een kopie van `gespiegeld(ob)` in `binnen()` (zoals `toets_spiegelschaal.py` doet) zou het afvangen; geen patch, want niet gevraagd en niet bewezen voor E.

**4. Patch B2** (`schouder-b2.patch`, op main plus `schouder.patch`; vervangt `schouder-b.patch`). Oude B noemde de buur als er geen kogel stond, zonder te zien welk scharnier "too close" gaf. Nieuw: `veroorzaker()` wijst elk scharnier op het deel (precies de scharnieren met bekende reik die `afstand.te_dicht_kogel` toetst, via `afstand.scharnieren(doel)`) toe aan het dichtstbijzijnde scharnier uit de rig. Dat moet binnen de botlengte liggen, en het tweede gewricht minstens twee keer zo ver. `dicht_bij_buur()` noemt "the elbow" of "the knee" alleen als er geen andere kogel is en alle scharnieren op het deel bij de buur van dezelfde kant horen. Anders blijft de neutrale melding "too close to another joint, keep N mm apart". `toets_b2.py` (zuiver Python, haalt de functies met ast uit rig.py): 13 van 13 goed, exit 0 (GEZIEN). Neutraal bij: ontbrekende knie (geen scharnier, of alleen de andere knie), ander scharnier (linkerknie of rechterelleboog op het deel), elleboog en knie samen, twijfel tussen twee gewrichten, ver weg, al een kogel, andere melding, nek. Specifiek bij: bekende linkerelleboog, bekende rechterknie, twee snijpunten van dezelfde elleboog. Gecontroleerd: `schouder.patch` plus `schouder-b2.patch` passen op f487ca8de (git apply), syntax goed, kern-tests 12 goed en 3 overgeslagen. Niet in Blender gedraaid (geen Blender voor mij); de ridder met B2 kan alleen de hoofdchat draaien. B blijft alleen diagnose voor Knight0, geen vrijgave.
