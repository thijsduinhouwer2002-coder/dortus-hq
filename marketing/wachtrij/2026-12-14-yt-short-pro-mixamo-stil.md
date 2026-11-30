# Short Click Joints Pro: Mixamo-figuur naar printbare actiefiguur (zonder stem)

- status: ingepland (YouTube Studio, wo 2 dec 12:00, https://youtube.com/shorts/kZ2sTZCJ4fk; hoofdchat 30 nov ±21:00). Was: gekeurd (Daan ja 8, #567), eerste beeld GESLAAGD (Gemini 1,0, `organisatie/blindtest/uitslag/click-joints-pro-short-mixamo-2026-11-29-2120.md`). **Pas plaatsen als Pro 1.2.12 in de winkel staat** (bevat de fix van #549, Bram 29 nov 20:30 GEZIEN): live 1.2.9 geeft in een venster met de standaard View direction maar 4 scharnieren en geen kogels.
- kanaal: yt-short
- soort: video
- product: click-joints-pro
- opdracht: hoofdmanager 29 nov 15:40 in #543
- bestand: `marketing/wachtrij/2026-12-14-yt-short-pro-mixamo-stil.mp4` (ronde 2 na Daan #563: 1080x1920, 30/1, 822 beelden, 27,4 s, 0 tijdstempels buiten 1/30 s, geluid_check GOED -13,4 dB piek -2,1 dB; GEZIEN met ffprobe 29 nov ±21:05)
- plaatsen: datum in de bestandsnaam is een voorstel (na de wachtrij tot 13 dec), de hoofdchat kiest
- Related video: 4-3l3MZZWPc
- beeld: echte schermopname van Blender 5.3.0 met interface onder Xvfb 1080x1920 (`commercie/filmpjes/regisseur-38/mixamo.py`, opgenomen 29 nov ±20:45 met de Pro-zip van main na #549/1.2.12), metingen in `commercie/filmpjes/regisseur-38/film-r2.json`. De robot van Dortus (eigen werk) met een rig met `mixamorig:`-botnamen en huid, als FBX weggeschreven zoals een Mixamo-download. In beeld met de echte muis en toetsen: File > Import > FBX, dubbelklik op robot.fbx, botnamen, klik op de figuur, Figure from rig, snel met het wiel naar de lijst "9 joints" en terug, de heup naar het midden (Shift + middelste knop) en met het wiel dichtbij, klik op Exploded view (het been schuift los en de kogel komt vrij boven de kom), N verbergt de zijbalk zodat de weergave de hele breedte vult, rustig om de heup draaien. Vangnet leeg (elke klik raakte echt).
- Eerlijk over de opname: de eerste 0,5 s is beeld 18,2 s uit dezelfde opname (heup dichtbij na Exploded view) met de kop. De lijst met gewrichten staat 1,3 s als uitsnede van de echte zijbalk ±1,7 keer groot in het midden (montage, geen nagebouwd beeld). Het wegschrijven van de FBX vóór de opname doet het script. De muiswijzer is in de montage op de echte plek getekend. De naam "Robot_A_A_A..." in de kop van de 3D-weergave is echt (zo noemt Pro de delen). Nergens staat dat wij printten, dat het past of dat het klikt.
- tekst in beeld (geen stem; Poppins ExtraBold op donkere band): "Got a character / with a Mixamo rig?" (0,0 s) / "Pro reads the / Mixamo bone names" (3,5 s) / "Click it, then / Figure from rig" (6,1 s, band onderin zodat de knop bovenin vrij blijft) / "A joint at every shoulder, / elbow, hip and knee" (8,9 s) / "Zoom in / on the hip" (12,8 s) / "Exploded view: / every part on its own" (15,5 s, op de echte klik) / "A ball joint in each / hip and shoulder" (18,1 s, op N) / "Print the Fit test first: / every printer is different" (21,7 s); daarna 2,5 s eindbeeld Pro van de Beeldmaker (#513, Daan ja 8 #514)
- muziek: "Deep Urban", Eugenio Mininni (Mixkit, https://assets.mixkit.co/music/623/623.mp3), vanaf 175,9 s. Licentie: Mixkit Stock Music Free License (DERDEN, https://mixkit.co/license/#musicFree)
- gemaakt_door: Regisseur (29 nov 2026)

## Titel
Mixamo character to a poseable 3D printed figure | Blender

## Tekst
```
Got a character with a Mixamo rig? Click Joints Pro reads the Mixamo bone names and adds the joints in one click with Figure from rig: ball joints in the neck, shoulders and hips, hinges with an end stop in the elbows and knees. Exploded view shows every part on its own.
Print the Fit test first: every printer is different.

Click Joints Pro, add-on for Blender: https://duinhouwer8.gumroad.com/l/click-joints-pro?utm_source=youtube-short

Music: "Deep Urban" by Eugenio Mininni (Mixkit)

#blender #3dprinting #mixamo #b3d #blenderaddon
```
Bron per bewering (GEZIEN in `commercie/filmpjes/regisseur-38/film-r2.json`, metingen.regels): 9 gewrichten: Left/Right elbow en knee "Hinge 0–135° preset", Neck "Ball ±20°", Left/Right shoulder "Ball ±30°", Left hip "Ball ±22°", Right hip "Ball ±30°". "Hinge with an end stop" uit `betaald/figuur.py` (PRESETS). "Reads the Mixamo bone names": Figure from rig herkent elk Mixamo-voorvoegsel (#526, Daan ja #538). Figure from rig en Exploded view zitten in de live Pro 1.2.9 (`platformen/blender/pro-1.2.9.md`); de kogels in een venster pas na #549.

## Controle (Regisseur, GEZIEN, 29 nov ±21:05 NL, ronde 2)
- ffprobe: 1080x1920, 30/1, 822 beelden, 27,4 s; 0 tijdstempels buiten 1/30 s. geluid_check GOED. Geen stem, dus geen synchroon-meting; kaarten "Exploded view" en "A ball joint..." staan op de echte klik en de echte N-toets (film-r2.json delen: uiteen 15,0 s, vol 17,6 s in de opname).
- 28 beelden bekeken (`commercie/filmpjes/regisseur-38/strook-r2.jpg`), groot: eerste beeld, lijst-uitsnede (10,3 s), klik Exploded view (15,7 s), na N (20,0 s).
- Moet-punten Daan #563: C1 zijbalk weg vanaf 18,1 s (N), weergave 1080 breed, heup 443 px op 30 mm; tussen 12,8 en 18 s staat de zijbalk er nog, want de knop Exploded view zit erin. C2 kaart 4 nu 3,9 s, met de lijst 1,3 s groot en leesbaar, scrollen 1 tik per beeld. C3 Exploded view nu dichtbij: het been schuift ±16 mm (GEZIEN lokaal, delta_location Pro) en de kogel komt vrij boven de groene kom. C4 heup dichtbij: kom ±270 px op 1080 (±1/4), kogel ±170 px, label Right hip ±30° van Pro zelf in beeld.
