Formaten in de knip-webtool (#1057, dortus tak webtool-3mf). maak.py maakt de proefmodellen (Bambu-stijl 3MF met component in apart bestand, OBJ, 3MF in centimeters; blok.obj met vierhoeken en negatieve nummers).
draai3.mjs knipt in Node met formats.js en knip.js; pagina3.mjs doet hetzelfde in de echte pagina (Chromium) en bewaart zip en 3MF.
Controle: ../test/controle.py (STL's), mf.py (3MF met lib3mf: objecten, waterdicht, binnen de plaat, geen overlap), ../test/gatproef.py.
