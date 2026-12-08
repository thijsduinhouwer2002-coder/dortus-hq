# Holle maker, dortus.com/tools/hollow/ (Webtool #1227, tak webtool-hollow van dortus)

Draaien (STL-uitkomsten worden opnieuw gemaakt, staan niet in de repo want te groot):
- `DORTUS=/pad/dortus MF=/pad/node_modules/manifold-3d/manifold.js node test-hollow.mjs` (bol, kubus, te dikke wand, voorbeelden zwaard en arm)
- `python3 trimesh-check.py` (dicht, en dunste wand van holte tot buitenkant van het origineel)
- `node pagina.mjs` (Chromium op 1366 en 390, voorbeeld, download, foute invoer, kaart)

Uitslag 8 dec 17:26 (GEZIEN): Node ALLES GOED; trimesh alle uitkomsten dicht, ook de paginadownload; wand 2 mm gevraagd: arm dunst 2,10 mediaan 2,28 (raster 0,33), zwaard dunst 1,99 mediaan 2,81 (raster 1,12), bol dunst 1,93 (oude ronde, voor de wand-is-minimaal-fix); 0 console-fouten.

Waarom zo: minkowskiDifference van Manifold te traag (16k driehoeken 33 s, GEZIEN). Manifold.levelSet crashte (memory access out of bounds) op sommige kubusmaten, in 3.5.4 en 3.5.5 (GEZIEN). Daarom eigen marching tetrahedra op het voxelraster. Gat iets naast het raster gezet: precies op het raster gaf platte splinters (trimesh niet dicht).
- 9 dec 00:25 (GEZIEN): voorbeeld is nu een eigen pion (maak-pion.mjs, 38 x 38 x 58 mm) in plaats van de dunne arm, op verzoek keurder; 2 gaten passen, 21,2 naar 10,9 cm³, download dicht, 0 console-fouten. pagina.mjs test wand 20 als 'te dik'.
