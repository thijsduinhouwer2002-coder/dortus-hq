# TikTok: "Joints you can print? Part 3" (issue #1258)

Film: `film-stil.mp4` (17,9 s, 1080x1920, 30 bps, stil). Eerste beeld: `eerste-beeld.png`. Part 2: `../joints-2/`, Part 1: `../joints-1b/`.
Andere opening dan Part 1 en 2 (keurder #1250, Lotte #1256): geen geel vlak, een witte vraag met donkere rand recht op het beeld, en een herkenbaar dier dat meteen beweegt.

## Wat je ziet (alles echt)
1. 0 tot 5,0 s: badeend (Poly Haven, CC0) met licht en schaduw. De kop is het echte kopdeel met de bal uit de tool, het lijf het echte deel met de kom. De kop kijkt opzij en draait in 1,2 s naar de kijker, knikt (hooguit 18 graden) en kijkt rond. Draaien om de as van de kom kan: bal en kom zijn rond en de tool snijdt de kom als kegel (gewricht.js regel 5 en 125). Hook "Can your print turn its head?" en PART 3 tot 1,5 s.
2. 5,0 tot 7,4 s: de echte gewricht-maker (zelfde bestanden als dortus.com/tools/joint/, meetverzoeken geblokkeerd): klik op de hals, ingezoomd op Make joint met de muis op de knop, dan de twee delen.
3. 7,4 tot 14,4 s: de twee echte STL's (`rauw/eend_ball.stl`, `rauw/eend_socket.stl`) van opzij: eerst de hele eend, dan schuift een snijvlak door het midden van de bal en zoomt de camera in. Snedevlak kop lila, lijf crème. Kop even omhoog los, terug, knikt hooguit 25 graden (de tool zegt 30). Vorm niet veranderd.
4. 14,4 tot 17,9 s: eindbeeld dortus.com/tools/joint.

Uitslag van de tool (GEZIEN): "Cut at 74.2 mm of 118.0 mm. Width here 46.1 mm, ball 27.5 mm." en "Ball joint: 27.5 mm ball, 0.20 mm clearance. Room to tilt 30 degrees in every direction before the parts meet (that is the stop). Socket opening 23.4 mm. Print both parts, then press the ball straight into the socket." Geen losse stukken.

## Opnieuw maken (vraagt de site-repo dortus in /home/claude/dortus)
`pip install trimesh scikit-image scipy && python3 maak_model.py 110 && TX=300 TY=222 node opname_web.mjs && MODE=eend N=150 node toon.mjs && MODE=snede N=210 node toon.mjs && python3 maak_film.py`

## Plaatsen (hoofdchat of Roep), pas na ja van Daan of Lotte en blinde test GESLAAGD
- Posttekst: `Part 3: give your print a head that turns. Free ball joint maker in your browser: click the neck, get a ball part and a socket part. Print one joint first and check the fit. Duck model by Plat251, Poly Haven (CC0). #3dprinting #3dprint #articulated #stl #rubberduck`
- Link in bio of eerste commentaar: https://dortus.com/tools/joint/?utm_source=tiktok&utm_campaign=joints-3 (curl 200)
- Stil (geluid_check FOUT 'geen geluidsspoor', zoals de andere films): stem van Max (ElevenLabs) als `stem-elevenlabs.mp3` naast de film leggen, dan maakt `groei-tiktok-stem.yml` film.mp4 met geluid_check. AI-vraag van TikTok: eerlijk ja aanvinken als er een gemaakte stem onder staat.

## Voorleestekst (ElevenLabs), zin voor zin
1. Can your print turn its head?
2. This duck's head sits on a ball joint.
3. Click the neck, and hit Make joint.
4. You get a ball part and a socket part.
5. Cut open, the ball sits in the socket.
6. Point two millimeter clearance, and room to tilt thirty degrees each way.
7. Free in your browser at dortus dot com slash tools slash joint.
