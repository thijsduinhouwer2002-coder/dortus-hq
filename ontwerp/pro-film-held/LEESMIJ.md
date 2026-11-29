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

**Ronde 2 (29 nov ±15:20):** in de eerste volledige render sprong het figuur bij beeld 206, 211 en 291 één beeld omhoog. De oorzaak: poseer zet het laagste punt op 0, en de teen van het gebogen been kwam even lager dan de voet (GEZIEN, verschil tussen beelden 2,5 naar 4,3). Nu blijft de rechtervoet op de vloer en start de knie zacht. Het hoofd beweegt in beeld vloeiend: de grootste versnelling is 3,1 px per beeld², zonder losse pieken (`kop_scherm` in film.json, GEZIEN). De eindkaart gebruikt nu de render zonder tekst, dus er staat geen wazige "Rig in." meer achter. Muziek: "Deep Urban" van Eugenio Mininni (Mixkit, Stock Music Free License: ook commercieel, geen naamsvermelding nodig, DERDEN https://mixkit.co/license/#musicFree), vanaf 12,968 s. Daardoor valt de inzet op de klik (beeld 68, 2,27 s, GEMETEN). Luidheid -16 LUFS.

**Versie 2 (29 nov ±18:20, na Daan #551: nee, 7 op "top top"; af ±19:25):** 12,9 s (1 s openingskaart, 301 gerenderde beelden, eindkaart), klik op beeld 36 van het verhaal (2,2 s in de film), muziek vanaf 13,035 s zodat de inzet op de klik valt. Wat er veranderde:
- **C1:** tijdens het uit elkaar vallen zoomt de camera in op heup en knie (beeld 96 tot 158), met de labels "Ball ±22°" en "Hinge 0–120°". De punten volgen het goud van elk gewricht (`scherm` in film.json).
- **C2:** bij de knie lopen de graden mee uit `knie_hoek` (wat de add-on gaf), met een meter. Op de stop (beeld 215, 120°) licht het kaartje op en staat er "stop". De knie vraagt 135°; de add-on houdt hem op 120°.
- **C3:** de opening is korter: "Your rigged figure." staat 1 s.
- **C4:** de camera loopt over één vloeiende baan (Catmull-Rom tussen sleutels), zonder stilstand bij de klik (GEZIEN: grootste versnelling van de draaihoek 0,15° per beeld²).
- Openingskaart nu uit beeld 80 (figuur heel in beeld, uit elkaar): `FILM_HAAK_BRON=80 HAAK_LABELS='{"Ball ±30°": [1430, 293], "Hinge 0–140°": [1524, 529], "Hinge 0–120°": [1405, 680]}'`, punten afgelezen op het beeld en meezoomend. Render: run 46286388768 (stuk 19 was leeg, 301 beelden zijn 19 stukken van 16), samengevoegd met `pro-film-held-samen.yml`.
