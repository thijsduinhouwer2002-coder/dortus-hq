# Regisseur 43: Short Click Joints Pro "van rig naar printbaar figuur in één knop" (issue #628, staand 1080x1920, zonder stem)

Stand ma 30 nov 2026 ±11:05 NL.
- `rig43.py`: echte opname, motor van regisseur-38/mixamo.py. Vóór de opname bouwt `maak_figuur()` de robot van de studio (eigen werk) met een rig in de namen van Blenders eigen Human (Meta-Rig) / Rigify (`thigh.L`, `shin.L`, `upper_arm.L`, `forearm.L`, `spine.004`), huid met gewichten, opgeslagen als `~/Documents/robot/robot.blend` (Export schrijft dan naast het bestand in `click_joints/`).
- In beeld met de echte muis en toetsen: botnamen, muis wijst `upper_arm.L` en `shin.L` aan, klik op de figuur, Figure from rig, wiel naar de lijst "9 joints" en terug, heup naar het midden en dichtbij, Exploded view, draaien, wiel naar Export STL en klik, File > Import > STL, in de bestandskiezer T en N (zijkanten in), dubbelklik op `click_joints`, de hand langs de 10 STL-bestanden, Esc.
- `stil43.py`: vaste tijdlijn, 7 stappen. `montage43.py`: kaarten, uitsnede van de lijst gewrichten en van de lijst STL-bestanden (`film.json` `lijst_inzet`, `kiezer_inzet`), 0,5 s eerste beeld vooraf, 2,5 s eindbeeld Pro (#513), muziek Mixkit 623.
- Workflow `.github/workflows/regisseur-43.yml` (alleen met de hand), release `regisseur-43`.

## Proef 1 tot 3 (lokaal, Blender 5.3.0 onder Xvfb, Pro-zip van main 30 nov, GEZIEN)
- Proef 1: alles raak, maar de melding van Export ("10 STL files in ...") verscheen niet in de statusbalk. Daarom nu de bestandskiezer als bewijs.
- Proef 2: bestandskiezer kapt de namen af bij 1080 breed ("click_joi..."), OCR vond de map niet. Nu T en N in de kiezer.
- Proef 3 (= r1): vangnet leeg. 816 beelden opname, Figure from rig 9 gewrichten (2 scharnieren uit de rig, 2 gespiegeld, 5 kogels als preset), 19 delen, Export 10 STL-bestanden (`film-r1.json`). Film 30,6 s, 918 beelden, 0 tijdstempels buiten 1/30 s, geluid GOED (-13,5 dB, piek -2,1 dB). `strook-r1.jpg`.
- Eerlijk: het pad in de kiezer is `/root/Documents/robot/` (lokaal als root opgenomen). Op de runner wordt dat `/home/runner/...`.

## Keuring
- Daan ja 8 (#640, 30 nov ±11:35). Kan: het pad `/root/Documents/robot/` in de kiezer leest als een server; bij een volgende opname `CJ_FIGMAP` onder een gewone gebruikersmap (bijvoorbeeld `/home/<naam>/Documents/robot`).
