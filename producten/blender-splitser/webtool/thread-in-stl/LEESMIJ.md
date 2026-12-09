# Schroefdraad in je eigen STL, dortus.com/tools/thread-in-stl/ (Webtool #1260, tak webtool-thread-in-stl van dortus)

Draaien (STL-uitkomsten worden opnieuw gemaakt, staan niet in de repo):
- `DORTUS=/pad/dortus MF=/pad/node_modules/manifold-3d/manifold.js OUT=/pad/uit node test.mjs` (npm i manifold-3d@3.5.4)
- `DORTUS=/pad/dortus node pagina.mjs` (Chromium op 1366 en 390, downloads in pagina/, beelden in kijken/)
- `python3 trimesh-check.py /pad/uit pagina`

Uitslag 9 dec 04:20 (GEZIEN): Node ALLES GOED (gatwand en pen binnen 0,05 mm van ISO grof plus speling, diepte op 0,01 mm, genus blind 0 en door 1, pen M8 in gat M8 met 0,2 speling: overlap 0 mm3 bij de beste stand, zonder speling 0,83 mm3); trimesh 7 van 7 plus 4 paginadownloads dicht en één deel; 0 console-fouten, geen zijscroll.
Keuring in de run: ja (keuring/2026-12-09-thread-in-stl.md), Moet geen.

Hoe: draad uit tools/thread/thread.js, plek en oppervlak uit tools/text/tekst.js (stralen onder een cirkel met 1,5 mm rand). Gat = moerdraad plus speling met 45 graden afschuining, pen = boutdraad een spoed onder het oppervlak geworteld met schuine punt.
Kan later (keurder): afschuining uitgang van doorgaand gat op het echte vlak in plaats van de onderkant van de doos; speling voor de pen; knop naar de draadmaker met maat en speling; test op een groot model.
