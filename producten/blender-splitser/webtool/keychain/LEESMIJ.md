# Sleutelhangermaker, dortus.com/tools/keychain/ (Webtool #1234, tak webtool-keychain van dortus, db98a07)

Draaien (STL-uitkomsten worden opnieuw gemaakt, staan niet in de repo):
- `DORTUS=/pad/dortus MF=/pad/node_modules/manifold-3d/manifold.js OT=/pad/node_modules/opentype.js/dist/opentype.module.js node test-keychain.mjs` (npm i manifold-3d@3.5.4 opentype.js@1.3.4)
- `DORTUS=/pad/dortus node pagina.mjs` (Chromium op 1366 en 390: vier vormen, gat links en boven, twee regels, graveren, te diep, foute invoer, losse letters, lege tekst, downloads)
- `python3 trimesh-check.py` (alle uitkomsten en paginadownloads dicht)
- `node kaart.mjs` (kaart op /tools/)

Uitslag 8 dec 19:20 (GEZIEN): Node ALLES GOED (4 vormen x 3 gatplekken: één deel, gat van 5 mm gaat er helemaal door, ring heeft materiaal, reliëf erbij = graveren eraf, hoogte 3 + 1 mm, maat = tekst + rand + gatstrook); trimesh 33 van 33 dicht; Chromium 0 console-fouten.

Hoe: Poppins Bold (OFL, meegeleverd) met opentype.js naar omtrekken (zelfde code als /tools/text/, gekopieerd zodat deze tak niet aan webtool-text vastzit), plaat als Manifold CrossSection (afgeronde rechthoek, label met schuine hoeken, rond, of rand rond de letters met offset), gat met minstens 2 mm ring, extrude, union of subtract.
Waarschuwingen op de pagina: rand voegt de letters niet samen (losse stukken), graveren door de plaat, minder dan 0,8 mm plaat onder de letters, letters onder 5 mm, gat onder 4 mm, plaat onder 2 mm.
Tweekleur: bij reliëf ook plaat en letters als twee STL's op dezelfde plek.
Niet getest: echte print, of een ring van 5 mm echt past (pagina zegt: meet je ring).
