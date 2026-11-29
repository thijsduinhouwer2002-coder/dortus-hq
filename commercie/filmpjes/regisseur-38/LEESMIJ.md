# Regisseur 38: Short Click Joints Pro "Mixamo-rig naar printbare actiefiguur" (issue #543, staand 1080x1920, zonder stem)

Stand zo 29 nov 2026 ±18:05 NL.
- `mixamo.py`: echte opname, motor van regisseur-34/pro_stl.py. Vóór de opname bouwt `maak_fbx()` de robot van de studio (eigen werk, rig met `mixamorig:`-namen) en schrijft hem als `/tmp/fig/robot.fbx`, met `scene.blend` ernaast zodat de bestandskiezer daar opent. In beeld: File > Import > FBX met de muis (opname begint als de kiezer open is), dubbelklik op robot.fbx, botnamen in beeld, klik op de figuur, Figure from rig, muis langs de lijst, Exploded view, inzoomen op de heup.
- `stil38.py`: vaste tijdlijn, 7 kaarten. `montage38.py`: kaarten bovenin, 2,5 s eindbeeld Pro van de Beeldmaker (#513) erachter, muziek Mixkit 623.
- Workflow `.github/workflows/regisseur-38.yml`, release `regisseur-38` (ook `scherm-ruw.ts`, `muis.txt`, `tijden.json`, zodat de montage los opnieuw kan).

## Proef 1 (run 46278250605, GEZIEN)
- 24,3 s, 0 tijdstempels buiten 1/30 s, geluid_check GOED (-13,4 dB, piek -1,5 dB). `strook-proef1.jpg`.
- Vangnet: `menu File` (tesseract leest "File" als "fi") en dus `import` (via script). Niet aanbieden.
- **Figure from rig gaf op de FBX maar 4 scharnieren en geen kogels**: zonder Limit Rotation (zit niet in een FBX) krijgen elleboog en knie 0–135° en past de kogel van schouder en heup er niet naast. Een echte Mixamo-FBX heeft dat ook. Gemeld aan Bram: #549. Kaarten 4 ("A joint at every shoulder, elbow, hip and knee") en 6 ("Ball joints and hinges") kloppen nu dus NIET; pas aan op wat Pro na #549 echt geeft.
- Verder: robot te klein (afstand nu 1,45 x hoogte), inzoomen kwam in het been (nu 70 mm op 300 px), de lijst met gewrichten stond niet in beeld (OCR "4 joints" niet gevonden; nakijken waar de lijst staat als het actieve deel gekozen is).

## Proef 2 (run 46279056849, GEZIEN) en proef 3 (lokaal nagebootst, 29 nov ±18:00)
- Proef 2: 24,3 s, 0 tijdstempels buiten 1/30 s, geluid GOED, maar vangnet `menu Import` en `import`: de film begon met de robot al ingeladen. Nog steeds 4 scharnieren, geen kogels.
- Drie oorzaken gevonden en opgelost in `mixamo.py`:
  1. Vóór de opname telde de beeldteller niet door, dus de muis gleed maar 1/N van de weg en de klik op File viel naast het menu. Nu schuift `naar()` zonder opname zelf in kleine stapjes.
  2. File > Import > FBX gebruikt in Blender 5.3 de ingebouwde FBX-lezer, die in meters inlaadt en de millimeterschaal van de scène negeert (robot werd 0,2 mm). Nu: FBX wegschrijven in mm, daarna de scène terug op meters, zoals bij een koper met een nieuwe scène; robot is dan 0,22 m, voor Pro 220 mm. Vaste maten in mm gaan via `EMM["u"]`.
  3. De robot had geen huid; zonder gewichten laat de FBX-lezer de band met de rig weg en ziet Pro geen rig. Nu krijgt hij een Armature-modifier en elk hoekpunt gaat naar het dichtstbijzijnde bot (`huid_gewichten`), zoals een echte Mixamo-download (rig met schaal 0,001, huid eronder).
- Lokaal met Blender 5.3.0 onder Xvfb (GEZIEN): echte klik op File, Import, FBX, dubbelklik op robot.fbx, botnamen, Figure from rig: **vangnet leeg**, figuur 148 x 42 x 220 mm, zoom 295 px op 300. Figure from rig geeft ook zo maar 4 scharnieren en geen kogels: #549 geldt dus ook voor een echte import zoals een koper hem doet.

## Volgende run
1. Wacht op #549 (Bram). Draai dan de workflow met die zip (main of zijn tak) en kijk of er kogels in schouder en heup komen.
2. Kaarten 4 en 6 gelijk aan de echte regels uit `film.json`. Eerste beeld door de blinde test (set als `organisatie/blindtest/sets/click-joints-pro-short-stl-film.json`), keuring Daan, wachtrij met Related video 4-3l3MZZWPc.

## Proef 3 en 4 (29 nov ±19:20 tot 20:55, GEZIEN)
- Proef 3 (run 46294588348, zip van main na #549): 9 gewrichten (kogels in nek, schouders, heupen; scharnieren in ellebogen en knieën), vangnet leeg. Maar: geen actief deel na Figure from rig ("Mesh: select a mesh", het grootste deel was een verborgen tussendeel), de lijst stond onder de rand van het scherm, en de kaart bovenin lag over de knop Figure from rig.
- Proef 4 (run 46295729698, e1b6ef0): zichtbaar deel actief en geselecteerd, de hand scrolt de zijbalk naar de lijst "9 joints" en terug, kaart 3 onderin (y 1420), kaart 4 4,5 s. Kaarten 5 tot 7 lokaal verschoven naar de echte klik (`montage38.py` "5+2.3" enz.) en 0,5 s eerste beeld vooraf (`montage38.py --eerste <opn> <uit> poppins 21.0`). Resultaat in `marketing/wachtrij/2026-12-14-yt-short-pro-mixamo-stil.mp4`.
- Volgende keer: het scrollen sneller (de lijst zit na ±18 tikken), dan hoeft kaart 4 niet zo lang; en dieper inzoomen op de heup.

## Ronde 2 na Daan #563 (29 nov ±20:30 tot 21:05, lokaal opgenomen met Blender 5.3.0 onder Xvfb, GEZIEN)
- Exploded view schuift alleen deel B langs de lidas, 3 x kogelstraal (heup ±16 mm, elleboog ±8 mm; lokaal gemeten met delta_location). Over het hele figuur valt dat weg, dus nu eerst dichtbij en dan de klik.
- Nieuw verloop stap 4 tot 6 in `mixamo.py`: wiel 1 tik per beeld naar de lijst, 0,9 s stil (`film["lijst_inzet"]`, de montage snijdt de lijst groot uit), terug; heup naar het midden, wiel tot 30 mm ±480 px (`CJ_GROOT`), klik Exploded view; N verbergt de zijbalk; draaien om de heup.
- `montage38.py`: kaarten kunnen op een echt moment staan (`@uiteen`, `@vol` uit film.json delen), uitsnede van de lijst (`inzet`). `stil38.py`: nieuwe tijden.
- Uitkomst: 27,4 s, 822 beelden, 0 tijdstempels buiten 1/30 s, geluid GOED, vangnet leeg. `film-r2.json`, `strook-r2.jpg`. Eerste beeld `ontwerp/pro-short-mixamo/beelden/short-mixamo-r2-beeld1-1080x1920.jpg` (opname 18,2 s).
