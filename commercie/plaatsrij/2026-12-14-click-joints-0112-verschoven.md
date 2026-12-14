STATUS: GEKEURD (code en toets, keuring producten/blender-gewrichten/keuring/2026-12-14-verschoven-straal.md, akkoord ja). Uitbrengen pas als de e2e-workflow op deze commit groen is (moet-punt M1, zie Testen). M1 en M2: groen in run 49265620444, zie "Uitslag e2e"; uitgebracht als 0.1.12 (tag `click-joints-v0.1.12`).

# Click Joints 0.1.12: Place joint gaf "Too thin" op een gewone cilinder naast de oorsprong

Webpagina's lees je met `curl` in Bash, nooit met WebFetch.

**Waarom (geld):** een nieuwe gebruiker die het eerst op een simpele vorm probeert (Add > Mesh > Cylinder, ergens in de scene) kreeg in 0.1.11 bijna altijd rood "Too thin here for a ball joint", hoe dik de cilinder ook was. Dat is de eerste klik van een proefgebruiker. Of dit de 1003 gratis downloads (GEZIEN, `meters/stand.md`, Blender Extensions) tegen 6 Pro-verkopen (opgave hoofdchat) verklaart: GOK, niet gemeten.

## De fout (GEZIEN 14 dec, lokaal Blender 4.2.23 en 5.3.0, gratis 0.1.11 en Pro uit main)
- Staaf van 5 mm straal, kogel 5 mm: op de oorsprong Good fit (wand 1,63 mm); 30 mm opzij langs Y, schuin verschoven (12,5; 30; -7) en met verschoven meshdata: rood, wand -1 ("the joint sticks out of the mesh"). 30 mm langs Z (langs de as van de staaf, haaks erop geen rij punten in het stralenvlak) ging goed.
- Standaardcilinder van Blender (32 punten, straal 6 mm, rechtop, Auto aan): op de oorsprong Good fit, op 6 van 6 andere plekken (30 mm tot 112 mm van de oorsprong) rood.
- Pro: Place joint met kogel heeft dezelfde fout (zelfde `passing.py`); het scharnier (Pin, `plaats_scharnier`) niet.
- AvatarSample_D (VRoid, 0,3 m): verschuiven met 30, 20 en 10 mm veranderde niets aan de uitslag op 7 botten. Een gesculpt model met schuine vlakken raakt de fout zelden; het is geen fout voor "elk model buiten de oorsprong". Wel opvallend en los hiervan: op AvatarSample_D geeft gratis Place joint met de cursor midden op het bovenbeen, onderbeen en de bovenarm rood (de bolnaad wordt 43 mm breed omdat de stralen ook rok of ander been raken); dat is een eigen taak, niet deze fix.

## Oorzaak
`BVHTree.ray_cast` mist een straal die precies over een rand tussen twee driehoeken loopt. De passingmeting (`passing.trechter_wand`, 48 stralen per ring) stuurt stralen in vlakken door de as; bij een cilinder ligt een rij punten precies in zo'n vlak. Op de oorsprong zijn die coördinaten exact 0 en raakt de straal; 30 mm verder geeft afronding een gaatje en mist hij. Eén gemiste straal maakte van de hele passing "sticks out", dus rood en niet snijden.

## De reparatie (in de kern, geldt voor gratis, eigen zip en Pro)
- `click_joints/passing.py`: nieuwe `straal(bvh, oorsprong, richting)`; mist een straal, dan nog eens met de richting 0,1 en 1 mrad gedraaid (vier kanten). Alle vier stralen in `passing.py` (smalste breedte, grootste straal, wand, trechterwand) gaan erdoor. Op 50 mm is het verschil hooguit 0,05 mm; de wanden op de oorsprong blijven precies gelijk (1,631 en 2,009 mm voor en na).
- `click_joints/cursor_lid.py`: `_straal` gebruikt dezelfde functie.
- Toets: `e2e/toetsen_verschoven.py`, aangeroepen in `e2e/test_achtergrond.py` (stap 4a): staaf op 5 plekken en de standaardcilinder op 3 plekken. Met de 0.1.11-kern 8 FOUT (5.3.0, log `producten/blender-gewrichten/keuring/2026-12-14-verschoven-0111-5.3.log`; zonder cilinder ook 6 FOUT op 4.2.23), met de fix 0 FOUT (log `...-verschoven-fix-5.3.log`; zonder cilinder 0 FOUT op 4.2.23).

## Testen (GEZIEN, lokaal op Windows, deze werkboom)
- `test_achtergrond.py` gratis, 4.2.23: 520 OK, 0 FOUT, afgebroken door geheugentekort van de machine bij "SPELING exact zelf uit" (niet tot het eind).
- `test_achtergrond.py` gratis, 5.3.0: 727 OK, 0 FOUT, afgebroken door geheugentekort in de laatste toets (toetsen_huid, robot l-knee).
- `test_direct.py` (eigen zip), `test_betaald.py` (Pro) en `test_achtergrond.py` met de Pro-zip: lokaal niet gedraaid (geheugen).
- Daarom moet-punt M1: de workflow `blender-gewrichten-e2e.yml` start vanzelf bij de push en draait gratis, Pro en direct op 4.2.23, 5.2.3 en 5.3.0. Pas uitbrengen als die run groen is; run-nummer hieronder.

## Uitslag e2e (M1 en M2, GEZIEN 14 dec met `organisatie/controle/actions.py 49265620444`)
Run 49265620444 (`blender-gewrichten-e2e.yml`, push, commit fe0b1615; na fe0b1615 is er niets in `producten/blender-gewrichten` veranderd tot de uitgave-commit). Elke suite stopt met code 1 bij één FOUT, dus "OK" = tot het eind gelopen met 0 FOUT. Het aantal OK-regels per suite staat alleen in het joblog, dat zonder sleutel niet te lezen is; niet gezien.

| Suite (stap in de job) | 4.2.23 | 5.2.3 | 5.3.0 |
|---|---|---|---|
| `test_achtergrond.py` gratis, met `toetsen_verschoven.py` (stap 7) | OK | OK | OK |
| `toets_zips.py`, `kern/tests`, `test_betaald.py` Pro (stap 9) | OK | OK | OK |
| `toets_direct_zip.py`, `test_direct.py` eigen zip (stap 10) | OK | OK | OK |
| `test_achtergrond.py` op de Pro-zip, geen terugval (stap 11) | OK | OK | OK |
| Overige toetsen en schermen (stappen 12 tot 25) | OK | OK | OK |

De run als geheel staat op "failure" door één job buiten de toetsen: `beeldbericht` (stap "Beeldbericht aan Bram", door de omvang van `berichten/bram.md`), geen add-on-toets.
Na de versiewissel (alleen `blender_manifest.toml` naar 0.1.12 en de hash daarvan in `toets_zips.py`): eigen zip lokaal `toets_direct_zip.py` 0 FOUT en `test_direct.py` 0 FOUT op Blender 4.2.23 en 5.2.5, beide zips `extension validate` goed (5.2.5); de gratis zip gelijk aan alle 21 hashes in GEKEURD.
- Lokaal gebruikt: `toetsen_teksten.py` en `toetsen_reis_vroid.py` gebruiken `ctypes.CDLL(None)`, dat werkt niet op Windows; de lokale runs gingen via een starter in de scratchpad die dat op ucrtbase zet (toetsen zelf ongewijzigd).

## Wat nodig is voor 0.1.12 (niet gedaan: niets uitgebracht)
1. `click_joints/blender_manifest.toml`: version 0.1.12.
2. `CHANGELOG.md`, bovenaan:
   ```
   ## 0.1.12 (<datum>)

   ### Fixed
   - Place joint said "Too thin" on a plain cylinder or rod that was not at the centre of the scene, even when it was thick enough. It now gives the same fit as at the centre.
   ```
3. Extensions: tag `click-joints-v0.1.12` pushen (workflow `click-joints-uitgave.yml`), daarna met `curl` de versie op extensions.blender.org nakijken.
4. Eigen gratis zip (direct-zip met teller en feedbackknop): opnieuw bouwen met `bash e2e/maak_zip.sh direct` uit dezelfde commit, `e2e/toets_direct_zip.py` en `e2e/test_direct.py` draaien, dan dortus.com/click-joints/click-joints-free.zip vervangen (repo dortus-site), daarna itch `click-joints` en Gumroad `click-joints-free` (hoofdchat), sha256 nakijken.
5. Pro: de volgende Pro-versie (na 1.2.28) neemt de fix vanzelf mee, want de Pro-zip bevat de kern. Opnemen in de changelog van Pro met dezelfde regel; Superhive, Gumroad Pro en de andere winkels via de gewone Pro-uitgave.
