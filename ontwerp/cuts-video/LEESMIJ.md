# Beelden voor de Click Cuts-video (issue #924 voor #909, Beeldmaker, 5 dec 2026)

- `beelden/miniatuur-1280x720.jpg`: YouTube-miniatuur van de lange video "How to split a model for 3D printing in Blender". Kop "TOO BIG / TO PRINT?" (4 woorden), links het paard heel in het gouden bouwvolume, pijl met "520 mm" en "12 PARTS", rechts de 12 delen met pennen. Kleine proef: `-168.jpg`, `-360.jpg`.
- `beelden/short-eerste-1080x1920.jpg`: eerste beeld van de Short, hook als vraag "TOO BIG FOR YOUR PRINTER?", paard in bouwvolume naast de delen, pillen 520 mm, BED 256 mm, 12 PARTS, 48 PINS. Onderste 300 px vrij voor de knoppen en titel van Shorts. Kleine proef: `-270.jpg`.

Bron: de Blender-render van het hoofdbeeld (`ontwerp/cuts-hoofdbeeld/beelden/paard-render.jpg`, Blender 5.3.0, Cycles). Het paard en de 12 stukken met 48 pennen komen uit de echte knop Split to fit van Click Cuts, printer Bambu Lab A1 (bed 256 mm), alle 12 groen (GEZIEN, `ontwerp/cuts-hoofdbeeld/beelden/paard.json`). Model: Horse Statue 01 van Poly Haven, CC0 ([polyhaven.com/a/horse_statue_01](https://polyhaven.com/a/horse_statue_01), [licentie](https://polyhaven.com/license)). Letters: Poppins ExtraBold (OFL 1.1). Geen AI-beeld, geen foto van een print.

Maken: `python3 ontwerp/cuts-video/bron/beelden.py ontwerp/cuts-hoofdbeeld/beelden/paard-render.jpg ontwerp/cuts-video/beelden`

Blinde test: sets `organisatie/blindtest/sets/cuts-video-miniatuur.json` (tegen Filaments Folly, iPaintSmallThings en Cleave, de uitlegvideo's bovenaan YouTube op dit onderwerp) en `cuts-video-short-eerste.json` (tegen twee Shorts van Cleave en een van CatPin). Uitslag in `organisatie/blindtest/uitslag/`.
