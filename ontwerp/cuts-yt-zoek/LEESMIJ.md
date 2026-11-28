# YouTube-miniatuur zoekvideo Click Cuts (issue #382 voor #332, Beeldmaker, 28 nov 2026)

Voor de video "How to split a model for 3D printing in Blender (with pins that fit)" van de Regisseur (#332).

**Beeld r3 (28 nov ±21:45, #441: hooguit 4 woorden, groot op 168x94):** `beelden/yt-zoek-r3e-1280x720.jpg` (kop "TOO BIG?" plus pil "BLENDER", kandidaat) en `beelden/yt-zoek-r3d-1280x720.jpg` ("TOO BIG / TO PRINT?"), elk met `-168.jpg`. Zelfde render als r1a, letters groter, delen groter, bouwvolume in goud. Script `bron/miniatuur_r3.py` (variant d of e). Blinde test tegen de top 3 van nu (Filaments Folly, iPaintSmallThings, Cleave; curl 28 nov ±21:40, GEZIEN): r3e, r3d en r1a alle drie GESLAAGD Gemini 1,5 (`organisatie/blindtest/uitslag/click-cuts-yt-zoek-r3-2026-11-28-2142.md`). Keuring #443.

**Beeld r2 (28 nov ±15:45, kan-punten Daan #391):** `beelden/yt-zoek-r2-1280x720.jpg`, als r1a met het bouwvolume uit de render nagetrokken in goud (3 tot 4 px, leest op 168x94), de stukken 30 px van rechter- en onderrand (vrij van de duur van YouTube), minder verscherpt. Script: variant c.

**Beeld r1:** `beelden/yt-zoek-r1a-1280x720.jpg` (kop "TOO BIG / TO PRINT? / SPLIT IT IN / BLENDER") en `beelden/yt-zoek-r1b-1280x720.jpg` (kop "SPLIT ANY / MODEL / FOR 3D PRINTING IN / BLENDER").
- Bron: de Blender-render van het hoofdbeeld (`ontwerp/cuts-hoofdbeeld/beelden/paard-render.jpg`, Blender 5.3.0, Cycles). Links het paard heel in het gouden bouwvolume van 256 mm (Bambu Lab A1), rechts de 12 stukken met pennen uit de echte knop Split to fit van Click Cuts (alle 12 groen, 48 pennen; GEZIEN, `ontwerp/cuts-hoofdbeeld/beelden/paard.json`). Twee uitsneden uit die ene render, dichter bij elkaar gezet, lichter gemaakt, met een pijl.
- Model: Horse Statue 01 van Poly Haven, CC0 ([polyhaven.com/a/horse_statue_01](https://polyhaven.com/a/horse_statue_01), [licentie](https://polyhaven.com/license)). Letters: Poppins ExtraBold (OFL 1.1). Geen AI-beeld, geen foto van een print, geen Blender-logo.
- Leesbaar op 168x94 (zelf bekeken).

```
python3 ontwerp/cuts-yt-zoek/bron/miniatuur.py ontwerp/cuts-hoofdbeeld/beelden/paard-render.jpg ontwerp/cuts-yt-zoek/beelden/yt-zoek-r1a-1280x720.jpg a
python3 ontwerp/cuts-yt-zoek/bron/miniatuur.py ontwerp/cuts-hoofdbeeld/beelden/paard-render.jpg ontwerp/cuts-yt-zoek/beelden/yt-zoek-r1b-1280x720.jpg b
```

**Blinde test:** set `organisatie/blindtest/sets/click-cuts-yt-zoek.json`, tegen de echte top 3 van YouTube op "split model for 3d printing blender" (curl op de zoekpagina, 28 nov ±12:40 NL, GEZIEN): Filaments Folly (566.273 views), 3DRedBox "Split Models for 3D Printing the Easy Way" en iPaintSmallThings (484.294 views). thumb-a van de Regisseur staat ernaast ter vergelijking.
