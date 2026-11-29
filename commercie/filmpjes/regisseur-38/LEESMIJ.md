# Regisseur 38: Short Click Joints Pro "Mixamo-rig naar printbare actiefiguur" (issue #543, staand 1080x1920, zonder stem)

Stand zo 29 nov 2026 ±17:10 NL.
- `mixamo.py`: echte opname, motor van regisseur-34/pro_stl.py. Vóór de opname bouwt `maak_fbx()` de robot van de studio (eigen werk, rig met `mixamorig:`-namen) en schrijft hem als `/tmp/fig/robot.fbx`, met `scene.blend` ernaast zodat de bestandskiezer daar opent. In beeld: File > Import > FBX met de muis (opname begint als de kiezer open is), dubbelklik op robot.fbx, botnamen in beeld, klik op de figuur, Figure from rig, muis langs de lijst, Exploded view, inzoomen op de heup.
- `stil38.py`: vaste tijdlijn, 7 kaarten. `montage38.py`: kaarten bovenin, 2,5 s eindbeeld Pro van de Beeldmaker (#513) erachter, muziek Mixkit 623.
- Workflow `.github/workflows/regisseur-38.yml`, release `regisseur-38` (ook `scherm-ruw.ts`, `muis.txt`, `tijden.json`, zodat de montage los opnieuw kan).

## Proef 1 (run 46278250605, GEZIEN)
- 24,3 s, 0 tijdstempels buiten 1/30 s, geluid_check GOED (-13,4 dB, piek -1,5 dB). `strook-proef1.jpg`.
- Vangnet: `menu File` (tesseract leest "File" als "fi") en dus `import` (via script). Niet aanbieden.
- **Figure from rig gaf op de FBX maar 4 scharnieren en geen kogels**: zonder Limit Rotation (zit niet in een FBX) krijgen elleboog en knie 0–135° en past de kogel van schouder en heup er niet naast. Een echte Mixamo-FBX heeft dat ook. Gemeld aan Bram: #549. Kaarten 4 ("A joint at every shoulder, elbow, hip and knee") en 6 ("Ball joints and hinges") kloppen nu dus NIET; pas aan op wat Pro na #549 echt geeft.
- Verder: robot te klein (afstand nu 1,45 x hoogte), inzoomen kwam in het been (nu 70 mm op 300 px), de lijst met gewrichten stond niet in beeld (OCR "4 joints" niet gevonden; nakijken waar de lijst staat als het actieve deel gekozen is).

## Volgende run
1. Wacht op #549 (Bram). Draai dan de workflow met die zip (main of zijn tak) en kijk of er kogels in schouder en heup komen.
2. Kaarten 4 en 6 gelijk aan de echte regels uit `film.json`. Eerste beeld door de blinde test (set als `organisatie/blindtest/sets/click-joints-pro-short-stl-film.json`), keuring Daan, wachtrij met Related video 4-3l3MZZWPc.
