# Keuring Click Joints Pro 1.2.31 (kandidaat), 25 december 2026, keurder A

Wat ik keurde: `click_joints_pro-1.2.31-kandidaat.zip` (sha256 begint met 79f094a2), broncode commit fd2fc0a86, naast de verkochte 1.2.30. Alles is gemeten op de computer. Er is niets geprint.

Akkoord: nee

Twee moet-punten, allebei slechter dan de verkochte 1.2.30. M1 is de zwaarste: bij Soldier snijdt Figure from rig de bovenkant van het hoofd af. De hoofdreparatie (tweede gewricht op de aangeklikte plek) werkt wel, en bij de andere figuren is de kandidaat gelijk of beter.

## Deel A: doet het wat beloofd is?

| # | Bevinding | Feit of vermoeden | Zekerheid | Bewijs, en wat het zou weerleggen |
|---|---|---|---|---|
| 1 | Een tweede gewricht komt op de aangeklikte plek. | Feit | hoog | Echt venster (Xvfb), `INVOKE_DEFAULT`, Blender 5.3.1 en 4.5.9. Place hinge, Place joint, Elbow, Knee, Ankle, Shoulder, Neck en Hip op een deel dat 20,4 tot 150,5 mm verschoven in beeld stond: fout hoogstens 0,01 mm. 1.2.30 zat er in dezelfde proef 20,4 tot 21,8 mm naast. |
| 2 | Ook het derde gewricht, een deel A van de tweede snede, een schuin geplaatste staaf, Bend 20 tot 90 met View direction, herhalen van de laatste handeling (`ed.undo_redo`) en een zelf verschoven deel B gaan goed. | Feit | hoog | Fout 0,0 mm, op 5.3.1. De cursor blijft staan. Logs: `beeld31`, `beeld45`, `kijk2n`, `kijk4n`. |
| 2b | **Figure from rig haalt bij Soldier de bovenkant van het hoofd weg.** 1.2.30 laat het hoofd heel. | Feit | hoog | Zie M1. Plaatje: `/tmp/keurA/soldier.png`. |
| 3 | **Place joint en Shoulder weigeren vaak een gewone lange, gladde staaf of kegel. 1.2.30 maakt ze allemaal.** | Feit | hoog | Zie M2. Kogel op 5.3.1: 28 van 80 cilinders en 27 van 80 kegels geweigerd, met 1.2.30 0 van 160. Alle weigeringen op lengtes van 300 en 400 mm. Op 4.2.23 en 4.5.9 hetzelfde bij cilinders van 200 en 300 mm: 17 van 39 en 16 van 40 geweigerd (kogel en Shoulder), met 1.2.30 0 van 40. |
| 4 | Punt 3 raakt gewone figuren niet of zelden. | Feit voor wat ik mat | midden | Balken 80 van 80 goed, gebogen lidvormen 160 van 160 goed, pop uit cilinders van 356 mm 60 van 60 en van 559 mm 60 van 60 goed. Bij geen van de Figure from rig-figuren staat deze reden bij de overgeslagen gewrichten. |
| 5 | Figure from rig levert dichte delen. | Feit | hoog | Tien figuren zelf gedraaid op 5.3.1 en de STL's nagemeten: Orion 7 gewrichten, Xbot 7, Mixamo-FBX 7, Michelle 7, readyplayer.me 5, VRoid fem 9, Soldier 4, Victoria 8, Samba 6, HairSample_Male 2. Alle STL's dicht, geen overlap in rust. Dicht zegt niet dat alles er nog aan zit, zie 2b. De dubbele randen die 1.2.30 in de STL's had, zijn weg. |
| 6 | Benen komen niet meer samen in een deel. | Feit | hoog | Elke losse shin en thigh ligt aan een kant van het midden. Michelle met 1.2.30: "left thigh" loopt van x -31,9 tot 31,9 en "right thigh" is 5 mm hoog. Met 1.2.31 worden beide heupen geweigerd en blijven 7 gewrichten over. |
| 7 | Orion, Robot, SampleB en cryptovoxels krijgen weer gewrichten. | Feit | hoog voor Orion, midden voor de rest | Orion zelf gedraaid: 7. De andere drie heb ik nagemeten op de uitvoer van de bouwer: 2, 3 en 4. Alle losse stukken in die delen zaten al los in het model. |
| 8 | **De soepeler regel voor losse stukken is te breken.** Verdwijnen kleine losse stukjes van het model in de snede, dan mag een even groot aantal echt losgesneden brokken blijven zitten. | Feit | hoog | Zie K1. Kunstmatig model met rig: Figure from rig leverde nieuwe losse brokken van 41,5 mm3 (proef 48) en 28,3 mm3 (proef 26), groen en zonder waarschuwing. 1.2.30 weigerde die twee. Grote brokken (514 en 760 mm3) kwamen er ook door, maar met de regel "a loose piece with no joint stayed inside this part". |
| 9 | Hetzelfde gat zit in Hinge, Knee en Shoulder, maar zat daar al in 1.2.30. | Feit | hoog | 18 proeven waarin 1.2.31 een los brok met groen licht gaf: 1.2.30 deed dat in alle 18 ook. Zonder losse stukjes in het model kwam er met deze knoppen in 1.2.31 geen los brok door. `los_stuk.py` zelf hield bij Place joint bijna alles tegen (2 kleine gevallen, 11 tot 15 mm3). |
| 10 | De elleboog van readyplayer.me buigt naar voren. | Feit | hoog | Eigen meting: botsing alleen nog aan het eind, 267 mm3. Bij 1.2.30 768 tot 1211 mm3 vanaf de helft. |
| 11 | Heupen van Victoria: belooft 0 tot 56 graden en botst al vanaf driekwart (21 tot 263 mm3). | Feit | hoog | In 1.2.30 precies hetzelfde, dus geen achteruitgang. |
| 12 | Geen verlies van gewrichten op figuren, behalve de terecht geweigerde heupen van Michelle. | Feit | hoog | Xbot 7 om 7, Mixamo 7 om 7, readyplayer.me 5 om 5, fem 9 om 9, Victoria 8 om 8, Samba 6 om 6, Soldier 4 tegen 3, maar met een kapot hoofd (M1) en de linkerelleboog van 135 naar 114 graden. De 1.2.30-uitvoer van Xbot, Mixamo, Michelle, readyplayer.me, fem en Samba komt van de bouwer, die van Victoria en Soldier maakte ik zelf. |
| 13 | Bestaande toetsen zijn niet versoepeld. | Feit | hoog | Alleen `toetsen_knie_eind.py` wijzigt een bestaande eis: met Manifold moest er een waarschuwing over verlies staan, nu mag die er juist niet staan. De maten van de delen worden nog steeds getoetst en kloppen. In `toetsen_rig.py` komen alleen eisen bij, de rest is nieuw. `toets_zips.py` wijkt niet af van main. |
| 14 | De toetsen vangen punt 3 niet. | Feit | hoog | De staaf in `toetsen_pro_in_beeld.py` is 200 mm. Een kogel op een staaf van 300 mm wordt nergens getoetst. |
| 15 | Vreemde handelingen (namen, schaal, spiegelen, lege mesh, verkeerde map) gaan netjes. | Feit | hoog | `vijand.py` op 5.3.1 en 4.2.23: geen crash, gelijke namen geven 4 bestanden, beeldje op schaal 0,002 is 123,9 mm met voet. |

## Moet (blokkeert akkoord)

**M1. Figure from rig snijdt bij Soldier de bovenkant van het hoofd af.** Feit, zekerheid hoog. Slechter dan de verkochte versie.

- Naspelen: `Soldier.glb` laden, rusthouding, schalen naar 300 mm hoog, Make watertight, Figure from rig, exporteren (ongeveer 22 minuten). Zelfde script voor beide versies: `/tmp/keurA/one.sh` met `reis.py`, optie `rust`. Daarna `/tmp/keurA/weg2.py`.
- Gemeten: van het model verdwijnt 17,9 cm3 tussen z 255 en 300 mm en x -16 tot 16 mm. De body is daarna 290 mm hoog in plaats van 300. Ook van de schouderstukken gaat een deel weg. In 1.2.30 is er bij het hoofd niets weg.
- 1.2.30 sloeg de rechterelleboog hier over met "the cut lost part of the model here". De kandidaat plaatst hem.
- De slotmelding van de knop noemt het niet: die zegt "4 joints" met alleen de overgeslagen gewrichten. Alleen op de twee onderarmen zelf staat "But the cut also changed the mesh away from the joint".
- Oorzaak (vermoeden, midden): de nieuwe volgorde van ellebooghoeken in `rig.py` (`op_voeten` en `schuin_voor`) kiest een stand waarvan de as langs het lijf loopt, en `verloren_stuk` laat die door. `verlies.py` ziet het verlies wel, maar valt terug op de oude snede.
- Dezelfde uitkomst staat al in de uitvoer van de bouwer (`/tmp/cj/uit/n6/Soldier`, ook 17,9 cm3 weg). Zijn verslag noemt het niet. Bij de negen andere figuren die ik draaide vond ik zo'n verlies ver van een gewricht niet.

**M2. Valse weigering op lange gladde vormen: "Part of the model would disappear with a cut here, so nothing was cut".** Feit, zekerheid hoog. Slechter dan de verkochte versie.

- Naspelen: lege scene, Add > Mesh > Cylinder, 64 zijden, straal 0,012 m, diepte 0,3 m. Cursor in het midden, as op 3D cursor, Place joint. 1.2.31 weigert na ongeveer 5 seconden. 1.2.30 plaatst binnen een halve seconde een goed gewricht. Op 15 plekken langs die staaf weigert 1.2.31 er 5, en 1.2.30 geen. Script: `/tmp/keurA/naspeel.py`.
- Oorzaak: `los_stuk.kwijt` in `click_joints/los_stuk.py`. Die neemt 4000 punten op de huid en eist dat elk punt binnen 0,1 mm van een deel ligt. Bij lange smalle vlakken meet hij 0,10 tot 0,16 mm op plekken ver van de snede, terwijl de delen compleet zijn. Drie zulke punten zijn genoeg voor een weigering.
- Gevolg: de koper krijgt een reden die niet waar is, en het verschuiven dat de melding aanraadt helpt niet altijd. Het model blijft heel, er komt dus geen slecht onderdeel uit.
- Gewicht: het raakt losse staven, kegels en vergelijkbare simpele lange vormen. Op figuren zag ik het niet. Wie vindt dat dit de uitgave niet mag ophouden, kan het bewust doorschuiven. Volgens de afgesproken grens is het een moet.

## Kan (mag later)

- **K1. Losse brokken bij een model met eigen losse stukjes** (punt 8 en 9). `rig.los_door_snede` en `scharnier.los_stuk` tellen alleen aantallen. `los_stuk.ruim` vergelijkt de stukken zelf en is veel moeilijker te breken. Geen moet: 1.2.30 gaf op zulke modellen met Figure from rig meestal helemaal geen gewricht, en op de vier echte figuren met losse stukken ging het goed. Naspelen: `/tmp/keurA/losrig.py`, proef 48 en 26.
- **K2.** Voeg een toets toe met een kogel op een staaf van 300 mm, op meer plekken.
- **K3.** De hele testronde op precies deze commit is nog niet gedraaid. Dat meldt de bouwer zelf ook. Doe dat voor het uitbrengen.
- **K4.** Hangt een koper deel B aan een ander object (parent), dan blijft het deel in beeld verschoven en telt die verschuiving als echt. Dat was in 1.2.30 ook zo.

## Niet gecontroleerd

- Of M1 ook bij andere figuren met armen opzij en losse uitrusting gebeurt. Ik zag het alleen bij Soldier.
- De echte knopweg in Blender 4.2: het venster start hier niet (libEGL ontbreekt). Op 4.2 alleen zonder venster getoetst.
- Echte muisklikken op de knoppen. Ik riep de knoppen aan met `INVOKE_DEFAULT`.
- AvatarSample_A, C, Vita, Seed en andere zware figuren.
- `test_betaald.py` gaf hier 1 fout: de Knight-toets liep vast. Waarschijnlijk omdat het Knight-bronmodel hier niet gemaakt kon worden: `gewrichten.json` ontbrak (vermoeden). In het log van de bouwer is die toets groen. `toetsen_benen_vast` en `toetsen_fouten` gaven bij mij 0 fouten op 5.3.1.
- Printen, passing en sterkte.
- Winkeltekst en handleiding heb ik alleen kort doorgelezen, niet regel voor regel getoetst.
