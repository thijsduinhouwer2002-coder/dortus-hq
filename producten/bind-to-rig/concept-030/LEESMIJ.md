# Click Bind 0.3.0, concept (E11, 24 dec 2026)
Kopie van 0.2.4 met de snelle kern van E2 (`../proef-snelle-kern`) als standaardmethode. **Nog nooit in Blender gedraaid. Niet uitbrengen, niet noemen in teksten.** De grens staat vast in `GRENS.md`.

- `click_bind/snel.py` is de nieuwe kern (alleen numpy), `kern.py` roept hem aan. Lukt hij niet, dan draait de oude methode en staat de reden in het rapport. In het paneel: Method, Fast of Classic.
- Dezelfde aanroep (`kern.bind(objs, arm)`) en veiligheden als 0.2.4. Dubbele punten worden alleen voor het rekenen samengevoegd.
- `Keep left and right apart` en `Fine hands` gelden alleen voor Classic: bij Fast gaven ze niets of een scheurtje in rokken.

## Draaien
HP, Git Bash, geen andere Blender open: `/c/Users/thijs/Tools/blender/blender-5.3.0-windows-x64/5.3/python/bin/python.exe -B -X utf8 /c/Users/thijs/Projects/dortus-hq/producten/bind-to-rig/concept-030/draai_030.py --wacht`
Rooktest op 2 figuren in Blender 5.3 en 4.2, dan de 20 van M27 met een beeld per figuur, dan het oordeel. Uitvoer in `dortus-uitgaven/bindmeting-030/`.

Cloudproject, 98 figuren: `python3 -B draai_030.py --wolk <map producten/bind-to-rig/proef van tak ct-7f0jvz> --blender <blender 5.3> --modellen <map waar akj-lead/akj-lead.glb in staat> --tegelijk 3`
Draait alleen Automatic Weights (controle dat het hetzelfde figuur is) en 0.3.0, en legt die naast de uitslagen die daar al in `uitslag/` staan. Nageteld met 0.2.4: geeft precies 44 / 5 / 49 tegen Surface Heat en 45 bruikbaar.

Met Surface Heat op de HP: `../proef-surface-heat/proef.py --cb <deze map>`; dat programma staat nog niet op de HP.

Zonder Blender: `proef/test_nep.py` (veiligheden en randgevallen) en `proef/meet_nep.py afstel` (figuren met een nagedane Blender).

## Bevroren
do 24 dec 02:40, voor de eerste meting in Blender: vingerafdruk van `click_bind/` is `063ce8da2ed5df43017de9425619c59faa4693a6e44bdbb23e90df0743320547` (staat ook in elke uitslag). Na de eerste uitslag niets meer aan de kern veranderen.

## Buiten Blender gemeten (GEZIEN, zelfde code, nagedane Blender)
Foute punten: soldier 2,5, meshy 27,6, vroid-f 3,5, xbot 4,2, seed-san 3,0, tps-soldaat 6,3, robotexpressive 6,8, vroid-e 5,1, vroid-g 7,8, KayKit 0 tot 2,8%.
E2 schreef 39% (tps) en 24% (robot): grotendeels een fout in zijn lezer, die deze twee bestanden scheef neerzette. Goed neergezet gaf zijn kern 28 en 6,6%.
Eerlijk: de regel voor IK-doelen kwam uit tps-soldaat en het weglaten van de botstaarten is bevestigd op robotexpressive. Die twee zijn dus geen bewijs. VRoid E en G en KayKit Mage waren niet eerder gebruikt, maar lijken op figuren van de afstelhelft.
