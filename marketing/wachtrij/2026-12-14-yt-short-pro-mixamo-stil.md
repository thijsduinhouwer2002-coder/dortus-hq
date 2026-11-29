# Short Click Joints Pro: Mixamo-figuur naar printbare actiefiguur (zonder stem)

- status: ter keuring (Daan), eerste beeld in de blinde test (`organisatie/blindtest/sets/click-joints-pro-short-mixamo.json`). **Pas plaatsen als de Pro-versie met de fix van #549 (af741f0, Figure from rig met Axis op View direction) in de winkel staat**: live 1.2.9 geeft in een venster met de standaard View direction maar 4 scharnieren en geen kogels (Bram #549, GEZIEN). De opname gebruikt main vanaf af741f0.
- kanaal: yt-short
- soort: video
- product: click-joints-pro
- opdracht: hoofdmanager 29 nov 15:40 in #543
- bestand: `marketing/wachtrij/2026-12-14-yt-short-pro-mixamo-stil.mp4` (1080x1920, 30/1, 789 beelden, 26,3 s, 0 tijdstempels buiten 1/30 s, geluid_check GOED -13,4 dB piek -2,1 dB; GEZIEN met ffprobe 29 nov ±20:55)
- plaatsen: datum in de bestandsnaam is een voorstel (na de wachtrij tot 13 dec), de hoofdchat kiest
- Related video: 4-3l3MZZWPc
- beeld: echte schermopname van Blender 5.3.0 met interface onder Xvfb 1080x1920 (workflow `regisseur-38.yml`, run 46295729698, release `regisseur-38`), Pro van main e1b6ef0. De robot van Dortus (eigen werk) met een rig met `mixamorig:`-botnamen en huid, als FBX weggeschreven zoals een Mixamo-download. In beeld met de echte muis: File > Import > FBX, dubbelklik op robot.fbx, botnamen, klik op de figuur, Figure from rig ("9 joints." onderin), de hand scrolt de zijbalk naar de lijst met 9 gewrichten en terug, Exploded view, inzoomen op de heup met de kogel. Vangnet leeg (elke klik raakte echt).
- Eerlijk over de opname: de eerste 0,5 s is beeld 21,0 s uit dezelfde opname (losse robot, ingezoomd) met de kop, zoals versie B van de STL-Short. Het wegschrijven van de FBX vóór de opname doet het script. De muiswijzer is in de montage op de echte plek getekend. De naam "Robot_A_A_A..." in de kop van de 3D-weergave is echt (zo noemt Pro de delen). Nergens staat dat wij printten, dat het past of dat het klikt.
- tekst in beeld (geen stem; Poppins ExtraBold op donkere band): "Got a character / with a Mixamo rig?" (0,0 s) / "Pro reads the / Mixamo bone names" (3,5 s) / "Click it, then / Figure from rig" (6,1 s, band onderin zodat de knop bovenin vrij blijft) / "A joint at every shoulder, / elbow, hip and knee" (9,1 s) / "Exploded view: / every part on its own" (15,9 s) / "Ball joints and hinges / with end stops" (18,4 s) / "Print the Fit test first: / every printer is different" (21,2 s); daarna 2,5 s eindbeeld Pro van de Beeldmaker (#513, Daan ja 8 #514)
- muziek: "Deep Urban", Eugenio Mininni (Mixkit, https://assets.mixkit.co/music/623/623.mp3), vanaf 175,9 s. Licentie: Mixkit Stock Music Free License (DERDEN, https://mixkit.co/license/#musicFree)
- gemaakt_door: Regisseur (29 nov 2026)

## Titel
Mixamo character to a poseable 3D printed figure | Blender

## Tekst
```
Got a character with a Mixamo rig? Click Joints Pro reads the Mixamo bone names and adds the joints in one click with Figure from rig: ball joints in the neck, shoulders and hips, hinges with an end stop in the elbows and knees. Exploded view shows every part on its own.
Print the Fit test strip first: every printer is different.

Click Joints Pro, add-on for Blender: https://duinhouwer8.gumroad.com/l/click-joints-pro?utm_source=youtube-short

Music: "Deep Urban" by Eugenio Mininni (Mixkit)

#blender #3dprinting #mixamo #b3d #blenderaddon
```
Bron per bewering (GEZIEN in `commercie/filmpjes/regisseur-38/film-proef4.json`, metingen.regels): 9 gewrichten: Left/Right elbow en knee "Hinge 0–135° preset", Neck "Ball ±20°", Left/Right shoulder "Ball ±30°", Left hip "Ball ±22°", Right hip "Ball ±30°". "Hinge with an end stop" uit `betaald/figuur.py` (PRESETS). "Reads the Mixamo bone names": Figure from rig herkent elk Mixamo-voorvoegsel (#526, Daan ja #538). Figure from rig en Exploded view zitten in de live Pro 1.2.9 (`platformen/blender/pro-1.2.9.md`); de kogels in een venster pas na #549.

## Controle (Regisseur, GEZIEN, 29 nov ±20:55 NL)
- ffprobe: 1080x1920, 30/1, 789 beelden, 26,3 s; 0 tijdstempels buiten 1/30 s. geluid_check GOED. Geen stem, dus geen synchroon-meting; kaarten 5 tot 7 schuiven mee met de echte klik op Exploded view (15,8 s in de opname).
- 27 beelden bekeken (`commercie/filmpjes/regisseur-38/strook-proef4.jpg`) en 5 groot (eerste beeld, Figure from rig, lijst 9 gewrichten, Exploded view, heup).
- Zwak punt, eerlijk gezegd: het inzoomen op de heup is matig (de figuur blijft half in beeld), en kaart 4 staat lang (±7 s) omdat het scrollen naar de lijst en terug tijd kost.
