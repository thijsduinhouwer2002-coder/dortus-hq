# Test schaaltool (dortus tak webtool-schaal, tools/scale/), #1081

- `node pagina.mjs`: Chromium, zwaard naar 800 mm hoog, zonder slot alleen Z, doos in inches met de knop x25,4, torus als 3MF en OBJ; daarna "Split it to fit" naar de knipper en daar knippen. Schrijft `uit_*.stl` en schermafdrukken.
- `python3 controle.py`: trimesh, elke uitvoer waterdicht (zelfde als de bron) en op maat binnen 0,05 mm.
- `node tools.mjs`: overzicht /tools/ met de nieuwe kaart op 1366 en 390.
- Let op: het voorbeeldzwaard van de knipper is volgens trimesh zelf niet waterdicht (7 losse delen die elkaar raken). Schalen verandert dat niet.
