# YouTube-miniatuur zoekvideo Click Joints Pro "articulated 3d prints blender" (issue #558, Beeldmaker, 30 nov 2026)

Voor de video "How to make articulated 3D prints in Blender" (`marketing/wachtrij/2026-12-01-yt-lang-zoek-articulated-3d-prints.md`, di 1 dec 17:00).

**Beeld r1:** `beelden/yt-articulated-r1a-1280x720.jpg` (houten pop heel, in looppose) en `beelden/yt-articulated-r1b-1280x720.jpg` (zelfde pop uit elkaar), elk met `-168.jpg` (grootte in de zoeklijst op de telefoon).
- Bron: de Blender-renders van de tekenpop-covers, release `tekenpop-1` (`render-b-pop169.png` en `render-b-dyn169.png`, 2560x1440, Cycles): de houten tekenpop van Dortus (eigen werk, `commercie/filmpjes/studio/figuur_tekenpop.py`) met de gewrichten die de echte knop Figure from rig van Pro maakte. Uit `b-dyn169.json` in die release (GEZIEN): 9 gewrichten, 10 delen, ellebogen 0 tot 140°, knieën 0 tot 120°. In r1b staan de delen alleen voor het beeld verder uit elkaar (staat zo in de json: "spat").
- Tekst: "ARTICULATED / 3D PRINTS / IN BLENDER" (het zoekwoord), "9 JOINTS · 10 PARTS" en "ONE CLICK" (één knop Figure from rig, zo staat het ook in de videotekst). Letters Poppins ExtraBold (OFL 1.1). Geen Blender-logo, geen AI-beeld, geen foto van een print, geen bewering over printen.
- De video zelf toont een MakeHuman-figuur (CC0); de miniatuur toont dezelfde knop op de houten pop. Beide zijn echte uitkomsten van Pro.

```
python3 ontwerp/pro-yt-zoek-articulated/bron/miniatuur.py <render-b-pop169.png> beelden/yt-articulated-r1a-1280x720.jpg a
python3 ontwerp/pro-yt-zoek-articulated/bron/miniatuur.py <render-b-dyn169.png> beelden/yt-articulated-r1b-1280x720.jpg b
```

**Blinde test:** set `organisatie/blindtest/sets/click-joints-pro-yt-articulated.json`, tegen de echte top 3 op YouTube bij "articulated 3d prints blender" (curl op de zoekpagina, 30 nov ±15:40 NL, GEZIEN): P1lotz "Articulated Dragon 3d print // Blender tutorial" (143.787 views), ZeroDotCMD "How To Design Articulating 3D Prints!" (49.544 views), The 3D Printer Bee "3D Printed Articulated Snake" (26.328 views).
