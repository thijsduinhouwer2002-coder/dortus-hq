# STL-spiegel, dortus.com/tools/mirror/ (Webtool, #1220)

Code: tak `webtool-spiegel` van repo dortus (3dd63a7), map `tools/mirror/` (spiegel.js = rekenwerk, app.js = pagina), kaart op `tools/index.html`, regel in `sitemap.xml`.

Drie standen: gespiegelde kopie (op dezelfde plek), links en rechts in één bestand (met gat), half naar heel (spiegelen over de vlakke kant en samenvoegen met Manifold). Bij elke spiegel wisselen hoek 2 en 3 van elke driehoek, anders staat het model binnenstebuiten.

## Testen
- `DORTUS=/home/claude/dortus MF=<node_modules>/manifold-3d/manifold.js node test-mirror.mjs` (schrijft uit_*.stl)
- `python3 trimesh-check.py /home/claude/dortus`
- `node pagina.mjs` (1366 en 390, schermafdrukken, downloads pagina_*.stl), `node open.mjs` (open doos)

## Uitkomst 8 dec (GEZIEN)
- Node: half schild 15481,5 mm3; spiegel X, Y, Z houdt volume positief en gelijk, alleen punten spiegelen geeft negatief (controle); links-rechts 90 mm breed, 2 delen; half naar heel 80 mm, 30963 mm3, 1 deel, genus 0. ALLES GOED.
- trimesh: alle uitkomsten waterdicht, driehoeken goed om, volume klopt; spiegel X gelijk aan trimesh-eigen spiegel.
- Downloads uit Chromium: zelfde volume als Node, waterdicht.
- Open doos: spiegel meldt 'not watertight' met repair-link (download mag), half naar heel weigert.
