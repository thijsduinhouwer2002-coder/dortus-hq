# Bron
- Model: "Rubber Duck Toy" door Plat251, Poly Haven, licentie CC0 (https://polyhaven.com/a/rubber_duck_toy, licentie https://polyhaven.com/license; auteur volgens https://api.polyhaven.com/info/rubber_duck_toy, curl 9 dec 2026). Een gewone badeend, geen merk, geen bekend figuur.
- `maak_model.py` haalt het glTF (1k) op, zet de eend rechtop, maakt hem dicht (voxels, marching cubes) en glad (Taubin, 12 rondes), 110 mm hoog, en kantelt hem 10 graden achterover zodat de snavel boven de hals uitkomt (een snede in de hals laat dan de hele snavel aan de kop). Uitslag: 82,4 x 115,1 x 118,0 mm, dicht, 1 stuk (GEZIEN). In de film staat de eend weer recht (`toon.mjs`).
- Tool: de gratis gewricht-maker van Dortus (dortus.com/tools/joint/), lokale kopie uit de repo dortus (main 663b95f; index.html, app.js en gewricht.js md5 gelijk aan live, GEZIEN curl 9 dec 03:00).
- Kop- en lijfdeel: uitvoer van de tool op die eend, Across Z, bal op het bovenste deel (kop), automatische bal 27,5 mm, speling 0,20 mm, 30 graden. Beide STL's dicht en 1 stuk (GEZIEN trimesh).
- Credit in de posttekst: "Duck model by Plat251, Poly Haven (CC0)".
