# Tekst op een STL, dortus.com/tools/text/ (Webtool #1230, tak webtool-text van dortus)

Draaien (STL-uitkomsten worden opnieuw gemaakt, staan niet in de repo):
- `DORTUS=/pad/dortus MF=/pad/node_modules/manifold-3d/manifold.js OT=/pad/node_modules/opentype.js/dist/opentype.module.js node test-text.mjs` (npm i manifold-3d@3.5.4 opentype.js@1.3.4)
- `DORTUS=/pad/dortus node pagina.mjs` (Chromium op 1366 en 390: naamplaatje, reliëf, graveren, te diep, foute invoer, over de rand, half schild)
- `python3 trimesh-check.py` (alle uitkomsten en paginadownloads dicht)
- `node kaart.mjs` (kaart op /tools/)

Uitslag 8 dec 18:40 (GEZIEN): Node ALLES GOED (reliëf erbij = graveren eraf op 0,001 mm3; hoogte groeit precies met 1 en 2 mm; een L leest goed op alle zes kanten); trimesh 15 van 15 dicht; 0 console-fouten.

Hoe: Poppins Bold (OFL, meegeleverd) met opentype.js naar omtrekken, Manifold CrossSection (NonZero) en extrude, dan union of subtract.
Vooraf schiet de tool stralen in het vlak onder de letters: hoogste en laagste punt. Reliëf: van 0,4 mm onder het laagste punt tot de hoogte boven het hoogste. Graveren: tot de diepte onder het laagste punt (minstens zo diep).
Meer dan 3 mm hoogteverschil onder de tekst: geen download, uitleg (anders wordt het een blok, GEZIEN op het halve schild: 58 mm).
Niet: tekst die de bolling van een oppervlak volgt; dat zou een volgende stap zijn.
