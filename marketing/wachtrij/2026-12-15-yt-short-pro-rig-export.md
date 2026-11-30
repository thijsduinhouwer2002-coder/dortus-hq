# Short Click Joints Pro: van rig naar printbaar figuur in één knop (zonder stem)

- status: ingepland (YouTube Studio, di 1 dec 12:00, https://youtube.com/shorts/wnbd8g0cFg8; hoofdchat 30 nov ±21:00). Was: gekeurd, eerste beeld GESLAAGD (Gemini 1,0, `organisatie/blindtest/uitslag/click-joints-pro-short-rig-2026-11-30-1053.md`), Daan ja 8 (#640). **Pas plaatsen als Pro 1.2.12 of nieuwer in de winkel staat** (kogels in schouder en heup bij een rig zonder Limit Rotation, fix #549; zelfde voorwaarde als `2026-12-14-yt-short-pro-mixamo-stil.md`).
- kanaal: yt-short
- soort: video
- product: click-joints-pro
- opdracht: hoofdmanager in #628
- bestand: `marketing/wachtrij/2026-12-15-yt-short-pro-rig-export.mp4` (1080x1920, 30/1, 918 beelden, 30,6 s, 0 tijdstempels buiten 1/30 s, geluid_check GOED -13,5 dB piek -2,1 dB; GEZIEN met ffprobe 30 nov ±11:00)
- plaatsen: datum in de bestandsnaam is een voorstel (na de Mixamo-Short), de hoofdchat kiest
- Related video: 4-3l3MZZWPc
- eerste beeld: `ontwerp/pro-short-rig/beelden/short-rig-r1-beeld1-1080x1920.jpg` (beeld 8,0 s uit de opname met de kop), blinde test set `organisatie/blindtest/sets/click-joints-pro-short-rig.json`
- beeld: echte schermopname van Blender 5.3.0 met interface onder Xvfb 1080x1920 (`commercie/filmpjes/regisseur-43/rig43.py`, opgenomen 30 nov ±10:45 met de Pro-zip van main), metingen in `commercie/filmpjes/regisseur-43/film-r1.json`. De robot van Dortus (eigen werk) met een rig in Blender-namen (thigh.L, shin.L, upper_arm.L, forearm.L) en huid. In beeld met de echte muis en toetsen: botnamen, klik op de figuur, Figure from rig, wiel naar de lijst "9 joints" en terug, heup dichtbij, Exploded view (kogel boven de kom), wiel naar Export STL en klik, File > Import > STL om de map te bekijken, dubbelklik op click_joints: 10 STL-bestanden met datum en grootte, Esc. Vangnet leeg (elke klik raakte echt).
- Eerlijk over de opname: de eerste 0,5 s is beeld 8,0 s uit dezelfde opname (na Figure from rig) met de kop. De lijst gewrichten (1,3 s) en de lijst STL-bestanden (±2,5 s) staan als uitsnede van het echte scherm groter in het midden (montage, geen nagebouwd beeld). De muiswijzer is in de montage op de echte plek getekend. De namen Robot_A_A_..._B.stl zijn echt (zo noemt Pro de delen). Nergens staat dat wij printten, dat het past of dat het klikt.
- tekst in beeld (geen stem; Poppins ExtraBold op donkere band): "Rigged a character / in Blender?" (0,0 s) / "Pro reads the / bone names of your rig" (3,3 s) / "Click it, then / Figure from rig" (5,9 s, band onderin) / "9 joints in one click: / balls and hinges" (8,7 s) / "Zoom in / on the hip" (12,7 s) / "Exploded view: / ball and socket" (15,9 s, op de echte klik) / "Then one click / on Export STL" (18,1 s) / "One STL file / per part" (21,5 s, band onderin, op het openen van de kiezer) / "Print the Fit test first: / every printer is different" (25,9 s, op Esc); daarna 2,5 s eindbeeld Pro van de Beeldmaker (#513, Daan ja 8 #514)
- muziek: "Deep Urban", Eugenio Mininni (Mixkit, https://assets.mixkit.co/music/623/623.mp3), vanaf 175,9 s. Licentie: Mixkit Stock Music Free License (DERDEN, https://mixkit.co/license/#musicFree)
- gemaakt_door: Regisseur (30 nov 2026)

## Titel
Rigged character to 3D printable joints in one click | Blender

## Tekst
```
Rigged a character in Blender? Click Joints Pro reads the bone names of your rig and adds the joints in one click with Figure from rig: ball joints in the neck, shoulders and hips, hinges in the elbows and knees. Exploded view shows each joint on its own, and Export STL writes one file per part.
Print the Fit test first: every printer is different.

Click Joints Pro, add-on for Blender: https://duinhouwer8.gumroad.com/l/click-joints-pro?utm_source=youtube-short

Music: "Deep Urban" by Eugenio Mininni (Mixkit)

#blender #3dprinting #rigging #b3d #blenderaddon
```
Bron per bewering (GEZIEN in `commercie/filmpjes/regisseur-43/film-r1.json`, metingen): 9 gewrichten "9 joints · 2 rig · 2 mirror · 5 preset": Left/Right elbow Hinge 0–140°, Left/Right knee Hinge 0–120°, Neck Ball ±20°, Left/Right shoulder Ball ±30°, Left hip Ball ±22°, Right hip Ball ±30°. Rig-namen herkend door `herken()` in `click_joints/betaald/rig.py` (thigh.L HIP, shin.L KNEE, upper_arm.L SHOULDER, forearm.L ELBOW, spine.004 NECK; lokaal getoetst 30 nov). Export: 10 STL-bestanden in `click_joints/` naast robot.blend (`export_bestanden`); "one file per part" uit `click_joints/exporteer.py` ("Write every visible joint part as an STL").

## Controle (Regisseur, GEZIEN, 30 nov ±11:00 NL)
- ffprobe: 1080x1920, 30/1, 918 beelden, 30,6 s; 0 tijdstempels buiten 1/30 s. mpdecimate: 192 bijna gelijke beelden, waarvan 90 het eerste beeld en het eindbeeld (bedoeld stil), de rest losse beelden verspreid in rustmomenten (geen bevriezing langer dan 1 s). geluid_check GOED. Geen stem, dus geen synchroon-meting; kaarten "Exploded view", "One STL file" en "Print the Fit test" staan op de echte klik, het echte openen van de kiezer en de echte Esc.
- 32 beelden bekeken (`commercie/filmpjes/regisseur-43/strook-r1.jpg`), groot: eerste beeld, botnamen (4,0 s), lijst gewrichten (10,6 s), hip na Exploded view (17,5 s), bestandskiezer met de 10 STL's (24,0 s).
