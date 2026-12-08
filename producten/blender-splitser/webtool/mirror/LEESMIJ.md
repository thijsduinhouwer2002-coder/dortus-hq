# STL-spiegel, dortus.com/tools/mirror/ (Webtool, #1220)

Code: tak `webtool-spiegel` van repo dortus (5a74bf4), map `tools/mirror/` (spiegel.js = rekenwerk, app.js = pagina), kaart op `tools/index.html`, regel in `sitemap.xml`.

Drie standen: gespiegelde kopie (op dezelfde plek), links en rechts in één bestand (met gat), half naar heel (spiegelen over de vlakke kant en samenvoegen met Manifold). Bij elke spiegel wisselen hoek 2 en 3 van elke driehoek, anders staat het model binnenstebuiten.

## Testen
- `DORTUS=/home/claude/dortus MF=<node_modules>/manifold-3d/manifold.js node test-mirror.mjs` (schrijft uit_*.stl)
- `python3 trimesh-check.py /home/claude/dortus`
- `node nakeuring.mjs` (links-rechts Z en klein snijvlak, 1366 en 390, schermafdrukken nk_*.png)
- `node pagina.mjs` (1366 en 390, schermafdrukken, downloads pagina_*.stl), `node open.mjs` (open doos)

## Uitkomst 8 dec (GEZIEN)
- Node: half schild 15481,5 mm3; spiegel X, Y, Z houdt volume positief en gelijk, alleen punten spiegelen geeft negatief (controle); links-rechts 90 mm breed, 2 delen; half naar heel 80 mm, 30963 mm3, 1 deel, genus 0. ALLES GOED.
- trimesh: alle uitkomsten waterdicht, driehoeken goed om, volume klopt; spiegel X gelijk aan trimesh-eigen spiegel.
- Downloads uit Chromium: zelfde volume als Node, waterdicht.
- Open doos: spiegel meldt 'not watertight' met repair-link (download mag), half naar heel weigert.

## Nakeuring-werk 8 dec 15:45 (moet-punten Lotte #1221, GEZIEN)
- Links en rechts langs Z: kopie ligt nu naast het origineel langs X, zelfde onderkant (min z 0), gap 10, 90 x 72 x 10 mm, 2 delen, waterdicht (Node, trimesh, download uit Chromium).
- Klein snijvlak: niet tegen het grootste vlak op een andere as (dan zou het voorbeeldschild, plat op het bed, ten onrechte waarschuwen: 512 tegen 2107 mm2), maar tegen de breedste doorsnede langs dezelfde as (15 sneden met Manifold). Onder een kwart: oranje 'Joined, but check the shape'. Halve bol met plat stukje bovenop langs Z: 59 tegen 626 mm2, waarschuwing; op X 1246 tegen 1243, groen; schild X 512 tegen 506, groen; schild X hoge kant 42 tegen 506, nu waarschuwing (was groen).
- Gevonden en opgelost: half naar heel met een Manifold-unie gaf op een halve bol genus 1 en trimesh 'niet waterdicht' (54 losse stukken) terwijl de pagina groen gaf. Nu joinHalf: vlak op de snijkant weg, spiegelbeeld erbij, randen vallen exact samen. Halve bol, cilinder, schild: waterdicht in trimesh, genus 0.
- Kan-punt: als Manifold niet laadt zegt de pagina 'not checked' in plaats van 'has holes'.
