# Proef scharnierdoos (tools/hinge-box/ op tak webtool-scharnierdoos van dortus, #1164)

- `draaiproef.mjs <pad naar doos.js> <uitmap>`: drie dozen (standaard 60x40x30, klein 30x20x15 zonder hoeken, groot 120x80x50 wand 3 speling 0,5), deksel van 0 tot 180 graden in stappen van 5 om de scharnieras, overlap met de doos. Uitslag 8 dec: 0,0000 mm³ bij elke stap, alle drie (GEZIEN).
- `draaiproef-browser-stl.mjs <box.stl> <lid.stl>`: zelfde proef op de twee STL's die Chromium van de pagina downloadde (80x40x30). Uitslag: 0,0000 mm³ van 0 tot 180; deksel 0,05 mm omlaag raakt de rand (24,5 mm³), dus hij ligt dicht op de doos (GEZIEN).
- trimesh op de browser-STL's: beide waterdicht, 1 lichaam, euler -4 (doos, 3 knokkels met gat) en -2 (deksel, 2 knokkels), buitenmaat 84 x 50 x 34,85 en 84 x 50 x 16,85 (GEZIEN).
- Niet getest: echt printen en of het scharnier soepel draait. Dat beloven we nergens.
Nodig: `npm i manifold-3d@3.5.4`, en `gewricht.mjs` (uit tools/joint/gewricht.js) naast de browserproef.
