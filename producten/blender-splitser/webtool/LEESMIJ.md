# Webtool C (proef): knippen voor je printbed in de browser
Pagina: repo dortus, tak `webtool-knippen`, `tools/split/` (index.html, app.js, knip.js). Niet live, noindex.
knip.js is de kern: STL inlezen, rechte sneden tot elk deel past (2 mm marge), pengaten 5 mm met speling, D-pen bij één pen, zip.
Testen: `test/draai.mjs` (zelfde code in Node) + `test/gatproef.py` (elk gat), `test/pagina.mjs` (echte pagina in Chromium),
`test/controle.py <zip>` (waterdicht, binnen bed, gaten tellen). Schermafdrukken in `kijken/`.
Uitslag 7 dec (GEZIEN): zwaard 1030 mm: 5 delen, 5 pennen (2 rond, 3 D), 10 van 10 gaten; kop 545 x 338 x 393 mm: 10 delen, 34 pennen,
gatproef 34 van 34 goed (randteller vindt 67 van 68 openingen, trimesh voegt één vlak anders samen). Alle STL's waterdicht en binnen het bed.
Nog niet: nummers graveren, magneten, delen plat leggen, open modellen dichtmaken (dat blijft Click Cuts voor Blender).
