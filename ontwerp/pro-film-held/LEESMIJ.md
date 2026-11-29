# Heldenfilm Click Joints Pro (hoofdchat, 29 nov 2026, issue #418)

Waarom: Thijs 29 nov 11:21, na "de Pro-pagina overtuigt niet" (125 kijkers op Superhive, 1 koper, GEZIEN): bovenaan de pagina een kort filmpje van topkwaliteit. Wie het ziet, snapt in 13 seconden wat het doet.

**Wat je ziet (13 s, 1920x1080, 30 beelden per seconde):** de robot in de heldenpose ("Your rigged figure."), een klik op Figure from rig, de gewrichten worden goud en het figuur valt uit elkaar ("9 joints."), weer in elkaar, het been naar voren en de knie tot zijn eindstop met een kaartje "Knee 0–120°", terug naar de heldenpose ("Rig in. Joints out."), en een eindkaart met merk, slagzin, "Add-on for Blender 4.2 and newer" en "Free version to try".

**Eerlijk:** robot = eigen werk (`commercie/filmpjes/studio/figuur_robot.py`). De gewrichten maakt de echte knop Figure from rig van Pro (zip van main). Aantal gewrichten en de stop van de knie komen uit `film.json` (wat de add-on meldde), niet uit de tekst. Het is een render, geen foto van een print. Geen AI-beeld.

**Maken:**
```
blender -b --factory-startup --python bron/film.py -- <pro-zip> <uit> 64     # opzet: film.blend met alle keyframes
blender -b <uit>/film.blend -o <map>/f_#### -F PNG -s 0 -e 334 -a              # renderen (kan in stukken)
python3 bron/tekst_film.py <map> <uit>/film.json <fontmap> ../click-joints/bron/icoon.svg film.mp4
```
In CI: `.github/workflows/pro-film-held.yml` (opzet, 20 machines renderen elk 17 beelden, release `pro-film-held-1`).
Zelfde studio, robot en goud als het GESLAAGDE hoofdbeeld (`ontwerp/pro-hoofdbeeld-robot`); `film.py` leent de functies uit `hoofdbeeld.py`.

**Proefbeelden op ware grootte (lokaal, 48 samples, GEZIEN):** beeld 0, 92, 160, 245 en de eindkaart. Daarop aangepast: gloed op de wand volgt de camera, uit elkaar verder weg (hoofd viel buiten beeld), wand en vloer groter (rand zichtbaar bij 58 graden opzij), been naar voren bij de knie (anders een stijve trap naar achteren).
