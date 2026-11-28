# Eerste beeld Short Click Cuts Fit test (issue #458 voor #457, Beeldmaker, 29 nov 2026)

Voor de Short zonder stem van de Regisseur (#457): "print one small block before you print the big one".

**Beeld r1:** `beelden/short-fittest-r1-1080x1920.jpg` (en `-168.jpg`, zo groot als in de lijst met Shorts; zelf bekeken, kop leesbaar).
- Kop "TEST FIT FIRST" (3 woorden). Boven het paard dat boven het gouden bouwvolume van 256 mm (Bambu Lab A1) uitsteekt, een pijl, onder het blok en de vier pennen uit de echte knop Make fit test van Click Cuts.
- Twee echte Blender-renders (Blender 5.3.0, Cycles), geen AI-beeld, geen foto van een print:
  - paard: uitsnede uit `ontwerp/cuts-hoofdbeeld/beelden/paard-render.jpg`; model Horse Statue 01 van Poly Haven, CC0 ([polyhaven.com/a/horse_statue_01](https://polyhaven.com/a/horse_statue_01), [licentie](https://polyhaven.com/license));
  - testblok: nieuwe render staand, `beelden/testblok-render-1080x900.png` (128 samples), pen 5 mm, gaten 0.15 tot 0.30 mm, blok 68 x 17,1 x 8,3 mm (GEZIEN, `beelden/testblok-render.json`).
- Letters Poppins ExtraBold (OFL 1.1).

```
# testblok: ontwerp/cuts-testblok/bron/cover.py (maat via TB_BX en TB_BY)
TB_BX=1080 TB_BY=900 TB_HOOG=0.95 TB_DRAAI=0.18 TB_VOOR=1.9 TB_LENS=110 TB_XB=0.04,0.96 TB_YB=0.06,0.94 TB_ZWEEF=7 \
  blender -b --factory-startup --python ontwerp/cuts-testblok/bron/cover.py -- ontwerp/cuts-hoofdbeeld/bron/hoofdbeeld.py <click_cuts.zip> testblok-render-1080x900.png testblok-render.json 128 100
python3 bron/eerste_beeld.py ../cuts-hoofdbeeld/beelden/paard-render.jpg beelden/testblok-render-1080x900.png beelden/short-fittest-r1-1080x1920.jpg
```

**Blinde test:** set `organisatie/blindtest/sets/click-cuts-short-fittest.json`, tegen 3 echte Shorts uit de top op YouTube (zoeken op "3d print tolerance test shorts" met curl, 29 nov ±01:30 NL, GEZIEN): "Would your 3D printer pass this test?" (22M views), "Why Your 3D Printed Hinges Won't Move" (744K) en "3D Printing Is My 6th Sense (Tolerance Testing)" (214K). Eerste beelden staand 1080x1920 (oar2).
