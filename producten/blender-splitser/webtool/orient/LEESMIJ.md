# Tests STL-oriëntatie (dortus.com/tools/orient/, tak webtool-orient van dortus, #1224)

- `maak-voorbeeld.mjs`: maakt het voorbeeld (T-beugel die verkeerd om staat, CC BY 4.0 Dortus).
- `test-orient.mjs`: T-beugel (zoals geladen 9,1 cm² overhang, beste kant 0, op z = 0, zelfde volume), kubus (grootste vlak, laagste stand), drempel (vlak op 60 graden: geen support bij 45, wel bij 20). ALLES GOED (GEZIEN 8 dec).
- `pagina.mjs`: Chromium op 1366 en 390, voorbeeld laden, kanten kiezen, hoek wisselen, downloads; 0 console-fouten (GEZIEN).
- `trimesh-check.py`: downloads waterdicht, volume 20.481,2 mm³ gelijk, min z 0 (GEZIEN).

Draai: `DORTUS=/home/claude/dortus MF=<pad>/manifold-3d/manifold.js node test-orient.mjs`, `DORTUS=... node pagina.mjs`, `python3 trimesh-check.py`.

Grens (eerlijk op de pagina): overhang boven een ander deel van het model telt als support tot het bed, bruggen tellen als overhang. Het is een gids, geen slicer.
