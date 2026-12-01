# Assemble clip (issue #722), di 1 dec 2026

Gemaakt met Click Cuts 1.1.14 (tak `claude/click-cuts-1.1.14`, commit 2705c97) in Blender 4.2.23: model splitsen, knop Assemble clip, verder niets aangepast aan camera, beelden of formaat. Alleen het uiterlijk is van ons (Workbench, kleur per stuk, achtergrond Nacht `#1D1426`), via `e2e/scherm_clip.py`.

- `click-cuts-assemble-clip-9x16.mp4`: Suzanne (Blender, vrij te gebruiken) in 8 stukken, 1080 x 1920, 24 fps, 67 beelden = 2,8 s (GEZIEN, ffprobe). De stukken vliegen in lijmvolgorde op hun plek, daarna schuift de camera in. Bovenin en onderin is ruimte voor tekst. Materiaal voor de Regisseur.
- `suzanne-1.jpg`, `suzanne-midden.jpg`, `suzanne-eind.jpg` en `suzanne-1-midden-eind.png`: beeld 1, 34 en 67 (540 x 960).
- `testblok-1-midden-eind.png`: het testblok uit de test (340 x 300 x 100 mm, 4 stukken op een A1 mini), beeld 1, 34 en 67.

Tests in 4.2.23 en 5.3.0 (GEZIEN, lokaal): op het laatste beeld staat elk stuk op 0,000000 mm van zijn plek, op elk beeld zitten alle hoeken in de camera, en export op beeld 1 en 34 (met en zonder Lay parts flat) geeft dezelfde STL-driehoeken als export zonder clip.
- `paneel-stap4-5.3.0.jpg`: het paneel in Blender 5.3.0 (e2e 46583907769, tak schermen): knop Assemble clip onder Exploded view.

## Langere clip, di 1 dec ±09:00 (tak `claude/click-cuts-1.1.14`, commit a2181c9)

Hoofdmanager vroeg 6 tot 10 s. De knop geeft nu elk stuk 1 s vlucht, 16 beelden tussen twee starts, start verder weg (1,0 x de afstand tot het midden in plaats van 0,6, Daans kan), daarna 2 s rust terwijl de camera inschuift. Hoe veel stukken ook: 6 tot 9,5 s. Zelfde werkwijze: Blender 4.2.23, knop Assemble clip, niets aangepast, alleen ons uiterlijk via `e2e/scherm_clip.py`.

- `click-cuts-assemble-clip-suzanne-7s-9x16.mp4`: Suzanne in 8 stukken, 1080 x 1920, 24 fps, 185 beelden = 7,7 s (GEZIEN, ffprobe). **Het beste materiaal voor een Short.**
- `click-cuts-assemble-clip-testblok-6s-9x16.mp4`: testblok in 4 stukken, 145 beelden = 6,0 s (GEZIEN, ffprobe).
- `suzanne-6s-1-midden-eind.jpg` en `testblok-6s-1-midden-eind.jpg`: beeld 1, midden en laatste.
- Tests: lokaal 4.2.23 en e2e 46600789580 groen in 4.2.23 en 5.3.0. Laatste beeld 0,000000 mm van de echte plek, alle hoeken op elk beeld in de camera, export op beeld 1 en 73 gelijk aan zonder clip.
- Het oude filmpje van 2,8 s (`click-cuts-assemble-clip-9x16.mp4`) blijft staan, maar zo ziet de knop er niet meer uit.
