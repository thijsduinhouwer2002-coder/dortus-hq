# Webtool: pennen- en verbindermaker (dortus-hq#1072)
Pagina: repo dortus, tak `webtool-pins`, `tools/pins/` (index.html, app.js, pins.js). STL en zip komen uit `../split/knip.js`, dus samen met tools/split/ plaatsen.
Kies rond, D-pen of vierkant, breedte 2 tot 20 mm, lengte 4 tot 60 mm, speling 0 tot 1 mm, 1 tot 50 stuks. Uit: pennen (staand, afschuining 0,5 mm), gatvorm (pen + 0,6 mm lang, breder met de speling, midden op de naad), proefblok met drie gaten (speling min 0,1, jouw, plus 0,1; onder 0,1: jouw, plus 0,1, plus 0,2) met 1, 2, 3 stippen.
Testen: `npm i manifold-3d@3.5.4; node draai.mjs; python3 controle.py` (5 gevallen, waterdicht, maten, gatbreedte in het blok), `pagina.mjs` (echte pagina in Chromium, 1366 en 390, zip).
Uitslag 7 dec (GEZIEN): 20 van 20 STL waterdicht; pen 5 x 12 mm precies, gatvorm 5,40 x 12,60, blokgaten 5,20 / 5,40 / 5,60 mm; D-pen 20 x 60 mm en 2 x 4 mm ook goed; pagina zonder fouten in de console, geen zijwaartse scroll op 390.
