# Assemble clip (issue #722), di 1 dec 2026

Gemaakt met Click Cuts 1.1.14 (tak `claude/click-cuts-1.1.14`, commit 2705c97) in Blender 4.2.23: model splitsen, knop Assemble clip, verder niets aangepast aan camera, beelden of formaat. Alleen het uiterlijk is van ons (Workbench, kleur per stuk, achtergrond Nacht `#1D1426`), via `e2e/scherm_clip.py`.

- `click-cuts-assemble-clip-9x16.mp4`: Suzanne (Blender, vrij te gebruiken) in 8 stukken, 1080 x 1920, 24 fps, 67 beelden = 2,8 s (GEZIEN, ffprobe). De stukken vliegen in lijmvolgorde op hun plek, daarna schuift de camera in. Bovenin en onderin is ruimte voor tekst. Materiaal voor de Regisseur.
- `suzanne-1.jpg`, `suzanne-midden.jpg`, `suzanne-eind.jpg` en `suzanne-1-midden-eind.png`: beeld 1, 34 en 67 (540 x 960).
- `testblok-1-midden-eind.png`: het testblok uit de test (340 x 300 x 100 mm, 4 stukken op een A1 mini), beeld 1, 34 en 67.

Tests in 4.2.23 en 5.3.0 (GEZIEN, lokaal): op het laatste beeld staat elk stuk op 0,000000 mm van zijn plek, op elk beeld zitten alle hoeken in de camera, en export op beeld 1 en 34 (met en zonder Lay parts flat) geeft dezelfde STL-driehoeken als export zonder clip.
- `paneel-stap4-5.3.0.jpg`: het paneel in Blender 5.3.0 (e2e 46583907769, tak schermen): knop Assemble clip onder Exploded view.
